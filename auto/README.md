# PID Speed-Control Exercise

A simplified car simulation with a PID controller. The controller uses proportional, integral, and derivative error terms to request acceleration, then converts that request into a throttle percentage between -1 and 1.

## Run

From the repository root, after installing [requirements](../requirements.txt):

```sh
python auto/run_template.py
```

Two plots show error and velocity over a 55-second simulation. The sample target speed is 20 m/s, and friction increases after roughly 35 seconds. These values are exercise settings, not measured performance of a real car.

For a noninteractive run in a shell without a display:

```sh
MPLBACKEND=Agg python auto/run_template.py
```

## Files

- [pid_template.py](pid_template.py): car state, physics update, PID calculation, and bounded throttle conversion. The integral accumulator is limited to reduce windup; the previous error is saved for the derivative calculation.
- [run_template.py](run_template.py): sample gains, friction change, simulation loop, and plots.
- [project_description.md](project_description.md): original exercise instructions.
- [class-versions/](class-versions/): older upstream teaching materials, not the current entry point.

The project is a learning simulation. Lateral steering, real hardware integration, and the optional machine-learning extension are not implemented here.

[Back to repository overview](../README.md)
