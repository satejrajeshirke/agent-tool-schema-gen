import unittest
from schema_gen import function_to_schema


def search(query: str, limit: int = 5) -> list:
    return []


class TestSchemaGen(unittest.TestCase):
    def test_function_to_schema(self):
        s = function_to_schema(search)
        self.assertEqual(s["name"], "search")
        self.assertEqual(s["parameters"]["required"], ["query"])


if __name__ == "__main__":
    unittest.main()
