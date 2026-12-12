import unittest
from app import greet

class TestApp(unittest.TestCase):

    def test_greet(self):
        self.assertEqual(
            greet("Students"),
            "Hello, Students! Welcome to our Cloud Lab."
        )

if __name__ == "__main__":
    unittest.main()
