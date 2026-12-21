# Andreev threshold-circuit research notes

- [Experiment archive](experiments/) contains exploratory computations, construction code, witnesses, and reports.
- [Andreev’s function and threshold ranks](rank-bound.md) describes a candidate improvement to the exact unrestricted gate lower-bound constant.
- [Full paper and project overview](../../results/andreev/) links to the manuscript and summarizes the results.

The archive preserves historical claims and solver output. Consult the [research state](../../results/andreev/docs/RESEARCH_STATE.md) for corrections and current proof status.

From this directory, the runner can stage an experiment and translate legacy paths. The dry run prints the command without executing it.

```sh
python3 tools/run_experiment.py --dry-run experiments/mixed_upper_sol/constructions.py
```

The Python dependencies for running experiments are listed in [requirements-recorded.txt](requirements-recorded.txt).
