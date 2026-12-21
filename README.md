# AI Research

Research papers, proofs, and reproducible experiments. Each result is an unrefereed, AI-assisted proof unless the project says otherwise.

The repository is organized by topic. Each topic has up to two subdirectories:

- `results/`: potentially publishable results, each with a manuscript.
- `notes/`: exploratory notes, barriers, partial results, failed attempts and open problems.

## Circuit complexity

| | Project | Paper or contents |
| --- | --- | --- |
| Result | [Improved Bounds for Depth-Two Threshold Circuits Computing Andreev’s Function](circuit-complexity/results/andreev/) | [Full paper (PDF)](circuit-complexity/results/andreev/paper.pdf) · [LaTeX source](circuit-complexity/results/andreev/paper.tex) |
| Result | [Boolean MCSP: results and literature check](circuit-complexity/results/mcsp/) | [Summary and literature check](circuit-complexity/results/mcsp/README.md) · [15 manuscripts](circuit-complexity/results/mcsp/papers/) |
| Notes | [Andreev threshold-circuit research notes](circuit-complexity/notes/andreev/) | [Experiment archive](circuit-complexity/notes/andreev/experiments/) · [Threshold-rank note](circuit-complexity/notes/andreev/rank-bound.md) |
| Notes | [Boolean MCSP: notes, barriers and minor results](circuit-complexity/notes/mcsp/) | Barriers, exploratory computations, two minor manuscripts, failed attempts |
| Notes | [Size of almost-universal hash functions and PRFs](circuit-complexity/notes/hashing-and-prf-size/) | **Unreviewed.** Claimed tight bounds `2n + n·2^{-Θ(log² n/ℓ)}` and `3n − o(n)`; improves the seed length of Chen–Li–Yang |
| Notes | [Average-case frontier lower bounds for nondeterministic circuits](circuit-complexity/notes/nondeterministic-average-case/) | Partial results and barriers; the target is not proved |

## Space complexity

| | Project | Paper |
| --- | --- | --- |
| Result | [LogCFL = UAuxPDA via Hoza's isolation for proof trees](space-complexity/results/logcfl-unambiguous/) | [LogCFL is unambiguous (PDF)](space-complexity/results/logcfl-unambiguous/paper.pdf) |
| Notes | [Two faster FPRAS proofs for #NFA](space-complexity/notes/nfa-fpras/) | [Discussion note (PDF)](space-complexity/notes/nfa-fpras/note.pdf) · [LaTeX source](space-complexity/notes/nfa-fpras/note.tex) |
| Notes | [Parity paths and logspace](space-complexity/notes/parity-logspace/) | [Space bounds and limitations](space-complexity/notes/parity-logspace/space-bounds.md) · [Lean patch](space-complexity/notes/parity-logspace/parity-lean.patch) |

## Algebraic complexity

| | Project | Paper |
| --- | --- | --- |
| Result | [The Shub–Smale conjecture and integer roots](algebraic-complexity/results/shub-smale/) | [How many integer roots can a short arithmetic program have? (PDF)](algebraic-complexity/results/shub-smale/paper.pdf) |

## Structural complexity

| | Project | Paper |
| --- | --- | --- |
| Result | An arithmetic hierarchy on short input lists | [PDF](structural-complexity/results/arithmetic-hierarchy/paper.pdf) · [LaTeX source](structural-complexity/results/arithmetic-hierarchy/paper.tex) |
| Result | Simultaneous inclusions and separations for leaf classes | [PDF](structural-complexity/results/leaf-diagrams/paper.pdf) · [LaTeX source](structural-complexity/results/leaf-diagrams/paper.tex) |
| Result | An oracle where UP = NP and the polynomial hierarchy is infinite | [PDF](structural-complexity/results/up-np-infinite-ph/paper.pdf) · [LaTeX source](structural-complexity/results/up-np-infinite-ph/paper.tex) |
