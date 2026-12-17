<script setup lang="ts">
import { computed } from 'vue'
import { useData, withBase } from 'vitepress'
import DefaultTheme from 'vitepress/theme-without-fonts'
import PageTools from './components/PageTools.vue'

const { page, lang, frontmatter } = useData()
const section = computed(() => page.value.relativePath.replace(/^pt\//, '').split('/')[0])
const isPt = computed(() => lang.value === 'pt-BR' || (page.value.isNotFound && typeof location !== 'undefined' && location.pathname.includes('/pt/')))
</script>

<template>
  <div class="site" :data-section="section">
    <DefaultTheme.Layout>
      <template #doc-before><PageTools v-if="!frontmatter.home" /></template>
      <template #not-found>
        <main class="lost">
          <p class="lost-code">404:</p>
          <h1>{{ isPt ? 'Essa página podia ter sido um YAML.' : 'This page could have been a YAML.' }}</h1>
          <p>{{ isPt ? 'Não é nem uma página. O endereço mudou ou nunca existiu.' : 'It is not even a page. The address changed, or never existed.' }}</p>
          <p><a class="marked-link" :href="withBase(isPt ? '/pt/' : '/')">{{ isPt ? 'Voltar ao começo' : 'Back to the start' }}</a></p>
        </main>
      </template>
    </DefaultTheme.Layout>
  </div>
</template>
