import unittest
from firmware.pid_controller import PIDController


class TestAntiWindup(unittest.TestCase):

    def test_upper_output_limit(self):
        pid = PIDController(1.2, 0.4, 0.1)
        output = pid.update(1000, 0, 0.1)
        self.assertEqual(output, 100)

    def test_lower_output_limit(self):
        pid = PIDController(1.2, 0.4, 0.1)
        output = pid.update(0, 1000, 0.1)
        self.assertEqual(output, -100)

    def test_positive_integral_windup(self):
        pid = PIDController(1.2, 0.4, 0.1)
        for _ in range(100):
            pid.update(1000, 0, 0.1)
        self.assertEqual(pid.integral, 0.0)

    def test_negative_integral_windup(self):
        pid = PIDController(1.2, 0.4, 0.1)
        for _ in range(100):
            pid.update(0, 1000, 0.1)
        self.assertEqual(pid.integral, 0.0)

    def test_recovery_after_saturation(self):
        pid = PIDController(1.2, 0.4, 0.0)
        for _ in range(100):
            pid.update(1000, 0, 0.1)
        output = pid.update(100, 100, 0.1)
        self.assertAlmostEqual(output, 0.0)


if __name__ == "__main__":
    unittest.main()
