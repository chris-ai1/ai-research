# Compressing a large defect set by counting short path segments

Research argument, December 2026. Unrefereed. This improves the
[sparse boundary criterion](path-boundaries.md), not the unrestricted
space upper bound. No experiments or Lean verification.

[Repeated compression](repeated-compression.md) further weakens the defect bound under a width condition.

## A weaker sufficient condition for all inputs

Use m arbitrary W by W binary matrices and a polynomial-width deterministic
layered automaton recognizing the defects for a seed. We can work directly
with a defect automaton. If given a degree-parity automaton, XOR its
output with path validity. Assume logspace entry-oracle access to its
transitions, polynomially many seeds and a proof that **every** seed
preserves the answer modulo two. Take m ≤ W and m tending to infinity.

Previously we asked that some seed leave at most W^O(1) defects on every
input. It suffices that some seed leave at most

    W^k,     where log(k+2) = o(log m).

For instance k = 2^sqrt(log m) works. One need not count up to W^k,
store a hash of that size or know k in advance. Logs are binary.

More generally if m = m(W) is logspace computable and k ≥ 1, the space
bound for polynomial-size parity products of length T with logspace
entry access becomes

    O(log n · (1 + ceil(log_m T) · log(k+2))).

At m = floor(log W) and the displayed example k this gives
O(log² n / sqrt(log log n)) for polynomial T. This is a conditional
implication. No universal generator meeting the premise is known here.

## 1. Compress an arbitrary layered multigraph

Let G have polynomially many vertices and edges in W, with unique edge
names, one source and one sink. All edges advance one layer. Give the
source and sink different layers, adding a last edge if necessary.
Write N(u,v) for the ordinary number of paths, including the empty
path at u. Fix a polynomial threshold B ≥ 2. Capped counts up to B,
with a separate overflow outcome, are available in nondeterministic
O(log W) space by [prime separation](cancellation.md#why-the-machine-can-certify-completeness).
Every successful computation returns the correct answer and some
computation succeeds. Count paths of G, never the number of ways to
verify an edge.

Starting at u on a path, cut at the first subsequent vertex v with
N(u,v) > B, or at the sink if it comes first. Restart from v. The key
monotonicity is along an actual path. Appending the next specific edge
injects all paths ending at its tail into paths ending at its head.
Consequently testing the last predecessor suffices to tell whether
a threshold crossing is the first.

Make a new graph on the same vertices. For each later v with N(u,v) > B
give the edge u to v the integer weight

    Σ_{e : w → v, N(u,w) ≤ B} N(u,w).

Include each parallel last edge separately. If v is the sink and
N(u,v) ≤ B, use N(u,v) instead. All remaining weights are zero. Each
summand is accessible by capped counting. The sum is bounded by B times
the number of incoming edges, so ordinary arithmetic fits in O(log W).

These weights count exactly the path segments selected by the rule.
Every path has unique cuts, and every concatenation of counted segments
obeys the rule. Hence the integer weighted path count is preserved.
Only after this identity do we reduce the weights modulo two.

Here is the useful bound on the new length. A complete path with j
threshold crossings gives j consecutive intervals with more than B
paths apiece. Arbitrarily substitute a path between each fixed pair of
endpoints, retaining the final tail. These choices give distinct paths
in G even if the substitutions change the first-crossing locations.
Thus at least (B+1)^j complete paths exist. If the total count is
at most B^k, every complete compressed path has at most k+1 edges.
The zero-path case needs no logarithm.

## 2. Certify the length instead of the count

Use **positive integer** edge weights to define support. For a proposed
length d test whether any source-to-sink path in the support has more
than d edges. This is reachability with a length counter, capped at d+1.
Negative answers use [inductive counting](https://epubs.siam.org/doi/abs/10.1137/0217058).
The graph has polynomial size and its local edge oracle uses the exact
capped count routine. Simulate a requested answer by a returning branch
of the appropriate subroutine, aborting on failure. Only constantly many
such local levels are nested.

Try d in increasing order and scan the seeds, keeping the first pair
that passes. For the defect automaton use one edge per input symbol
from each state, with a final transition to the sink from accepting
states. Determinism gives one path per accepted word. With B = W the
promised seed passes by d = k+1. If no promise is available, the original
graph length is always an upper bound. The selected seed and d fit in
O(log W) bits.

To compute the parity use the binary weighted adjacency of the selected
compressed graph, with a unit loop added only at the sink. Its d-th
power at the source and sink counts all complete paths modulo two,
since each shorter path has exactly one padding. Ignore unreachable
vertices and dead ends implicitly. A balanced product recursion costs
O(log W · log(d+2)) bits including the local edge oracle. The adjacency
can also be reused as the input to another compression.

In particular, for an arbitrary polynomial-size layered multigraph on
input length n, take B = n. If it has P complete paths, the parity
algorithm uses

    O(log n · log(2 + log(1+P)/log n))

nondeterministic space without a supplied bound on P. One can try
lengths up to the original length, reusing the same counters. This
specialization has no generator hypothesis.

## 3. Compose with arbitrary input products

Pad the width to a fixed polynomial W in the original input length n
and the length to the next power of m. At a node of the balanced m-ary
tree, the factors are the true products in the children. The preceding
algorithm sees them only through entry calls. The seed search, local
reachability, capped counting and adjacency powering keep their own
state while one child runs. Their local graphs do not encode child
configurations. By induction every completed entry call is correct and
a successful execution exists. This gives additive stack cost and
proves the stated bound. The original matrix product may be completely
dense.

## 4. A stronger iterative tradeoff

Even k = m^α for a fixed 0 < α < 1 can suffice if the width growth
is controlled. Suppose the same guarantee holds for every sufficiently
large arity r ≤ W, with at most W^(r^α) defects. Assume the graph in
Section 1, including all its time layers, can be padded to dimension
at most W^c for a fixed c ≥ 1. Use a fixed computable padding bound,
and allow a slightly larger c for rounding. Require

    c α < 1.

Start directly with the full product, padding W to dominate T. Apply
Sections 1 and 2 recursively to the resulting shorter product, until
the length is bounded by a constant. For any fixed β with α < β < 1/c
the new length is at most r^β above a constant threshold. After j steps
log width is at most c^j log W and log length at most β^j log T.
The sum of suspended space costs is at most

    O(log W · Σ_{j=0}^J c^j),     J ≤ log_(1/β)(log T) + O(1).

For c > 1 this is O(log W · (log T)^(log_(1/β) c)) for T ≥ 2,
strictly subquadratic in log n. For c = 1 the sum costs
O(log W · (1 + log log T)) for T ≥ 2. Equivalently a width bound
W^(1+o(1)) permits any fixed α < 1 by choosing c slightly above one.

One implementation detail matters here. An oracle for a shorter
product calls back into the previous level's compressed adjacency.
Finish the seed and length search before descending. Keep the chosen
parameters at each level, and on an adjacency request run at most one
local oracle per level along the return chain. No level starts a fresh
search for its own seed during this callback. The total storage is
bounded by a constant times the displayed sum, including saved search
parameters. Intermediate dimensions may be superpolynomial in n, so
the uniformity assumption is in the current log width.

The direct bound in Section 3 needs no width tradeoff or repeated
applicability at smaller arities. Neither argument constructs the missing
uniform rule.
