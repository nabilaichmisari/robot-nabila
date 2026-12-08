class PIDController:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0.0
        self.previous_error = 0.0

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be positive")

        error = setpoint - measurement

        proportional = self.kp * error

        self.integral += error * dt
        integral = self.ki * self.integral

        derivative = self.kd * (
            error - self.previous_error
        ) / dt

        output = proportional + integral + derivative

        self.previous_error = error

        return output


if __name__ == "__main__":
    pid = PIDController(kp=1.2, ki=0.4, kd=0.1)

    setpoint = 100
    measurement = 80
    dt = 0.1

    output = pid.update(setpoint, measurement, dt)

    print("=== PID Controller ===")
    print(f"Setpoint    : {setpoint}")
    print(f"Measurement : {measurement}")
    print(f"Error       : {setpoint - measurement}")
    print(f"PID Output  : {output:.2f}")
