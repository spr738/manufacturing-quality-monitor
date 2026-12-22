import json
import unittest
from pathlib import Path
from project import solve

class ProjectTest(unittest.TestCase):
    def test_demo(self):
        data = json.loads(Path(__file__).with_name("demo.json").read_text(encoding="utf-8"))
        result = solve(data)
        self.assertEqual(result['out_of_control'], [1,2])

if __name__ == "__main__":
    unittest.main()
