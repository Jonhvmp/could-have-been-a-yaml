<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { useData, withBase } from 'vitepress'
import { data } from '../../data/demo.data'
import { kindOf } from '../kinds'
import Tree from './Tree.vue'

interface Pair { at: string; say: string; file: string; key: string; claim: string }
const { frontmatter: f, lang } = useData()
const demo = computed(() => data[lang.value === 'pt-BR' ? 'pt' : 'en'])
const pairs = computed<Pair[]>(() => f.value.call.pairs)

// The words on the left and the lines on the right must exist in the example base. If not, the build stops.
for (const p of pairs.value) {
  if (!demo.value.transcript.some((l) => l.at === p.at && l.text.includes(p.say))) throw new Error(`not in the transcript: ${p.say}`)
  if (!demo.value.files[p.file]?.includes(p.claim)) throw new Error(`not in ${p.file}: ${p.claim}`)
}
const said = computed(() => demo.value.transcript.map((l) => {
  const bits: { text: string; pair: number }[] = []
  let rest = l.text
  pairs.value.forEach((p, i) => {
    const at = p.at === l.at ? rest.indexOf(p.say) : -1
    if (at < 0) return
    if (at) bits.push({ text: rest.slice(0, at), pair: -1 })
    bits.push({ text: p.say, pair: i })
    rest = rest.slice(at + p.say.length)
  })
  if (rest) bits.push({ text: rest, pair: -1 })
  return { ...l, bits }
}))
const written = computed(() => [...new Set(pairs.value.map((p) => p.file))].map((file) => ({
  file, kind: kindOf(file), lines: pairs.value.map((p, i) => ({ ...p, i })).filter((p) => p.file === file)
})))

// ---- the signature moment: what was said is marked, crosses over and becomes a line ----
const stage = ref<HTMLElement>()
const done = ref(0)          // how many lines have been written
const active = ref(-1)       // the pair being shown
const touched = ref(false)   // the visitor took over
const thread = ref('')
let alive = true
let timer = 0
const wait = (ms: number) => new Promise((r) => (timer = window.setTimeout(r, ms)))
const at = (side: string, i: number) => stage.value?.querySelector<HTMLElement>(`[data-${side}="${i}"]`)

function connect(i: number) {
  const [a, b, s] = [at('said', i), at('line', i), stage.value]
  if (!a || !b || !s) return
  const box = s.getBoundingClientRect()
  const last = [...a.getClientRects()].pop()!
  const to = b.getBoundingClientRect()
  // Straight to the margin, then it bends in the gap, so it never runs over the words.
  const edge = a.closest('.said')!.getBoundingClientRect().right - box.left + 8
  const endsTurn = a.closest('.turn')!.textContent!.trim().endsWith(a.textContent!.trim())
  const start = endsTurn ? last.right - box.left + 4 : edge
  const [y1, x2, y2] = [last.top + last.height / 2 - box.top, to.left - box.left - 5, to.top + 17 - box.top]
  const mid = (edge + x2) / 2
  thread.value = x2 > edge ? `M${start} ${y1} L${edge} ${y1} C${mid} ${y1} ${mid} ${y2} ${x2} ${y2}` : ''
}
async function write(i: number) {
  active.value = i
  thread.value = ''
  await wait(560)
  const [a, b, s] = [at('said', i), at('line', i), stage.value]
  if (!alive || touched.value || !a || !b || !s) return
  const [box, from, to] = [s.getBoundingClientRect(), a.getBoundingClientRect(), b.getBoundingClientRect()]
  const ghost = document.createElement('span')
  ghost.className = 'flying'
  ghost.dataset.kind = kindOf(pairs.value[i].file)
  ghost.textContent = pairs.value[i].say
  ghost.style.width = `${Math.max(from.width, 120)}px`
  s.append(ghost)
  const move = (r: DOMRect) => `translate(${r.left - box.left}px, ${r.top - box.top}px)`
  await ghost.animate([
    { transform: move(from), opacity: 1, fontVariationSettings: '"MONO" 0, "CASL" 1' },
    { transform: move(to), opacity: 1, offset: 0.86, fontVariationSettings: '"MONO" 1, "CASL" 0' },
    { transform: move(to), opacity: 0, fontVariationSettings: '"MONO" 1, "CASL" 0' }
  ], { duration: 900, easing: 'cubic-bezier(.6,.05,.2,1)' }).finished.catch(() => {})
  ghost.remove()
  if (!alive) return
  done.value = Math.max(done.value, i + 1)
  await nextTick()
  connect(i)
}
async function play() {
  touched.value = false
  done.value = 0
  active.value = -1
  thread.value = ''
  await wait(700)
  for (let i = 0; i < pairs.value.length; i++) {
    if (!alive || touched.value) return
    await write(i)
    await wait(1100)
  }
}
function show(i: number) {
  touched.value = true
  done.value = pairs.value.length
  active.value = i
  nextTick(() => connect(i))
}
const redraw = () => active.value >= 0 && done.value > active.value && connect(active.value)
onMounted(() => {
  window.addEventListener('resize', redraw)
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { show(0); return }
  ;(document.fonts?.ready ?? Promise.resolve()).then(() => alive && !touched.value && play())
})
onBeforeUnmount(() => { alive = false; clearTimeout(timer); window.removeEventListener('resize', redraw) })

// ---- ask ----
const question = ref(0)
const answer = computed(() => demo.value.ask[question.value].output.split('\n').map((l) => l.split(/(\[[\d-]{10}[^\]]*\])/)))
</script>

<template>
  <main class="home">
    <section class="home-call" aria-labelledby="home-title">
      <header>
        <h1 id="home-title">{{ f.call.title[0] }} <span class="typed">{{ f.call.title[1] }}</span></h1>
        <p>{{ f.call.lead }}</p>
        <p class="go">
          <a class="cta" :href="withBase(f.call.start.link)">{{ f.call.start.text }}</a>
          <a class="marked-link" :href="f.call.template.link">{{ f.call.template.text }}</a>
        </p>
      </header>
      <div ref="stage" class="stage">
        <div class="said">
          <p class="stage-label">{{ f.call.said }}</p>
          <p v-for="l in said" :key="l.at + l.who" class="turn"><span class="who">{{ l.who.split(' ')[0] }} <time>{{ l.at }}</time></span>
            <template v-for="(b, j) in l.bits" :key="j"><span v-if="b.pair >= 0" role="button" tabindex="0" class="phrase" :data-said="b.pair" :data-kind="kindOf(pairs[b.pair].file)"
              :class="{ on: active === b.pair || done > b.pair, now: active === b.pair }" @click="show(b.pair)" @keydown.enter="show(b.pair)" @keydown.space.prevent="show(b.pair)" @mouseenter="done >= pairs.length && show(b.pair)">{{ b.text }}</span><template v-else>{{ b.text }}</template></template></p>
        </div>
        <div class="written" :class="{ waiting: done < pairs.length }">
          <p class="stage-label">{{ f.call.written }}</p>
          <div v-for="g in written" :key="g.file" class="sheet" :data-kind="g.kind">
            <p class="sheet-name"><span class="mark" :data-kind="g.kind">{{ g.file }}</span></p>
            <button v-for="l in g.lines" :key="l.i" type="button" class="entry" :data-line="l.i" :class="{ in: done > l.i, now: active === l.i }"
              @click="show(l.i)" @mouseenter="done >= pairs.length && show(l.i)"><b>{{ l.key }}:</b> {{ l.claim }}</button>
          </div>
        </div>
        <svg class="thread" aria-hidden="true"><path v-if="thread" :key="thread" :d="thread" pathLength="1" :data-kind="active >= 0 ? kindOf(pairs[active].file) : ''" /></svg>
      </div>
      <p class="stage-note">{{ f.call.note }} <button type="button" class="again" @click="play">{{ f.call.again }}</button></p>
    </section>

    <section class="home-ask">
      <h2>{{ f.ask.title }}</h2>
      <p>{{ f.ask.lead }}</p>
      <div class="ask">
        <div class="questions" role="group" :aria-label="f.ask.title">
          <button v-for="(q, i) in f.ask.questions" :key="q" type="button" :aria-pressed="question === i" @click="question = i">{{ q }}</button>
        </div>
        <div class="answer" aria-live="polite">
          <p class="answer-command"><span>$</span> {{ demo.ask[question].command }}</p>
          <pre :key="question" tabindex="0"><span v-for="(l, i) in answer" :key="i" class="row" :class="{ top: l[0].startsWith('#') }" :style="{ '--i': Math.min(i, 24) }"><template v-for="(b, j) in l" :key="j"><span v-if="j % 2" class="mark" data-kind="meeting">{{ b }}</span><template v-else>{{ b }}</template></template>{{ '\n' }}</span></pre>
        </div>
      </div>
    </section>

    <section class="home-when">
      <h2>{{ f.when.title }}</h2>
      <dl>
        <div v-for="w in f.when.steps" :key="w.key">
          <dt><a :href="withBase(w.link)">{{ w.key }}</a></dt>
          <dd><q>{{ w.say }}</q> {{ w.text }}</dd>
        </div>
      </dl>
    </section>

    <section class="home-files">
      <h2>{{ f.files.title }}</h2>
      <p>{{ f.files.lead }}</p>
      <Tree />
    </section>

    <section class="home-not">
      <h2>{{ f.not.title }}</h2>
      <p v-for="n in f.not.lines" :key="n" class="comment">{{ n }}</p>
    </section>

    <section class="home-start">
      <h2>{{ f.start.title }}</h2>
      <ol><li v-for="s in f.start.steps" :key="s">{{ s }}</li></ol>
      <p class="go"><a class="cta" :href="withBase(f.start.link)">{{ f.start.text }}</a> <a class="marked-link" :href="withBase(f.start.explain.link)">{{ f.start.explain.text }}</a></p>
    </section>
    <footer class="home-end">{{ f.end }}</footer>
  </main>
</template>
