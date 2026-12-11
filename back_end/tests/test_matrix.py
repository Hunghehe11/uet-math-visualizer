import unittest
from fractions import Fraction

from math_engine.matrix import Matrix


class GaussAnalysisTests(unittest.TestCase):
    def test_gauss_analysis_returns_echelon_and_rref(self):
        result = Matrix([
            [1, 2, 1],
            [2, 4, 0],
            [1, 1, 1],
        ]).gauss_analysis()

        self.assertEqual(
            result["echelon"],
            [
                [Fraction(2), Fraction(4), Fraction(0)],
                [Fraction(0), Fraction(-1), Fraction(1)],
                [Fraction(0), Fraction(0), Fraction(1)],
            ],
        )
        self.assertEqual(
            result["rref"],
            [
                [Fraction(1), Fraction(0), Fraction(0)],
                [Fraction(0), Fraction(1), Fraction(0)],
                [Fraction(0), Fraction(0), Fraction(1)],
            ],
        )
        self.assertEqual(result["rank"], 3)
        self.assertEqual(result["determinant"], Fraction(-2))

    def test_gauss_analysis_handles_missing_pivot_column(self):
        result = Matrix([
            [0, 2, 4],
            [0, 1, 3],
            [0, 0, 0],
        ]).gauss_analysis()

        self.assertEqual(
            result["echelon"],
            [
                [Fraction(0), Fraction(2), Fraction(4)],
                [Fraction(0), Fraction(0), Fraction(1)],
                [Fraction(0), Fraction(0), Fraction(0)],
            ],
        )
        self.assertEqual(
            result["rref"],
            [
                [Fraction(0), Fraction(1), Fraction(0)],
                [Fraction(0), Fraction(0), Fraction(1)],
                [Fraction(0), Fraction(0), Fraction(0)],
            ],
        )
        self.assertEqual(result["rank"], 2)
        self.assertEqual(result["determinant"], Fraction(0))


if __name__ == "__main__":
    unittest.main()
