# Three shared registers for products and dyadic parity paths

Research argument, 12 December 2026. No experimental or Lean verification.
All matrices are over the binary field, vectors in registers are rows, and
all logarithms are binary. Sizes here count binary workspace, not input or
output. All three registers are charged to the algorithm. The method is
related to transparent computation with global storage, as discussed in
[Goldreich's exposition of Cook–Mertz](https://eccc.weizmann.ac.il/report/2024/109/)
and to [register programs for matrix powering](https://eccc.weizmann.ac.il/report/2025/055/).
The derivation below is self-contained and makes no priority claim.

## 1. Reusing an uncleared register

For b by b transfer M, implement the operation Y ← Y + X M on two distinct
b-bit registers, preserving X and restoring the third register Z to its
entry value. The specification holds for every initial triple. To implement
a product C D, make these four recursive calls in order:

    Z += X C       (borrow Y)
    Y += Z D       (borrow X)
    Z += X C       (borrow Y)
    Y += Z D       (borrow X)

If Z started at z then the contributions to Y are (z + X C)D and z D.
Their sum is X C D and the second update of Z restores z. A child may
use its borrowed register in exactly the same way, since the specification
is for arbitrary starting contents. This is a straightforward induction,
with no recursive saving or clearing of register contents. Sums of transfer
matrices are implemented by consecutive calls with the same X and Y.

## 2. Unconditional bound for an iterated product

Let W ≥ 1 and T ≥ 1 be the common width and number of factors. Suppose
entries are explicit or computable in O(log n) space, where W,T ≤ poly(n).
Choose a positive register size b ≤ poly(n). Put

    q = ceil(W / b),     h = ceil(log T),     k = ceil(log q).

Pad width to bq by zeros and length to 2^h with identities. Regard each
matrix as q by q blocks of size b by b. To apply block (i,j) of an interval
product, bisect the interval. For every a from 0 to q−1, apply the four
updates of Section 1 with C the left product's block (i,a) and D the
right product's block (a,j). At a leaf apply an input block by streaming
its indexed entries. There is no need to store the block.

Use the requested input coordinate's block and output coordinate's block
at the root. Initialize X to the corresponding unit vector and Y to zero,
then read the required bit of Y. Each suspended frame is a k-bit index a
and a two-bit phase identifying which update is running. The phase determines
the child side and the permutation of register roles. Starting at the root,
replay all frames to recover the current interval address, register roles,
and two block indices: on a left call replace j by a, on a right call
replace i by a. All these replay variables fit in one O(log n) area. A
return at phase four and the final a pops the frame. No sentinel index
is needed, including when q = 1. Use a single stack pointer.

Hence for a single output bit we have the following bounds:

    space ≤ h(k+2) + 3b + O(log n) bits
    entry queries ≤ b² (4q)^h.

The time is at most (4q)^h poly(n) for polynomial-time entry access.
Replaying the stack only costs a polynomial factor. For comparison, a
plain scalar split has (2W)^h leaves and a midpoint index of ceil(log W)
bits at each level. If W = T = n, choosing b = ceil(log(n+1)) gives

    space ≤ log² n − log n log log n + O(log n)
    time  ≤ 2^(log² n − log n log log n + O(log n)).

This is a saving in a specified algorithm and bit model. It does not
give o(log² n) space at polynomial width and polynomial length, or a
separation from all previously known algorithms. Binary work bits matter
for this comparison: ordinary space classes hide constants. At W = O(log n)
and T polynomial, b = Θ(log n) suffices for deterministic logspace.

### Bounded branching gives an additional saving

Suppose each configuration has at most a fixed number d of outgoing
transition occurrences and these are accessible in logarithmic space.
Number occurrences before reducing modulo two, even when two lead to
the same configuration. Pad halting computations by a unique continuation
and route accepting halts to a common sink by the final clock step.
For L consecutive steps, enumerate the d^L strings of transition indices,
rejecting invalid indices at a vertex rather than treating them as extra
padding. Simulate each from the specified start, XORing the test for the
specified end. L = ceil(log(n+1)) gives polynomial time and O(log n)
space. Replace every such block by its parity matrix. The last block
may be shorter.

Now put h = ceil(log(ceil(T/L))) in Section 2. At b = L, the two
savings are simultaneous. For W,T bounded by fixed powers of n and
each at least n^ε for fixed ε > 0, the bound is

    (log T − log log n)(log W − log log n) + O(log n) bits.

For T = W = n this is log² n − 2 log n log log n + O(log n).
The same expression bounds the binary logarithm of time. This is a
bound for clocked bounded-branching paths with the stated W,T, not
a choice of W=T=n for every logspace machine. The conversion from
machine space to W and T has machine-dependent exponents.

Why not iterate this saving? A complete binary tree of L decisions
with distinct leaves has 2^L odd endpoints. Hence the next block matrix
can have polynomial row support. Even invertibility does not prevent
this phenomenon: starting at zero, at step j either keep the index
or flip bit j, producing every L-bit endpoint once. To make the
*individual layers* invertible instead, allow the flip only if that bit
is zero. These are unitriangular sums of the identity and a strict
one-bit update. Their product still has a full first row. Enumerating
strings over a polynomial alphabet instead of a constant alphabet
permits only constantly many decisions in a logarithmic buffer.

## 3. Replacing the rank index stack for an ordered DAG

For a strictly upper triangular binary adjacency A on N ≤ poly(n) vertices,
split consecutive intervals in half recursively. Let F_I = (Id + A[I,I])⁻¹
be the path matrix including empty paths. For a node I with children L, R,
let B_I be the sibling rectangle A[L,R] of rank r_I. Group a binary rank
factorization into b-wide chunks, padding the last with zeros:

    B_I = Σ_a U_a V_a.

The procedure on I applies the b by b transfer P F_I Q, with conceptual
endpoint matrices P of size b by |I| and Q of size |I| by b. At the root
place the desired source and destination indicators in the first row of P
and first column of Q respectively, and use zeros elsewhere. Block inversion
gives the exact decomposition

    P F_I Q = P_L F_L Q_L + P_R F_R Q_R
            + Σ_a (P_L F_L U_a)(V_a F_R Q_R).

Use two single-child calls and then the four-update procedure per chunk.
At a leaf the transfer is an outer product of one column and one row.
It can be applied by looping over indices and regenerating their bits.

Each frame needs its phase and a chunk number, not a component index.
The branch record tells whether P or Q was replaced by the corresponding
ancestor's factor. Scan back to the most recent replacement, replay the
prefix to find that ancestor, and use its chunk number and the current
leaf to regenerate the endpoint entry. Other descents only restrict the
endpoint to a smaller interval. Factors are never materialized or held
across calls. This also handles r_I = 0 by omitting the crossing sum.

Let Rmax = max r_I. With self-delimiting chunk numbers, the space is

    O(log n + b + log²(2+Rmax)
      + max_path Σ_{I on path} log(2+r_I/b)).

This includes O(log n + log²(2+Rmax)) reusable rank-factor scratch, by
the prefix condensation and cofactor construction in
[dyadic-rank.md](dyadic-rank.md). Determine r_I afresh when testing the
end of a loop. The only input to that procedure is the original adjacency
oracle, never a recursively computed path matrix. No factor-entry call
is active while evaluating a child. At b = ceil(log(2n)) the uniform
corollary for Rmax ≤ poly(n) is

    O(log(2n) · log(2 + Rmax / log(2n))).

Indeed log²(2+Rmax) is O(log n) for Rmax ≤ log²(2n), and for larger
Rmax the last logarithm is Ω(log(2+Rmax)). In particular, dyadic ranks
O(log n) now yield deterministic logspace. The sum over a path is
essential when ranks are unevenly distributed.

## 4. Consequence for the combined algorithm

Use Section 3 on the correction interaction graph of
[basis-search.md](basis-search.md). Its entry queries are verifiable
in O((H+1) log n) nondeterministic space for background cancellation
depth H. A verified bit must have a returning branch and the same value
on all returning branches. Sequentially substituting these procedures
into the deterministic computation preserves that property. Count
their scratch once, in addition to the three registers and stack.
For polynomial dimensions this gives

    O(log(2n) · (1 + H + log(2 + Rmax / log(2n))))

nondeterministic space. Constant H and logarithmic dyadic interaction
rank therefore suffice for NL. No universal bound on H or Rmax is assumed.
