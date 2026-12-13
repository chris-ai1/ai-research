# Parity paths: bounds and limitations

Research notes, 12 December 2026. These are mathematical arguments, not
Lean declarations, experimental findings, or claims of publication priority.
The unrestricted target of o(log² n) nondeterministic space is unresolved
by these arguments.

Throughout, n controls polynomial dimensions and input access, T counts
layers, W is the width, and logarithms are binary. The explicit product bounds
use W = T = n and O(log n) work bits for input access. The DAG bound
counts all vertices in N. The bit counts are algorithmic upper bounds.

| Model or sufficient condition | Upper bound | Argument |
|---|---|---|
| Layered multigraph with P source-to-sink paths, polynomially many vertices and edges, logspace access | Nondeterministic O(log n · log(2 + log(1+P)/log n)) | [Threshold cuts](defect-compression.md#1-compress-an-arbitrary-layered-multigraph) |
| Two gates, m strips with ≤ r distinct nonzero component patterns each | Deterministic O(L · [1 + log(2 + 504^r/L) + log(1 + mr/L)]), L = ceil(log(2n)) | [Synchronizing components](synchronized-components.md) |
| Four shared gates with c controller switches and s component switches | Deterministic O(log n · (1 + log(1 + min(c,s)/log(2n)))) | [Two-sided bound](shared-choices.md#8-also-exploit-switches-at-the-controller) |
| Seven-state controller, k ≤ ceil(log(2n)) components, s changes of swap direction | Deterministic O(log n · (1 + log(1 + s/log(2n)))) | [Shared choices](shared-choices.md) |
| q control states and at most p visible register bits in the suffix symmetry test | Deterministic O(log n · (1 + log q + p)) | [Translation symmetries](translation-symmetry.md) |
| Arbitrary binary matrix product | log² n − 2 log n log log n + O(log n) bits | [Borrowed indices](stack-storage.md) |
| Constant branching before path reduction | log² n − 3 log n log log n + O(log n) bits | [Condensed product](stack-storage.md#4-summing-the-savings) |
| Arbitrary ordered N-vertex parity DAG, logarithmic adjacency access | ½ log² N − 2 log N log log N + O(log N) bits | [Shrinking cuts](stack-storage.md#5-ordered-dags-without-a-rank-oracle) |
| Ordered parity DAG with maximum dyadic sibling rank R | Deterministic O(log n · log(2+R/log n)) | [Shared registers, §3](shared-registers.md) |
| Cancellation depth H and interaction rank R | Nondeterministic O(log n · (1+H+log(2+R/log n))) | [Shared registers, §4](shared-registers.md) |
| At most d odd endpoints in either direction at every dyadic interval | Deterministic O(log n · log(2+d)) | [Two-way parity](two-way-parity.md) |
| Constant degrees except at k arbitrary levels of the padded dyadic tree | Deterministic O((1+k) log n) | [Exceptional scales](two-way-parity.md#allowing-exceptional-scales) |
| A hidden sparse background and well-separated errors of logarithmic transported dimension, with the specified distance and degree conditions | Deterministic O(log n) | [Recovering the split](hidden-split.md) |
| Frames sparsifying every log-length window of a recursive hierarchy to constant row degree, from the indexed dictionaries in the note | Nondeterministic O(log² n / log log n) | [Local windows](local-windows.md) |

[Noisy row lists](noisy-rows.md) gives a separate sufficient condition
for O((log n)^(1+ε)) space for every fixed ε > 0. A uniform logspace
list must contain one candidate with agreement at least 3/4 + η for
some fixed η > 0 on every product and requested starting row. The
decoder uses smaller product instances recursively. [XOR boosting](weak-rows.md)
relaxes the agreement to 1/2 + δ for any fixed δ > 0. For advantage
(log N)^(−a), 0 < a < 1, the space bound becomes O((log n)^p) for
every p > max(1,2a). Neither hypothesis is established.

[Path boundaries](path-boundaries.md) gives another open target for
arbitrary products. By [defect compression](defect-compression.md), a
uniform rule leaving at most W^k defects on m growing factors suffices
when log(k+2) = o(log m). With at most W m^O(1)
vertices and uniform access across smaller arities, even k = o(m)
[suffices by repetition](repeated-compression.md). The [seeded query
tradeoff](block-forcing.md) rules out a fixed polynomial saving below
W² entry probes per word for these targets.

## What changed

The unconditional product algorithm stores just the two current block
numbers outside the payload stack. It borrows the older numbers as
vector storage and restores them in time for each pop. This saves an
additional log n log log n bits up to O(log n) for W = T = n.

1. The transfer recursion charges for the number of **chunks** in a
   rank factorization. It can act on a whole logarithmic-size chunk
   using three registers shared across the stack. For R = O(log n)
   this removes the previous log log n overhead.
2. The two-way walk solves a different problem. It stores a single
   vertex address and returns by port number. A reversible trip alone
   would not suffice, since we still need to compare two destinations.
   The comparison proof explains how to do that with constant suspended
   control, including when a lower call needs all the same scratch.
   An adaptive bottom-up pass charges each level separately, so a
   few dense levels do not force the worst-case bound throughout.
3. The hidden-split algorithm combines that walk with a code-based
   reconstruction of matrices from individual entries. Its partial-solver
   version always verifies the properties needed for a correct output.
   Distance is used to guarantee recovery, not to justify blindly trusting
   a recovered matrix.
4. The window algorithm permits independent input-dependent changes
   of basis at different scales. Its endpoint counting argument rules
   out a general construction based on strictly local dictionaries.

## Checks worth prioritizing in an independent review

* The rank-factor cost depends on the uniform extraction proof in
  [dyadic ranks](dyadic-rank.md). The unconditional layered product
  proof and the two-way walk do not depend on that extraction.
* The hidden-split proof can use the generator-span checkpoint directly,
  independently of the rank-factor algorithm. The two-way walk needs
  a bound on both shores and on products at the aligned internal nodes.
* The space statements count temporary registers even when their
  contents are restored. An input addressing convention or a change
  in configuration encoding can change leading constants in the
  explicit bit counts. These savings preserve the asymptotic class.
* The next missing step for unrestricted inputs is a global, low-space
  way of obtaining useful coordinates or an alternative structural
  guarantee. A nonconstructive factorization by itself is insufficient.
