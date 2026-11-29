import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1]
CHECK = SKILL / "scripts" / "check_plan.py"


def run(*args, cwd=None):
    return subprocess.run([sys.executable, *map(str, args)], cwd=cwd, capture_output=True, text=True)


class PlanTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name)
        self.example = json.loads((SKILL / "assets/plan.example.json").read_text(encoding="utf-8"))

    def validate(self, plan, *, valid, contains):
        path = self.project / "plan.json"
        path.write_text(json.dumps(plan), encoding="utf-8")
        result = run(CHECK, path)
        self.assertEqual(result.returncode, 0 if valid else 1, result.stderr)
        self.assertIn(contains, result.stdout + result.stderr)

    def test_step_order_and_transitive_inputs(self):
        self.example["steps"].append({
            "id": "proof", "action": "Compare the proof", "after": ["catalog"],
            "needs": ["ordered-ids"], "produces": [],
            "checks": [{"expect": "The proof matches the source order.", "covers": []}],
        })
        self.example["steps"].reverse()
        self.validate(self.example, valid=True, contains="4 steps")

    def test_cycle(self):
        self.example["steps"][0]["after"] = ["catalog"]
        self.validate(self.example, valid=False, contains="Dependency cycle")

    def test_disconnected_input(self):
        self.example["steps"][2]["after"] = ["credits"]
        self.validate(self.example, valid=False, contains="missing input")

    def test_unknown_predecessor(self):
        self.example["steps"][2]["after"] = ["typo"]
        self.validate(self.example, valid=False, contains="unknown predecessor")

    def test_uncovered_requirement(self):
        self.example["steps"][2]["checks"][0]["covers"] = []
        self.validate(self.example, valid=False, contains="without a linked check")

    def test_unknown_requirement(self):
        self.example["steps"][2]["checks"][0]["covers"] = ["elsewhere"]
        self.validate(self.example, valid=False, contains="unknown requirement")

    def test_duplicate_step_id(self):
        self.example["steps"][1]["id"] = self.example["steps"][0]["id"]
        self.validate(self.example, valid=False, contains="Duplicate step ID")

    def test_duplicate_json_key(self):
        path = self.project / "plan.json"
        path.write_text('{"goal":"x","goal":"y"}', encoding="utf-8")
        result = run(CHECK, path)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Duplicate JSON key", result.stderr)


if __name__ == "__main__":
    unittest.main()
