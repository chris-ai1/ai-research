# A seeded query tradeoff for long products

Research argument, December 2026. Unrefereed. This extends
[the short-product query argument](seeded-queries.md) to all growing
arities m ≤ W. No experiments or Lean verification.

## Result

Use the decision-tree model of that note. On every input, for each
seed separately, the XOR over the word-indexed trees must equal the
specified entry of the product of m binary W by W matrices. On each
input some seed has at most K accepting trees. Any tree may query any
matrix adaptively. Let Q be its worst-case number of individual entry
queries and S the number of seeds.

Suppose m tends to infinity, m ≤ W, ln S ≤ W^o(1), and Q ≤ W^(2−ε)
for fixed ε > 0. Then

    log_W K ≥ (m/2) log_W(m W² / Q) − o(m).

In particular, K = W^o(m) forces Q ≥ W^(2−o(1)) even when m is
polynomial in W. This includes both the earlier compression targets
and [the repeated compression criterion](repeated-compression.md).
For a degree rule add m probes to obtain the defect bit. This still
rules out a fixed polynomial saving below W². All probes here refer
to one word and seed, including any preprocessing charged to that
evaluation. This is no restriction on space alone.

For m ≤ Q ≤ W^(2−ε) the exponent is tight with unlimited workspace.
The old block construction uses side b = floor(sqrt(Q/m)). Divide each
coordinate into blocks of side at most b, and give one representative
per block sequence the parity of all paths confined to that sequence.
At most m b² probes suffice. There are at most ceil(W/b)^(m−1) such
representatives. Taking logarithms gives the reverse bound up to o(m).
If Q < m the degree-m product polynomial cannot be the XOR of the
depth-Q decision trees, so that range is impossible.

## 1. Independent blocks of free variables

Use binary logs unless marked ln. Choose an odd l tending to infinity
with l = o(log W) and l = o(m), for example the largest odd integer
at most sqrt(min(m, log W)). Take r = floor((m−1)/(l+1)) blocks of l
free matrices each. Separate blocks by an all-ones matrix and place
one all-ones matrix at each end. Pad any remaining positions with
identities outside this construction.

The specified product entry is the product over blocks of the XOR
of all free-ended path monomials in that block. Every combination P
of one path per block gives a distinct degree-rl monomial. Freeze
all free entries outside P arbitrarily. Its top coefficient is still
one. Hence for each seed and each input X, changing only entries of P
can make some tree accept on a transcript reading every entry of P.
Otherwise all accepting leaves would contain an even number of the
completions. Choose one such witness for each X,P.

Call P hit at X if a tree accepting at X reads all of P. A uniform
combination chooses all vertices independently. The odd layers within
all blocks use disjoint pairs of vertices, so their a = r(l+1)/2
entry locations are independent and uniform in their layers. By the
arithmetic-geometric mean inequality a transcript of Q probes contains
a random P with probability at most (Q/(a W²))^a. On X good for the
fixed seed the hit probability is therefore at most

    ρ = K (Q/(a W²))^a.

## 2. A grid of choices

In each block independently sample t = floor(W²/(64Q)) independent
paths with replacement. Index combinations by the grid [t]^r. A tuple
is clean if its witness reads no location of any unselected sample in
any block. Conditional on the selected paths, each witness probe has
probability at most (t−1)/W² of meeting an unselected sample in its
own block. Thus the expected unclean fraction is at most 1/64.
In particular at least 3/4 of the grid is clean with probability at
least 15/16. This estimate uses Q total probes across the blocks.

Put p = 2^(−l). For every good X the
expected hit fraction is at most ρ, since each grid tuple has uniform
marginals jointly across the blocks. For any τ with ρ ≤ τ/8, the
probability of a hit fraction at least τ is at most 1/8. Thus for
each good X the grid has probability at least 1/2 of being at least
3/4 clean with hit fraction strictly below τ.

Now take X uniform, fix the grid and expose only entries outside its
union. Call a tuple forceable if its selected paths are disjoint in
locations from all unselected samples and there is a realizable
accepting transcript agreeing with the exposure, reading all selected
locations and no unselected sample locations. Every clean tuple is
forceable. Choose one such transcript for each forceable tuple using
only the exposure. It prescribes one l-bit pattern per selected path.
A match in every block guarantees a hit. For any one block the paths
that occur in forceable tuples at different sample indices are disjoint.
Consequently their l-bit strings are independent uniform strings.
The required pattern at an index can depend arbitrarily on the other
indices of its tuple. Matches of whole tuples need not be independent.

## 3. Revealing one block at a time

First work on any subgrid of side u in each block. Its forceable
fraction is f. Keep weights on the **full tuples** in the subgrid,
initially their forceability indicators. Only forceable tuples that
match all blocks revealed so far can carry positive weight.

After j blocks keep a nonnegative weight on each full tuple. For every
fixed suffix of r−j indices the average over the first j indices is at
most one. Initially this holds. To reveal block j+1 fix the suffix
after that block. For each candidate index i in this block let a_i
be the average current weight over the first j indices, so a_i ≤ 1.
Let Z_i be the same average retaining only tuples matching the newly
revealed string at i. Conditionally on the past, the Z_i are independent,
0 ≤ Z_i ≤ a_i, and E Z_i = p a_i. An unused index has Z_i = a_i = 0.
Multiply all matching full-tuple weights by 2/p, discard mismatches,
then scale down together for this suffix if needed to cap the new
prefix average at one. Thus with μ = Σ_i a_i / u the new average is

    min(1, 2 Σ_i Z_i / (pu)).

The expected new average is at least μ (1 − exp(−pu/8)). Write
Z_i = a_i Y_i with 0 ≤ Y_i ≤ 1, adding an independent Bernoulli(p)
for each zero a_i. Then E Y_i = p and the Y_i are independent.

Reduce each Y_i independently to a Bernoulli(p) by
randomized rounding conditional on Y_i. Jensen's inequality shows
the expected capped average can only decrease. For the resulting
independent B_i, let N = Σ B_i. Pointwise the capped average is at
least

    (Σ a_i B_i / N) · min(1,2N/(pu))

with zero convention at N = 0. Given N, the selected subset is uniform,
so the conditional expectation of the fraction for N > 0 is μ. Finally
Pr[N < pu/2] ≤ exp(−pu/8), by the exponential moment bound for a
binomial variable. This proves the claimed estimate for all μ.

Averaging over suffixes and iterating, the expected final average
is at least f (1 − r exp(−pu/8)). It is bounded by one. Since each
matching tuple has final weight at most (2/p)^r, a final average of
at least 1/4 implies a hit fraction at least (p/2)^r / 4 in this
subgrid.

## 4. Amplification with disjoint subgrids

Choose u = ceil(32 ln(2r+2)/p) and b = floor(t/u). Here
u = W^o(1), so b ≥ W^(ε−o(1)). For an exposure with at least 3/4
forceable tuples, form b disjoint batches of u indices in each block.
Match the first batch of each block together to form one subgrid,
the second batches to form another, and so on. There is a choice
with mean forceable fraction at least 3/4. Indeed random independent
permutations in each block give this in expectation. Fix such a
choice before exposing any additional bits. At least b/2 subgrids
have f ≥ 1/2. Their matching experiments use disjoint entries and
are independent conditional on the exposure.

For each of those subgrids the expected final average is at least
7/16. Since it is at most one, the chance of a final average at
least 1/4 is at least 1/4. A single successful subgrid forces
a hit fraction in the whole grid of at least

    τ = (u/t)^r (p/2)^r / 4.

Thus if ρ ≤ τ/8 the probability a good X has hit fraction at least
τ over the random grid is at most 1/8. Combining with cleanliness,
each good X has probability at least 1/2 of both high cleanliness
and hit fraction strictly below τ. On the other hand, conditional on
the exposure the probability of both events is at most (3/4)^(b/2),
since every good subgrid must fail. Consequently

    Pr_X[good for this seed] ≤ 2 (3/4)^(b/2).

A union bound over seeds contradicts coverage. Therefore ρ > τ/8.
The subgrid loss is harmless in the exponent since

    log_W(8/τ) = O(r + rl/log W) = o(m).

Using a = (1−o(1))m/2 in the formula for ρ proves the claim. All
random choices were for the counting proof only.
