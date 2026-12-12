# Computing sparse parity products by walking both ways

Research argument, 12 December 2026. No experiments or Lean verification.
All logarithms are binary. A related motivation for the equality subroutine
is [Pyne, Sheffield and Wang, Catalytic Communication, ITCS 2025](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2025.79).
The subroutine below uses more than three rounds. It does not claim their
three-round tradeoff. All temporary storage counts towards the space bound.

## Statement

Let M_1,...,M_T be binary W by W matrices. Split the product recursively
into consecutive halves until individual factors remain. At each node I,
let G_I be the bipartite graph of the nonzero entries of the binary
product for I. That is, an edge means an odd path count across I.
Assume G_I has maximum degree d on **both** shores at every node.
Given deterministic entry access using s scratch bits, one requested
entry of the product is decidable deterministically in

    O(s + log(2W) + log(2T) log(2+d)) bits.

For polynomial W,T and logspace entry access, constant d gives L,
polylogarithmic d gives O(log n log log n), and d = n^o(1) gives
o(log² n). The assumption is on the products, not just the input factors.
The same argument works for any accessible split tree of height h with
logspace navigation, replacing log(2T) by h+1.

## The address problem

We keep a single vertex address. For each graph we give each vertex's
incident edges local numbers, or ports, from 1 through its degree. A
step given a direction, an address and a port either fails without
changing the address, or moves across that edge and returns its port
at the other end. Thus the opposite step with the returned port restores
the old address. This is a semantic inverse, not a requirement that
the whole Turing machine be reversible.

A parent needs to compare two possible destinations from a common
start. Saving one address across the calculation of the other would
cost log W bits per level. Testing one bit at a time would still suspend
a log log W bit loop index. The following subroutine avoids both.

## Comparing revisitable addresses with constant suspended state

Suppose x and y are two ℓ-bit strings, ℓ ≥ 1. An excursion exposes either
string, allows an operation on it, then returns to the common start.
The excursion can borrow all the shared temporary registers, but must
restore their values on return. We show how to compare x with y using
a constant number of excursions, O(ℓ) shared bits in arbitrary initial
states, and O(1) private bits across excursions (besides the two route
descriptors). All work registers are restored, apart from the result.

Set b = ceil(log(ℓ+1)), m = ceil(ℓ/b), and group x,y into m unsigned
base-2^b digits, padding with zeros. Work modulo 2^(3b). The integer

    Δ = Σ_i (x_i − y_i)²

is nonnegative and strictly smaller than 2^(3b), since m < 2^b.
It is zero exactly for equality. Use a dirty scalar D and a dirty
vector A of m elements of this ring. The following sequence adds Δ to
D and restores A. Lines referring to x or y are separate excursions.

    D += x·x
    D += y·y
    A += x
    D -= 2 A·y
    A -= x
    D += 2 A·y

Each update on an exposed address is an ordinary local loop. Its
indices and arithmetic scratch are dropped before the trip back.
The inverse sequence subtracts Δ. Denote the two operations by + and −.

It remains to distinguish D from D+Δ without knowing D. For each of
its three digits use a dirty bit array Z of length 2^b and one clean
output bit c initially zero. With j the fixed digit position, run

    c ^= Z[digit_j(D)]
    +
    toggle Z[digit_j(D)]
    −
    c ^= Z[digit_j(D)]
    +
    toggle Z[digit_j(D)]
    −

The two toggles restore Z. The reads differ exactly when the original
digit and shifted digit agree. D returns to its initial value, including
if the arithmetic wrapped around. All three equality bits are one exactly
when Δ = 0. Digit position has three possibilities. There is no address
index suspended across an excursion. A takes 3bm = O(ℓ) bits, Z takes
2^b = O(ℓ), and all temporary loops use one shared scratch area.

## Defining the parent ports

At a leaf use increasing index order for neighbors, with the reverse
port obtained by counting the appropriate initial segment of the opposite
list. Direct entry access suffices.

For I = L followed by R, assume steps on L and R have been implemented.
From a left endpoint s try all pairs (a,b) of child ports in order.
Follow a in L to u, then b in R to t. If b fails, undo a. If both succeed,
the returned ports in reverse order give a return route from t via u to s.
The reverse enumeration starts with R backwards followed by L backwards.
There is a bijection of valid forward and reverse two-step routes with
interchanged endpoints. For a fixed s,t they are indexed by the possible
intermediate vertices u.

Keep exactly one route between s and t when the number of such routes
is odd, and none otherwise. Specify the survivor as the lexicographically
first **forward** pair, even when enumerating from the right. To test a
candidate from either side, scan all other valid candidates from that side.
Use the address comparison above to test if their far endpoints coincide.
Toggle a parity bit for each match, including the candidate itself, and
record whether a matching route has a smaller forward pair. In reverse
enumeration the forward pair is obtained as the return route. Only a
constant number of ports, counters and bits is retained. The test is
independent of traversal direction since the sets between fixed endpoints
correspond bijectively and the forward order agrees.

Number surviving pairs locally in their enumeration order. To execute a
parent step, select the requested survivor, walk it, then count survivors
from the new endpoint up to and including its known reverse pair to
obtain the reverse port. This last scan uses only two-step excursions
made from **child** steps, never a parent step. Each excursion ends by
following its return route. On failure the original address is intact.
This proves the induction invariant. Parity of the route count is precisely
the binary matrix product rule.

## Resources and verification

The shared arrays may have different contents when a recursive step goes
out and when it comes back. Each child restores the contents it received
and computes an answer independent of them. This is why the equality
test can modify the arrays between outward and return calls. The unique
address register is overwritten by the step. No invocation stores its
original address in its frame. Local loops over address digits, and the
leaf's loops over matrix indices, use scratch that is not suspended over
recursion. Which interval is active follows from the child directions in
the stack. A call has only a constant number of stages and O(log(2+d))
private bits. Depth is O(log(2T)), and the work per level entails at most
(2+d)^O(1) child calls. The extra polynomial cost of local arithmetic,
input access and stack replay is additive per call. In particular for
constant d and polynomial dimensions and entry time the time is polynomial.

To avoid assuming the degree promise, verify levels bottom-up. For every
node and vertex on both shores test for an additional survivor beyond
the proposed limit using already validated children. At a leaf just scan
the row or column. No saved table is needed. A failing input can be rejected
or the bound doubled and the verification restarted. On a validated root,
enumerate incident edges from the requested source and test for the target.

The degree condition can coexist with full rank and exponentially many
ordinary paths. For instance, repeat the invertible binary 2 by 2 matrix
with rows 11 and 10 in disjoint diagonal blocks. Ordinary path counts
grow at Fibonacci rate, while every binary product has degree at most two
and full rank. This example only checks compatibility of the hypotheses.

Conversely, support at the leaves alone is insufficient. On k-bit indices
at layer j let every vertex stay put and let a vertex with bit j zero also
set that bit to one. Each layer has both degrees at most two and is
invertible, yet after k layers the all-zero source has 2^k odd endpoints.
This is a limit of the parameter, not a lower bound against other algorithms.

## Allowing exceptional scales

The maximum degree need not be charged uniformly. Let d_j bound the
two degrees for all nodes at depth j, where the root has depth zero.
Use bounds computable from j in logarithmic scratch space. At depth j
the route indices are pairs of child ports of size O(log(2+d_(j+1)))
bits, and a local port takes O(log(2+d_j)). Thus the bound becomes

    O(s + log(2W) + Σ_j log(2+d_j)).

The same estimate holds without supplying these bounds. First pad the
time length to a power of two by identities and use the resulting fixed
tree for this version. Start with the maximum leaf degree by direct
scans, and record its rounded-up binary length. Given bounds for all
deeper levels, scan every vertex on both sides of every node at the
next level. Count survivors by the two-step procedure with the known
child bounds. No port of the level currently being measured is needed.
Take the maximum and append its binary length (at least one) in unary
with a delimiter. Using a power-of-two upper bound at most twice the
positive maximum only changes constants. The table occupies space
of the same order as the stack and can be scanned from its start as
needed. One global scan holds its address and count in O(log(2WT))
bits. The scans are sequential, not recursively nested.

In particular constant degrees at all but k levels give deterministic
O((1+k) log n) space with polynomial dimensions and logspace entry
access. Arbitrary dense products are allowed at those k levels.
With k = O(log log n) this gives O(log n log log n). This observation
alone does not handle inputs dense at a linear fraction of the levels.

Equivalently, for a tree with Θ(log n) levels, the space estimate
is subquadratic in log n whenever the geometric mean of the values
2+d_j is n^o(1). The algorithm does not have to know which levels
are exceptional. This is a sufficient condition for this upper bound
to improve, not a necessary condition for a language to be easy.

## Extension to weighted blocks

The same bound has a useful variant when the factors are W by W arrays
of weights in a finite ring with identity and characteristic two. Let a
weight occupy p bits in a fixed injective representation. Assume addition,
multiplication, testing zero and accessing input weights use O(p+s)
scratch. The graphs record **nonzero product weights** at the aligned
intervals; multiple routes can contribute different weights. The bound
becomes

    O(p + s + log(2W) + log(2T) log(2+d)).

Here is the extra induction invariant. In addition to walking the edge,
one may request a stationary operation Y += X w on a specified edge of
weight w. It starts and ends at the same endpoint, preserves X, and
restores a third borrowed ring register. Even when referenced from the
right, w is the original forward weight. All three are arbitrary on
entry and can be shared across the entire computation.

For a two-step route with weights u,v in forward order, implement
Y += X(uv) by the four calls

    Z += X u,   Y += Z v,   Z += X u,   Y += Z v.

The identity follows by distributivity, without commuting the factors.
If the needed child is not incident to the starting endpoint, walk to
the intermediate vertex using the other edge, perform the stationary
update, and walk back. The two child-port descriptions can be recorded
by taking an initial round trip. Thus each operation calls only smaller
intervals. Summing these updates over all candidates reaching a fixed
destination implements Y += X w for the full edge weight w. Matching
destinations is exactly the address test above.

For port selection we now retain the first forward pair exactly when
that sum of products is nonzero. There is no need to store w in the
parent frame. Run the aggregate update once, add the ring identity
to X, run the update again, and restore X. This translates dirty Y by
w. Compare the encodings of Y and Y+w via the comparison subroutine
with ℓ = p. For the latter excursion perform the translation, expose
the shifted register, and perform the translation once more to undo it.
The comparison arrays are distinct from the three ring registers.
All nested calls may borrow both banks and restore their current
contents. The number of operations per level is still polynomial in
2+d, independent of p. After the nonzero test, forward selection and
reverse port recovery are as before. Stationary updates for a selected
edge can regenerate its route by the same child-only tests. A leaf
directly reads its weight. At the root choose X = 1 and Y = 0 to read
an output weight, returning zero if no edge exists.

Consequently constant block degree gives deterministic logarithmic
space even for binary blocks of side floor(√log n), or extension-field
scalars described by O(log n) bits. Binary blocks use the full matrix
ring, so this allows arbitrary noncommuting block values.

For blocks of side b there is a second option if every nonzero aligned
block is invertible. Use b-bit vectors as the three registers, and in
the nonzero test toggle X by the first unit vector rather than the
identity matrix. Its image under a nonzero block cannot vanish by
assumption. The resulting bound charges b rather than b², allowing
b = O(log n) for L. This last test alone does not certify the
invertibility promise and must not be used on general blocks.
