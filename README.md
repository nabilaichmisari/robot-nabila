# Robot Nabila

## Author
Nabila Ichmisari

## Project Description
Implementation of Version Control System and CI/CD
for a robotics project using Git and GitHub.

## Project Features
- Robotics monorepo structure
- Python PID controller
- Anti-windup controller
- Unit testing
- GitHub Actions CI

## Tools
- Ubuntu
- Git
- GitHub
- Python 3

## Course
Robot Architecture - Week 8

## How to Run

Run the PID controller:

    python3 firmware/pid_controller.py

## Unit Testing

Run all unit tests:

    python3 -m unittest discover -s tests -v

## PID Parameters

- Kp = 1.2
- Ki = 0.4
- Kd = 0.1
- Setpoint = 100
- Measurement = 80
- Sampling time = 0.1 seconds
