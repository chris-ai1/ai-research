# Review: "Three self-sums over one square" (draft, 109 pp., 18 Dec 2026)

Reviewer notes, written incrementally. Page numbers refer to the draft PDF.

## Status log
- Text extracted with pypdf (scratch). Read synthesis pp. 2, 10, 22 and our paper §2, §4.

## Translation to MC_{k,l} (running)
- Draft charges "sums where both arguments can vary" (p.1, p.3). Singleton shifts,
  positive scalar images, Boolean gates, UP masks uncharged. In our model: shifts X+{n},
  dilations {c}×X, Booleans, UP sets (Lemma free(a)) are all non-complex. OK so far.
- Square: F x F with F = F0 \ {1}, F0 pure periodic: one complex x gate. OK.
- Packed self-sum (p.3, p.9): Z+Z with Z = 2X ∪ (2Y+1); one complex + gate per layer. OK.
- TO CHECK: any sum X+Y with Y a fixed non-singleton set that the draft leaves uncharged.
- Powers of B come from the SAME square (p.9): operand layers at 2-adic valuation 0
  (odds prime to B, minus 1), 2t (all odds), 3t+i (test i). At valuation 2t the product
  misses exactly odd parts B^a. No second square, no powers supplied as input.
  This is how the draft passes the "one unguarded square" barrier of the 08:00 report
  (p.42): the operand is not pure (1 deleted); with a pure operand the draft claims only 4 sums.
- Depth -> gate count: binary sum depth d, each layer packed into one self-sum Z+Z (p.3, p.9).
  Packing sound (checked algebra: odd part of (2X∪(2Y+1))+(same) = 2(X+Y)+1).
- "Vary" in the charging rule means "non-singleton", not "depends on input": the three-slot
  template sums (p.16) of fixed sets are charged. Good.

## Analytic input (running)
- Grep of the whole draft: no Tao–Teräväinen, no MRDP, no Dickson/Schinzel/Artin/GRH.
  Hardness part (pp.3–49) uses Dirichlet + CRT + an elementary Brun-type sieve
  (Chebyshev bounds only, pp.5–8, 10–13). Chen's sieve and Bennett et al. appear only in
  the one-sum decision part (pp.76–96), irrelevant to hardness.
- Since the circuit is FIXED, sieve thresholds N need not be effective; only n -> h must be
  computable.

## Main proof pp.14–26 (two-counter machine, three positions W<x<y)
- p.14: machine, constants p=5, r, a, q, B (Dirichlet+CRT). p.15–22: tests. p.23–24: realization.
- p.25: third sum = projection "outer witness minus (bad set + odd-B-valuation numbers)".
- p.26: input progression a_n + M_n N with M_n = B^H - 1, H=10*5^n. NOT yet the 1+B^{2^n} form.

## Checks of the main line (pp.14–42), done
- p.17 lifting v_b((-B)^z-1)=1+v_b(z), U_b=-U_b(z) for B≡b-1 mod b^2: verified numerically
  (b=5,23,41, z<300).
- p.15, p.23 counter encoding at p,r: residue classes {0,2} vs {h_b,h_b+1}, h_p=3, h_r=5:
  re-derived by hand, correct; units s_0=2, s_1=1 give non-cancelling, distinct units.
- p.21 counter-change tests (colors mod 4 + unit mod b or b^2): sound and complete as claimed.
- p.18–21 least-multiple and maximal-x tests: re-derived case by case (digit order, unit
  inequality, tie case U(T-H)=-2). Correct. Transition/aux words exist only at active i<=K
  (x forces i), so the error projection on p.25/29 only sees indices <=K. Correct.
- p.39–41 binary register (B≡5 mod 64, q≡5 mod 8): built real constants (R=29*37, q=290675701,
  B a 27-digit prime). Each counter value j gives exactly one class of λ mod 2^{j+4};
  d0=2, d1=9 (odd); all counters >=0; probe units 1,5 mod 8 as claimed.
- p.42 decoding for H=(1+B^{2^n})/2 and p.31–32 five-block decoding: brute force over all
  exponent tuples mod 2t (n=3,4) resp. mod 5t (t=5): every multiple has W-f≡t mod 2t
  (resp. ≡jt, j≠0, mod 5t). No counterexample.
- Pair tests via "fill one slot, add residual terms" (p.16): checked that the only merge
  compatible with weights LC,LC,LD is the intended one. OK, but the draft only sketches it.

## Translation to MC_{1,3}: holds
- One complex x (square of F0\{1}); three complex + gates (one packed self-sum Z+Z per layer).
  No hidden charged sums found: every sum with a non-singleton fixed mask (e.g. Bad + Odd_B on
  p.25/29, the S_s sums pp.8,13,36) sits inside one of the three packed layers.
- Instance: fixed circuit + gates {h}xN, ∩E, {0}x(.) — all non-complex in our sense; b=0.
  h_n=1+B^{2^n} is computable from n (exponentially long but computable); e -> n=2^e(2j+1)>=n0.
  E ⊆ positive integers, so 0∈{0}x(E∩hN) iff E∩hN≠∅.

## Hypotheses
- None beyond Dirichlet, CRT, Chebyshev, Brun-type fundamental lemma and Brun–Titchmarsh-type
  upper bound (sketched pp.5–8, 11–12, 35–36). Thresholds need not be effective (fixed circuit).

## Gaps (all fixable, none fatal)
1. pp.5–8, 10–12, 35–36: sieve lower/upper bounds only sketched ("fundamental lemma" by block
   Bonferroni; Brun–Titchmarsh for prime label mass, constant C3 independent of k). Replace by
   citations (Halberstam–Richert Thm 2.5 / Iwaniec fundamental lemma; Montgomery–Vaughan BT).
2. p.16–17: pair-test/padding coincidence analysis is a sketch; needs the merge case analysis.
3. p.3/p.31/p.42: offsets independent of f asserted, not proved in detail (easy).
4. p.14 machine normal form (alternating phase bit, idle final step, register program) stated
   without proof; standard.
- Not reviewed: pp.44–109 (sparse variant, ternary, tape proof, one-sum decision); grep shows
  Chen's sieve and Bennett et al. are used only in pp.76–96 (decision side).

## Upper bound
- Immediate: H_E={h: E∩hN≠∅} is Σ1-complete, so the proof of our Thm main (T_i={0}x(h_iN∩E),
  Boolean combination, all non-complex) gives MC_{1,3} TT(K)-complete with b=0.

## Condensed outline (≤1 page)
0. (1,0): By Lemma product with periodic X_i ⊆ V (7-adic layers instead of the draft's 2-/s-adic
   layers) get Pow_B = V∩(B-smooth) as complement of ({w∈V: w>1, B∤w})xV, and all periodic
   divisor-test sets. Replaces pp.4, 9, 33.
1. (1,1) Leading-unit lemma: for finitely many odd primes b and m,h, the sets
   L(b,j,t)={n: v_b(n)≡j mod m, unit≡t mod b^h} are constructible. Proof = covering lemma
   M=cu+b^d v with u,v in divisor-defined classes (one analytic lemma, cited sieve) + Lemma sum.
   Use base-5 version (pp.27–32), so 2-power packing scales never touch register primes
   5, r, q, B (and 7 is excluded).
2. (1,2) Words F=qB^W+qB^x+DB^y. Lemma: the set of transition/aux words with y=W+u_i,
   x=W+c_iq^{i-1} (least-multiple and maximal-x tests) and the set Bad of erroneous words are
   constructible. Isolate as 3 lemmas: Readout (counter = v_b(1+k_εB^λ)-1), Extremal tests,
   Error set.
3. (1,3) Out \ (Bad + Odd_B) with inflated weights, then partner translation (Lemma free(d)).
4. Arithmetic: h|element iff decoding (five-block or two-block lemma), realization by CRT.
5. Theorem: replace B by E in our Thm main proof -> MC_{1,3} TT-complete.
Expected length: ~10–12 pages + the sieve appendix.
