# Counting after local cancellation

A research argument for a restricted upper bound and a barrier to extending it.
There is no general improvement for parity logspace here. No Lean verification
or priority claim. All matrices describe edges between successive layers.
The input has T ≥ 1 layers of edges, each a W by W binary matrix, with
polynomial W,T and logspace entry access. All logarithms are binary.

## A hierarchy measured by ordinary path counts

Fix a polynomial cap K ≥ max(2,W). An interval of one matrix has height zero.
For a longer interval of length m, choose any stride 1 ≤ b < m and partition
into chunks of length b, with a possibly shorter last chunk. Replace each
chunk by its product modulo two. Multiply those binary products over the
**ordinary nonnegative integers**. A partition passes if every entry of
this ordinary product is at most K. Its cost is one plus the largest
height of a child. Minimize over passing partitions. Write H for the
height of the whole input. The balanced two-child split always passes
since it has only W possible intermediate vertices.

**Claim.** Given a height budget h ≤ ⌈log T⌉, the three-valued query
"too deep, even, odd" for an interval and specified endpoints can be
answered in nondeterministic O((h+1) log n) space, where n is the
input length. A returned answer is always correct, and there is at
least one returning branch. Other branches may abort. Thus constant
height gives NL and height O(log log n) gives NSPACE(log n log log n).
An instance-adaptive machine can try increasing budgets until success.
The worst-case space bound is still O(log² n). These are bounds for a
specific algorithm. A restricted language can reject the too-deep case.

## Why the machine can certify completeness

For a fixed partition the compressed graph has one binary edge for each
odd connection. Count vertex sequences, never computations witnessing
the presence of an edge. Encode a sequence of intermediate vertices
injectively in L bits using fixed-width fields. L is polynomial.
Try the first 1 + L K(K−1)/2 primes. They have O(log n) bits by standard
prime bounds and can be enumerated by trial division. For at most K paths,
some prime separates them: every nonzero pairwise difference has at most
L distinct prime divisors. For each prime:

1. Ask whether two distinct compressed paths have equal residue. Guess
   both paths in parallel tracking their current vertices, a disagreement
   bit and two running residues. Skip a colliding prime.
2. For an injective prime, enumerate all residues, testing whether a path
   with that residue exists. Count occupied residues up to K+1. Return the
   count or overflow. If every prime collides, return overflow.

An overflow is exact even without a promise. For more than K paths,
no injective prime could give a smaller count. For zero or one path,
the collision test is automatically negative.

The tests are reachability questions on polynomial-size graphs with
locally computable edges. For a negative answer use inductive counting
as in [Immerman's complement theorem](https://epubs.siam.org/doi/abs/10.1137/0217058).
The key space detail is to complement **only that local graph**.
Its vertices do not include the lower-level recursion stack. An adjacency
query calls a child procedure returning the correct bit or aborting.
When simulating a test, guess its yes/no answer, verify it with the
appropriate procedure, and abort on failed verification. Every successful
subcall agrees, so any finite list of correct oracle answers has a joint
successful execution. This gives additive, not multiplicative, stack cost.
The prime hashing idea is related to
[work on space-bounded ambiguity](https://www.cse.iitk.ac.in/users/rtewari/papers/reachfewl_cc.pdf).

At budget zero answer one-layer queries directly and report too deep
for longer intervals. Otherwise scan strides in order. Check that every
child has height within h−1 by querying it at one fixed pair, since
height is independent of the requested endpoints. If so, run the above
counter for every pair. On the first passing stride return the desired
count modulo two. If none pass return too deep. Correctness follows by
induction and reduction of integer matrix multiplication modulo two.
Only counters, indices, and one local reachability computation are live
per level. The child matrices and partitions are always recomputed.
Polynomial work per level raised to O(h+1) is consistent with the space
bound. This construction uses elementary scans and the reachability
complement algorithm, not a random oracle.

## What makes the restriction nontrivial

For even W, let J be all ones, M = I + J over GF(2), and
C = I + e₀ e₁ᵀ. Then M² = I and every layer in (M, MC) repeated m
times is invertible. Contracting pairs yields C. Its ordinary mth
power is I + m e₀ e₁ᵀ. Thus K ≥ max(W,m) suffices for height at most
two even with exponentially many original paths. With W=8, m=31 and
K=32 the ordinary (0,1) count before cancellation has 50 digits.
This is an illustration of the parameter, not a hard family.

## A reduction defeating arbitrary choices of intervals

Here is a stronger obstruction than high path counts on one example.
For any W by W binary A, use vectors u=(1,1,0,0)ᵀ and v=(0,1,1,0)ᵀ.
Let E(A) be A ⊗ (u vᵀ) padded with one additional zero row and column.
Define Φ(A) = J + E(A) of odd dimension 4W+1, in characteristic two.

Both vectors have even weight and vᵀu=1. Hence E(A)E(B)=E(AB),
J E(B)=E(A) J=0 and J²=J. Consequently

    Φ(A) Φ(B) = Φ(AB).

Every nonempty interval has the same form after parity compression.
The entry (4s,4t+1) of the product is the complement of the original
(s,t) bit (zero-based indexing). Each entry of the transformed input
can be generated in logspace. The flip is immaterial for decision
procedures closed under complement.

Every fourth coordinate (offset 3) and the extra coordinate have
all-one rows and columns. Call these W+1 coordinates safe. Across any
partition into q nonempty chunks, independently choosing a safe vertex
at each intermediate boundary gives at least (W+1)^(q−1) ordinary paths
between **any** two endpoints, even after exact parity compression of
all children. Thus q ≤ 1 + log K / log(W+1). For polynomial K and
polynomially growing W (W ≥ n^ε for fixed ε > 0) this is constant.
Padding the original graph with unused vertices before lifting ensures
such width. A tree with T leaves then needs Ω(log T) height even for
arbitrary unequal intervals and endpoint-specific choices of cuts.
This is a barrier for the criterion, not a lower bound against all algorithms.

## Bounded-degree version for the all-pairs criterion

Even degree two at both ends of each edge can be imposed. Replace each
lifted matrix by a gadget of a common length g = O(log W). For each
source use a binary fan-out tree with one leaf per possible destination
(pad to a power of two), and for each destination a reversed binary
tree with one leaf per possible source. Connect the corresponding leaves
by a single edge precisely for each present matrix entry. For each safe
diagonal entry omit that leaf connection, instead connecting the boundary
vertices by a private chain of length g. Use a single edge from each
source to its tree root and another from each reversed root to its
destination to leave room for the private chains. This gives exactly
one path for each present edge, indegree and outdegree at most two,
and polynomial width. Unused vertices can pad layers. The construction
is indexable in logspace.

At every time there are W+1 marked vertices, the private-chain vertices
or safe boundary vertices. For two times separated by at least 2g,
every marked pair has odd path count: the forced suffix and prefix
of the chains surround at least one complete lifted matrix. At a
passing node of an arbitrary interval decomposition, retain the two
endpoints and select interior cuts greedily at distance at least 2g
from both endpoints and one another. Deleting cuts cannot increase
the ordinary product of the parity-compressed pieces, since replacing
a nonnegative count by its parity only decreases it. If p cuts are
retained, the original all-pairs test therefore requires (W+1)^p ≤ K
for p ≥ 1. Thus p is bounded by a constant.

For precision, every original interior cut lies within 2g of an endpoint
or selected cut by maximality. These O(1) neighborhoods have total
length O(g). The portions of the parent outside the neighborhoods are
O(1) gaps, each contained in one child. If L_h is the maximum length at
height h, this gives L_h ≤ O(g) + O(1) L_(h−1), with L_0 = 1. Covering
Tg layers still requires Ω(log T) height. This extension uses the
all-pairs test, unlike the dense construction. Its height analysis is on
paper only.

## Experimental checks

Run python3 cancellation.py. The experiment uses explicit integer
products and memoization to measure minimum height, and sets of codes
to test the prime argument. It deliberately does not implement the
space-bounded reachability algorithm. It checks every width-two,
length-three binary chain, 100 seeded random chains, the invertible example,
all 256 width-two lifted multiplication identities and 4,096 lifted
three-layer chains. The tests also check 16 degree-two gadgets for exact path counts, degree bounds and marked-pair parity across three gadgets.
