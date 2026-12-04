import unittest
from core import analyze_graphql_query

class TestGraphqlGuard(unittest.TestCase):
    def test_depth_and_introspection(self):
        ok = analyze_graphql_query("{ viewer { id name } }", max_depth=4)
        self.assertTrue(ok["allowed"])
        bad = analyze_graphql_query("{ a { b { c { d { e } } } } __schema { types { name } } }", max_depth=3)
        self.assertFalse(bad["allowed"])
        self.assertEqual(len(bad["violations"]), 2)

if __name__ == "__main__":
    unittest.main()
