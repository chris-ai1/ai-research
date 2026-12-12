# Finding a hidden sparse and low-rank split in deterministic logspace

Research argument, 12 December 2026. No experimental or Lean verification.
All ranks and matrix operations are binary. Hamming weights and distances
are ordinary integers. Logarithms in space bounds are binary.

## Result

Consider a product of T binary W by W matrices M_i with polynomial
dimensions in n and logspace entry access. Suppose there is a decomposition

    M_i = S_i + E_i

with the following properties. Only the original matrices are inputs.

1. Both row and column weights of S_i are at most a fixed d. The same
   bound holds for every aligned dyadic product of consecutive S_i, using
   a fixed balanced binary split of the time interval.
2. E_i has rank at most r = O(log n). Its column space has minimum
   nonzero weight at least δW for fixed δ > 0. Its row space has minimum
   nonzero weight strictly greater than 2d(r+1). For simplicity assume
   W ≥ 8kd, where k = 1 + ceil(80(r+4)/δ). If W is smaller, the full
   vector already fits in O(log n) bits for these fixed parameters.
3. At every boundary c the following space has dimension O(log n):

       V_c = span of all rows of E_i S[i+1,c) for i < c.

   Here factors are numbered starting at 0 and intervals are half-open.
   One sufficient condition is a common O(log n)-dimensional row code
   containing every row of every E_i and invariant under the S_i.

Then one entry of the full product is computable in deterministic
O(log n) workspace. The algorithm does not need the code, the components,
their bases, or the decompositions of any subproducts. Parameter bounds
are fixed as part of the algorithm.

### Recover one entry of E from M

Fix a target row i and column j, suppressing the layer index. Sample
k row indices via the walk described below. Search all subsets of the
sample positions of size at most r. Use the first subset whose XOR of
observed rows of M differs from M[i,:] in at most d(r+1) positions. Vote
with its j-th bit, or vote zero if there is no such subset.

Two conditions make the vote correct:

* The sampled clean rows of E span its row space.
* No sampled row is corrupted by S in column j.

For the first condition, a basis inside the sample gives a passing subset.
Each selected observed row contributes at most d errors, as does the target.
Conversely every passing subset has clean sum within 2d(r+1) of E[i,:].
The difference lies in the row code, so it must be zero. The second
condition makes the observed j-th bit of the selected sum exact.
The target entry of M itself may be corrupted. Zero E is allowed, with
the minimum-distance hypotheses interpreted only on nonzero vectors.

### A short deterministic enumeration of samples

Pad with zero rows to N = ceil(√W)² ≤ 4W. Use the 8-regular graph on
the square grid modulo ceil(√W) from [Hoory, Linial and Wigderson,
Construction 8.1 and Theorem 8.2, p. 503](https://disco.ethz.ch/courses/fs11/seminar/paper/stephan-3.pdf#page=65).
Its four forward neighbors are (x+2y,y), (x+2y+1,y), (x,y+2x),
(x,y+2x+1), plus the four inverse maps. The nonconstant top adjacency
eigenvalue is at most 5√2. Lazify with eight additional stay labels.
The normalized lazy walk P is positive semidefinite and has spectral
gap at least 1/20. Enumerate every starting vertex and every word of
k−1 labels from the 16 choices. Use strict majority over these votes.
The stationary random walk is only an analysis of this enumeration.

For a set of density α, the probability of missing it throughout the
walk is at most (1−α/20)^(k−1). Indeed for a vector supported on the
complement its squared projection on constants is at most 1−α times
its squared norm, by Cauchy–Schwarz. The compression of P to the
complement has operator norm at most 1−α/20, giving the bound.

Failure of spanning means some nonzero linear functional on the clean row
space vanishes on the sample. Its evaluations on all rows form a nonzero
column-code word: extend the functional to the ambient space and multiply
E by its coefficient vector. Thus the support has density at least δ/4
after padding. A union bound over at most 2^r functionals bounds failure
by 2^r exp(−δ(k−1)/80) < 1/8. By stationarity and column sparsity, the
chance of hitting any corruption in column j is at most kd/N ≤ 1/8.
Consequently more than half of all votes are correct. No independence
between the two good events is asserted.

The walk description, subset mask and vote counters take O(log W + k)
bits. Recover a sampled index by replaying the walk, and compute distances
one column at a time. This gives a deterministic entry oracle for E and
therefore for S. For fixed δ and r = O(log n) the enumeration has
polynomial size. The recovery lemma alone uses only the one-layer promises.

### Access the background across arbitrary gaps

Apply the [two-way algorithm](two-way-parity.md) to the dyadic products
of S. A general interval is a union of O(log T) consecutive aligned
intervals. Enumerate the words of outgoing port numbers, one per piece.
Discard any word whose walk fails and XOR the tests for ending at the
requested vertex. There is one port word per path in this contracted
graph. The word uses O(log(2T) log(2+d)) bits. The interval cover can be
regenerated by scanning the split tree, taking maximal contained nodes
in order. Empty gaps use the identity. No matrices are saved.

### Track just the deviation from the background

Start at a requested unit row x. Let b_c = x S[0,c) and let z_c
be the difference between the true row after c steps and b_c. Then

    z_0 = 0,       z_{c+1} = z_c M_c + b_c E_c.

Because z_c M_c = z_c S_c + z_c E_c, induction gives z_c in V_c.
The rows generating V_c are accessible by the preceding gap algorithm
and a single dot product at a time. We need only a short exact encoding
of z_c, even though b_c and the true row can both be dense.

For a dimension bound a = O(log n), use a binary extension field of
size 2^p > W 2^a, with p = a + ceil(log(W+1)). Interpret vectors as
coefficient lists of polynomials. As in the earlier checkpoint argument,
some field point is injective on V_c: fewer than 2^a nonzero polynomials
each have fewer than W roots. Search points until for every coordinate
there exists a binary linear functional taking each evaluated generator
to its correct bit. An injective point passes by extending its inverse
linearly. Every passing decoder works on the whole span. Enumerate the
functionals by p-bit masks in a polynomial basis, one at a time. Find
an irreducible modulus by trial division if needed.

Keep the point and the evaluation of z_c. To advance, pick a passing
point for V_{c+1}. Compute the bits of z_{c+1} from the displayed
recurrence one by one, decoding the old bits by fresh searches and
querying b_c on demand. Accumulate the new evaluation by Horner's rule.
All subroutines read only the input or the current checkpoint. In
particular none recursively regenerates an earlier z. At the end recover
the desired bit by adding the corresponding bit of b_T.

This proves the stated space bound. More generally the same accounting
is O(log(2n) log(2+d) + r/δ + a) bits with the displayed distance
and size inequalities. Alternatively, the dyadic-rank algorithm can
replace the final step when only sibling ranks of the interaction graph
are small: use a token for row j of E_i, with incoming column e_j and
outgoing row E_i[j,:]. Between times i < l the interaction block is
E_i S[i+1,l). The rank of a single E_i alone is not enough.

## Dense example with many hard-looking splits

Take k₀ ≥ 3 and T < 2^k₀−1. Use m = 2^k₀−1 + k₀ labels, one for each
nonzero binary k₀-vector plus one extra copy of each standard basis
vector. Repeat every label five times as rows of a W by k₀ matrix U,
where W = 5m. Then UᵀU = I: among all nonzero vectors each bit and
each pair of distinct bits occur together an even number of times.
The extra basis rows supply I and the repetition count is odd.

Let S have a five by five all-ones diagonal block for each label and
zeros elsewhere. Then S² = S, SU = U and UᵀS = Uᵀ. Let Q represent
multiplication by a primitive element of GF(2^k₀) in a binary basis.
Take M = S + U(Q+I)Uᵀ. Every nonempty length l ≤ T satisfies

    M^l = S + U(Q^l+I)Uᵀ.

The formula follows by multiplication and Q^l+I is invertible because
the element has order larger than T. The error row and column codes
are the span of the columns of U, of minimum weight at least 5·2^(k₀−1).
The transported errors stay in that same code. For sufficiently large
k₀ the hypotheses hold with d=5, r=a=k₀ and fixed positive δ. The
coordinate indices may be permuted independently at each boundary, with
the adjacent layers changed consistently. This transports the code and
keeps all conclusions without requiring a known common basis.

Every interval has rank m: on the column space of S the action is Q^l
on the image of U and identity on its complementary kernel of Uᵀ,
and on the kernel of S it is zero. Each row has weight at least
5·2^(k₀−1)−5. Thus ordinary counts grow rapidly under any partition,
and if T grows as a power of W a polynomial all-pairs count cap permits
only constantly many children per node. A low-rank checkpoint on the
raw matrices also needs at least m bits. Even subtracting an arbitrary
permutation from a layer leaves rank at least W−m. Two such residuals
separated by permutations have product rank at least W−2m by the rank
inequality. This forces a large interaction rectangle for a pure
permutation background with one group of events per layer. For an
exactly aligned binary split one can take T to be a power of two and
pad each group of events to the same power-of-two size.

The example illustrates the parameters. It is not a hardness claim.
The hidden-split theorem concerns arbitrary inputs meeting the promises,
not only this explicitly structured sequence.

## Turning promises into a safe fast path

The distance assumptions guarantee that the voting stage recovers the
intended E. They are unnecessary for soundness. For any proposed voting
parameters let the computed entries define E, resolving ties by zero,
and define S = M + E exactly. Verify the degree bound bottom-up as in
the two-way algorithm. If it passes, the background oracle is correct.
At each boundary explicitly verify that the point search succeeds for
all coordinates. Even if the assumed dimension was too small, every
passing point works on the true generated span by linearity. On either
failure return “unresolved”, never a parity bit.

Thus a fixed logspace budget gives a deterministic logspace partial
solver that never returns an incorrect answer, including off the promise.
One can try a succession of fixed-budget candidate decoders, or switch
to the general algorithm on failure. The fallback keeps the unrestricted
worst case quadratic in the logarithm. This check is a proof about
the algorithm, not a reported experimental validation.
