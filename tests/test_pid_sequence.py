import unittest
from firmware.pid_controller import PIDController


class TestPIDSequence(unittest.TestCase):

    def test_sequential_update(self):
        pid = PIDController(1.2, 0.4, 0.1)

        first = pid.update(100, 80, 0.1)
        second = pid.update(100, 90, 0.1)

        self.assertAlmostEqual(first, 44.8)
        self.assertAlmostEqual(second, 3.2)
