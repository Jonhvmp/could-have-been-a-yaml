"""The pages must tell the truth: every `console` block runs, and both languages have the same content."""
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DOCS = REPO / "docs"
FENCE = re.compile(r"^( *)```(\w*)(?: \[([^\]]+)\])?\n(.*?)^\1```$", re.S | re.M)


def pages(folder):
    return sorted(p.relative_to(folder) for d in ("guide", "base", "tool", "agents", "help") for p in (folder / d).glob("*.md"))


def matches(expected, actual):
    """`...` alone on a line stands for any lines, including none."""
    parts = [re.escape(line.rstrip()) if line.strip() != "..." else None for line in expected]
    rx = "".join(r"(?:.*\n)*?" if p is None else p + r"\n" for p in parts)
    text = "".join(line.rstrip() + "\n" for line in actual.splitlines())
    return re.fullmatch(rx, text) is not None


def text_of(md):
    return re.sub(FENCE, "", md)


@unittest.skipUnless(DOCS.exists() and (REPO / "examples/demo").exists(), "docs/ or examples/ was removed from this copy")
class Docs(unittest.TestCase):
    def run_page(self, path):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "base"
            shutil.copytree(REPO, base, ignore=shutil.ignore_patterns("docs", ".git", "node_modules", "__pycache__"))
            for _, lang, name, body in FENCE.findall(path.read_text(encoding="utf-8")):
                if name and path.name == "first-call.md":
                    (base / name).parent.mkdir(parents=True, exist_ok=True)
                    (base / name).write_text(body, encoding="utf-8")
                if lang != "console":
                    continue
                for step in re.split(r"^(?=\$ )", body, flags=re.M)[1:]:
                    command, *expected = step.splitlines()
                    args = shlex.split(command[2:])
                    self.assertEqual(args[:2], ["python3", "tools/calls.py"], command)
                    done = subprocess.run([sys.executable, *args[1:]], cwd=base, capture_output=True, text=True)
                    while expected and not expected[-1].strip():
                        expected.pop()
                    out = (done.stdout + done.stderr).rstrip("\n") + "\n"
                    self.assertTrue(matches(expected, out), f"\n{path.relative_to(REPO)}\n{command}\n--- page\n"
                                    + "\n".join(expected) + f"\n--- tool\n{out}")

    def test_every_console_block(self):
        for folder in (DOCS, DOCS / "pt"):
            for page in pages(folder):
                with self.subTest(str(folder.name + "/" + str(page))):
                    self.run_page(folder / page)

    def test_both_languages_match(self):
        self.assertEqual(pages(DOCS), pages(DOCS / "pt"))
        for page in pages(DOCS):
            en, pt = (f.read_text(encoding="utf-8") for f in (DOCS / page, DOCS / "pt" / page))
            with self.subTest(str(page)):
                for what, rx in (("headings", r"^#+ "), ("table rows", r"^\|"), ("list items", r"^ *(?:-|\d+\.) ")):
                    self.assertEqual(len(re.findall(rx, text_of(en), re.M)), len(re.findall(rx, text_of(pt), re.M)), what)
                self.assertEqual([f[1:3] for f in FENCE.findall(en)], [f[1:3] for f in FENCE.findall(pt)], "code blocks")

    def test_internal_links(self):
        for folder, prefix in ((DOCS, "/"), (DOCS / "pt", "/pt/")):
            for page in pages(folder):
                for link in re.findall(r"\]\((/[^)#\s]*)", (folder / page).read_text(encoding="utf-8")):
                    with self.subTest(f"{page} -> {link}"):
                        self.assertTrue(link.startswith(prefix), "link leaves the language")
                        target = link.strip("/") or "index"
                        self.assertTrue((DOCS / f"{target}.md").exists() or (DOCS / target / "index.md").exists(), "page missing")


if __name__ == "__main__":
    unittest.main()
