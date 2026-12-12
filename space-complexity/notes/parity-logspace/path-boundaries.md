# A sparse boundary problem on the cube of path names

Research argument, December 2026. Unrefereed. This is a sufficient
condition for a worst-case asymptotic improvement. The uniform construction
needed to obtain that improvement remains open. No experiments or Lean
verification.

Two follow-ups [relax the defect cap](defect-compression.md) and
[extend the query lower bound to seed search](seeded-queries.md).

## The combinatorial problem

Take m arbitrary W by W binary matrices and endpoints s,t. Use a word
x of m−1 intermediate vertices, padding W to a power of two by zero
rows and columns. Write F(x) for the product of the selected entries.
The domain contains **all** words, including invalid paths. We want
the XOR of F over that domain.

Draw an undirected multigraph on the words. An edge toggles the two
values at its ends. The defect set is

    D = {x : F(x) ≠ deg(x) mod 2}.

Every edge contributes twice, so |D| mod 2 is the answer. Edges can
overlap, and even words with F = 0 can carry flow. For example, on a
three-vertex line, marking just the endpoints is canceled by the two
edges. No pair of marked vertices is adjacent. This freedom matters
when restricting the allowed edges.

Here is a precise resource for drawing graphs. A deterministic layered
automaton reads one word left to right and outputs a bit at the end.
The bit must be the parity of the degree. Only this aggregate bit needs
to be streamed. The graph can be specified by a mathematical rule.
For instance for each coordinate i choose a star centered at symbol 0
on each fiber obtained by freezing the other coordinates. Give its
edge to a nonzero symbol a the bit g_i(x with symbol i replaced by a).
At a nonzero symbol the contribution is that edge bit. At zero it is
the XOR of the edge bits over all a ≠ 0. Arbitrary such rules are sound.
Equivalently each contribution is a function summing to zero on every
i-fiber. The star realizes every such function.

Fix a single deterministic generator G taking a seed and entry-oracle
access to the m matrices. It describes the initial state, transitions
and output of a polynomial-width layered automaton by logspace local
queries. Require a proof that for **every** seed the output is a graph
boundary, for example by the fiber construction. No test of this global
property is assumed. The seed has O(log W) bits, and m ≤ W. Define

    δ_G(W,m) = max over matrices and endpoints
               min over seeds |D|.

The order of quantifiers is crucial. A different generator for every
instance could simply encode the answer. The quantity counts exceptional
words, without charging their length, the number of paths, the number
of edges or the number of connected components.

## Why this is an asymptotic target

Suppose for some logspace-computable unbounded m = m(W) ≤ W tending
to infinity a fixed generator satisfies δ_G(W,m) ≤ W^C for a constant C.
Then every polynomial-width, polynomial-length parity product with
logspace entry access is in nondeterministic o(log² n) space. Even
m = log* W suffices. For m = floor(log W) the result is
O(log² n / log log n).

Indeed pad width to W = n^a for a fixed sufficiently large integer a
(and round to a power of two). Pad the length T by identities to a power
of m. At a node of the balanced m-ary tree take the m child products
as the oracle matrices. For each seed form the automaton for D by XOR
with F, retaining just the previous symbol and one validity bit for F.

Count its accepted words up to W^C with overflow by the
[prime separation argument](cancellation.md#why-the-machine-can-certify-completeness).
For clarity, an accepted word has at most (m−1) log W bits. Among more
than that length times the number of pairs of W^C words many distinct
primes, one separates any set of at most W^C words. Test collisions by
running two copies in parallel, tracking disagreement and residues.
For an injective prime count occupied residues by reachability. If no
prime works the count exceeds the cap. The automaton is deterministic,
so there is no multiplicity from verifying a word. Distinct symbols
leading to the same state are distinguished in the collision test.

All local graphs have polynomial size. Negative reachability answers
use [inductive counting](https://epubs.siam.org/doi/abs/10.1137/0217058)
on those graphs. Simulate an entry query by a child call that either
returns its true bit or aborts, with at least one successful branch.
Thus all completed tests are exact, and any correct sequence of tests
has a successful execution. Return the parity for the first seed
without overflow. Soundness follows from the edge identity for every
seed. Existence follows from the bound on δ_G. At most O(log n) bits
are suspended per level, giving

    O(log n · (1 + log T / log m)).

In fact the number of states, seed count and defect cap can all be
W^b for a constructible b ≥ 1, with O(b log W) local work and
b ≤ log m. The same proof gives the improvement whenever b = o(log m).
Prime sizes and local reachability addresses then take O(b log W) bits.
This relaxation permits superpolynomially many defects.

## An unconditional width result and its uniformity gap

For every input, the minimum defect count with unrestricted transition
tables is at most one, even for width O(W) and just the coordinate
stars. Here is an explicit construction explaining exactly which tables
are problematic.

Put r = m−1, x_0 = s, x_m = t. Let p_i(a) be the parity of prefixes
ending at a after i steps, starting with p_0 the indicator of s. Define

    F_i(x) = [x_1 = ... = x_i = 0] p_(i+1)(x_(i+1))
             · ∏_{j=i+2}^m A_j[x_(j−1),x_j]       (0 ≤ i ≤ r).

In particular F_0 = F and F_r is concentrated at the all-zero word.
For i = 1,...,r, F_(i−1) + F_i sums to zero over symbol i by the
recurrence for p_(i+1). Draw its star with the nonzero edge bits
F_(i−1). Their boundaries telescope to F + F_r. The degree parity
can be read with O(W) states by tracking validity, the previous
vertex and whether all symbols were zero. There is also a direct
way to compute it without a table for the final answer. On words containing a
nonzero symbol return the streamed F. On the all-zero word compute the last
prefix dot product by scanning p_r and the last matrix, then XOR F.
This last scan uses O(log W) scratch given the prefix table.

This proves that neither the amount of flow nor the width of an
automaton with arbitrary tables is the bottleneck. Producing the
tables p_i by the original recursion would spend the saving again.
In particular, hardwiring the final answer would make the width
statement alone vacuous as an algorithm.

## A necessary change from prefix routing

There is a sharp obstruction to a tempting uniform construction.
Restrict to the above stars, replacing p_i by candidate rows u_i,
with u_1 = A_1[s,*]. For x with first nonzero symbol at j, the only
possible stars incident to x are those at i ≤ j. At each i < j the
center contribution is

    ((u_i A_(i+1))[x_(i+1)] + u_i(0) A_(i+1)[0,x_(i+1)])
      · ∏_{l=i+2}^m A_l[x_(l−1),x_l].

At j the leaf contribution is u_j(x_j) times the suffix. Thus a wrong
early row can contaminate many words. More precisely, for any i ≥ 2
and any nonzero a, compare the actual defect bits on words with the
first i−1 symbols zero and x_i = a. If all earlier rows were exact,
these bits are exactly

    (p_i(a) + u_i(a)) · ∏_{l=i+1}^m A_l[x_(l−1),x_l].

Later rows cannot repair them. This follows by telescoping the exact
earlier stars. Hence appending dense suffixes can force entrywise
exactness far from the final layer.

The following stronger test avoids assumptions about earlier rows
and prevents an easy suffix from revealing the desired prefix parity.
Given arbitrary matrices B_1,...,B_k and a target a ≠ 0, append h
all-ones matrices, with h > C+1 and k+h = m. Freeze the coordinates
x_k = a and x_(k+1),...,x_(m−1) arbitrarily. Sum the defect bits over
all x_1,...,x_(k−1). Every star before k cancels inside this slice.
Every star after k is absent because x_k ≠ 0. The only crossing edge
bit is u_k(a), at the all-zero prefix. The slice sum is therefore

    (B_1 ... B_k)[s,a] + u_k(a).

If wrong, every one of W^(h−1) disjoint slices contains a defect.
Thus any successful seed necessarily encodes the exact prefix bit.
A single seed must in fact give the entire nonzero part of that row
correctly. Relabeling covers a target originally numbered zero.

For a **single** generator rule without seed search, any uniform
construction of these candidate rows with polynomial defects would
already evaluate arbitrary products just a constant number of factors
shorter. For many seeds, the obstruction forces a correct row in the
list, without identifying which one. This argument uses the restriction
that the crossing edge depends on the suffix only by its path-validity
factor. It does not apply to general stars.

## A cut theorem for arbitrary edges and seed search

The slice argument extends beyond stars. Take h > C+1 fixed and W
sufficiently large that W^(h−1) > 2W^C. For the padded input above,
let S_z consist of all words with x_k = a and trailing symbols z.
For **any** graph, summation over the slice gives

    (B_1 ... B_k)[s,a] = |D ∩ S_z| + |edges crossing S_z|  (mod 2).

Each internal edge is counted twice. At most W^C slices meet D.
Thus the majority of the crossing parities recovers the answer.

Suppose the generator meets the polynomial defect target and, for
each successful seed, crossing edges for each such slice have polynomial
count and can be recognized by a polynomial-width deterministic
streaming automaton on polynomial-length edge names. Require one name
per edge, including an occurrence index for parallel edges, and logspace
transition access given the seed and slice. Then arbitrary products of
k = m−h factors already have an NL entry algorithm, even with seed
search. Use the defect counter to select a successful seed on the padded
input, then the same counter on crossing names for each z. Take majority.
Here the input factors are directly accessible, so no recursive calls
are made. The number of slices is polynomial since h is constant.
One can even use just 2W^C+1 predetermined distinct slices.

This separates two kinds of access. The positive reduction needs only
the degree parity on each word. It never needs an enumeration of
crossing edges. Sparse cuts with easy edge access require solving the
short product problem already at the level of the construction. For
the candidate-row stars above there is just one possible crossing
edge per slice when the first k−1 symbols are zero. With accessible
u_k this proves the NL conclusion for that approach as well.

Raw edge counts alone can be inflated by adding cycles. The argument
still applies if the crossing parity admits *any* uniformly accessible
polynomial-size set of witnesses of the indicated kind whose cardinality
has that parity. No necessity of dense graphs is asserted.

The defect counter alone also gives NL on short products by identity
padding. The additional content of the cut calculation is the recovery
of each prefix entry from crossing parities, independent of how the
degree automaton works. In particular with one guaranteed rule and
deterministically enumerable polynomial crossing lists it gives
deterministic logspace by majority, without invoking the defect counter.

## A query lower bound independent of how the graph is drawn

Consider one fixed rule, without seed search. Suppose that at a fixed
word x its degree parity can be determined by at most q adaptive queries
to individual input matrix entries in the worst case. There is no space
restriction here. If every input leaves at most K defects, then

    W^(m−1) ≤ K · 2^(q+m) · binom(q+m,m).

For each fixed word x form the decision tree of its defect bit by
querying F and then the degree parity. Its depth is at most Q = q+m.
Remove repeated queries along a branch. Each accepting leaf has
probability at least 2^(−Q) on uniformly random independent binary
matrices. Summing the probabilities over leaves and then words gives
the expected defect count, at most K. There are therefore at most
K·2^Q accepting leaves across **all** these trees.

Each accepting leaf is a product of at most Q distinct literals, so
its multilinear polynomial over the binary field contains at most
binom(Q,m) monomials of degree m. XOR over all accepting leaves and
words. By the handshake identity this polynomial agrees with the product
entry on every binary input. Multilinear polynomials agreeing on the
Boolean cube coincide, by successive restriction of each variable to
zero and one. The product entry has W^(m−1) distinct degree-m path
monomials because the variables of different layers are disjoint.
Counting possible contributors gives the inequality.

In fact for K polynomial and growing m the query lower bound is
(1−o(1)) m log W. If Q ≥ m log W this follows immediately by
subtracting m. Otherwise binom(Q,m) ≤ (e log W)^m, so

    q ≥ (m−1) log W − log K − m log(e log W) − m.

Merely checking a constant
number of candidate paths cannot work for a single universal rule.
This is a query lower bound, not a space lower bound. It permits
rescanning the matrices and does not address seed search.

## The remaining construction problem

Find uniformly streamable degree parities with few defects for a growing
number of arbitrary factors. The slice test explains a concrete design
constraint. Flow must be allowed to cross a slice at many prefixes, or
to vary with the suffix, if it is to avoid explicitly predicting an
entire prefix row at one crossing. No bound of the required form on
δ_G for a fixed uniform generator is proved here.
