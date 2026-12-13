# Parity paths and logspace

Can nondeterminism decide every language in ⊕L using less than O(log² n)
space? These AI-assisted research notes give partial results. The general
question remains open in this work. Start with the [bounds and limitations](space-bounds.md).

## From machines to paths

A polynomial-time nondeterministic logspace machine accepts in the ⊕L
sense if it has an odd number of accepting computations. On a fixed input
of length n, a configuration takes O(log n) bits, so there are at most
polynomially many. Make a layer of configurations for each time step.
Each transition occurrence gives an edge. A halted computation has one
continuation per padding step, and accepting computations go to a common
final target. This preserves the accepting count exactly.

Let Mᵢ[u,v] be the number of edges from u to v at step i modulo two.
The source-to-target entry of the product over GF(2) is the answer.
For example, two transitions to the same successor cancel. In ordinary
NL the two transitions still witness reachability.

A simulator can generate individual entries in logspace from the input,
layer and configuration indices. Storing the entire graph would defeat
the point. Conversely, for a polynomial-length, polynomial-width layered
graph with deterministic logspace edge access, a logspace counting
machine can guess each next vertex using a unique binary name, reject
invalid names, and check the edge. For a graph with parallel edges it
can instead use the reduced binary entries. Arbitrary nonuniform
branching programs need not supply this access.

Thus an unrestricted space improvement for these parity products would
transfer to ⊕L. Bounds that require low ranks, few odd neighbors or
special coordinate systems transfer to machines admitting those
representations. Logspace alone gives no such guarantee here. Also,
width W and length T are polynomial in n, not necessarily equal to n.
The explicit bit savings for W = T = n still have order log² n.

## Reading guide

- [Weak row prediction](weak-rows.md) reduces the required agreement
  to an inverse-logarithmic advantage over guessing. [Row probes](row-probes.md)
  gives a uniform baseline and a cubic worst-case query lower bound
  for deterministic candidate bits at the target advantage.
- [Noisy row lists](noisy-rows.md) reduces near-logarithmic space
  simulation to producing a polynomial list of approximate product
  rows in logspace. The uniform predictor is open.
- [Repeated compression](repeated-compression.md) shows that a sublinear
  exponent of the defect count would suffice given controlled width
  growth. [Block forcing](block-forcing.md) gives a matching query
  tradeoff for short and long products with unrestricted memory.
- [Defect compression](defect-compression.md) replaces the polynomial
  defect cap by a larger one via path segmentation. [Seeded query
  bounds](seeded-queries.md) show how many matrix entries the rule
  must inspect, even with a choice of seeds.
- [Path boundaries](path-boundaries.md) asks how many words remain after
  toggling both endpoints of graph edges. It gives a sufficient asymptotic
  target and a cut obstruction for constructing the graph.
- [Borrowing suspended indices](stack-storage.md) improves the worst-case
  bit bounds for arbitrary products, constant-branching paths and ordered DAGs.
- [Synchronizing components](synchronized-components.md) gives logspace
  for schedules with few distinct component histories per strip, even
  when every component switches frequently.
- [A seven-state controller and two swaps](shared-choices.md) gives a
  proposed ⊕L-complete model with state-independent choices between
  invertible linear maps. Just two fixed pairs of a seven-cycle and
  a swap suffice, with a final bit test in each block. Restricting
  either side to one direction gives L.
- [Translation symmetries](translation-symmetry.md) gives a deterministic
  algorithm for a partially visible binary register. It includes a dense
  full-rank example, automatic restarts and path-dependent exceptions.
- [Shared registers](shared-registers.md) gives the general bit accounting
  and improves a [dyadic cut-rank argument](dyadic-rank.md).
- [Two-way parity walks](two-way-parity.md) reuse vertex addresses.
  [Hidden splits](hidden-split.md) combines that technique with recovery
  of low-rank errors.
- [Cancellation](cancellation.md), [basis search](basis-search.md) and
  [local windows](local-windows.md) explore nondeterministic simulations
  and barriers to extending them.

## Verification scope

The [Lean patch](parity-lean.patch) contains earlier work for
[cslib-frontier at 1585818467](https://github.com/cslib-community/cslib-frontier/tree/15858184670b5b57f3152eaba2a921018828987d).
It includes the uniform NC² and deterministic O(log² n) inclusions for
parity logspace on binary words and the algebraic correctness and size
bounds for low-rank checkpoints. The focused Lean builds passed in the
development checkout. The newer space analyses above are mathematical
arguments awaiting independent review. The patch does not formalize them.

Apply the patch with `git apply` in a checkout of the linked revision.
The affected Lean targets can be checked there with

```sh
scripts/build.sh CslibFrontier.Computability.Circuit.Boolean.UniformNC.GapL \
  CslibFrontier.Computability.BranchingProgram.ParityCheckpoint \
  CslibFrontierTests.Computability.Circuit.Boolean.UniformNC.IntegerMatrixPowering \
  --wfail --iofail
```

The earlier small-instance checks cover [checkpoint decoding](parity_checkpoint.py),
[dyadic ranks and interactions](check.py), and [path cancellation](cancellation.py).
They use explicit data structures and do not measure Turing-machine space.
