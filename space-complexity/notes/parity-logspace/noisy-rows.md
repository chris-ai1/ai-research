# From a noisy list of rows to near-logarithmic space

Research argument, December 2026. Unrefereed. This is a worst-case
reduction. I do not have the predictor required by the hypothesis.
No experiments or Lean verification. All logs are binary.

[Weak row prediction](weak-rows.md) relaxes the agreement requirement
below to any constant advantage over half and handles vanishing advantages.

## The prediction problem

Take any product of at most N binary matrices of common dimension at
most N and a specified starting row index. A fixed algorithm, given
a candidate number and a column, outputs one bit using O(log N) work
bits and read-only entry queries. There are at most N^C candidates
for a fixed C. They describe binary rows. For every input **some** row
in this list must agree with the true product row on at least a
3/4 + η fraction of its coordinates, for a fixed 0 < η < 1/4.

No indication of which row works, which coordinates are good, or how
lists on different products relate is required. The predictor may
rescan all factors. A nondeterministic version may abort, provided
some branch returns and all returning branches give the same bit on
each query. It must define the same list on every reread.

**Conditional result.** Such a predictor implies, for every fixed ε > 0,
a simulation of ⊕L in O((log n)^(1+ε)) space, deterministic for a
deterministic predictor and nondeterministic for the returning version.
In particular it suffices to obtain a polynomial list of noisy rows,
even when the correct row could have arbitrary weight. This does not
assume a sparse graph of corrections or any width bound on it.

The proof encodes a row, recovers a list of exact candidates by
generalized minimum-distance decoding, and selects the right candidate
one prefix at a time. The algebra inside the decoder is itself reduced
to smaller instances of the original problem. Using a quadratic-log
solver for those instances directly would lose the conclusion.

## 1. A linear encoding available by appending one factor

Choose a fixed integer d > 2, to be set at the end. Let
b = ceil(N^(1/d)), and let q be the least power of two at least Lb,
where L is a sufficiently large constant depending on d and η.
Work over K = GF(q). Index a padded binary row by [b]^d and regard
its bits as field elements. In each direction interpolate at b fixed
distinct field points by a polynomial of degree less than b, then
evaluate at all q points. Finally encode each field symbol by the q
binary inner products of its binary representation with all binary
vectors of length log q. This gives q^(d+1) bits. The map is binary
linear. Distinct inner codewords differ in exactly q/2 bits.

Each generator entry is computable in O(log N) space. Multiply the
d univariate Lagrange basis values and take the requested inner
product. A binary irreducible polynomial for the field can be found
by enumerating monic candidates and trial divisors. Use the same
field and ordering on all calls at this size. All indices and a
constant number of field elements fit in the stated scratch space.

Put D = q−b+1. Two distinct univariate codewords differ at at least
D points by the root bound. Define Δ_j = (q/2) D^j for 0 ≤ j ≤ d.
Choose L so that

    Δ_d / (2 q^(d+1)) = (D/q)^d / 4 > 1/4 − η.

One can do this with a constant L because D/q ≥ 1−1/L. The use of a
constant d is important for the encoded dimension to be polynomial.

To predict a prefix row, pad the original matrices by zero rows and
columns to the encoded dimension and append the binary generator,
zero outside its original input rows. The specified row of this
new product is exactly the encoded prefix. The predictor uses
O(log N) space at this polynomially larger size. Its entry queries
refer only to original factors, zeros and the explicit generator.
No prefix values are supplied to it.

## 2. Soft decisions without a list of possible decoding histories

For one symbol retain a tentative value v and an integer cost c
between zero and Δ/2. In case of half-integers use doubled costs.
The invariant for any true value a is that the number of corruptions
in the underlying received block is at least

    c                  if a = v,
    Δ − c              otherwise.

For the binary inner code enumerate all q symbols and compute their
Hamming distances. If the nearest distance is less than Δ_0/2, use
the nearest symbol with that distance as cost. The triangle inequality
proves the invariant. Otherwise use any symbol and cost Δ_0/2.

Now fix a line of q such outputs (v_i,c_i) with common Δ. For a
degree-less-than-b evaluation word z define

    B(z) = Σ_{i:z_i=v_i} c_i + Σ_{i:z_i≠v_i} (Δ−c_i).

The represented blocks along this line are disjoint. Thus B at the
true word lower bounds their total errors. Also B(z)+B(z') ≥ DΔ for
distinct words. Find the unique word with B(z) < DΔ/2 if it exists.
For any requested original interpolation point return its symbol
in that word with cost B(z). If none exists output any symbol with
cost DΔ/2. The same invariant follows with Δ replaced by DΔ. In
particular, a different true symbol forces a different line word.

Here is the search. Put reliability w_i = 1−2c_i/Δ. Erase positions
with w_i ≤ θ and try ordinary errors-and-erasures decoding for every
distinct threshold pattern for 0 ≤ θ < 1. For a uniform θ the expected
number of erasures plus twice the number of unerased disagreements
with z equals 2B(z)/Δ. If B(z) < DΔ/2, some pattern has this integer
strictly below D. Try θ = 0 and all reliability values below one.
The thresholds have O(log N)-bit representations. Recompute the full
score of each returned codeword and accept only a passing one.
The averaging is a proof of existence. The algorithm is deterministic.

Apply this step successively in the d directions, requesting only
one original grid coordinate at a time. At each step fix the previously
decoded coordinates at their original interpolation points. The true
symbols in the next direction still form a degree-less-than-b word.
For a fixed output coordinate, each merge combines disjoint blocks of
received bits. By induction fewer than Δ_d/2 errors force the correct
symbol at every requested grid point. A poor list member also gives
a well-defined output, possibly wrong. Break all ties by fixed orders
and project a final field value onto its constant binary coefficient.

## 3. Implementing one line with smaller product queries

For completeness the line decoder needs only O(log N) elementary
scratch and serial calls to a binary matrix product solver at dimension
and length O(q² log q). Its input symbols and costs have read-only
oracle access. The calls may in turn access that oracle.

For an erasure set E of size s ≥ D discard the trial. Otherwise form
H(X) = ∏_{a∈E}(X−a). Multiply unerased symbols by H at their points
and fill erased positions with zero. The sought word now evaluates
a polynomial of degree less than b+s. The remaining error values
are nonzero at e unknown points, where a successful trial satisfies
2e ≤ q−b−s. Set h = q−b−s. For 0 ≤ j < h compute the syndromes

    S_j = Σ_{a∈K} a^j y_a

of the modified received word y, using a^0 = 1. The true polynomial
contributes zero since the resulting degree is at most q−2 and the
sum of each such monomial over K is zero. Thus S_j is the j-th moment
of the error values.

Try sizes t from floor(h/2) down to one and take the first nonsingular
Hankel matrix (S_(i+j)) for 0 ≤ i,j < t. If none exists take t = 0.
On a successful trial this gives t = e. Larger matrices have rank
at most e, and the size-e matrix is a Vandermonde matrix times the
invertible diagonal of error values times the transposed Vandermonde.
For zero errors all syndromes vanish.

For t > 0 solve the Hankel system with right hand side −S_(i+t)
by Cramer's rule. The solution gives the coefficients below the
leading one of a monic polynomial of degree t. On a successful trial
it vanishes at every error point by the same Vandermonde factorization.
For t = 0 use the constant one. Interpolate the original word using
the first b unerased nonroots and their original tentative symbols.
There are enough on a successful trial. Reject if there are too few.
Evaluate by Lagrange products, rescanning to find the points. Even
on a failed trial this returns a genuine codeword or rejects. Section 2
checks its score before any use.

Only determinants need more than elementary scratch. For a t by t
field matrix M, the [formal-series elimination identity](dyadic-rank.md#uniform-access-to-binary-rank-factors)
can also be implemented by a short layered product. For clarity,
factor det(I+zM) by successively taking the ratio on indices ≥ i
to the determinant on indices > i. With J the indices > i the ratio is

    1 + z M_ii + z² M_iJ (I+z M_JJ)^(-1) M_Ji.

This is the Schur complement in characteristic two. Inverses exist
as formal series. Truncate at degree t. The coefficient of degree t
in the product of the ratios is det M.

Use one stage per i, each with t steps. At its start choose either
the constant term or begin a walk from i, staying strictly above i
internally and returning to i once. Use M entries as weights. A
diagonal step is a walk of length one. After the constant choice
or the return, idle with unit weight for the rest of the stage.
Only completed walks pass to the next stage. Track total walk length
from 0 to t and drop any overflow. Thus there is exactly one padding
for each contribution. Summing paths ending with total t gives the
coefficient above. There are O(t²) states for the current vertex or
idle status and the counter, and O(t²) layers including stage resets.
Replace each field weight by its binary multiplication matrix in the
chosen basis. Starting at the coordinate for one and reading the
requested output bit gives a binary product of width O(q² log q)
and length O(q²). Parallel transitions add in the field. Its entries
use O(log N) scratch plus queries to the line data. Neither the matrix
nor a coefficient vector needs to be stored.

## 4. Select exact rows and bound the stack

Maintain a single candidate index for the true previous prefix row,
starting with the known unit row. For the next prefix scan candidate
indices of its encoded prediction. Compare each decoded coordinate
against the dot product of the previous decoded row and the appropriate
column of the next original matrix. Keep the first candidate passing
all coordinates. A correct candidate exists by Sections 1 and 2.
By induction the retained index always describes the true row.
The previous row is regenerated from its own candidate number and
prefix length alone. Regeneration never repeats the selection of its
predecessors. Two independent decoder queries are run serially.

Let S(N) count space for a single product entry, excluding its own
input entry oracle. Computing a decoder output in direction j can
suspend one smaller product solver while that solver queries data
from direction j−1. It can also make many serial solver calls. There
are only d nested directions, and inner decoding and predictor access
take O_d(log N) space. Consequently, taking a monotone upper envelope,

    S(N) ≤ d S(O_d(N^(2/d) log N)) + O_d(log N).

In this accounting a smaller solver must read its input through an
oracle. When that oracle runs a lower decoding direction the solver's
stack remains charged. At most one such solver per direction is live
at once at the current scale. The solver's own internal nesting is
already in S at the smaller scale. All selection loops and coordinates
at the current scale take O_d(log N) bits in total. For a returning
predictor, every successful query is consistent and at least one branch
can finish each finite sequence of queries.

Choose d so large that d (2/d)^(1+ε) < 1. Above a constant cutoff
the same strict inequality holds with 2/d replaced by the log-size
ratio of the smaller instance to N. Induction gives
S(N) = O_d((log N)^(1+ε)). Below the cutoff solve directly. The
constant η in the hypothesis is independent of d, since L can
increase with d. Polynomially many configurations and steps of a
clocked parity-logspace machine give the claimed class implication.

## An equivalence at the subquadratic threshold

The same proof works if the predictor itself uses o(log² N) bits,
with an o(log² n) conclusion. Its polynomially inflated argument
does not change little-o at this scale. Choose d > 4. In the space
recurrence replace the additive term by o(log² N). The sum of the
d squared log-size ratios tends to 4/d < 1. For any positive target
coefficient, the additive cost above a sufficiently large cutoff is
at most that coefficient times the available contraction margin times
log² N. The finitely many smaller instances contribute a lower-order
term, as seen by bounding their cost by a constant times (log N)^p
for any fixed p < 2 sufficiently close to two with d (2/d)^p < 1.
Thus the quadratic coefficient can be made arbitrarily small.

Conversely an exact subquadratic-space product-entry algorithm supplies
one perfect candidate by querying the desired column. This gives
equivalence at that threshold in the entry-oracle model. For the
nondeterministic direction use returning bit algorithms throughout.

## What this leaves open

The hypothesis asks for one predictor on all binary products. Agreement
on ordinary unencoded rows for a special input distribution would not
justify applying it to encoded prefixes or the decoder's products.
The list can contain arbitrary bad rows and can change completely
from one prefix to the next. The result gives no unconditional
subquadratic simulation or lower bound against such predictors.
