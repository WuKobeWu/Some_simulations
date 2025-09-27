from fractions import Fraction
import unittest
import random
from lib.mrt_poison import MRTPOSION_SIM, MRTPOSION_THRORY

class TestMRTPoison(unittest.TestCase):
    def setUp(self):
        # each test前都建立一個固定參數的實例
        self.sim = MRTPOSION_SIM(length=10, n_poison=5, n_gas=9)
    
    def test_init(self):
        with self.assertRaises(ValueError):
            MRTPOSION_SIM(length=10, n_poison=11, n_gas=9)
        with self.assertRaises(ValueError):
            MRTPOSION_SIM(length=10, n_poison=5, n_gas=11)
        with self.assertRaises(ValueError):
            MRTPOSION_SIM(length=10, n_poison=6, n_gas=5)

    def test_random_set(self):
        random.seed(42)
        result = self.sim._random_set(10, 5)
        # check length
        self.assertEqual(len(result), 5)
        # check range
        self.assertTrue(all(0 <= x < 10 for x in result))

    def test_surviving_mrt(self):
        random.seed(42)
        result = self.sim._surviving_mrt()
        # should be bool
        self.assertIsInstance(result, bool)

        # run several times, should have both True and False
        true_count = 0
        false_count = 0
        for _ in range(100):
            result = self.sim._surviving_mrt()
            if result:
                true_count += 1
            else:
                false_count += 1
        self.assertTrue(true_count > 0)
        self.assertTrue(false_count > 0)

    def test_simulation_mrt(self):
        random.seed(42)
        result = self.sim.simulation_mrt(1000)
        # should be float
        self.assertIsInstance(result, float)
        # between 0 and 1
        self.assertTrue(0 <= result <= 1)

class TestMRTPOSION_THRORY(unittest.TestCase):
    def setUp(self):
        self.theory = MRTPOSION_THRORY(length=10, n_poison=5, n_gas=9)
    
    def test_theoretical_mrt_float(self):
        result = self.theory.theoretical_mrt_float()
        self.assertIsInstance(result, float)
        # between 0 and 1
        self.assertTrue(0 <= result <= 1)
        # theoretical value should be 0.5
        self.assertEqual(result, 0.5)

    def test_theoretical_mrt_fraction(self):
        result = self.theory.theoretical_mrt_fraction()
        self.assertIsInstance(result, Fraction)
        # between 0 and 1
        self.assertTrue(0 <= result <= 1)
        # theoretical value should be 0.5
        self.assertEqual(result, 0.5)

if __name__ == "__main__":
    unittest.main()
