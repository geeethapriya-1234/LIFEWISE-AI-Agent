
import unittest
import sys
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

spec = importlib.util.spec_from_file_location("math_tool", ROOT / "tools" / "math_tool.py")
math_tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(math_tool)
TOOLS = math_tool.TOOLS


class TestAgentTools(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(TOOLS["add"](10, 20), 30)

    def test_subtraction(self):
        self.assertEqual(TOOLS["subtract"](20, 10), 10)

    def test_multiplication(self):
        self.assertEqual(TOOLS["multiply"](10, 5), 50)

    def test_division(self):
        self.assertEqual(TOOLS["divide"](20, 5), 4)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            TOOLS["divide"](10, 0)


if __name__ == "__main__":
    unittest.main()
