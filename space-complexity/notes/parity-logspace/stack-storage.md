# Borrowing the suspended indices in parity recursion

Research argument, December 2026. Unrefereed. No experiments or Lean
verification. All logs are binary. We count work bits, including storage
that is restored. The input is read-only. This is a refinement of the
[three-register algorithm](shared-registers.md#1-reusing-an-uncleared-register).

## Worst-case bounds

Write L = ceil(log(2n)). Assume polynomial dimensions and deterministic
O(L)-bit entry access. For **every** product of T binary W by W matrices,
one specified entry can be computed deterministically in

    log T · (log W − 2 log L) + O(L) bits

when W and T are each at least a fixed positive power of n. For paths
with constant branching and logspace transition access the bound is

    (log T − log L)(log W − 2 log L) + O(L) bits.

In both statements the same bound applies to the log of running time
with polynomial-time access. In particular at W = T = n these save
respectively 2 log n log log n and 3 log n log log n over log² n,
up to additive O(log n). Each improves the earlier bit bound by
log n log log n + O(log n). No condition on intermediate products,
bases, schedules, ranks or cancellations is needed.

An additional application to arbitrary ordered N-vertex parity DAGs
gives ½ log² N − 2 log N log log N + O(log N) bits with logarithmic
adjacency access. Here N counts all vertices, not the width of one layer.

These are upper bounds for specific binary algorithms. They still have
quadratic logarithmic order.

## 1. A variable block at every cut

Pad the product with identities to length 2^h, h = ceil(log T).
At depth d, starting at zero, split the middle coordinate set into
consecutive blocks of capacity b_d. Let

    q_d = ceil(W / b_d),      k_d = ceil(log q_d).

Use the actual last block size. The input and output coordinate sets of
a call are blocks chosen at earlier cuts, possibly of different sizes.
At the root they are the requested singleton sets. If X and Y are row
registers of those respective sizes, a call adds X times the indicated
rectangular submatrix to Y, preserving X and every other data bit.

For middle block a let C and D be the left and right rectangular
transfers through a. With a third register Z of the size of a, execute

    Z += X C
    Y += Z D
    Z += X C
    Y += Z D

using recursive calls. If Z starts at z, the contributions to Y sum to
(z + X C)D + zD = X C D. Z returns to z. Looping over a implements
the specified update. Leaves stream entries with two indices. Initialize
the root X to one and Y to zero. This argument needs only the indicated
register prefixes, and works for every initial content of the third
register.

## 2. Which indices can be overwritten?

Keep two **current** block numbers in ordinary scratch, one at each
endpoint. In a left descent retain the left endpoint, push the old right
number, and install a as the right number. In a right descent push the
old left number and install a on the left. On return the installed
number is still current, so recover a from it and pop the displaced
number. There is no separate saved copy of the loop index.

An endpoint born at cut i uses k_i bits. Root numbers use zero bits.
At depth d the multiset of births of the two current endpoints and the
d displaced endpoints is exactly the two roots and cuts 0 through d−1,
one of each. Thus the payload stack length is

    P_d = Σ_{i<d} k_i − widths of the two current numbers.

The phase stack is separate and always readable, with two bits per
active cut. Replaying phases determines both endpoint birth depths,
the current interval and the register roles. No block number is needed
for this replay. Widths depend on birth depth alone. Thus a pop knows
how many bits to recover, even for an endpoint whose number has been
temporarily overwritten. The two current numbers, loop scratch and
entry oracle require only O(L) additional bits.

## 3. Three lanes inside the payload

Here is a general choice of sizes. Let B ≥ 3 be O(L) and at least
ceil(log W). Set

    K_d = Σ_{i<d} k_i,     b_d = floor((3B + K_d)/3).

This recurrence is forward, since k_d depends only on b_d and W.
All its values can be regenerated with O(L) scratch by integer counting.
Place a reserve of 5B bits before the payload and stripe the combined
array into three lanes by address modulo three. At depth d its occupied
prefix has length

    5B + P_d ≥ 3B + K_d.

Therefore every lane has at least b_d bits. Use two distinct lane
prefixes for X,Y and the third for Z. The root singletons fit in the
reserve. The capacities are nondecreasing, so both inherited registers
fit as well. A push appends bits strictly beyond this prefix, even if
the current update has used every bit of its three registers.

The critical invariant is that a call preserves both current endpoint
numbers and all data in the array it inherited except its output lane
prefix. No call consults the contents of payload frames already present
at entry as addresses. It may read and write them as register data.

* A leaf accesses the input using the current numbers and the birth
  depths, then adds only to the output prefix.
* Before a child, push the displaced number **after** the parent's
  occupied prefix. The child's two active registers lie entirely in
  the parent's prefix. By induction the child can disturb the appended
  bits temporarily, but its output misses them. Hence they are restored
  when popped. The current numbers are also preserved by the child.
* After the four calls, the third lane is restored by cancellation,
  including any displaced numbers in that lane. This proves the
  invariant at the parent.

In particular the algorithm never tries to decode an older number
while it is carrying a temporary vector. Replaying all block numbers
as in the earlier implementation would fail here. Only the phases
are replayed. Variable stack lengths can be tracked by one pointer.
The three lanes are views of one bit array, implementable by scans.

The peak space is at most K_h + O(L) bits. At depth d there are at
most 4q_d children per call, and the per-call overhead, including leaf
work, is polynomial. Hence log time is at most K_h + O(L) as well.

## 4. Summing the savings

For polynomial W,T with log W, log T = Θ(L), choose B = Θ(L) as above.
Since k_i ≤ B and h = O(L), every b_i is O(L²). Consequently
k_i ≥ log W − 2 log L − O(1) = Ω(L) for sufficiently large n.
This gives b_d = Θ((d+1)L) uniformly. Rounding costs O(1) per level, so

    K_h = h(log W − log L) − log(h!) + O(h)
        = h(log W − 2 log L) + O(L).

The second line follows by bounding the sum of logs by integrals
and using h = Θ(L). At smaller dimensions the recurrence itself still
applies. For constant branching first condense L consecutive steps by
[enumerating transition occurrences](shared-registers.md#bounded-branching-gives-an-additional-saving).
The new height is log T − log L + O(1), and the entry routine uses
O(L) scratch. The two savings coexist.

For a clocked parity-logspace machine on inputs of length n take W
to bound the configurations per time and T its time bound. A halting
path has one continuation per padding step and accepting paths end at
one sink. The constant-branching formula applies with those dimensions.
For W = Θ(n^a), T = Θ(n^c), fixed a,c > 0, it reads

    ac log² n − (a + 2c) log n log log n + O(log n).

This holds for any such machine with the stated configuration access.
The exponents depend on the machine.

## 5. Ordered DAGs without a rank oracle

Pad N vertices to 2^h in topological order, h = ceil(log N), using
isolated vertices. In the [triangular inverse recursion](shared-registers.md#3-replacing-the-rank-index-stack-for-an-ordered-dag)
factor each sibling rectangle A[left,right] trivially as itself times
the identity. Thus the middle dimension at depth d is W_d = 2^(h−d−1).
Use the same recurrence with W_d in place of W and B = max(3,h).
Endpoint maps are restricted to the current interval. A replacement
is either a column block of a sibling rectangle or a row block of
the identity. Its entries are accessible from the birth depth, phase
path and current block number. The root maps select the source and
target. At a singleton apply the outer product of the two endpoint maps.

The two within-child terms each descend once without replacing either
endpoint. In such a descent push k_d dummy bits, giving exactly the
same payload length formula with dummy births included. Pop and discard
them on return. The crossing terms have the four phases of Section 1.
Six phases still require O(1) bits per level. Thus space and log time
are at most K_h + O(h) with polynomial-time logarithmic-space adjacency
access.

For the first half of the depths k_i = Ω(h) since b_i = O(h²).
Thereafter the accumulated K_d is already Ω(h²). Hence throughout
b_d = Θ((d+1)h). In summing k_d, replacing the positive part of
h−d−1−log b_d by the signed expression costs O(log² h) in total,
as only the last O(log h) levels can be negative. Thus

    K_h = h(h−1)/2 − h log h − log(h!) + O(h)
        = h²/2 − 2h log h + O(h).

## 6. A limit of this metric

In a balanced recursion explicitly enumerating a partition of W middle
coordinates into blocks that each fit as a free binary vector in
O(L²) work bits, at least W/O(L²) blocks are needed. A fixed-width
index for that partition therefore takes at least log W − 2 log L − O(1)
bits. Summing these index widths over h levels matches Section 4 up to
O(L) for the uncondensed product. This is a limit on the sum of
fixed-width indices in that design. It does not lower-bound space for
other ways of evaluating the sum, representing the vectors, or
recovering the indices. Further gains beyond O(L) in that sum require
changing at least one of these features.
