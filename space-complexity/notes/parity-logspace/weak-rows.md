# Boosting a weak row predictor by querying XORs

Research argument, December 2026. Unrefereed. No experiments or Lean
verification. The weak predictor in the hypothesis remains open.

## A weaker target for all products

Use the [noisy row list model](noisy-rows.md). A uniform algorithm can
be asked for any bit of any one of polynomially many candidate rows.
It has logarithmic space, access to the matrix entries and no advice.
Each query must have a consistent answer. As before, we can also use
nondeterministic routines with at least one returning branch and
agreement on all returning branches.

**Claim.** It suffices that on every input some candidate agree with
the specified true product row on at least 1/2 + δ of its coordinates,
for **any fixed** δ > 0. This implies exact parity-logspace simulation
in space O((log n)^(1+ε)) for every fixed ε > 0, in the same deterministic
or returning model.

Even an advantage of (log N)^(−a), for any fixed 0 < a < 1 and
sufficiently large size parameter N, suffices for subquadratic space.
More precisely one obtains O((log n)^p) for every fixed
p > max(1,2a). N bounds both width and length, and may be taken to be
their maximum. All logs are binary.

The proof is an XOR amplification argument. Its space-sensitive step
is to describe a large ensemble of predictor queries using **two**
field elements and one sign bit per sample. Storing an independent
column address per sample would lose much of the second claim.

## 1. Reduce to predicting a rank-one sign tensor

Write y in {−1,1}^W for the true row in signs, using b ↦ (−1)^b.
We can ask for guesses at the tensor with entries

    Y(i_1,...,i_t) = y(i_1) ... y(i_t).

Pad every matrix to dimension W^t by zeros and append the binary
matrix whose column for a tuple is the XOR of its t coordinate unit
vectors. Repeated indices cancel. The new row, in signs, is exactly Y.
This is a virtual input. A requested entry takes O(t log N) bits to
generate by indexing, including the case W = 1. No tensor is stored.

For a good candidate let F be its sign tensor. Assume its normalized
inner product with Y is at least γ > 0. For a position j and an ordered
context of t−1 other indices, let f be the vector obtained by varying
position j in F. Choose a uniform slice by choosing j and the context
uniformly and independently. Below all averages and inner products
are normalized. We need only the following two parameter inequalities.

    (γ/2)^(1/t) ≥ 99/100,       λ ≥ 2t/γ.

Take λ integer. These inequalities allow t = O(1 + log(1/γ)).

## 2. A bounded mixture of slices recovers the row

There are coefficients c_f in [−1,1], indexed by slice labels even if
vectors coincide, such that

    h = λ E_f c_f f,       g = clip(h,−1,1),
    E_i (y(i)−g(i))² ≤ 1 − (99/100)².

To prove this choose h in the displayed compact convex set minimizing

    E_i [Φ(h(i)) − y(i)h(i)],

where Φ(s) is s²/2 on [−1,1] and |s|−1/2 outside. Its derivative
is clipping. With r = y−g, the first-order condition along each
segment from h to another feasible h' gives ⟨r,h'⟩ ≤ ⟨r,h⟩.
Maximizing independently over the slice coefficients therefore gives

    λ E_f |⟨r,f⟩| = ⟨r,h⟩ ≤ ⟨r,g⟩ ≤ 1.

The middle inequality holds coordinatewise because outside the clip
interval the residual points back into it. In particular ⟨y,g⟩ ≥
⟨g,g⟩. Replace the t copies of y in the tensor correlation by g one
at a time. At each position, after fixing the other coordinates, the
change is a slice correlation with r times a factor of magnitude at
most one. Summing the absolute bounds over positions costs at most
t/λ. Thus

    γ/2 ≤ ⟨F,g^⊗t⟩ ≤ (E_i |g(i)|)^t.

It follows that E_i g(i)² ≥ (99/100)². Expanding the squared error
and using ⟨y,g⟩ ≥ ⟨g,g⟩ proves the assertion. This optimization is
only an existence proof. No convex solver is needed by the predictor.

## 3. Turn the mixture into a short list index

Take M = ceil(100 λ²) samples. Let H = t W^(t−1) be the number of
slice labels. Use a binary field of size Q, the least power of two
at least max(M, 100λH). Choose two field elements A,B uniformly.
The values A z_j + B at M distinct field points are pairwise independent
and uniform. Interpret them as integers and reduce modulo H to get
labels. The sum of absolute differences between their marginal
probabilities and uniform is at most H/Q. This biases each coordinate
of h by at most 1/100 after scaling by λ.

For the proof only, independently round each sampled coefficient to
a sign with conditional mean c_f. The resulting signed slice vectors
are pairwise independent. Their scaled average h' has expected
normalized squared distance to h at most λ²/M + 1/10000. Thus some
choice of A,B and M signs has

    E_i (y(i) − clip(h'(i),−1,1))²
        ≤ 2(1 − (99/100)²) + 2(1/100 + 1/10000) < 0.061.

Here clipping is nonexpansive. A wrong majority sign costs at least
one in squared distance, including ties under a fixed tie rule. Hence
this candidate agrees on over 93% of coordinates.

Enumerate the good tensor candidate along with all the others, two
field elements and all M-bit strings. For one column, regenerate
each slice and sum its signed vote in a counter. The rounding
probabilities and the unknown target never enter the algorithm.
Field arithmetic uses O(log Q) space, including finding an irreducible
polynomial by trial division. The total index length and workspace are

    O(t log N + M + log(2λ)).

For constant γ these are logarithmic, giving a polynomial list and
the first claim by [recursive decoding](noisy-rows.md).

## 4. Vanishing advantage and space accounting

For advantage at least (log N)^(−a), take t a sufficiently large
constant multiple of log log N, rounded up. The virtual input has
log size at most 2t log N for large N. We can take
γ = Θ((t log N)^(−a)) as a lower bound on correlation. The first
parameter inequality holds by the choice of constant. For uniform
integer parameters one may replace a by a slightly larger rational
a' < min(1,p/2), take γ a downward dyadic rounding of (2t log N)^(−a')
using rounded-up logs, and round λ up. Then

    t log N + M = O(t log N + t^(2+2a') (log N)^(2a'))
                = o((log N)^p).

The boosted list may be superpolynomial. In the prefix selection of
the earlier proof only the current and previous indices and a scan
counter need to survive. Enumerate fixed-length indices, assigning
a default row to unused encodings. Each decoded bit of a specified
candidate is regenerated without running earlier prefix searches.
Thus the larger list adds the displayed space bound, not its size.
At the polynomial inflation used by the earlier code this additive
term is still o((log N)^p). The same recurrence becomes

    S(N) ≤ d S(O_d(N^(2/d) log N)) + o((log N)^p).

Choose fixed d with d (2/d)^p < 1. Induction above a constant cutoff
gives O((log N)^p). The argument is for space, with no polynomial-time
claim for superpolynomial lists.

## What remains

This reduces the agreement needed from a logspace predictor. It does
not supply that predictor. In particular, applying the construction
to larger inputs worsens an advantage that is inverse polynomial in
width. The [baseline and probe obstruction](row-probes.md) quantify
this gap.
