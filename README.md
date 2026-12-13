# Formula Slug Software Onboarding

Personal fork of [Formula Slug's FS-5 software onboarding projects](https://github.com/formulaslug/fs-5-software-intro-projects) for the 2026-27 design cycle. Original instructions and starter materials belong to the upstream project; this fork includes my autonomous-control exercise work.

## Start here

| Area | Material | Status in this fork |
| --- | --- | --- |
| Autonomous | [PID controller exercise](auto/project_description.md) | Implemented controller and plotting script; see [run instructions](auto/README.md) |
| Simulation | [Physics simulation instructions](sims/instructions.md) | Upstream exercise and starter template |
| Data | [Data exercises](data/projects.md) and [Python library guide](data/python-library-info.md) | Upstream learning materials and sample data |

A PID controller adjusts a command based on current, accumulated, and changing error. Here, it controls the speed of a simplified one-dimensional car; it is not production vehicle-control software.

## Setup

Python 3.10 or newer is required for the type annotations used in the exercise.

```sh
python -m venv .venv
# Activate .venv using your operating system's command, then:
python -m pip install -r requirements.txt
python auto/run_template.py
```

The autonomous script displays velocity and error plots. The sample run increases friction after roughly 35 seconds. [auto/README.md](auto/README.md) explains the files and a headless plotting command.

## Verification

```sh
python -m unittest discover -s tests -v
```

Checks cover derivative history, first-step behavior, integral limiting, and throttle bounds. The unfinished simulation template and optional learning exercises are retained as starter materials, rather than presented as completed projects.

## Attribution

Forked from [formulaslug/fs-5-software-intro-projects](https://github.com/formulaslug/fs-5-software-intro-projects). The `auto/class-versions/` folder contains older upstream class-based teaching material; the current exercise uses the dictionary-based controller in `auto/pid_template.py`.
