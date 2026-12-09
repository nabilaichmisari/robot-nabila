class PIDController:
    def __init__(self, kp, ki, kd,
                 output_min=-100, output_max=100):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0.0
        self.previous_error = 0.0
        self.output_min = output_min
        self.output_max = output_max

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be positive")

        error = setpoint - measurement

        proportional = self.kp * error
        candidate_integral = self.integral + error * dt

        derivative = self.kd * (
            error - self.previous_error
        ) / dt

        raw_output = (
            proportional
            + self.ki * candidate_integral
            + derivative
        )

        # Anti-windup protection
        if not (
            (raw_output > self.output_max and error > 0)
            or
            (raw_output < self.output_min and error < 0)
        ):
            self.integral = candidate_integral

        # Output saturation
        output = max(
            self.output_min,
            min(self.output_max, raw_output)
        )

        self.previous_error = error

        return output


if __name__ == "__main__":
    pid = PIDController(kp=1.2, ki=0.4, kd=0.1)

    setpoint = 100
    measurement = 80
    dt = 0.1

    output = pid.update(setpoint, measurement, dt)

    print("=== PID Controller with Anti-Windup ===")
    print(f"Setpoint    : {setpoint}")
    print(f"Measurement : {measurement}")
    print(f"Error       : {setpoint - measurement}")
    print(f"PID Output  : {output:.2f}")
