# Searching for compatible coordinate changes in parity computations

Research argument. No experiments or Lean verification. No priority claim.

## What is being searched

Let M_0,...,M_{T-1} be W by W binary matrices. The requested bit is
x M_0 ... M_{T-1} y, with x a row and y a column. All matrix arithmetic
is over GF(2). Assume W,T are polynomial in input length n and entries
are accessible in logspace. Dimensions and number of layers are positive.

For each boundary i and coordinate a, provide two candidates for column a
of Q_i and independently two for row a of P_i. The lists are generated
by fixed logspace algorithms from the input and indices. They need not
be given as advice or stored. A repeated candidate pins a vector.

For each layer i, specify a background B_i and a set E_i of positions
where the transformed matrix may disagree with B_i. These too have
logspace entry access. The goal is to find coordinates such that

    P_i Q_i = I
    (P_i M_i Q_{i+1})[a,b] = B_i[a,b]     for (a,b) outside E_i.

There are just two variables per coordinate and boundary, one for each
kind of vector. For the first equation forbid each pair of row and column
choices whose dot product differs from the Kronecker delta. For the
second forbid each pair whose bilinear form differs from the specified
bit. A forbidden pair (u=c, v=d) gives the clause (u≠c OR v≠d).
Entry tests only use two indices and a parity accumulator. The resulting
2-CNF is polynomial sized and can be generated one clause at a time.
The equivalence is exact. Both matrices are square, so the first
equation implies Q_i P_i = I as well.

## A consistent assignment without an assignment tape

Use the implication graph. Reject if a literal and its negation are
mutually reachable. For a literal l, form a key consisting of the number
of literals reaching l (including l), followed by the least index in
its strongly connected component. Keys coincide within a component
and strictly increase along edges between components. The first claim
follows from mutual reachability. For the second, the predecessor set
strictly grows because the new vertex itself was not a predecessor.

Make l true exactly when its key exceeds the key of its negation.
Distinct components with equally many predecessors have different
least indices. For l → m the contrapositive edge ¬m → ¬l gives

    key(m) ≥ key(l) > key(¬l) ≥ key(¬m)

whenever l is true. Thus all clauses hold. Reachability and its complement
are available in nondeterministic logspace by inductive counting. To
use a query as a bit, guess the answer and verify the corresponding
side, aborting branches on failed verification. For each query there
exists a returning branch and all returning branches agree. Scanning
vertices therefore computes keys with O(log n) scratch. This solves
the consistency problem even under arbitrarily many rereads.

The same method works when one test depends on more bits but its
allowed relation is given by logspace-generable binary clauses. No
extension to arbitrary ternary relations is implicit here.

## Hybrid evaluation

Write N_i = P_i M_i Q_{i+1}. Then

    x M_0 ... M_{T-1} y = (x Q_0) N_0 ... N_{T-1} (P_T y).

Use one event e=(i,a,b) for each allowed discrepancy. Its actual
coefficient d_e is N_i[a,b] + B_i[a,b]. Thus the correction is a sum
of d_e times matrix units. Order events by time and then lexicographically.
For times i<j define the potential interaction matrix

    K[(i,a,b),(j,c,d)] = B[i+1,j)[b,c],

where B[p,q) is the consecutive product and an empty product is I.
Other entries are zero, including interactions within one layer.
Using row-vector propagation, put

    u_e = (x Q_0 B[0,i))[a]
    v_e = (B[i+1,T) P_T y)[b]
    D   = diag(d_e).

The answer is the sum of the background-only term and

    u D (I + K D)^(-1) v.

Expansion selects a strictly increasing sequence of correction times,
with an ordinary background product in each gap. Nilpotence makes this
a finite identity. With no events the second term is zero.

On every sibling rectangle the actual interaction matrix K D is just
K with some columns zeroed. Its rank cannot increase. Crucially K uses
only the background and the allowed positions. Its rank bound holds
for every satisfying choice, so optimizing over assignments is unnecessary.

Let h bound the cancellation height of all required background intervals,
including the whole product, with polynomial count cap. Let r bound the
binary ranks of all sibling rectangles in the fixed recursive bisection
of K. The earlier cancellation and dyadic-rank arguments give space

    O(log n (1 + h + log(2+r))).

The dyadic algorithm is deterministic with entry queries. A query calls
the background procedure or the canonical basis search using reusable
scratch. The local graphs used to verify a negative answer never store
the recursive machines as vertices. This is the reason costs add.
See [cancellation](cancellation.md) and [dyadic ranks](dyadic-rank.md).

With prescribed bounds this can recognize failure as well. Check the
height of each required interval before testing the cut ranks. Test rank
at least r+1 using the prefix condensation test from the dyadic argument.
Scan polynomially many logspace-indexed templates if desired. Abort a
branch on an invalid subquery certificate, never interpret an aborted
branch as evidence of unsatisfiability.

## Searching without specified correction positions

Use the full event set, all T W² triples in time order. Rather than
zeroing only columns, use D K D as the interaction matrix and u D as
the initial row. This gives exactly the same answer because D² = D.
It is crucial here to remove both rows and columns of inactive events.

Fix a candidate interaction matrix L, strictly increasing in time,
with dyadic ranks at most r. It can be identically zero. No correction
positions need be given. For every pair e,f with K[e,f] different
from L[e,f], impose

    NOT (d_e = 1 AND d_f = 1).

These are exactly the conditions for D K D = D L D. Therefore the
actual interaction inherits the rank bound from L on every sibling
rectangle, even if K has huge rank. Only a completion of the active
submatrix is needed. The entries of K need not themselves be low rank.

Each condition involves at most four Boolean selectors. Construct its
truth table, respecting any shared selectors. Forbid each assignment
to one or two of them with no extension to a locally passing tuple.
Test whether the conjunction of these clauses reproduces the table
on all assignments. If it does, include the clauses. If any table
fails this test, report that this version is inapplicable. There is
no conclusion about existence of a frame in the latter case. For
tables passing this test the search is exact, with the same space
bound as before. Empty relations can be rejected immediately.

Two automatic cases are useful.

* If each d_e is a disjunction of unary tests on its selectors,
  the forbidden simultaneous event distributes into binary clauses.
* If every other boundary has a fixed frame, every transition has
  at most one variable endpoint. Every d_e then depends on at most
  one selector. This still permits exponentially many frames at
  each unfixed boundary. Fixing those boundaries is a restriction.

For L = 0, the product in transformed coordinates reduces to the
background plus the sum of all single-correction terms. This is
an automatic search for a system with no surviving two-correction
paths. It does not demand few corrections. For instance, with B_i = I,
it forbids a correction into a coordinate followed at a later time
by any correction out of that coordinate. The sets of sources and
destinations are discovered by the constraints.

When checking a clause requires a background bit obtained by recursive
cancellation, attach that query as a scratch subroutine to the implicit
implication graph's adjacency test. The negative reachability routine
is run on the graph of literals, not on this subroutine's computation
tree. The consistency argument therefore still has additive space cost.

## A useful relaxation

The two candidates per vector can be replaced by q ordered candidates
if the forbidden pairs for each constraint are unions of logspace-indexed
products of initial or final segments of the two orders. Use threshold
bits [choice ≥ k], with the implications that enforce monotonicity.
Each forbidden product is one binary clause. This allows polynomial q
without assuming arbitrary q-domain constraints reduce to 2-SAT.

## A concrete family with exponentially many admissible frames

In even dimension choose a fixed invertible matrix F_i with logspace
access to it and its inverse. Take Q_i = F_i S_i where S_i consists
of independent two-coordinate blocks

    [1  z]
    [0  1]

with z in {0,1}. Each block is its own inverse. A column of Q_i and
a row of P_i = S_i F_i^(-1) each have at most two candidates. This
gives 2^(W/2) distinct possibilities per boundary before transition
constraints, even if F_i is dense. Fix any easy B and allowed positions
of low interaction rank. Choose any matching N and hide it as
M_i = Q_i N_i P_{i+1}. The search recovers compatible coordinates,
which need not coincide with the hidden ones. No hidden bits are inputs.

For example, B_i = I and every E_i the same single diagonal position
give interaction rank at most one. More generally, an arbitrary number
of wildcards may go from a set A into a disjoint set C, provided no
background interval can take a vertex in C back into A. Then K is zero.

## Where this stops

Unrestricted invertible frames can trivialize an invertible chain:
take Q_0 = I and Q_{i+1} = M_i^(-1) Q_i. Finding the resulting
vectors is essentially the product problem. The theorem needs candidate
lists computable without the answer. It does not show that universal
lists with small h and r exist.

Choosing every scalar bit of a vector independently loses the binary
constraint property. Even x XOR y = z cannot be expressed as a
conjunction of binary clauses with existential auxiliary variables.
Every binary clause is preserved by coordinatewise majority of three
solutions, and taking witnesses before majority shows projection
preserves this property. The satisfying tuples 000, 011, 101 have
majority 001, which violates the equation. This rules out that direct
encoding, not algorithms exploiting other structure of entire instances.
