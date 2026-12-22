# MC_{1,k}: one complex product, constantly many complex additions

Working notes (research sub-agent, 2026-12-21). Appended incrementally.

## 0. What a (1,k)-circuit can see

* Before the unique complex product only UP sets exist (sums/Booleans/dilations of UP sets are UP).
  So the product is `A x B` with A,B UP (packed as in Lemma product).
* Base family **B** := Boolean closure of affine images/preimages of the sets `A x B` (A,B UP).
  It contains: Pow, 3^N, primes, primes in a class, PP, D_R = {P_r+2} (but NOT D_R x V),
  Y = {all odd prime factors = 1 mod 4}, "has an odd divisor in class c mod M", etc.
* After the product: Booleans, affine maps, and k sums over B-sets. Every N-dependent test is
  "N - (x_1+...+x_j) in S" with x_i from B-sets and S a B-set (nested at most k deep).

**Polarity obstruction.** A B-atom is (a Boolean combination of) "y has a divisor d in UP class C
with cofactor in UP class C'". The positive side is forceable by CRT (put a prime of C into y);
the negative side ("no divisor in C") is sieve-hard for a generic y and is only available
when y is *structured* (sum of two coprime squares, cyclotomic value, Fermat product, or a
number with a known explicit factorization). In the paper the negative side of the mark tests
is supplied by the sparse non-UP divisor family D_R (counting argument (iii) in Lemma real);
that is exactly what the second product buys.

**Counting obstruction.** If the split set has polylog(N) elements below N (Pow, 2^i3^j grids,
the 3-smooth Z of elementary-one-product.md), CRT control of every split costs more than
log N bits; only splits over doubly-exponential sets (PP, ~log log N elements) are cheap.

## 1. Reformulating what the second product supplies

For shaped N = 2^z(2^A+1) (A = 2^u+1-z odd) and a split with index t, Lemma readout gives
`D_r | y+P_a  <=>  R_r | A  and  r | t-a`.  Since A is odd and r|n <=> (2^r-1)|(2^n-1):

    Mark_sigma(N,t)  <=>  exists r in R_sigma with (2^r - 1) | gcd(A, 2^{t-a} - 1).

So the second product is used for one thing only: an *exponent-level* divisibility with a
variable modulus (R_r, r unbounded). Both arguments (A from N, t from the split) live in
exponents; every B-test sees exponents only through Pow / PP / fixed periods.

## 2. Route A: quadratic norm forms (gcd readout) + killing the tail
Gadget: for p inert in Q(sqrt2), p | T^2-2W^2 => p | gcd(T,W). So "T^2-2W^2 in V" reads gcd(T,W):
a genuine variable-divisor test, with the hard side structural. Needs W^2 as a split value.
* Squares of a rich set are not in B; squares of smooth sets are, but then gcd(T,W) only sees
  fixed small primes. Hence W must be U+d with U^2 from N and 2Ud from the split
  (elementary-one-product.md), which creates the tail of non-square D = U^2+s+2z.
* **Covering-system kill (new, fails).** Kill a bad D by a fixed inert prime l | T with l | D, or
  by T^2 = 2D (mod p) with (D/p) = -1. Any kill that depends on z only modulo a fixed M cannot
  separate a bad z from the good z_0 = Ud when z = z_0 (mod M); infinitely many such z exist in any
  infinite split set. So kills must use primes growing with N.
* With growing primes and a PP-sparse split set (#bad ~ log log N, so counting is fine) each bad D
  needs an *explicit* small inert p with (D/p) = -1: a least-nonresidue / pseudosquare statement,
  not available elementarily. Making it explicit by forcing p | P_j+e and p | U-f turns
  (D/p) into a fixed Legendre symbol (good, by reciprocity) but costs one congruence on the index h
  of U per bad j, i.e. ~h constraints on h: circular. **Route A abandoned.**

## 3. Route B: exponent tests available in B (what the "3Y+1" trick really gives)
The PP trick generalises: for a 2-term number 2^b(2^d-1) the B-test "n/3 in Y" holds iff d is a
power of two (the paper's argument, applied to the odd part; Y ignores powers of 2). With a fixed
2-part one also gets "d+c in Pow" for constants c, and fixed-period conditions on d.
For 2^b(2^d+1) the odd prime factors are = 1 mod 2^{nu_2(d)+1}, so only nu_2(d) is visible.
Beyond rigid families (d in c*Pow) the factor classes of 2^d +- 1 are uncontrolled (d prime gives
"random" classes), so B sees exponents only through Pow-membership of differences and periods.
This is Semenov/Buechi-type information; it gives no exponent divisibility with a varying modulus.
**Route B gives no substitute for D_R x V.**

## 4. Route C: let the mark be an equality, not a divisibility
Idea: at a marked split, make y+P_a *equal* a structured multiple of D_r that lies in B, e.g.
2^c(2^{2R_r}-1) = 2^c D_r (2^{R_r}-1) (recognisable when c is fixed). Equality tests are exact, so
there are no accidental divisors. Fails: N has boundedly many binary terms, so an exact equation
N - P_t + P_a = (2-term number) holds for O(1) indices t, while a chain needs H+1 marks.
Making N longer destroys every structural test (bounded number of sums removes O(1) terms).

## 5. Route D: finite divisor family R' inside the first product
D_{R'} for finite R' is UP, so D_{R'} x V comes for free from the first product, and soundness
(Lemma miss-sound) does not depend on how marks are defined. But realization needs the run's primes
p, q_j in R', so it covers only runs of bounded length: a decidable restriction.
With a fixed modulus the mark set is periodic in v, and a periodic next-closed set carries no run.
**Varying moduli are unavoidable, and in a (1,k)-circuit they can only come from sums or structure.**

## 6. Status and the precise gap
**No proof of MC_{1,k}-hardness for any k.** Proved here: only the small observations in §§0–5
(the gcd reformulation in §1, the covering-system impossibility in §2, Route D's soundness
independence). Everything else is a recorded failure.

**Sufficient lemma (would finish the job with k = 2):** a (1,1)-constructible family containing
Pow, PP, Y_* and sets Y'_{sigma,b} (sigma = +-1, b in calB) such that for every shaped N and
split (t,y) with address v <= m_N:  y in Y'_{sigma,b} <=> Mark_sigma(N, v+b), where Mark is any
predicate that (i) is invariant under multiplying the address by units mod every active modulus
(Lemma shift) and (ii) can be prescribed on {1..m} by a CRT/Dirichlet choice of N (Lemma real).
Then Prop rules adds one sum and Lemma constr/select/real go through unchanged: (1,2).

**Why it is hard (barrier, informal):** a B-atom has one CRT-easy polarity ("has a divisor in a
UP class") and one hard polarity. In the paper the hard polarity of the mark test is supplied by
the sparse divisor family D_R (counting argument (iii)). In a (1,k)-circuit the hard polarity has to
be *structural*, and every available structure (sums of two squares, Fermat/cyclotomic factors,
norm forms x^2-2y^2) lives on numbers with O(1) binary terms or needs squares of a rich set.
On O(1)-term numbers, B plus sums sees exponents only Semenov-style, with no varying modulus.
Norm forms give a varying-modulus gcd test but bring back the non-square tail. Killing that tail
needs explicit small non-residues (pseudosquare problem), or fails outright by Route A's z = z_0 mod M obstruction.
Promising untried direction: Hieronymi–Schulz (N,+,2^N,3^N) undecidability. 3^N is in B,
but their proof uses full first-order logic. One would need to check that it fits the unary
sum/Boolean fragment, and whether it avoids Baker-type estimates.

## 7. Hieronymi–Schulz

**Citation (verified, arXiv API + Crossref).** P. Hieronymi, C. Schulz, *A strong version of Cobham's theorem*,
STOC 2022, pp. 1172–1179, doi:10.1145/3519935.3519958; arXiv:2110.11858 (v2, 2023-09-01);
journal version SIAM J. Comput. (STOC'22 special issue), doi:10.1137/22M1538065. Theorem B: FO(N,+,k^N,l^N)
is undecidable for multiplicatively independent k,l. (Source read: TeX at arxiv.org/e-print/2110.11858.)

### 7.1 The reduction (§3 of the paper)
* **Source problem:** halting of a TM on the empty tape, encoded via finite subsets of the grid N^2
  (Thomas' proof of undecidability of WMSO of the grid). Sentence phi_M := ∃(K1,K2,L1,L2)∈D theta_M.
* **Key definable relation:** lambda(y) = leading power of k (quantifier-free given k^N: z∈k^N ∧ z≤y<kz).
  S = {(x,y)∈k^N×l^N : lambda(y−lambda(y)) = x} (x = second-leading k-power of y), i.e. ∃z∈k^N (x<z ∧ z+x≤y<z+kx).
  S(x) := {y : (x,y)∈S} is finite for each x.
* **Genericity (Lemma pickoutvalues):** for every word r over {0..R} there are n and m_0<…<m_s with
  S(k^{n+i}) ∩ [l^{m_0}, l^{m_s}] = {l^{m_j} : r_j = i}. Proof: Kronecker density of k^N l^{-N} plus an
  elementary measure/interval argument (Lemmas 2.1–2.2).
* **Grid:** (K1,K2,L1,L2)∈D gives an R1×R2 grid. Columns are k-powers in (K1,K2] (successor ×k). Rows are
  S(K1)∩[L1,L2), with successor sigma_2(K1,L) = next element of S(K1). Cell (K,L) carries the colour
  c = #{L'∈S(K) : L<L'<sigma_2(K1,L)} (Theta_c). Bits of c<2^u give u sets (Omega_{u,v}).
* **Quantifier shape:** ∃^4 ∀K∀L [ … ∃L'∀L'' … ], and inside that sigma_2 (∀ "nothing in between") and
  Theta_c (∃ c witnesses, ∀ no more). About 5 alternations and Θ(2^u) variables, where u = |Q|+|Σ|.
  K1 occurs in nearly every atom. It ties together the row index L and the colour count via S(K) and S(K1).

### 7.2 Baker? **No.**
Baker appears only in the introduction, as motivation: Baker implies each S(x) is finite, and
2^a−3^b=m has bounded solutions. The proof uses only Kronecker density (log k/log l irrational) and a
Lebesgue-measure covering lemma. Nothing effective or Diophantine is needed.
Thus finiteness of S(x) is never used; it is only noted that there is no uniform bound.

### 7.3 What a (1,k)-circuit can express, as logic
* The only unbounded quantifier is the free nonemptiness test 0·X (paper §2). It is a *closed* ∃n ψ(n):
  X has no parameter besides n itself, so the result is TT(K)-shaped. Every sum split n = x + y has x,y ≤ n.
  Hence Σ1 sentences of the form ∃(witness) ∀≤(bounded) are fine *as to prefix*. HS's ∀K∈(K1,K2], ∀L∈[L1,L2) and
  the inner sigma_2/Theta quantifiers are all bounded by K2, L2. Alternation is free via complement; each quantifier costs one sum.
* **Laminarity (the real constraint).** After a split n = c·x + d·y + e, the value x is visible only in
  the subcircuit computing X. That subcircuit can test x by many unary B-predicates (Booleans share the node value)
  and split it again, but x can never meet a sibling y or a cousin z except through their partial sum.
  So a (1,k)-formula is ∃/∀ over ≤ k+1 pieces. Every atom is a *unary* B-predicate applied to a partial sum from a
  laminar (tree) family. There is no atom R(x,z) for two pieces that also occur in other atoms.
* One cannot pack tuples into one number to undo this. Separating x from z in n = x·2^M + z needs a varying
  2^M (×c is constant only) or digit extraction (lambda / V_2-type relations). B has neither: §0 and §6 explain that
  B sees exponents only through Pow, PP and fixed periods, and λ(n) = z is a binary relation.

### 7.4 Verdict on HS → MC_{1,k}: **does not transfer.**
Precise obstruction: every HS atom has the parameter K1 (and K, L, L') *shared across many atoms*. Examples are S(K1,L) and
S(K,L'); L1 ≤ L < L' < sigma_2(K1,L) ≤ L2; and Theta_c(K1,K,L), which ties three variables to a count. Even the
basic S(x,y) ≡ ∃z∈k^N (x<z ∧ z+x ≤ y < z+kx) uses z in two inequalities with two other pieces. That is non-laminar.
A second, lesser problem is that HS needs Θ(2^u) quantifiers to count colours c < 2^u. So the variable count grows with M,
and a fixed k needs a universal machine with input coding, which HS does not provide. Baker is not the issue.

### 7.5 Follow-ups (arXiv API, checked 2026-12-21)
* Karimov–Luca–Nieuwveld–Ouaknine–Worrell, arXiv:2407.05191: the **existential** fragment of
  FO(Z,<,+,α^N,β^N) is **decidable**. It uses Baker/Matveev bounds. Their §8 gives an undecidable 3-block (∃∀∃) fragment.
  So there is no Σ1-hard existential fragment to borrow.
* S. Reid, arXiv:2612.19489 (v3, Dec 2026; preprint, Lean-formalized, unrefereed): an **∃²∀⁷** fragment (2 ∃ β-powers,
  5 ∀ β-powers, 2 ∀ α-powers, quantifier-free Presburger matrix) is Σ1-complete, via two-counter machines.
  This is the best candidate: the variable count is constant (9) and the universal variables are bounded by det-guards (A ≤ αY' ≤ αY_s).
  Baker/Matveev **is** used here, for completeness only (Lemma baker, to avoid spurious tags).
  The matrix has the same defect, though. The atoms are linear (in)equalities that share Y_0, Y', A, C, D_1, D_2 among many terms, e.g.
  g=A−Y', C ≤ g < βC, r_q = g−C−Y_0β^{-3-q}, r_q < D_1 ≤ βr_q+1. That is not laminar, so it cannot be simulated with k sums.
* Nieuwveld, arXiv:2608.24410: the existential fragment of FO(Z,<,+,V_α,V_β) is decidable (coprime α, β). This is irrelevant to circuits.
* HS conclusion (§5): the existential fragment of FO(N,+,k^N,l^N) is "likely decidable". KLNOW confirmed this.

**Net.** Neither proof gives MC_{1,k}. The missing ingredient is the same one §6 names: a *binary* relation between two
quantified pieces, usable as an atom. In HS/Reid that relation is "z ≤ y < βz" with z reused. In the circuit, that relation is exactly what
the second product (or a sum whose summand is also tested elsewhere) would have to provide. A fix would need a single B-set
encoding {pair-code : pair in S}, e.g. {2^i + 3^j : 2^i = second-leading bit of 3^j}. No such divisor-type B-set is known, and it seems implausible.
