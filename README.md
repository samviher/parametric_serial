# Serial Parametric Curve Simulation

## Overview

For this project, I tested to see how changing the frequency parameter `b` affects the length of a parametric curve.

The equations I used were:

- x(t) = cos(t) + cos(bt)
- y(t) = sin(t) + sin(bt)

The program calculates 2,000 curves as `b` increases from 1 to 10. Each curve contains 5,000 points, with `t` ranging from 0 to 2π.

To find the arc length, I calculated the distance between each consecutive point and added those distances together.

This version runs on one CPU core on Great Lakes.

## Environment

I used Mamba to create the software environment for this project.

The following versions were used:

- Python 3.13.2
- NumPy 2.2.6
- pytest 8.3.5

To recreate the environment:

```bash
mamba env create -f environment.yml --prefix ~/mamba_envs/parametric_serial
```

To activate it:

```bash
eval "$(mamba shell hook --shell bash)"
mamba activate ~/mamba_envs/parametric_serial
```

## Testing

I created seven pytest tests to check:

- Array dimensions
- Parameter values
- Initial curve
- Coordinate bounds
- Straight-line length
- Zero arc length
- Circle circumference

To run the tests:

```bash
python -m pytest tests/ -v
```

All seven tests passed on Great Lakes. GitHub Actions is also set up to run the tests automatically whenever a commit is pushed.

## Running the Program

To submit the job on Great Lakes:

```bash
sbatch job.slurm
```

To check the status:

```bash
squeue -u $USER
```

The job requests one CPU core, 256 MB of memory, and two minutes of runtime. The program does not use parallel processing or GPUs.

## Results

The results are saved in `results/arc_lengths.csv`. The file contains 2,000 arc length measurements and is 224 KB.

| b | Arc Length |
|---|---:|
| 1 | 12.566370 |
| 10 | 62.988619 |

When `b` is equal to 1, the curve is a circle with a radius of 2. The circumference should be 4π, which is very close to what the program calculated.

When `b` increased from 1 to 10, the arc length became about five times larger. This shows that increasing the frequency parameter can increase the length of the curve.

The calculated lengths are approximations since the program uses a finite number of points.

## Great Lakes Job Information

| Measurement | Result |
|---|---|
| Job ID | 1628769 |
| Node | gl3015 |
| Status | COMPLETED |
| Exit Code | 0:0 |
| CPU Cores | 1 |
| Simulation Runtime | 0.556034 seconds |
| Total Job Runtime | 2 seconds |
| Requested Memory | 256 MB |
| Memory Used | 26.32 MB |
| CPU Efficiency | 50% |
| Memory Efficiency | 10.28% |

The program completed
