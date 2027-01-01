"""Checks against hand-computed cases."""
import unittest

from score_contract import audit, EXAMPLE


class ScoreContractTests(unittest.TestCase):
    def test_example(self):
        value = audit(**EXAMPLE)
        self.assertEqual(value["coverage"], .5)
        self.assertEqual(value["mean"], .5)
        self.assertEqual(set(value["errors"]),{"bad_shape","raised"})

    def test_no_valid_scores(self):
        self.assertIsNone(audit({"a": [True,0,0,0], "b": [1,-1,0,0]})["mean"])
        self.assertEqual(audit({"a":[0,5,1,1]})["token_differences"],{"a":3})

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            audit(**{'results': {}})
