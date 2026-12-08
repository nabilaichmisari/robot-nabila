import unittest
from firmware.pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_pid_output(self):
        pid = PIDController(1.2, 0.4, 0.1)
        output = pid.update(100, 80, 0.1)
        self.assertAlmostEqual(output, 44.8)

    def test_zero_error(self):
        pid = PIDController(1.2, 0.4, 0.1)
        output = pid.update(100, 100, 0.1)
        self.assertEqual(output, 0.0)

    def test_invalid_dt(self):
        pid = PIDController(1.2, 0.4, 0.1)
        with self.assertRaises(ValueError):
            pid.update(100, 80, 0)


if __name__ == "__main__":
    unittest.main()
