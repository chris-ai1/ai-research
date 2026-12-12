# A nearly quadratic entry-query obstruction even with seed search

Research argument, December 2026. Unrefereed. This strengthens the
[single-rule bound](path-boundaries.md#a-query-lower-bound-independent-of-how-the-graph-is-drawn).
It is a lower bound for a query model. It gives no space lower bound.

[Block forcing](block-forcing.md) extends the tradeoff to all growing arities up to W.

## Result

Let m ≤ W tend to infinity. A rule has S seeds. For each seed and each
word x, it computes a defect bit by a deterministic decision tree
querying at most Q individual entries of the m binary W by W matrices.
The trees may be nonuniform and use unbounded computation and memory.
Require two properties.

1. For every input and **every** seed the XOR of all defect bits equals
   the specified product entry.
2. On each input at least one seed leaves at most K ones.

For polynomial S and K these properties force Q ≥ W^(2−o(1)).
The same conclusion holds for log_W K = m^o(1) if m is small enough
that log_W K = o(log W), and more generally whenever

    log_W K = o(min(m, log W)),     ln S ≤ W^o(1).

For degree-parity queries add at most m probes to check path validity.
Since m ≤ W, this does not change the conclusion. Here log is binary
and ln is natural. The word set may be any fixed finite index set.
Only the two displayed requirements matter.

## 1. Restrict the input to a free-ended chain

Choose 1 ≤ l ≤ m−2. Use all-ones first and last matrices, l arbitrary
internal matrices, and identities elsewhere internally. The answer is
the XOR of the distinct monomials

    ∏_{i=1}^l A_i[v_(i−1),v_i]

over all l+1 free vertices. Write P for the set of l entry locations
of one such path. Under a uniform random path each layer's location
is uniform among W² entries. Locations in odd layers are independent.

Fix one seed and a binary assignment X to all free entries. For
**every** P there is a way to change just its l entries so that some
defect tree accepts and its accepting transcript queries all of P.
Indeed, freeze the other entries. The coefficient of the product of
these l variables is one, since no other path contains all of P.
Equivalently the XOR over the l-dimensional cube of completions is one.
An accepting leaf missing a variable contributes an even number of
completions. Thus some accepting leaf reads them all. Fix one such
witness transcript for each X,P by any tie breaking.

Say P is hit at X if some currently accepting tree queries all of P.
For a fixed transcript of at most Q probes let q_i count distinct free
probes in layer i. With a = ceil(l/2), the probability it contains
a uniform P is at most

    ∏_{i odd} (q_i / W²) ≤ (Q / (a W²))^a.

This uses independence on the odd layers and the arithmetic-geometric
mean inequality. On an input good for this seed, at most K trees accept.
A random path is then hit with probability at most

    ρ = K (Q / (a W²))^a.

## 2. Simultaneous forcing

We prove the following quantitative alternative for Q ≥ 1. Put
p = 2^(−l) and t = floor(W² / (16 Q)). When t ≥ 1 and ρ ≤ p/32,

    Pr_X[good for this seed] ≤ 2 exp(−pt/8)

for uniformly independent free entries. The important feature is the
tail bound, which allows a union bound over seeds.

Sample t paths independently with replacement. For fixed X, call
index i clean if its witness transcript from Section 1 touches none
of the other sampled paths' locations. Given X and path i, each
other path touches that transcript with probability at most Q/W² by
a union bound over probes. Thus the expected number of unclean indices
is at most t/16. With probability at least 3/4 at least 3t/4 are clean.
On a good X the expected number of hit indices is at most tρ, so with
probability at least 3/4 at most pt/8 are hit. Both events occur with
probability at least 1/2 for every good X.

Now fix the sampled paths and expose only the entries **outside their
union**. Call an index forceable if its path is disjoint from all other
sampled paths in entry locations and there exists an accepting transcript
which queries all its locations, queries no location of any other sampled
path, and agrees with the exposed entries. Require the transcript to
be realizable. Forceability depends only on the exposure. Every clean
index is forceable, because its witness agrees with X off its own path.
This change from clean to forceable is essential for independence.

For each forceable index choose one such transcript using only the
exposure. With probability p its l unexposed bits match the transcript,
which guarantees a hit even for adaptive trees. These matching events
are independent across forceable indices because their location sets
are disjoint. If at least 3t/4 are forceable, the probability of at
most pt/8 hits is at most exp(−pt/8). For example let H count matching
events. Markov's inequality on exp(−H) gives the upper bound

    exp(pt/8) · (1 − p(1−1/e))^(3t/4) ≤ exp(−pt/8).

If fewer are forceable the joint event is impossible. Averaging over
the exposure and the paths and comparing with the lower probability
1/2 on good X proves the alternative.

## 3. Consequences and tightness in the query model

If every input has a good seed then 2S exp(−pt/8) ≥ 1 whenever the
alternative applies. Suppose Q ≤ W^(2−ε) for fixed ε > 0. Choose l
tending to infinity, at most m−2, with l = o(log W) and log_W K = o(l).
Such a choice exists under the displayed hypotheses, for instance by
taking a rounded geometric mean of 1 + max(0,log_W K) and min(m−2,log W).
Then ρ ≤ p/32 eventually, while pt ≥ W^(ε−o(1)).
This contradicts the seed bound. The case Q = 0 is impossible since
the answer varies with the input.

There is also a matching exponent for the number of defects at fixed
probe exponent. Take m growing with m = o(log W), Q ≤ W^(2−ε) for
0 < ε < 2, and polynomial S. Set l = m−2. The tail bound forces
ρ > p/32. Hence

    log_W K ≥ (ε/2 − o(1)) m.

Conversely divide the vertex set into blocks of size at most
b = floor(sqrt(W^(2−ε)/m)). For each sequence of m−1 blocks, use
one representative word to output the parity of all paths staying in
those blocks. Other words output zero. Query all entries of the induced
rectangles, at most m b² probes per representative. XOR over blocks
is exact. There are at most ceil(W/b)^(m−1) representatives, giving

    log_W K ≤ (ε/2 + o(1)) m.

The correction has even total parity and hence can be realized by a
graph, for example by pairing its marked vertices. Computing the
representative bit here allows unrestricted memory. This matching
construction does **not** give a logspace transition generator.

The [compression criterion](defect-compression.md) therefore cannot
be reached with a fixed polynomial saving in probes per word at these
arities. A logspace algorithm may still scan whole matrices, and the
argument places no restriction on what can be done with such scans.
