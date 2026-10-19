import tempfile
import unittest
from pathlib import Path
from tools.repo_map import index_repo
from tools.benchmark import summarize

class TestArgosUtilities(unittest.TestCase):
    def test_repo_map(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "sample.py").write_text("def fix():\n    return 1\n", encoding="utf-8")
            result = index_repo(Path(directory))
            self.assertEqual(result["files_indexed"], 1)
            self.assertEqual(result["files"][0]["symbols"][0]["name"], "fix")

    def test_benchmark(self):
        result = summarize([{"passed": True, "elapsed_seconds": 3}, {"passed": False, "elapsed_seconds": 5}])
        self.assertEqual(result["pass_rate"], 0.5)
        self.assertEqual(result["mean_elapsed_seconds"], 4)

if __name__ == "__main__":
    unittest.main()
