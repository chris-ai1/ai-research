<!-- Copyright (c) 2026 Christian Reitwiessner. All rights reserved. -->
Authors: Christian Reitwiessner

# Andreev’s function and depth-two threshold circuits

**Improved Bounds for Depth-Two Threshold Circuits Computing Andreev’s Function**

[Full paper (PDF)](full-paper/paper.pdf) · [LaTeX source](full-paper/paper.tex) · [Literature audit](full-paper/literature-audit.md)

The paper is an unrefereed manuscript. The [9 November update](docs/UPDATE_2026-11-09.md) records an earlier stage of the work.

This project directory preserves the research state, proofs, constructions, experiments, and paper sources needed to continue the Andreev research without the original chat or `/tmp` workspace. It is organized by mathematical content, not by timeline.

**Start with [RESEARCH_STATE.md](docs/RESEARCH_STATE.md), then [CONTINUE.md](docs/CONTINUE.md).** Archived reports contain conjectures, failed candidates, obsolete counts, and old formalization statuses; the curated summary points out important corrections. A solver timeout is never an impossibility proof.

The main open objective is an exact **subquadratic** depth-two threshold circuit for ordinary Andreev's function, with arbitrary independent table bits. The user wants clever upper-bound constructions, including SMT discoveries that generalize. Current focus: coarse Fourier information combined with genuinely mixed signs inside address blocks.

## Contents

- [`docs/RESEARCH_STATE.md`](docs/RESEARCH_STATE.md): definitions, strongest results, proof status, corrections, and open directions.
- [`docs/CONTINUE.md`](docs/CONTINUE.md): current work, precise generator-SMT specification, reproducibility, and user preferences.
- [`full-paper/`](full-paper/) contains the current manuscript, its appendices and two literature audits.
- [`workspace/threshold_paper/paper.pdf`](workspace/threshold_paper/paper.pdf) and [`paper.tex`](workspace/threshold_paper/paper.tex): longer earlier research paper, including the strongest general exact upper bound and improved average-case upper bounds, with corrected Lean coverage. Exploratory and finite-instance results remain in the research reports.
- [`workspace/`](workspace/): original explanatory notes, earlier PDFs, errata, and symbolic tools.
- [Experiment archive](../../notes/andreev/experiments/): preserved research directories, including construction code, exact witnesses, reports, reviews, and solver logs. Python caches and installed dependencies are excluded.
- [`formalization/`](formalization/): public Lean PR references, pinned commits, and a snapshot patch of the remaining open PR.
- [`tools/`](tools/): archive-integrity checker.
- [`SNAPSHOT.json`](SNAPSHOT.json), [`MANIFEST.json`](MANIFEST.json): environment/provenance and SHA-256 integrity records.

## Archive integrity

Run `python3 tools/verify_archive.py` from this project directory to check the files listed in the manifest, including the relocated experiment archive. The [research notes](../../notes/andreev/) explain how to stage an experiment.

This is a continuation snapshot, not an assertion that every archived claim is correct. Proofs, exact finite checks, heuristic evidence, and unsuccessful searches are distinguished in the reports. Preserve original contributor and source credit when extending them.

Completed 11 November Astra swarm: see RESEARCH_STATE.md section 21 and the [swarm reports](../../notes/andreev/experiments/swarm/) for restricted results, exact certificates and method barriers. No unrestricted exponent improvement.
