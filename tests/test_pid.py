"""Checks for the implemented dictionary-based PID exercise."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location(
    "pid_template", Path(__file__).resolve().parents[1] / "auto/pid_template.py")
pid = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pid)


class PIDTests(unittest.TestCase):
    def test_derivative_uses_previous_error_after_first_step(self):
        car = pid.make_car(desired_v=10, dt=0.1)
        acceleration, error = pid.calculate_desired_acceleration(car, 0, 0, 1)
        self.assertEqual(acceleration, 0)
        self.assertEqual(error, 10)
        self.assertEqual(car["error_prev"], 10)
        car["v"] = 2
        acceleration, error = pid.calculate_desired_acceleration(car, 0, 0, 1)
        self.assertAlmostEqual(acceleration, -20)
        self.assertEqual(error, 8)
        self.assertEqual(car["error_prev"], 8)

    def test_integral_is_limited_in_both_directions(self):
        for target, expected in [(1000, 20), (-1000, -20)]:
            car = pid.make_car(desired_v=target)
            pid.calculate_desired_acceleration(car, 0, 1, 0)
            self.assertEqual(car["net_integral"], expected)

    def test_throttle_is_bounded(self):
        self.assertEqual(pid.acceleration_to_throttle_percentage(1000), 1)
        self.assertEqual(pid.acceleration_to_throttle_percentage(-1000), -1)
        self.assertAlmostEqual(pid.acceleration_to_throttle_percentage(2.5), 0.5)

    def test_physics_updates_state(self):
        car = pid.make_car(dt=0.1)
        pid.update(car, 1)
        self.assertAlmostEqual(car["a"], 3)
        self.assertAlmostEqual(car["v"], 0.3)
        self.assertAlmostEqual(car["x"], 0.03)
        self.assertEqual(car["step"], 1)


if __name__ == "__main__":
    unittest.main()
