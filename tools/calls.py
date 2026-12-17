#!/usr/bin/env python3
"""Agent tool for a calls base: plain files in, short context packs out. Needs Python 3.9+ and PyYAML."""
import argparse
import json
import re
import shlex
import subprocess
import sys
import time
import unicodedata
from datetime import date
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing: pip install -r requirements.txt")

HOME = Path(__file__).resolve().parent.parent
ROOT = HOME
SCHEMA = yaml.safe_load((HOME / "schema/records.yaml").read_text(encoding="utf-8"))
KINDS = {"person": "people", "organization": "organizations", "project": "projects"}
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"


# ---------- reading ----------
class Dumper(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)


def read(path):
    return path.read_text(encoding="utf-8")


def front(path):
    """Split a Markdown file into (frontmatter text, body)."""
    m = re.match(r"---\n(.*?)\n---\n", read(path), re.S)
    if not m:
        sys.exit(f"{path}: no YAML frontmatter")
    return m.group(1), read(path)[m.end():]


def parse(text, path):
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as e:
        where = getattr(e, "problem_mark", None)
        sys.exit(f"{rel(path)}: invalid YAML{f' near line {where.line + 1}' if where else ''}: {getattr(e, 'problem', e)}")
    return data


PLACEHOLDER = re.compile(r"\{[a-z][^{}:\n]*\}")


def rel(path):
    return path.relative_to(ROOT).as_posix()


def load():
    db = {"meeting": {}, "person": {}, "organization": {}, "project": {}, "blank": []}

    def add(kind, rid, path, text):
        if PLACEHOLDER.search(text):
            db["blank"].append(rel(path))
            return
        rec = parse(text, path)
        if not isinstance(rec, dict):
            sys.exit(f"{rel(path)}: expected a mapping")
        rec["_path"] = path
        db[kind][rid] = rec

    for p in sorted(ROOT.glob("meetings/*/*/meeting.md")):
        add("meeting", p.parent.name, p, front(p)[0])
    for kind, folder in KINDS.items():
        for p in sorted((ROOT / folder).glob("*.yaml")):
            add(kind, p.stem, p, read(p))
    for name in ("decisions", "commitments"):
        p = ROOT / f"ledger/{name}.yaml"
        db[name] = (parse(read(p), p) if p.exists() else None) or []
    db["notes"] = {p.stem: p for p in sorted((ROOT / "notes").glob("*.md"))}
    return db


def config():
    p = ROOT / "config.yaml"
    return (yaml.safe_load(read(p)) if p.exists() else None) or {}


def as_list(value):
    return value if isinstance(value, list) else [] if value is None else [value]


def cite(src):
    return ", ".join(str(s) for s in as_list(src))


def norm(text):
    return "".join(c for c in unicodedata.normalize("NFD", str(text).lower()) if unicodedata.category(c) != "Mn")


def meetings_of(db, key, rid):
    return [mid for mid, m in db["meeting"].items() if rid in as_list(m.get(key))]


# ---------- index ----------
def build_index(db):
    tally = {}
    for c in db["commitments"]:
        tally[c.get("status")] = tally.get(c.get("status"), 0) + 1
    idx = {
        "meetings": [
            {"id": mid, "kind": m.get("kind"), "title": m.get("title"), "participants": as_list(m.get("participants")),
             "organizations": as_list(m.get("organizations")), "projects": as_list(m.get("projects")),
             "summary": m.get("summary"), "path": rel(m["_path"])}
            for mid, m in sorted(db["meeting"].items(), reverse=True)],
        "people": [
            {"id": i, "name": p.get("name"), "aliases": as_list(p.get("aliases")), "relation": p.get("relation"),
             "organizations": [o.get("org") for o in as_list(p.get("organizations"))], "headline": p.get("headline"),
             "meetings": len(meetings_of(db, "participants", i)), "research": (p.get("research") or {}).get("status")}
            for i, p in db["person"].items()],
        "organizations": [
            {"id": i, "name": o.get("name"), "aliases": as_list(o.get("aliases")), "relation": o.get("relation"),
             "headline": o.get("headline"), "research": (o.get("research") or {}).get("status")}
            for i, o in db["organization"].items()],
        "projects": [
            {"id": i, "name": p.get("name"), "kind": p.get("kind"), "status": p.get("status"),
             "headline": p.get("headline"), "next_step": p.get("next_step")} for i, p in db["project"].items()],
        "notes": [rel(p) for p in db["notes"].values()],
        "ledger": {"decisions": len(db["decisions"]), "commitments": tally},
    }
    return "# Generated, never edit. Rebuild: python3 tools/calls.py index\n" + yaml.dump(
        idx, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=240)


def cmd_index(_):
    (ROOT / "index.yaml").write_text(build_index(load()), encoding="utf-8")
    print("index.yaml written")


# ---------- check ----------
PRIVATE = {
    "e-mail": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "phone": re.compile(r"\+\d{1,3}[ -]?\(?\d{2,4}\)?[ -]?\d{3,5}[ -]?\d{3,4}\b|\(\d{2,3}\) ?\d{3,5}[ -]\d{4}\b"
                        r"|(?<![\w-])\d{2,3}[ -]\d{4,5}[ -]\d{4}\b|(?<![\w-])\d{3}[-.]\d{3}[-.]\d{4}\b"),
    "national id": re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|(?<![\w-])\d{3}-\d{2}-\d{4}(?![\w-])"),
}


def problems(db):
    bad = [f"{b}: template not filled, {{placeholders}} left" for b in db["blank"]]
    known = set(db["meeting"]) | set(db["notes"]) | {"owner"}

    def fields(where, rec, spec):
        if not isinstance(rec, dict):
            bad.append(f"{where}: expected a mapping")
            return
        allowed = set(spec["required"]) | set(spec.get("optional", []))
        bad.extend(f"{where}: missing {k}" for k in spec["required"] if rec.get(k) in (None, ""))
        for k, v in rec.items():
            if k.startswith("_"):
                continue
            if k not in allowed:
                bad.append(f"{where}: unknown field {k}")
            elif isinstance(spec.get(k), list) and v not in spec[k]:
                bad.append(f"{where}: {k}={v} not allowed, use one of {', '.join(spec[k])}")

    def source(where, src):
        bad.extend(f"{where}: unknown src {s}" for s in as_list(src)
                   if s not in known and not str(s).startswith("https://"))

    def refs(where, kind, ids):
        bad.extend(f"{where}: unknown {kind} {i}" for i in as_list(ids) if i not in db[kind])

    def private(where, text):
        text = re.sub(r"https://\S+", "", text)
        bad.extend(f"{where}: {label} found, keep it out of records" for label, rx in PRIVATE.items() if rx.search(text))

    for kind in ("meeting", "person", "organization", "project"):
        for rid, rec in db[kind].items():
            where = rel(rec["_path"])
            fields(where, rec, SCHEMA["records"][kind])
            if rec.get("id") != rid:
                bad.append(f"{where}: id differs from the path")
            if not re.fullmatch(SLUG, rid):
                bad.append(f"{where}: id is not kebab-case")
            for group in ("facts", "terms"):
                for n, f in enumerate(as_list(rec.get(group)), 1):
                    fields(f"{where} {group} {n}", f, SCHEMA["fact"])
                    if isinstance(f, dict):
                        source(f"{where} {group} {n}", f.get("src"))
            if rec.get("research"):
                fields(f"{where} research", rec["research"], SCHEMA["records"]["research"])
            if kind != "meeting":
                private(where, read(rec["_path"]))

    for mid, m in db["meeting"].items():
        where = rel(m["_path"])
        refs(where, "person", as_list(m.get("participants")) + as_list(m.get("mentioned")))
        refs(where, "organization", m.get("organizations"))
        refs(where, "project", m.get("projects"))
        refs(where, "meeting", m.get("follows"))
        if not mid.startswith(str(m.get("date"))) or m["_path"].parent.parent.name != mid[:4]:
            bad.append(f"{where}: date differs from the path")
        if m.get("recorder") != "none" and not m.get("original") and not (m["_path"].parent / "transcript.md").exists():
            bad.append(f"{where}: transcript.md missing and no `original` saying where it is")
        for target in re.findall(r"\]\((?!https?:|#)([^)\s]+)\)", front(m["_path"])[1]):
            if not (m["_path"].parent / target.split("#")[0]).exists():
                bad.append(f"{where}: broken link {target}")
    for p in db["person"].values():
        refs(rel(p["_path"]), "organization", [o.get("org") for o in as_list(p.get("organizations"))])
    for p in db["project"].values():
        refs(rel(p["_path"]), "organization", p.get("organizations"))
        refs(rel(p["_path"]), "person", p.get("people"))

    for name in ("decisions", "commitments"):
        ids = [r.get("id") for r in db[name]]
        for rec in db[name]:
            where = f"ledger/{name}.yaml {rec.get('id')}"
            private(where, "\n".join(str(v) for v in rec.values()) if isinstance(rec, dict) else "")
            fields(where, rec, SCHEMA["ledger"][name])
            source(where, rec.get("src"))
            refs(where, "project", rec.get("projects"))
            if ids.count(rec.get("id")) > 1:
                bad.append(f"{where}: duplicate id")
            bad.extend(f"{where}: replaces unknown {r}" for r in as_list(rec.get("replaces")) if r not in ids)
            if name == "decisions":
                refs(where, "person", rec.get("by"))
            else:
                refs(where, "person", as_list(rec.get("owner")) + as_list(rec.get("to")))
                if rec.get("status") == "done" and not rec.get("evidence"):
                    bad.append(f"{where}: done without evidence")
    owner = config().get("owner")
    if owner and owner not in db["person"]:
        bad.append(f"config.yaml: owner {owner} has no record in people/")
    if not bad:
        idx = ROOT / "index.yaml"
        if not idx.exists() or read(idx) != build_index(db):
            bad.append("index.yaml: stale, run `calls.py index`")
    return bad


def cmd_check(_):
    db = load()
    bad = problems(db)
    names = {"meeting": "meetings", **KINDS, "decisions": "decisions", "commitments": "commitments"}
    print("\n".join(bad) if bad else "ok: " + ", ".join(f"{len(db[k])} {v}" for k, v in names.items()))
    return 1 if bad else 0


# ---------- asking ----------
def resolve(db, query):
    hits = []
    for kind in KINDS:
        for rid, rec in db[kind].items():
            names = [norm(n) for n in [rid, rec.get("name")] + as_list(rec.get("aliases"))]
            if norm(query) in names:
                return [(kind, rid)]
            if any(norm(query) in n for n in names):
                hits.append((kind, rid))
    return hits


def fact_line(f):
    extra = [x for x in (f.get("confidence") if f.get("confidence") not in (None, "high") else None,
                         f"until {f['until']}" if f.get("until") else None) if x]
    return f"- {f['type']}: {f['claim']}" + (f" ({', '.join(extra)})" if extra else "") + f" [{cite(f['src'])}]"


def owed_line(c):
    return (f"- [{c['status']}] {'+'.join(as_list(c['owner']))}: {c['what']}"
            + (f" (due {c['due']})" if c.get("due") else "") + f" [{cite(c['src'])}]")


def section(title, lines):
    if lines:
        print(f"\n## {title}\n" + "\n".join(lines))


def cmd_brief(a):
    db, owner, missing = load(), config().get("owner"), 0
    for query in a.ids:
        hits = resolve(db, query)
        if len(hits) != 1:
            print(f"{query}: " + ("not found" if not hits else "which one? " + ", ".join(h[1] for h in hits)) + "\n")
            missing = 1
            continue
        kind, rid = hits[0]
        rec = db[kind][rid]
        print(f"# {rec['name']} ({kind} {rid}, {rec.get('relation') or rec['kind'] + ', ' + rec['status']})\n{rec['headline']}")
        for k in ("aliases", "site", "stage", "next_step", "links"):
            if rec.get(k):
                print(f"{k}: {cite(rec[k])}")
        for o in as_list(rec.get("organizations")):
            oid, role = (o["org"], o.get("role")) if isinstance(o, dict) else (o, None)
            print(f"org: {oid}" + (f", {role}" if role else "") + f". {db['organization'].get(oid, {}).get('headline', '')}")
        section("Facts", [fact_line(f) for f in as_list(rec.get("facts"))])
        section("Terms", [fact_line(f) for f in as_list(rec.get("terms"))])
        section("How to talk", [f"- {x}" for x in as_list(rec.get("how_to_talk"))])
        section("Open questions", [f"- {x}" for x in as_list(rec.get("open_questions"))])
        key = {"person": "participants", "organization": "organizations", "project": "projects"}[kind]
        mids = sorted(meetings_of(db, key, rid), reverse=True)
        projects = {rid} if kind == "project" else {
            i for i, p in db["project"].items() if rid in as_list(p.get("people")) + as_list(p.get("organizations"))}
        # The owner and partners are in everything: show only what they owe, not every decision.
        ours = rid == owner or rec.get("relation") in ("owner", "partner", "own")
        if kind != "project":
            section("Projects", [f"- {i} ({db['project'][i]['status']}): {db['project'][i]['next_step']}" for i in sorted(projects)])
        section("Meetings, newest first", [f"- {m}: {db['meeting'][m]['summary']}" for m in mids[:a.limit]])
        section("Decisions that hold", [] if ours else [
            f"- {d['date']}: {d['what']} [{cite(d['src'])}]" for d in db["decisions"] if d["status"] == "holds"
            and (projects & set(as_list(d.get("projects"))) or set(as_list(d["src"])) & set(mids))][-a.limit:])
        owed = [c for c in db["commitments"] if c["status"] in ("open", "unverified") and (
            rid in as_list(c["owner"]) + as_list(c.get("to")) or (not ours and projects & set(as_list(c.get("projects")))))]
        section("Owed", [owed_line(c) for c in sorted(owed, key=lambda c: (c["status"] != "open", str(c.get("due") or "9999")))[:a.limit * 2]])
        r = rec.get("research")
        if r:
            print(f"\nresearch: {r['status']}" + (f", checked {r['checked']}" if r.get("checked") else "")
                  + (f". not found: {'; '.join(as_list(r['not_found']))}" if r.get("not_found") else ""))
        print()
    return missing


def cmd_find(a):
    words = [norm(w) for w in a.words]
    files = [p for k in KINDS.values() for p in (ROOT / k).glob("*.yaml")]
    files += [*(ROOT / "ledger").glob("*.yaml"), *(ROOT / "notes").glob("*.md"), *ROOT.glob("meetings/*/*/*.md")]
    shown = 0
    for p in sorted(files, reverse=True):
        if p.name == "transcript.md" and not a.transcripts:
            continue
        for n, line in enumerate(read(p).splitlines(), 1):
            low = norm(line)
            if all(w in low for w in words):
                at = max(0, low.find(words[0]) - 110)
                print(f"{rel(p)}:{n}: {line.strip()[at:at + 300]}")
                shown += 1
                if shown >= a.limit:
                    print(f"(stopped at {a.limit}; use more words or raise --limit)")
                    return 0
    if not shown:
        print("nothing found" + ("" if a.transcripts else "; try --transcripts"))
    return 0


def cmd_open(a):
    db = load()
    rows = [c for c in db["commitments"] if c["status"] == "open" or (a.all and c["status"] == "unverified")]
    if a.owner:
        rows = [c for c in rows if a.owner in as_list(c["owner"])]
    rows.sort(key=lambda c: (str(c.get("due") or "9999"), cite(c["src"])))
    today = date.today().isoformat()
    for c in rows:
        print(("LATE " if c.get("due") and str(c["due"]) < today else "") + f"{c['id']} {owed_line(c)[2:]}")
    if not rows:
        print("nothing open")
    old = sum(c["status"] == "unverified" for c in db["commitments"])
    if old and not a.all:
        print(f"({old} older items nobody checked: --all)")


def cmd_gaps(_):
    db = load()
    active = [p for p in db["project"].values() if p["status"] in ("active", "waiting")]
    rows = []
    for kind in ("person", "organization"):
        for rid, rec in db[kind].items():
            live = sum(rid in as_list(p.get("people")) + as_list(p.get("organizations")) for p in active)
            status, questions = rec["research"]["status"], as_list(rec.get("open_questions"))
            if status != "done" or questions:
                rows.append((-live, status, kind, rid, questions))
    for live, status, kind, rid, questions in sorted(rows, key=lambda r: r[:4]):
        print(f"{rid} ({kind}, research {status}, {-live} live projects)" + "".join(f"\n  ? {q}" for q in questions))
    if not rows:
        print("no gaps")


# ---------- writing ----------
def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", norm(text)).strip("-")


def cmd_new(a):
    if a.kind == "meeting":
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-" + SLUG, a.id):
            sys.exit("a meeting id is yyyy-mm-dd-english-slug")
        target, source = ROOT / "meetings" / a.id[:4] / a.id / "meeting.md", "meeting.md"
    else:
        if not re.fullmatch(SLUG, a.id):
            sys.exit("an id is lowercase kebab-case")
        target, source = ROOT / KINDS[a.kind] / f"{a.id}.yaml", f"{a.kind}.yaml"
    if target.exists():
        sys.exit(f"{rel(target)} already exists")
    target.parent.mkdir(parents=True, exist_ok=True)
    text = read(HOME / "templates" / source)
    if a.kind == "meeting":
        text = text.replace("{yyyy-mm-dd}-{english-slug}", a.id).replace("date: {yyyy-mm-dd}", f"date: {a.id[:10]}")
    else:
        text = re.sub(r"^id: .*$", f"id: {a.id}", text, count=1, flags=re.M)
        text = text.replace("{yyyy-mm-dd}", date.today().isoformat())
    target.write_text(text, encoding="utf-8")
    print(rel(target))


def cmd_init(a):
    cfg = config()
    if cfg.get("owner"):
        sys.exit(f"already set up for {cfg['owner']}; edit config.yaml")
    pid, today = slug(a.name), date.today().isoformat()
    if not pid:
        sys.exit("write the name with letters")
    quoted = json.dumps(a.name, ensure_ascii=False)
    person = ROOT / f"people/{pid}.yaml"
    person.parent.mkdir(parents=True, exist_ok=True)
    org = ""
    if a.company:
        oid = slug(a.company)
        (ROOT / "organizations").mkdir(exist_ok=True)
        (ROOT / f"organizations/{oid}.yaml").write_text(
            f"id: {oid}\nname: {json.dumps(a.company, ensure_ascii=False)}\naliases: []\nrelation: own\n"
            f'headline: "The company of the owner of this base."\nfacts: []\nopen_questions: []\n'
            f"research: {{status: done, checked: {today}}}\nupdated: {today}\n", encoding="utf-8")
        org = f"organizations: [{{org: {oid}}}]\n"
    person.write_text(
        f"id: {pid}\nname: {quoted}\naliases: []\nrelation: owner\n{org}"
        f'headline: "Owner of this base."\nfacts: []\nresearch: {{status: done, checked: {today}}}\nupdated: {today}\n', encoding="utf-8")
    path = ROOT / "config.yaml"
    path.write_text(re.sub(r"^owner:.*$", f"owner: {pid}", read(path), count=1, flags=re.M), encoding="utf-8")
    cmd_index(a)
    print(f"ready, owner is {pid}. Next: add how transcribers misspell the name to `aliases` in {rel(person)}")


# ---------- transcripts ----------
WISPR = "Library/Application Support/Wispr Flow/meetings"
SLAIKY = "Documents/Slaiky/Transcripts"
LINE = re.compile(r"^\**\[?(\d{1,2}(?::\d{2}){1,2})\]?\**[ \t]*(?:([^:*\n]{1,60}?):\**[ \t]+)?(.*)$")
END = "__END__"


def shell(script, host):
    cmd = ["bash", "-c", script] if host == "local" else [
        "ssh", "-o", "ConnectTimeout=8", "-o", "BatchMode=yes", host, script]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=40)
    if r.returncode:
        raise OSError(r.stderr.strip()[:200] or "could not read the transcript")
    return r.stdout


def seconds(stamp):
    total = 0
    for part in str(stamp).split(":"):
        total = total * 60 + int(part)
    return total


def clock(sec):
    return f"{sec // 60:02d}:{sec % 60:02d}"


def parse_wispr(raw):
    rows = []
    for line in raw.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("text") and d.get("timestamp"):
            s = d.get("speaker") or {}
            who = s.get("name") or ("mic" if s.get("source") == "mic" else f"speaker {s.get('id')}")
            rows.append((seconds(d["timestamp"]), who, d["text"].strip()))
    return rows


def parse_text(raw):
    """Lines such as `[01:02] Ana: hi`, `**[00:01:02] Ana:** hi` or `01:02 hi`."""
    rows = []
    for line in raw.splitlines():
        m = LINE.match(line.strip())
        if m:
            rows.append((seconds(m.group(1)), (m.group(2) or "speaker").strip(), m.group(3).strip()))
        elif rows and line.strip() and not line.startswith(("#", "<!--", "- ", "---")):
            rows[-1] = (*rows[-1][:2], f"{rows[-1][2]} {line.strip()}")
    return rows


def fetch(source, name, host, final=False):
    """Return (name, rows, ended)."""
    if source == "file":
        if not name:
            sys.exit("--source file needs --name PATH")
        raw = shell(f"cat {shlex.quote(str(Path(name).expanduser()) if host == 'local' else name)}", host)
        return name, parse_wispr(raw) or parse_text(raw), False
    folder = WISPR if source == "wispr" else SLAIKY
    if not name:
        name = shell(f'cd "$HOME/{folder}" && ls -t | head -1', host).strip()
        if not name:
            raise OSError(f"no recording in ~/{folder}")
    inside = shlex.quote(name)
    if source == "wispr":
        pick = "if [ -f refined.ndjson ]; then cat refined.ndjson; else cat live.ndjson; fi" if final else "cat live.ndjson"
        raw = shell(f'cd "$HOME/{folder}" && cd {inside} && {{ {pick}; }} && {{ [ -f refined.ndjson ] && echo {END}; true; }}', host)
        return name, parse_wispr(raw), raw.rstrip().endswith(END)
    raw = shell(f'cd "$HOME/{folder}" && cat {inside}', host)
    ended = bool(re.search(r"<!-- slaiky-transcript \S+ ended -->", raw))
    return name, parse_text(re.sub(r"<!--.*?-->", "", raw)), ended


def merged(rows):
    out = []
    for sec, who, text in rows:
        if out and out[-1][1] == who:
            out[-1][2] += " " + text
        else:
            out.append([sec, who, text])
    return out


def live_settings(a):
    live = config().get("live") or {}
    return a.source or live.get("source") or "wispr", a.host or live.get("host") or "local", live.get("every_seconds") or 20


def say(text):
    print(text, flush=True)


def cmd_live(a):
    source, host, every = live_settings(a)
    every, name, seen, fails, quiet = a.every or every, a.name, None, 0, 0
    silence = max(1, 180 // every)
    while True:
        try:
            name, rows, ended = fetch(source, name, host)
            if fails >= 3:
                say("READING AGAIN")
            fails = 0
            if seen is None:
                seen = sum(1 for r in rows if r[0] < seconds(a.since))
                say(f"reading {source}: {name}")
            for sec, who, text in merged(rows[seen:]):
                for i in range(0, len(text), 450):
                    say(f"[{clock(sec)}] {who}: {text[i:i + 450]}")
            quiet = 0 if len(rows) > seen else quiet + 1
            seen = len(rows)
            if ended:
                say("END_OF_CALL")
                return 0
            if quiet == silence:
                say("WARNING: 3 minutes without new lines; the recorder may have stopped")
        except (OSError, subprocess.TimeoutExpired) as e:
            fails += 1
            if fails == 3 or a.once:
                say(f"FAILED to read the transcript: {e}")
            if a.once:
                return 1
        if a.once:
            return 0
        time.sleep(every)


def cmd_pull(a):
    folder = ROOT / "meetings" / a.id[:4] / a.id
    if not (folder / "meeting.md").exists():
        sys.exit(f"create it first: calls.py new meeting {a.id}")
    target = folder / "transcript.md"
    if target.exists() and not a.force:
        sys.exit(f"{rel(target)} exists; --force replaces it")
    source, host, _ = live_settings(a)
    try:
        name, rows, _ = fetch(source, a.name, host, final=True)
    except (OSError, subprocess.TimeoutExpired) as e:
        sys.exit(f"could not read the transcript: {e}")
    if not rows:
        sys.exit(f"no lines found in {name}")
    body = "\n".join(f"[{clock(s)}] {w}: {t}" for s, w, t in merged(rows))
    target.write_text(f"# Transcript\n\nRecorder: {source}. Automatic: speaker labels and names may be wrong, read by content.\n\n{body}\n",
                      encoding="utf-8")
    print(f"{rel(target)}: {len(rows)} lines, until {clock(rows[-1][0])}. First words: {rows[0][2][:80]}")


# ---------- command line ----------
def main(argv=None):
    global ROOT
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=HOME, help="another base, such as examples/demo")
    sub = ap.add_subparsers(dest="cmd", required=True, metavar="command")

    def add(name, text):
        return sub.add_parser(name, help=text, description=text)

    p = add("init", "set the owner of this base")
    p.add_argument("name"); p.add_argument("--company")
    p = add("brief", "context pack of people, companies or projects")
    p.add_argument("ids", nargs="+"); p.add_argument("--limit", type=int, default=8)
    p = add("find", "search records and summaries")
    p.add_argument("words", nargs="+"); p.add_argument("--transcripts", action="store_true")
    p.add_argument("--limit", type=int, default=30)
    p = add("open", "open commitments")
    p.add_argument("--owner"); p.add_argument("--all", action="store_true")
    add("gaps", "who still needs research, and what to ask")
    p = add("new", "start a record from its template")
    p.add_argument("kind", choices=["meeting", *KINDS]); p.add_argument("id")
    for name, text in (("live", "stream the transcript of the call in progress"),
                       ("pull", "save a finished transcript into its meeting")):
        p = add(name, text)
        if name == "pull":
            p.add_argument("id"); p.add_argument("--force", action="store_true")
        else:
            p.add_argument("--since", default="0:00"); p.add_argument("--every", type=int)
            p.add_argument("--once", action="store_true")
        p.add_argument("--source", choices=["wispr", "slaiky", "file"])
        p.add_argument("--name", help="recording name, or the path when the source is `file`")
        p.add_argument("--host", help="`local` or an SSH alias")
    add("index", "rebuild index.yaml")
    add("check", "validate everything")
    a = ap.parse_args(argv)
    ROOT = a.root.resolve()
    return globals()[f"cmd_{a.cmd}"](a) or 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
    except BrokenPipeError:
        sys.exit(0)
