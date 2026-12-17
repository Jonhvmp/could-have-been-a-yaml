"""Run: python3 -m unittest discover -s tests"""
import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import calls  # noqa: E402

CALL = "meetings/2026/2026-03-03-quillmere-foods-discovery"


@unittest.skipUnless((REPO / "examples/demo").exists(), "examples/ was removed from this copy")
class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "base"
        shutil.copytree(REPO / "examples/demo", self.root)

    def run_cmd(self, *argv):
        out = io.StringIO()
        with redirect_stdout(out):
            code = calls.main(["--root", str(self.root), *argv])
        return code, out.getvalue()

    def swap(self, path, old, new):
        p = self.root / path
        text = p.read_text(encoding="utf-8")
        self.assertIn(old, text)
        p.write_text(text.replace(old, new, 1), encoding="utf-8")


class Check(Base):
    def assertProblem(self, expected):
        code, out = self.run_cmd("check")
        self.assertEqual(code, 1, out)
        self.assertIn(expected, out)

    def test_demo_is_valid(self):
        self.assertEqual(self.run_cmd("check")[0], 0)

    def test_repository_base_is_valid(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(calls.main(["check"]), 0, out.getvalue())

    def test_unknown_source(self):
        self.swap("people/ines-duarte.yaml", "src: 2026-03-03-quillmere-foods-discovery", "src: 2026-01-01-nope")
        self.assertProblem("unknown src 2026-01-01-nope")

    def test_value_outside_the_schema(self):
        self.swap("people/ines-duarte.yaml", "relation: lead", "relation: friend")
        self.assertProblem("relation=friend not allowed")

    def test_private_data_in_a_record(self):
        for text, label in (("ines@example.com", "e-mail"), ("+1 555 010 9999", "phone"), ("(27) 99999-0000", "phone"),
                            ("123.456.789-09", "national id")):
            with self.subTest(text):
                p = self.root / "people/theo-park.yaml"
                before = p.read_text(encoding="utf-8")
                self.swap("people/theo-park.yaml", "Delivers the projects.", f"Delivers. {text}")
                self.assertProblem(f"{label} found")
                p.write_text(before, encoding="utf-8")

    def test_private_data_in_the_ledger(self):
        self.swap("ledger/commitments.yaml", "Send the week-by-week plan.", "Call Theo at +1 555 010 9999.")
        self.assertProblem("ledger/commitments.yaml c-2026-03-10-1: phone found")

    def test_done_needs_evidence(self):
        self.swap("ledger/commitments.yaml", ', evidence: "Presented live on 2026-03-10."', "")
        self.assertProblem("done without evidence")

    def test_unknown_people_in_the_ledger(self):
        self.swap("ledger/commitments.yaml", "to: ines-duarte", "to: nobody")
        self.assertProblem("unknown person nobody")

    def test_missing_transcript(self):
        (self.root / CALL / "transcript.md").unlink()
        self.assertProblem("transcript.md missing")

    def test_stale_index(self):
        self.swap("people/ines-duarte.yaml", "Operations director at", "Director at")
        self.assertProblem("index.yaml: stale")

    def test_new_record_must_be_filled(self):
        for args in (("meeting", "2026-04-01-next-call"), ("person", "new-person"),
                     ("organization", "new-org"), ("project", "new-project")):
            self.assertEqual(self.run_cmd("new", *args)[0], 0)
        code, out = self.run_cmd("check")
        self.assertEqual((code, out.count("template not filled")), (1, 4))
        self.assertEqual(self.run_cmd("brief", "ines")[0], 0)

    def test_new_never_overwrites(self):
        with self.assertRaises(SystemExit):
            self.run_cmd("new", "person", "ines-duarte")


class Ask(Base):
    def test_brief_by_misspelled_name(self):
        code, out = self.run_cmd("brief", "Agnes")
        self.assertEqual(code, 0)
        for part in ("person ines-duarte", "About 60 hours", "Pick the four people", "fixed price, six weeks"):
            self.assertIn(part, out)

    def test_replaced_decision_is_hidden(self):
        self.assertNotIn("per seat", self.run_cmd("brief", "quillmere-foods")[1])

    def test_unknown_name_fails(self):
        self.assertEqual(self.run_cmd("brief", "zzz")[0], 1)

    def test_find_ignores_accents_and_skips_transcripts(self):
        self.assertIn("ines-duarte", self.run_cmd("find", "Inês")[1])
        self.assertIn("try --transcripts", self.run_cmd("find", "price", "list.", "So", "come")[1])
        self.assertIn("transcript.md", self.run_cmd("find", "price", "list.", "So", "come", "--transcripts")[1])

    def test_open_by_owner(self):
        out = self.run_cmd("open", "--owner", "theo-park")[1]
        self.assertIn("c-2026-03-10-1", out)
        self.assertNotIn("c-2026-03-10-2", out)


class Setup(Base):
    def test_init_creates_a_valid_base(self):
        root = Path(self.tmp.name) / "fresh"
        for folder in ("ledger", "notes"):
            (root / folder).mkdir(parents=True)
        for f in ("config.yaml", "ledger/decisions.yaml", "ledger/commitments.yaml"):
            shutil.copy(REPO / f, root / f)
        self.root = root
        self.assertEqual(self.run_cmd("init", "José d'Ávila", "--company", "Acme: Labs")[0], 0)
        code, out = self.run_cmd("check")
        self.assertEqual(code, 0, out)
        self.assertTrue((root / "people/jose-d-avila.yaml").exists())
        with self.assertRaises(SystemExit):
            self.run_cmd("init", "Someone Else")


class Transcripts(Base):
    def test_text_formats(self):
        rows = calls.parse_text("# x\n\n**[00:01:02] Ana:** hello\n[01:10] Bo: hi: there\nsecond line\n1:15 no speaker\n")
        self.assertEqual(rows, [(62, "Ana", "hello"), (70, "Bo", "hi: there second line"), (75, "speaker", "no speaker")])

    def test_wispr_format(self):
        raw = "\n".join([json.dumps({"meta": {}}), "broken", json.dumps(
            {"timestamp": "1:05", "text": " hey", "speaker": {"id": 2, "source": "mic", "name": None}})])
        self.assertEqual(calls.parse_wispr(raw), [(65, "mic", "hey")])

    def test_live_from_a_file(self):
        path = str(self.root / CALL / "transcript.md")
        code, out = self.run_cmd("live", "--source", "file", "--name", path, "--host", "local", "--once", "--since", "1:00")
        self.assertEqual(code, 0)
        self.assertIn("[01:20] Theo Park: We can fix that.", out)
        self.assertNotIn("Thanks for making time", out)

    def test_live_reports_a_missing_file(self):
        code, out = self.run_cmd("live", "--source", "file", "--name", str(self.root / "no.md"), "--host", "local", "--once")
        self.assertEqual(code, 1)
        self.assertIn("FAILED", out)

    def test_pull_keeps_what_exists(self):
        source = Path(self.tmp.name) / "my call.txt"
        source.write_text("[00:01] Ana: one\n[00:02] Ana: two\n[00:03] Bo: three\n", encoding="utf-8")
        args = ("pull", "2026-03-03-quillmere-foods-discovery", "--source", "file", "--name", str(source), "--host", "local")
        with self.assertRaises(SystemExit):
            self.run_cmd(*args)
        self.assertEqual(self.run_cmd(*args, "--force")[0], 0)
        text = (self.root / CALL / "transcript.md").read_text(encoding="utf-8")
        self.assertIn("[00:01] Ana: one two\n[00:03] Bo: three", text)


if __name__ == "__main__":
    unittest.main()
