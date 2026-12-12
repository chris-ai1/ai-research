# Repeated compression with small growth in width

Research argument, December 2026. Unrefereed. This is a sufficient
condition on a single uniform rule for **all** input products. The
rule remains to be constructed. No experiments or Lean verification.

## Claim

In the [defect compression problem](defect-compression.md) suppose
the generator works on every sufficiently large arity r and width U
with r ≤ 2^sqrt(log U). Logs are binary. Assume the following.

* Every seed gives the right parity. At least one seed leaves at most
  U^k defects with k ≤ g(r) for a common function g(r) = o(r).
* The defect automaton, counting all its layers and the extra sink,
  has at most U r^C vertices for a fixed C. Polynomially many seeds
  and transitions in U suffice. Local access uses O(log U) bits,
  uniformly in r and U. The size condition concerns the automaton
  recognizing defects directly, including any validity check.

Then polynomial-length, polynomial-width parity products with logspace
entry access admit a nondeterministic o(log² n) space simulation.
In particular this would apply to all of ⊕L. No rate of convergence
for g(r)/r is needed. The earlier one-step condition required
log(k+2) = o(log r). Here even k = r/log log r would suffice.

## Proof

First take r factors at width U. Use threshold B = U in the
[segment construction](defect-compression.md#1-compress-an-arbitrary-layered-multigraph).
Search seeds and lengths as in that proof. The result is a product
of length d ≤ g(r)+1 and width at most U r^C. The new entry oracle
uses O(log U) bits plus the input entry oracle. Padding to a power of
two is absorbed by enlarging C. It is the number of vertices that
controls width because the compressed adjacency is reused at each
step. No extra time index is required.

Take an initial block of R factors at width W with
R ≤ 2^sqrt(log W). Repeat the reduction on the shorter product. If
no seed and length up to floor(r/2) passes, use balanced recursion
directly at this stage. This fallback occurs only at bounded arities,
because g(r)/r tends to zero. Stop directly at length one. Thus the
algorithm need not know g. The arities only decrease and the padded
widths only increase, so all subsequent calls remain in range.

Write r_j and U_j for the current length and padded width. At each
successful stage r_(j+1) ≤ r_j/2. Hence

    log U_j ≤ log W + C Σ_{i<j} log r_i
            ≤ log W + O((log R)²) = O(log W).

This is why the starting block length matters. The number J of
successful stages is o(log R). Indeed for every fixed A > 1, all
sufficiently large r shrink by a factor at least A. Thus
J ≤ log R / log A + O_A(1). Divide by log R and let A grow.

Store the chosen seed, length and oracle parameters at each stage.
A query to an earlier adjacency runs its local oracle using these
parameters. Only one local computation per stage can be suspended
on any chain of calls to older oracles. No earlier seed search is
restarted. As in [the iterative argument](defect-compression.md#4-a-stronger-iterative-tradeoff),
each returning branch agrees with the exact answer and at least one
returns. Consequently the entire block costs O((1+J) log W) bits
in addition to an entry query on one original factor.

Finally choose W a power of two polynomial in n large enough for
the original width and at least n. Use

    R = 2^floor(sqrt(log W)).

Pad the original length T by identities and use a balanced R-ary
product tree. Every node starts again at width W because a child
presents an entry of its original W by W product. The inflated widths
are internal to individual nodes. At most one chain of node computations
is suspended. Thus the total space is

    O((1 + ceil(log T / log R)) (1+J) log W) = o(log² n).

## Quantitative version

If g(r) ≤ r/(log r)^δ for fixed δ > 0, the bound is
O(log² n / log log n). While log r ≥ sqrt(log R), each successful
step decreases log r by Ω(log log R). The tail has at most
O(sqrt(log R)) halvings. Thus J = O(log R / log log R), and
log log R = Θ(log log n).

This direction and the [seeded query obstruction](block-forcing.md)
constrain different resources. The rule here may inspect all input
entries repeatedly. A fixed polynomial saving below U² probes per
word is incompatible with the required defect count, even if the
automaton can use unrestricted memory to determine that word's bit.
