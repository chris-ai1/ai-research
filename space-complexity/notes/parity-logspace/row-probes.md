# A baseline predictor and a near-full-input probe requirement

Research argument, December 2026. Unrefereed. No experiments or Lean
verification. Use [the row prediction problem](noisy-rows.md). Logs
are binary. A list is indexed, with one candidate shared across all
columns. The advantage is the agreement fraction minus 1/2.

## 1. A uniform baseline on every input

At width W and size bound N ≥ max(W,2), the following deterministic
logspace list attains advantage Ω(min(1,sqrt(log N / W))). It ignores
the matrix entries. Split the coordinates into k = min(W,ceil(log N))
blocks of sizes differing by at most one. Generate four-wise independent
uniform signs by evaluating a uniform polynomial of degree at most
three at distinct points of a binary field of size between W and 2W
(use size two for W = 1), then using one fixed binary coordinate as
the sign bit. The Vandermonde property gives independence. Enumerate
all coefficient choices and all k independent block sign flips.

For a fixed target in signs and a block of length b, the sum Z of the
signed agreements before flipping has E Z² = b and E Z⁴ ≤ 3b².
Hölder gives E |Z| ≥ sqrt(b/3). Choosing the best flip on each block
and then the best polynomial therefore gives total correlation
Ω(sqrt(kW)), before dividing by W. The list has polynomial size and
every bit can be regenerated with O(log N) scratch.

This is optimal in order for lists independent of the entries. Every
row can occur already in one factor. For a uniform random target the
probability of advantage δ for any one fixed row is at most
exp(−2δ²W) by the exponential moment bound for independent signs.
A polynomial-size union bound gives the claim.

## 2. A probe lower bound for lists using the input

Use width N and at most N binary factors. Suppose a deterministic
candidate-bit algorithm with at most N^C candidates always achieves
advantage δ. Allow arbitrary memory, nonuniform algorithms and adaptive
entry probes. For δ²N larger than a sufficiently large multiple of
log N (depending on C), its worst-case number of probes **per bit**
must satisfy

    q = Ω_C(N³ / log N).

This charges all preprocessing for the requested candidate and column.
It permits unrestricted reuse of probes during that query. The bound
does not apply directly to nondeterministic returning algorithms.

### Pack independent parities into the product

Put r = floor((N−1)/3). Use a constant coordinate initialized to one,
r accumulators, r broadcast coordinates and r collection coordinates.
All except the constant start at zero. For each i from 1 to r use
three linear maps.

1. Copy the constant into every broadcast coordinate, preserving the
   constant and the accumulators.
2. Multiply the broadcast row by a fresh arbitrary r by r binary matrix
   X_i into the collection coordinates, preserving the constant and
   the accumulators.
3. Add the sum of the collection coordinates into accumulator i,
   preserving the constant and the other accumulators.

Clear unused temporary coordinates as needed. Each free bit occurs
in just one input entry. The accumulators now contain the r separate
parities of r² bits apiece. One final factor applies a fixed r by N
binary matrix G from the accumulators to all output coordinates.
There are 3r+1 ≤ N factors.

Choose G so every XOR of between one and k distinct columns has
weight at least r/4, where k is even and O_C(log N).
For k ≤ cN with a sufficiently small absolute c this is possible.
For independent uniform entries each fixed nonempty XOR has probability
at most exp(−r/8) of lower weight. There are at most (eN/k)^k such
sets for k ≤ N/2. Choose c small and take a union bound. This matrix
is fixed for the proof, and may even be known to the algorithm.

### All small sets of error signs are independent

Fix a candidate. Draw the X_i uniformly and independently. For a set
of j distinct output columns with 1 ≤ j ≤ k, their true XOR is the
parity of at least r³/4 independent variables. Run the j prediction
trees successively. If kq < r³/4, every joint transcript leaves at
least one variable of that parity unread. Conditioning on the transcript
fixes only the probed values. The XOR of the j prediction errors is
therefore unbiased. Since this holds for every nonempty subset of at
most k columns, the error signs are k-wise independent unbiased signs.

Let Z be their sum. Its kth moment is the independent-sign moment,
at most (kN)^(k/2). Indeed each contributing tuple admits a pairing
of equal indices and there are at most k^(k/2) pairings. Therefore

    Pr[Z ≥ 2δN] ≤ (k / (4δ² N))^(k/2).

Take k the least even integer at least (C+2) log N.
With δ² N at least a sufficiently large multiple of log N, the ratio
is at most 1/4. The union over candidates then has probability less
than one. Consequently kq ≥ r³/4, giving

    q = Ω_C(N³ / log N).

The construction uses only a logarithmic k. In fact if δ ≥ N^(−1/2+η)
for any fixed η > 0, take a fixed even k with ηk > C+1. The probability
bound is O_k(N^(−ηk)), so the same reasoning gives

    q = Ω_(C,η)(N³).

Thus all inverse-logarithmic advantages in [the boosting result](weak-rows.md)
already require a constant fraction of the full input in the worst
case for a candidate bit. This is tight in the unrestricted-memory
query model by reading the input and computing the product.

The hard family itself has an exact logspace solver: rescan the matrices
to compute each accumulator and combine the required ones. This is
why the obstruction concerns input probes and leaves the space question
open.
