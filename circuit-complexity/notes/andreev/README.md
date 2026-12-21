<!-- Copyright (c) 2026 Christian Reitwiessner. All rights reserved. -->
Authors: Christian Reitwiessner

# Andreev threshold-circuit research notes

[Full paper (PDF)](../../results/andreev/paper.pdf) · [LaTeX source](../../results/andreev/paper.tex)

The paper is an unrefereed manuscript. The main open objective is an exact subquadratic depth-two threshold circuit for ordinary Andreev’s function with independent table bits.

- [Research state](docs/RESEARCH_STATE.md) summarizes results, corrections, and open directions. [Continuation notes](docs/CONTINUE.md) and the [9 November update](docs/UPDATE_2026-11-09.md) record earlier work.
- [Experiment archive](experiments/) contains exploratory computations, construction code, witnesses, and reports.
- [Threshold-rank note](rank-bound.md) describes a candidate improvement to the exact unrestricted gate lower-bound constant.
- [Literature audit](docs/literature-audit.md) and [earlier related-work audit](docs/related-work.md) document comparisons with prior work.
- [Lean formalization records](formalization/) include PR references, pinned commits, and a snapshot patch.
- [Earlier manuscript (PDF)](workspace/threshold_paper/paper.pdf) and [LaTeX source](workspace/threshold_paper/paper.tex) are in the [research workspace](workspace/) alongside errata and explanatory notes.

From this directory, the first command verifies the archive manifest. The second prints the staging command without executing the experiment.

```sh
python3 tools/verify_archive.py
python3 tools/run_experiment.py --dry-run experiments/mixed_upper_sol/constructions.py
```

[Snapshot provenance](SNAPSHOT.json) and [Python dependencies](requirements-recorded.txt) are recorded for the experiment archive.
