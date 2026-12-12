# Synchronizing components across many controller switches

Original research argument, December 2026. Unrefereed. No experiments or
Lean verification. Logarithms are binary. We use the designated-bit
version of the [two-gate schedule](shared-choices.md#tying-the-two-directions-together).
The input length is n, L = ceil(log(2n)), and k ≤ L components have two
binary coordinates each. The method also covers the four-pair core.

## A directly checkable logspace case

Make one row for each maximal run of the same controller generator H or J.
Put a one in column j if the run addresses component j an odd number of
times. In the two-gate model the swap is determined by the row.

**Claim.** Cut this binary matrix horizontally into m strips. If within
each strip the columns have at most r distinct nonzero patterns, with
r ≥ 1, the answer can be computed deterministically in space

    O(L · [1 + log(2 + 504^r/L) + log(1 + mr/L)]).

Here r ≤ L is specified or computable in logspace. The cuts need not
be supplied. In particular, r constant and m = O(log n) give L-space
even if every component changes direction polynomially many times and
all complete columns are different. More generally 504^r = O(L) and
mr = O(L) suffice. For r = o(L) and m = n^o(1) the bound is o(L²).

The proof uses a constant-size matrix **per pattern**, shared by every
component matching it. We first prove the algebra, then give a more
flexible bound in which different patterns may restart at different times.

## 1. Expanding one run

Use K = GF(8). On the tensor of the controller and all component vectors,
summing the two choices of an instruction gives I + G ⊗ S_j. The final
coordinate is the parity sought, since multiplication of the designated
bits is their conjunction. Hence we can extend scalars to K throughout.

Each G has three distinct eigenvalues λ in K, all different from zero
and one. Indeed G is conjugate to multiplication by a generator of K*,
whose three Frobenius conjugates are distinct. Let P(G,λ) be the spectral
projectors. These are fixed constants, for example the products of
(G − μI)/(λ − μ) over the other eigenvalues μ.

On the λ eigenspace the component factor for one instruction is

    I + λS = (1 + λ) [I + λ/(1 + λ) · (S − I)].

Write U(S,λ) for the bracket. It is triangular with diagonal ones and
squares to I, for either swap. Thus a run i of length ℓᵢ contributes

    Σ_λ (1 + λ)^ℓᵢ P(Gᵢ,λ) ⊗ ⨂_j U(Sᵢ,λ)^pᵢⱼ,

where pᵢⱼ is the row bit above. The scalar counts every instruction,
including those canceled in pairs. This formula follows by orthogonality
of projectors within the run. There is no commutativity assumption
between runs.

In the four-pair model use as each cell the triple, indexed by λ, of
ordered products of U(S,λ) for that component in the run. Use the
identity triple as zero. These constant-size cells can be computed
by scanning. In either version all cell values at any λ belong to

    Γ = SL₂(K),   |Γ| = (8² − 1) · 8 = 504.

Indeed the first column can be any nonzero vector, and determinant one
imposes one independent affine equation on the second.

## 2. A product with few states and occasional outputs

For each run i allow r tracks. A track a specifies a triple of matrices
V(i,a,λ) in Γ. A component may use a track for a consecutive interval of
runs when its cells agree with that track throughout. It may also idle
for any interval of identity cells. Give each track its own partition
into pieces. Require that every component's use of a track be a union
of whole pieces of that track. Multiple components may use the same
piece. For each component the used pieces must be disjoint in time
and cover all its nonidentity cells. Empty usage is allowed.

Assume track values, piece boundaries and users can be enumerated in
logspace independently of eigenvalue choices. Write d for the total
number of pieces across tracks, counting unused pieces as well. Within
a time window use the induced partition, cutting at its two ends.

For a fixed eigenvalue string, the summary of one piece is the ordered
product of its V matrices, latest on the left. It has only 504 possible
values. Enumerate a proposed list of summaries for a window. With the
list fixed, each component's requested basis entry is obtained by
multiplying the summaries it uses in time order. Multiply these k entries
together. It remains to weight this product by the controller entry
summed over precisely the eigenvalue strings giving that list.

Use a layered weighted product over K with states

    (controller coordinate, M₁, …, Mᵣ) in {1,2,3} × Γ^r.

Start all M at I. At run i sum three transitions, one per λ, with
controller matrix (1 + λ)^ℓᵢ P(Gᵢ,λ). Update each Mₐ to V(i,a,λ) Mₐ.
Whenever a piece ends, require equality to the listed value and reset
that track to I. All tracks end at the window boundary. Thus the
identity-to-identity register entry with the requested controller
coordinates is exactly the required weight. In particular, eigenvalue
strings giving identical summaries are added with their full weights.
Summing the weighted component products over lists now gives the
window entry by distributivity.

If the window contains O(L) pieces, the list takes O(L) bits. A product
entry of width 3·504^r over K reduces to binary width 9·504^r by replacing
each scalar by its three-dimensional multiplication map in a fixed
binary basis. Apply the map to one and read its three bits. Each layer
entry is computable by scans with O(L) scratch. The
[shared-register algorithm](shared-registers.md#2-unconditional-bound-for-an-iterated-product)
therefore gives space O(L · [1 + log(2 + 504^r/L)]). This charges for
the entire weighted calculation, including the sum over eigenvalues.

For longer inputs end a window at the first row at which at least L
original pieces have ended, then start afresh. Each such window has
fewer than L+r original endings and at most r additional truncated
pieces. Include a final leftover window if needed. There are at most
1 + floor(d/L) windows. Balance the product of their operators in the
original tensor basis of dimension 3·2^k, summing over one intermediate
basis index at each split. The stack costs O(L log(1 + d/L) + L) bits.
The list and weighted calculation are used only at a leaf. This proves

    space = O(L · [1 + log(2 + 504^r/L) + log(1 + d/L)]).

All window cuts can be replayed by scans. When there are no gates,
just test the initial coordinate.

## 3. Finding strips and allowing exceptions

Within a strip assign one track to each distinct nonzero column,
ordered by first component index, and pad with idle tracks. Restart
all tracks at each strip boundary. This gives d = mr. Counting patterns
requires only repeated pairwise comparisons by scans. Restricting to
a subinterval cannot increase the number of distinct nonzero columns.
Thus taking the longest legal prefix repeatedly minimizes m. Indeed,
remove that prefix from any optimal partition and keep the surviving
suffix of the last strip it touches. This proves the opening claim.

A different useful case has r fixed background tracks and a fixed
assignment of components to them. Suppose e cells disagree with the
assigned values. Cut the affected background track immediately before
and after each exceptional row, leaving all other tracks alone. Omit
the exceptional component from that single-row piece. Use one extra
track per simultaneously exceptional component, assigned by increasing
component index in that row. If at most u exceptions occur per row,
cut only the extra tracks used in the row immediately before and after
it, and use identity elsewhere. There are at most r + u + 4e pieces
on r + u tracks. Thus O(L) scattered errors with bounded simultaneous
multiplicity preserve logspace for bounded r. The backgrounds and
assignment here are given or logspace computable. For example one can
take a single background equal to the majority cell of each row with
fixed tie breaking.

## 4. Distinct full histories and constant local diversity

Take k growing and k strips. In strip j repeat a four-run motif 2^k
times. The controller directions are H,J,H,J. Address every component
once in each of the first two runs. In the third address only j, and
in the fourth address all components except j. Use k ≥ 2. Then L = Θ(k).
Every strip has two column patterns. Across the whole input each
component has its own pattern, and every component is active in both
directions in every motif. The strip algorithm uses deterministic
logspace. The proof permits arbitrary choices of the two groups in
each strip and arbitrary variation of their row bits within the strip.

For comparison, any interval containing L+2 complete motifs exceeds
the controller-switch, component-switch and minority-deletion budgets
of [Sections 7–8](shared-choices.md#7-a-sharper-measure-than-switches).
It also mixes all k components. Consequently those tests alone need
polynomially many intervals on this family. This comparison concerns
the tests, not a lower bound for other algorithms.

## 5. Exact physical targets

For the two-gate alphabet the very same binary strips work for an
arbitrary exact target tuple, replacing 504 by 586. This requires some
care since the parity mask forgets whether an even multiplicity was zero.

Use the physical permutation representations of dimensions seven and
three. The controller is a seven-cycle, so over K it has all seven
seventh roots as eigenvalues, each once. On the component space the
three basis labels are the nonzero binary vectors. The map sending
each label to its vector intertwines the action with the natural
two-dimensional action. Its kernel is the constant line, complementary
to the coordinate-sum-zero plane since three is odd. Restricting the
map to that plane is therefore an isomorphism. In these coordinates
a component swap acts by (1,S) on the direct sum.

For λ different from one, remove the same scalar as before and use
(1,U(S,λ)) on each addressed component. For λ = 1 remove no scalar
and use (0,S − I). Its square is zero. **If any component occurs twice
or more in a run, discard the entire λ = 1 summand for that run.**
The fixed swap throughout the run makes this valid even with intervening
visits to other components. Detect this condition by scanning the
original run. In every surviving λ = 1 summand the parity mask records
the actual occurrences exactly. Use the identity for absent components.

A track product now belongs to the union of

    (1,M) with M in Γ,
    (0,M) with rank M at most one.

This set is closed under multiplication. The second part has
1 + (8² − 1)²/(8 − 1) = 568 elements, counting zero and outer products
modulo reciprocal scaling. Thus the direct count gives 1072 states.
One can reduce this count by moving the nonzero scalar of each rank-one
matrix into the weight. Use one canonical representative per pair of
lines, normalizing the first nonzero entry to one. When multiplying a
track update by its stored representative gives (0,cM) with normalized
M and c nonzero, multiply the transition weight by c raised to the
number of users of the current piece. Each user receives exactly one
copy of the removed scalar. The user set is fixed throughout a piece.
Keep zero as a separate value, without extracting any scalar. This
gives 504 + 1 + (8 + 1)² = **586** states. Use this sharper constant
in the bound. Final component entries are taken after transforming
back to the physical basis. The original outer recursion now uses
dimension 7·3^k, whose index still fits in O(L) bits.

## 6. Where this stops

Rows can encode arbitrary nonempty masks by addressing their members
once and alternating generators. For example repeat a cycle of k
singleton masks 2^k times. Every k consecutive rows distinguish all
k columns. For r < k every strip has length at most r, so the strip
bound cannot give a subquadratic guarantee on all inputs. This says
nothing about the intrinsic difficulty of that periodic example.
