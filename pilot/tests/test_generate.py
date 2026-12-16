"""12 tests for pilot/generate_artifacts.py (stub mode)."""
import json, pathlib, subprocess, sys, tempfile, shutil
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GEN = ROOT / "pilot" / "generate_artifacts.py"


def run_gen(*args, cwd=ROOT):
    return subprocess.run(
        [sys.executable, str(GEN), *args],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        timeout=60,
    )


class TestGenerator(unittest.TestCase):

    def setUp(self):
        self.tmpdir = pathlib.Path(tempfile.mkdtemp(prefix="_gen_test_"))
        shutil.copytree(ROOT / "pilot", self.tmpdir / "pilot", dirs_exist_ok=True)
        shutil.copytree(ROOT / "docs", self.tmpdir / "docs", dirs_exist_ok=True)
        # remove manifest + artifacts + failures
        for f in (
            self.tmpdir / "pilot" / "manifest.json",
            self.tmpdir / "pilot" / "artifacts",
            self.tmpdir / "pilot" / "failures",
        ):
            if f.is_dir():
                shutil.rmtree(f)
            elif f.exists():
                f.unlink()

    def tearDown(self):
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    # T1
    def test_01_dry_run_stub(self):
        r = run_gen("--dry-run", cwd=self.tmpdir)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("dry-run complete", r.stdout)

    # T2
    def test_02_dry_run_openai_no_model(self):
        cfg = self.tmpdir / "pilot" / "config.yaml"
        # replace provider name (any quote style)
        import re
        content = cfg.read_text()
        content = re.sub(r'name:\s*"stub"', 'name: "openai"', content, count=1)
        cfg.write_text(content)
        r = run_gen("--dry-run", cwd=self.tmpdir)
        self.assertEqual(r.returncode, 2)
        self.assertIn("requires model.name", r.stdout)

    # T3
    def test_03_limit_1_stub(self):
        r = run_gen("--limit", "1", "--language", "python", "--task", "task1",
                    cwd=self.tmpdir)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        manifest = json.loads((self.tmpdir / "pilot" / "manifest.json").read_text())
        self.assertEqual(len(manifest["entries"]), 1)

    # T4
    def test_04_resume_skips_existing(self):
        run_gen("--limit", "1", "--language", "python", "--task", "task1", cwd=self.tmpdir)
        r2 = run_gen("--limit", "1", "--resume", "--language", "python", "--task", "task1",
                     cwd=self.tmpdir)
        self.assertEqual(r2.returncode, 0)
        self.assertIn("skip", r2.stdout)

    # T5
    def test_05_generate_all_stub_refused(self):
        r = run_gen("--generate-all", cwd=self.tmpdir)
        self.assertEqual(r.returncode, 2)
        self.assertIn("refusing", r.stdout)

    # T6
    def test_06_validate_empty(self):
        (self.tmpdir / "pilot" / "manifest.json").write_text('{"entries":[]}')
        r = run_gen("--validate", cwd=self.tmpdir)
        self.assertEqual(r.returncode, 0)

    # T7
    def test_07_validate_detects_tamper(self):
        # generate until we get one ok entry
        for attempt in range(20):
            run_gen("--limit", "1", "--resume", "--language", "python", "--task", "task1", cwd=self.tmpdir)
            manifest = json.loads((self.tmpdir / "pilot" / "manifest.json").read_text())
            ok_entries = [e for e in manifest["entries"] if e["status"] == "ok"]
            if ok_entries:
                break
        self.assertTrue(ok_entries, "could not generate any ok entry in 20 attempts")
        artifact = self.tmpdir / ok_entries[0]["artifact_path"]
        artifact.write_text(artifact.read_text() + "\n# TAMPERED")
        r = run_gen("--validate", cwd=self.tmpdir)
        self.assertEqual(r.returncode, 1)
        self.assertIn("hash mismatch", r.stdout)

    # T8
    def test_08_stub_status_distribution(self):
        run_gen("--limit", "20", "--language", "python", "--task", "task1",
                cwd=self.tmpdir)
        manifest = json.loads((self.tmpdir / "pilot" / "manifest.json").read_text())
        statuses = [e["status"] for e in manifest["entries"]]
        self.assertTrue(any(s == "ok" for s in statuses), "no ok")
        self.assertTrue(any(s != "ok" for s in statuses), "no failures")

    # T9
    def test_09_failures_separate_dir(self):
        run_gen("--limit", "12", "--language", "python", "--task", "task1",
                cwd=self.tmpdir)
        manifest = json.loads((self.tmpdir / "pilot" / "manifest.json").read_text())
        for e in manifest["entries"]:
            if e["status"] != "ok":
                self.assertTrue("failures" in e["artifact_path"])
                self.assertTrue((self.tmpdir / e["artifact_path"]).exists())

    # T10
    def test_10_prompt_hash_stable(self):
        run_gen("--limit", "1", "--language", "python", "--task", "task1", cwd=self.tmpdir)
        m1 = json.loads((self.tmpdir / "pilot" / "manifest.json").read_text())
        h1 = m1["entries"][0]["prompt_hash"]
        (self.tmpdir / "pilot" / "manifest.json").unlink()
        run_gen("--limit", "1", "--language", "python", "--task", "task1", cwd=self.tmpdir)
        m2 = json.loads((self.tmpdir / "pilot" / "manifest.json").read_text())
        h2 = m2["entries"][0]["prompt_hash"]
        self.assertEqual(h1, h2)

    # T11
    def test_11_protocol_hash_recorded(self):
        run_gen("--limit", "1", "--language", "python", "--task", "task1", cwd=self.tmpdir)
        m = json.loads((self.tmpdir / "pilot" / "manifest.json").read_text())
        self.assertIn("protocol_hash", m["entries"][0])
        self.assertTrue(m["entries"][0]["protocol_hash"].startswith("sha256:"))

    # T12
    def test_12_openai_requires_model(self):
        cfg = self.tmpdir / "pilot" / "config.yaml"
        # replace provider name (any quote style)
        import re
        content = cfg.read_text()
        content = re.sub(r'name:\s*"stub"', 'name: "openai"', content, count=1)
        cfg.write_text(content)
        r = run_gen("--limit", "1", "--language", "python", "--task", "task1",
                    cwd=self.tmpdir)
        self.assertEqual(r.returncode, 2)
        self.assertIn("model.name", r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
