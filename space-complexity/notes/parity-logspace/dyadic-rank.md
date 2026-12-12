# Path parity through dyadic cuts of low binary rank

Research note, December 2026. This is a mathematical argument and small-instance
experiment. No claim of publication priority or Lean verification.

## Claim

Let A be the strictly upper triangular binary adjacency matrix of a DAG in
topological order, with parallel edges counted modulo two. Bisect its ordered
vertices recursively, stopping at singletons. At every internal interval I let
B_I be the rectangle of edges from the left child to the right child and write
r_I for its rank over GF(2). Put R = max r_I (zero for a singleton) and

    D = max over root-to-leaf paths p of sum over I on p of log₂(2 + r_I).

For N vertices, the parity of paths from s to t, including the empty path,
can be computed deterministically in

    O(log(2N) + D + log²(2 + R)) bits,

in addition to the scratch space for one adjacency query. In particular
the bound is O(log(2N) log(2 + R)). The algorithm is uniform and needs
neither ranks nor factorizations as advice. For polynomial-size instances
with logspace entry access, polylogarithmic R gives O(log n log log n),
and R = n^o(1) gives o(log² n). A large rank at just one cut can incur
the log²(2 + R) term in this argument.

## From permutations with corrections to this DAG

Work with row vectors. At step t the transformation is

    x ↦ x P_t + Σ_a (x u_{t,a}) v_{t,a},

where P_t is a permutation matrix, u is a column and v is a row. Write
P[i,j) for the ordered product of permutations at times i through j−1.
Times run from 0 to T−1. Make one event e = (t,a) per correction, ordered
by time. For initial row x and final column y use

    b_e = x P[0,t) u_e
    A_ef = v_e P[t+1,s) u_f    if f = (s,c), s > t, and 0 otherwise
    c_e = v_e P[t+1,T) y.

The desired scalar is x P[0,T) y + b (I + A)⁻¹ c. Expanding the original
product gives the all-permutation term and one term for each nonempty
strictly increasing sequence of correction times. The expansion of the
inverse is I + A + A² + … and accounts for exactly those sequences.
Corrections in one time step cannot interact with one another. An empty
event list gives just the all-permutation term. Each entry can be computed
by routing one coordinate at a time through the permutations and taking
a parity sum. This costs logarithmic space for polynomial dimensions,
lengths and numbers of terms with logspace access to P, u, v, x and y.
If the corrections are specified as low-rank matrices with no decomposition,
the factor procedure below can be applied to each one. The event rank
then refers to that particular decomposition and ordering.

## The recursion and its stack

For interval I write F_I = (I_identity + A[I,I])⁻¹. Compute a scalar
x_I F_I y_I with endpoints restricted to the interval. At a leaf this
is the product of two bits. If the children are L and H, choose
B_I = Σ_j p_j q_j with r_I terms. Block triangular inversion gives

    x_I F_I y_I = x_L F_L y_L + x_H F_H y_H
                  + Σ_j (x_L F_L p_j)(q_j F_H y_H).

All operations are over GF(2). Graphically, a path either stays in one
child or crosses the split exactly once.

Use depth-first evaluation. Each active frame stores the kind of term,
a constant number of partial bits, and for crossing terms a self-delimiting
index j. To test when to stop the loop one can recompute the cut rank.
The left/right branch choices already specify the interval. To determine
a requested endpoint bit at a leaf, scan the stack backwards to the most
recent replacement of that endpoint. A crossing into L replaces the right
endpoint by p_j and a crossing into H replaces the left endpoint by q_j.
All other steps only restrict the domain. Recover the generating interval
by replaying its branch prefix. Thus no frame stores an absolute vertex,
a vector, a matrix, or an ancestor address. The total stack is O(D) bits.
A single reusable scratch area holds counters, a recovered interval and
the factor-entry procedure. No parent factor query is active during a
recursive call. This last fact avoids paying the rank algorithm at every
level of the stack.

## Uniform access to binary rank factors

Here is a self-contained construction. For an m by n binary matrix B
with dimensions at most N, test rank at least k by considering every row
prefix C with at least k rows. Form the k by k polynomial matrix

    E_ij(z) = Σ_{u,v} C_uv z^((i+1)u + (j+1)v),    0 ≤ i,j < k,

where u,v start at zero. Test whether some prefix has det E nonzero
as a polynomial over GF(2). This is a Vandermonde rank condensation.

If rank B < k, every determinant vanishes by factorization through C.
Otherwise a prefix has rank exactly k, since adding a row increases rank
by at most one. For that prefix write C = U V with U of full column rank
k and V of full row rank k. Then E = W U V W'ᵀ where W_iu = z^((i+1)u)
and W' uses column indices. To see det(W U) ≠ 0, expand by Cauchy–Binet.
A basis of rows u₁ < … < u_k contributes a minor of W with unique leading
degree Σ_i i u_i (here i starts at one), by strict rearrangement.
Greedily choosing independent rows from largest index down yields a basis
componentwise at least as large as every other sorted basis, since it
maximizes the number chosen in each suffix. Consequently that basis
alone gives the highest degree. The same proof applies to V W'ᵀ.
Their product is nonzero. We use both sides at the same indeterminate
only after passing to a prefix of rank exactly k.

The polynomial degree is at most 2 k² N. Work in a binary extension field
of size strictly greater than 2 N³ and enumerate all its elements z.
A nonzero polynomial cannot vanish on that whole field. A polynomial
basis of degree d = O(log(2N)) can be obtained by enumerating monic
polynomials and testing divisibility by all monic polynomials of positive
degree at most d/2. Irreducibles of every positive degree exist.
Store the field point and modulus once. Compute any requested bit of E
by scanning entries of C and accumulating powers, using O(log(2N)) scratch.

For clarity, the small determinant itself can be evaluated without
storing k field elements. In formal series in t modulo t^(k+1), factor
det(I + t E) by successive elimination of the first remaining index h,
using the trailing principal submatrix J of indices larger than h. The
ratio of the determinant on {h} ∪ J to that on J is

    1 + t E_hh + t² E_hJ (I + t E_JJ)⁻¹ E_Jh.

Every denominator has constant term one, so this is valid even for singular
E. The product telescopes. Extract coefficient k, which equals det E.
For degree l ≥ 2 the coefficient of a factor is
E_hJ (E_JJ)^(l−2) E_Jh. Use balanced convolution for the product of
the k series, and balanced powering for matrix entries. For empty J
the positive-length excursions vanish. Both recursions together have
depth O(log(2+k)). At a field multiplication, compute just the requested
output bit as the XOR over pairs of input bit positions whose basis
product has that bit set. Recompute the basis product in shared scratch.
A suspended frame stores O(log(2+k) + log(2+d)) bits of small indices
and partial Boolean values. Absolute prefix and field parameters are
global, never copied per frame. Thus space is

    O(log(2N) + log(2+k) (log(2+k) + log(2+d)))
      = O(log(2N) + log²(2+k)).

This is the closed-walk determinant idea of [Mahajan and Vinay](https://cjtcs.cs.uchicago.edu/articles/1997/5/contents.html)
specialized to characteristic two. It also gives a binary determinant
procedure on demand with no extension needed.

Test increasing k through the first failure or the smaller dimension.
For a matrix of rank r this only calls tests of order at most r+1.
Find the ith greedy independent row by scanning for the first row prefix
of rank at least i, and likewise for columns by transposition. Let U₀,V₀
be these row and column index sets and G = B[U₀,V₀]. It is invertible:
the coordinates V₀ distinguish all vectors in the row space since the
columns V₀ span all columns. Thus

    B = B[:,V₀] G⁻¹ B[U₀,:].

Use the columns of the first factor as p_j and rows of the remaining
product as q_j. An entry of G⁻¹ is a transposed cofactor since the
nonzero determinant is one. Reconstruct the selected row and column
indices on demand. The cofactor determinant calls rank tests on entries
of the original rectangle to identify pivots, never on another cofactor.
This is constant nesting and costs O(log(2N) + log²(2+r)) scratch.
Rank zero gives an empty crossing sum. This completes the bound.

## How far does it go?

Each individual layer may be full rank. For example, take P = I and
corrections e_i e_(i+1)ᵀ in sequence. Every layer and every product of
layers is invertible, yet A is a path with dyadic ranks at most one.
The old row-space checkpoint cannot compress these products. The new
argument uses only interactions between corrections. Related structured
matrix terminology is discussed by [Pernet and Storjohann](https://arxiv.org/abs/1701.00396).
Here only sibling rectangles of a fixed bisection need small rank.

There is an exact obstruction to relying on individual ranks. For any
strictly upper triangular binary adjacency A, use one transformation
I + e_i A[i,:] per vertex in order. Each is an involution, since A_ii = 0.
The row update propagates the current path parity at i to its outgoing
neighbors. Its event interaction matrix is exactly A. Zero rows may
be omitted or represented by zero corrections. Even elementary single-bit
XOR updates suffice by splitting each fan-out into individual edges.
Thus the unrestricted identity-plus-rank-at-most-one case already
contains the original parity path problem. This reduction is logspace.
Large dyadic rank is a limitation of the bound, not a complexity lower
bound. For example a matching across the root split has large rank.

More strongly, take a complete binary recursion tree of contiguous
intervals. On each internal interval put a matching from the first half
to the second half in order, and take the union of all these edges.
Each edge belongs to exactly one sibling rectangle. Every such rectangle
is an identity, giving D = Θ(log² N) even with outdegree O(log N).
The bound cannot improve in general by merely observing that layers
are invertible or locally sparse. Exploiting the ease of routing those
matchings without expanding their rank is a separate problem.

## Checks

Run `python3 check.py` in this directory. The script checks the algebraic
identities, using explicit arrays, caching and a polynomial determinant
oracle for small examples. It does not implement the space-efficient
storage discipline or measure a Turing machine. All 512 binary 3 by 3
matrices, all 32,768 ordered six-vertex DAGs with source first and target
last, and 500 seeded random chains were tested.
