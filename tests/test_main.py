import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from cafe_notes.main import NAME, greet  # noqa: E402


class TestGreet(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Asha"), "Hello Asha, this is " + NAME + "!")


if __name__ == "__main__":
    unittest.main()
