import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from amplifier_gain import estimate_gain


class AmplifierGainTests(unittest.TestCase):
    def test_gain_is_inverting_without_emitter_degeneration(self):
        gain, load = estimate_gain(1e-3, 4700, 10000)
        self.assertLess(gain, 0)
        self.assertTrue(math.isclose(load, 4700 * 10000 / 14700))

    def test_emitter_resistance_reduces_gain_magnitude(self):
        direct, _ = estimate_gain(1e-3, 4700, 10000)
        degenerated, _ = estimate_gain(1e-3, 4700, 10000, 220)
        self.assertLess(abs(degenerated), abs(direct))

    def test_invalid_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            estimate_gain(0, 4700, 10000)
        with self.assertRaises(ValueError):
            estimate_gain(1e-3, 4700, 10000, -1)


if __name__ == "__main__":
    unittest.main()
