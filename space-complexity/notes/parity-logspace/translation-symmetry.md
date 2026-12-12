# Parity paths with a partially visible binary register

Research note, December 2026. This is an unrefereed mathematical argument.
No computational experiments or Lean verification. No priority claim.

## Result

Let the states of a layered parity branching program be pairs (a,x)
with a in a control set of size q and x in V = GF(2)^k. Write W = q 2^k.
Assume T ≥ 1 layers of edges, W and T polynomial in the input length n,
and deterministic logspace access to transition **parities** M_i.
Zero rows, parallel edges reduced modulo two, and singular matrices are
allowed. A source and target specify one requested product entry.

For each time i define U_i to be the subspace of register translations
that can be continued through all remaining layers, as defined below.
Put p = max_i codim U_i. Then the entry can be computed in deterministic

    O(log(2n) · (1 + log q + p)) bits.

Neither the subspaces nor the continuing maps are provided. In particular
constant q and p give L. Subpolynomial q and p = o(log n) give
o(log² n) space. The labels (a,x) are part of the representation. The
algorithm does not search arbitrary permutations of the state space.

There are two extensions. The algorithm can automatically choose intervals
on which to restart the symmetry calculation. A separate expansion allows
exceptional transitions whose times depend on the path. Both are described
below. No argument here gives small parameters for all parity programs.

## Why look at the matrix multiplication exponent?

[OpenAI's October 2026 paper](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex)
bounds the arithmetic exponent over the complex numbers. An
[exposition valid over every field](https://arxiv.org/abs/2611.09716)
also covers GF(2). An arithmetic operation count for producing all entries
of a product does not bound the space for a single entry of a long product.
A more useful idea here is the paper's separation of labels with a Fourier
filter and a second weight that detects mismatches. We use a different
two-weight filter for binary carries. None of the space estimates below
assumes a fast matrix multiplication subroutine.

## 1. Find translations that survive a suffix

Times run from 0 to T. Define the linear relation H_i by

    (u,v) ∈ H_i  iff  M_i[(a,x+u),(b,y+v)] = M_i[(a,x),(b,y)]
                      for every a,b,x,y.

It contains zero, and composition of translations proves closure under
addition. It can be tested by scanning the matrix, with O(log n) bits.
For a given interval use the entire V at its right boundary. For the
full sequence compute backwards from U_T = V by

    U_i = {u : there is a v in U_(i+1) with (u,v) in H_i}.

This is a linear projection of a subspace. The final target is not a
constraint on U_T. It is tested by coefficient extraction after the walk.

Store a basis of U_(i+1)⊥, using at most pk bits. To test u for membership
in U_i enumerate v, checking H_i and the stored dot products. To build a
basis of U_i⊥ enumerate all k-bit masks z. Retain z if it annihilates all
passing u and is independent of masks already retained for this new basis.
Test independence by enumerating their binary combinations. Use two banks
and discard the old bank at the end of each step. This needs O(log n + pk)
bits and polynomial time because k,p ≤ log W. Recompute any needed bank
by scanning backwards from the end. Nothing is recursively recomputed
inside a single backwards scan.

For u in U_i, let L_i u be the lexicographically least permitted v in
U_(i+1). This choice is linear. The possible v form a coset of the fixed
subspace Z = {v in U_(i+1) : (0,v) in H_i}. The least vector of a coset
is its unique member zero on the leading coordinates of a row-echelon
basis of Z. Indeed each leading bit can be cleared without changing any
earlier bit. Those zero constraints are linear, and the sum of two chosen
representatives is a permissible representative of the sum. Enumeration
finds this choice without storing an echelon basis of Z. No inverse of L_i
is ever used.

## 2. Separate the visible control from the hidden translation

Write x = c + u, with c the least representative of its U_i coset and
u in U_i. The visible state (a,c) has at most Q = q 2^p possibilities.
Rank and unrank representatives by enumeration if necessary. Only their
short ordinals need to be held in recursive frames. Pad unused visible
states with zeros.

From (a,c), enumerate each b,y with M_i[(a,c),(b,y)] = 1. Write
y = c' + r in the next coset decomposition. This gives a visible edge
to (b,c') with hidden update

    u' = L_i u + r.

For fixed u this enumeration is exact: translation by L_i u bijects
the possible destinations of (a,c) with those of (a,c+u). Retain separate
edges even when their visible endpoints coincide. The update is linear
in u with the **same** linear part on every edge of a layer.

Let F_i = L_(T−1) ... L_i, with F_T the identity. Compute F_i on one
vector at a time by scanning forward, reconstructing the required suffix
banks. Give this visible edge the k-bit label F_(i+1) r. The final register
is exactly

    F_0 u_0 + XOR of the edge labels.

In particular the requested entry is the parity of visible walks to
the final control with label XOR equal to z = x_target + F_0 u_0.
The final representative is zero. This derivation also covers a program
given directly by branch-dependent offsets and layer-dependent linear
updates, including singular and mutually noncommuting updates.

## 3. Filter the XOR without enumerating label sequences

Work in R = GF(2)[t_0,...,t_(k−1)] / (t_0²,...,t_(k−1)²).
Encode a k-bit label a by

    g(a) = ∏_{j : a_j = 1} (1 + t_j).

In R, g(a)g(b) = g(a XOR b). Replace each visible edge by its weight
g(a), summing parallel weights. Let P be the requested entry of the
product of these visible matrices, first computed as a formal polynomial
**without** imposing the square-zero rules. Let c_a be the desired path
parity for XOR a. Reducing P in R gives Σ_a c_a g(a).

For a bit mask s let f_s be the coefficient of the squarefree monomial
with support s. Then f_s = Σ_{a ⊇ s} c_a, and

    c_z = Σ_{s ⊇ z} f_s.

Indeed a fixed a containing z is counted 2^|a minus z| times. Only a = z
contributes in characteristic two.

To recover these coefficients with one scalar variable, let B = Tk+1
and substitute t_j = X^(B·2^j + 1). A monomial with multiplicities m_j
gets exponent

    B · Σ_j m_j 2^j + Σ_j m_j.

The second sum is less than B. Thus the coefficient at B·s + popcount(s),
using s as an unsigned integer, is exactly f_s. To see why, normalize
the first sum to binary by carrying. Each carry reduces the second sum
by one while preserving the first. Equality with popcount(s) forces
zero carries. No monomial containing a square can contaminate this
coefficient. Simply substituting X^(2^j) would fail because t_j² and
t_(j+1) would collide.

All exponents are at most D = BT(2^k−1) + Tk, polynomial in n. Choose
a binary extension field K with |K|−1 > D and O(log n) bits per element.
For the substituted polynomial P* and any 0 ≤ e ≤ D,

    [X^e] P* = Σ_{α ∈ K, α ≠ 0} α^(−e) P*(α).

This follows from the power sum on the cyclic multiplicative group.
Its order is odd, so the normalizing factor is one in K. The order
strictly exceeds D, excluding wraparound. Enumerate field elements and
masks s containing z, reusing the same storage. A polynomial basis can
be obtained by trial division for a monic irreducible of the chosen
degree. All field operations and exponent counters fit in O(log n) bits.
For k = 0 the label is empty and one can skip the filter entirely.

## 4. Space for a visible product

For fixed α the visible matrices have entries in K. Generate one entry
by the preceding scans. The cost is O(log n + pk) scratch. A naive
recursion saving an entire field element per level would lose the bound.
Use the [shared-register construction](shared-registers.md) on field
elements instead. A call adds X times one interval entry to Y, restoring
the third register Z. At a split, for each visible middle state with
left and right entries C,D, call

    Z += X C,    Y += Z D,    Z += X C,    Y += Z D.

The old contribution of Z cancels, leaving X C D. A frame stores a
middle ordinal and phase in O(1+log Q) bits. Replay ancestors to recover
the interval and endpoints. All three field registers are shared and
charged once. The endpoint and field scans are not active recursively.
The total is

    O(log n + pk + log(2T) · (1+log Q)),

as claimed. The procedure is deterministic. Fixed Q gives polynomial
time as well, since the recursion has constant branching and logarithmic
depth and all other enumerations are polynomial.

## 5. Automatic restarts

For a budget b call a contiguous interval good if its own backwards
scan, initialized to the whole space at its right end, has maximum
codimension at most b. Subintervals of good intervals are good:
shortening the suffix can only enlarge the spaces. Also allow every
single layer as an atomic interval, using its original entry oracle.

Find a minimum-cardinality partition into allowed intervals by taking
the longest allowed prefix repeatedly. A first greedy piece can replace
all pieces it covers plus the beginning of the next one, leaving at
most a suffix of that piece. The suffix is still allowed. Induction
proves optimality. Find the longest piece by testing endpoints and
stopping a scan on discovering the (b+1)st independent mask. Record
only indices and a count. Regenerate any part of the partition by replay.

Let m_b be the resulting number of pieces. An outer ordinary binary
product recursion has width W and length m_b, with each leaf supplied
by the small visible product algorithm or one raw layer. Its stack stays
in memory only once during a leaf calculation. Thus the bound is

    O(log(2n) · (1 + log q + b + log m_b)).

One can attain the minimum of this expression up to constants without
knowing b. Try b = 0,1,2,4,..., stopping when log m_b ≤ b or when b
reaches k. At k the entire sequence is good. If b* minimizes
b + log m_b then every b ≥ b* + log m_(b*) satisfies the stopping
inequality by monotonicity. Earlier scans cost no more than the final
budget. For constant q and b, polynomially many layers can therefore
be handled in L if a constant number of restarts suffices, and in
O(log n log log n) space if polylogarithmically many suffice.

## 6. Exceptional reads whose times vary by path

There is a different way to tolerate exceptions. Write M_i = A_i + D_i
over GF(2), with logspace entry access to both and regular background
A satisfying the symmetry hypothesis. For instance, remove the rows
that read an unrestricted register at selected control states and put
them in D_i. The background may have zero rows. Let x,y be source row and
target column. Write A[l,r) for the corresponding consecutive product.
At time i keep one token (i,a) for each nonzero row a of D_i, representing
the state just before a possible exceptional transition. Restrict each
displayed block to these row and column indices at its endpoints.
Define a row u, block matrix K and column v by

    u_i = x A[0,i),
    K_ij = D_i A[i+1,j)    for i < j, and zero otherwise,
    v_i = D_i A[i+1,T) y.

Picking the increasing sequence of exceptional times in the product gives

    x M[0,T) y = x A[0,T) y + u (I + K + K² + ...) v.

All sums are finite. If u K^h = 0, all higher terms vanish. This condition
can be tested exactly by scanning the coordinates of the resulting row.
For a split partitioning the edges, it holds if no path from the source
can use more than h exceptional transitions. Indeed a contributing term
of u K^h would already have used h exceptions and reached a token from
which one more is possible. Restricting the tokens to nonzero rows is
important for this implication. Algebraic cancellation can make the
row vanish even earlier.

Test exponents 1,2,4,... until the row vanishes. The first
tested exponent at least T always works by strict block triangularity.
For a successful exponent h, the upper-right block of

    [ K  I ]^h
    [ 0  I ]

is the needed sum through K^(h−1). Binary powering uses
O(log(2h) log n) outer space. Each K entry calls the regular interval
procedure sequentially, so the total is

    O(log(2n) · (1 + log q + p + log(2h))).

Here h is the first successful tested exponent. If q and p are constant,
even a polylogarithmic number of unrestricted reads per path fits in
O(log n log log n) deterministic space. The exceptional times need not
belong to a common short list. For a path interpretation the bound is
on all source-reachable path prefixes, not just paths ending at the target.

## 7. A dense full-rank family

Let V = GF(2)^s × GF(2), W = 2^(s+1), s ≥ 4, and choose T+1 distinct
s-bit strings h_0,...,h_T. For each h let D_h be the convolution matrix
whose entry from (x,b) to (y,c) is

    h · (x + y) + [x + y = h]    in GF(2).

All these matrices ignore the last coordinate. Every product D_h D_g
is zero because the two intermediate last-bit choices give identical
summands. Use M_i = I + D_(h_i) + D_(h_(i+1)). Every nonempty interval
[i,j) has product I + D_(h_i) + D_(h_j) by telescoping. This product
squares to I, so it has full rank. Each row has weight between W/2−5
and W/2+5: the nonzero linear form is balanced, two indicator terms
change at most four entries, and the identity changes one.

Even the difference from the identity has rank at least W/4−2.
The two indicators act by first summing each last-bit pair, then
applying the sum of two distinct translations on s-bit strings,
then duplicating the result. The first map is onto, the last injective,
and the middle map has rank 2^(s−1): after a permutation it is I plus
a fixed-point-free involution, one rank per pair. The linear-form part
has rank at most two, by separating x and y.

Nonetheless all layers have q = 1 and p = 0 since every simultaneous
translation of the source and destination leaves the entries unchanged.
The algorithm works without the strings h_i. These matrices were chosen
for a direct check of the parameters, not as evidence of hardness.
Independent invertible linear relabelings at the boundaries preserve
full rank, row weights and p = 0. The comparison with the identity
above refers to the original coordinates.

For contrast, a single final test of the register can destroy all
the continuing translations of a long prefix of identity matrices.
One restart before the test restores the small bound. This illustrates
why tracking only the maximum for the entire input can be misleading.

## Limitation

An arbitrary logspace transition program may have no nonzero continuing
translations in the given coordinates. For example, a layer with just
one nonzero entry has trivial translation stabilizer, although evaluating
that particular matrix is easy. If the visibility parameter is Θ(log n)
throughout and no useful partition or exceptional split is available, the
analysis still gives O(log² n). The result does not imply ⊕L = NL or an
unrestricted o(log² n) simulation.
