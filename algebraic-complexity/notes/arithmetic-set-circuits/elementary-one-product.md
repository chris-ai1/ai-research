# A quadratic construction for one product, with an unresolved tail

**Status.** I do not have a proof of undecidability. The positive part is an exact finite interpolation lemma with a growing range of offsets. It realizes every bit pattern on a finite grid and enforces zero at every other tested point, including off-grid points. The bit uses a single sum. Its offset bound depends on the witness, and I cannot remove the bound. I give the remaining condition for a three-sum reduction below.

The construction uses CRT, quadratic reciprocity and the qualitative [Dirichlet theorem on primes in arithmetic progressions](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec18.pdf#page=1). The latter is a substantial standard theorem. No quantitative progression theorem, prime tuples or lower-bound sieve is used. The basic grid and guard are adapted from Note XXV, H2 and H9–H12.

## The sets and the finite statement

Choose an integer g divisible by 8, write e = g/2, and put

    P = 2^g,  Q = 3^g,  X = {P^i Q^j : i,j ≥ 0},
    Z = {2^(1+ei) 3^(ej) : i,j ≥ 0},
    V = {n ≥ 1 : every odd prime p dividing n has (2/p) = +1}.

Here (2/p) is the Legendre symbol. Call an odd prime with (2/p) = −1 inert. The full bit at address s is

    B_N(s) = [N − 2s ∈ W],       W = V + 4Z.

Negative arguments give zero. In the finite statement write B_N(s;H) for the same test with z ∈ Z restricted to z ≤ H.

**Finite interpolation.** For any integer B ≥ 1 and any subset F of X ∩ [1,B], there are arbitrarily large U ∈ Z and, for each such chosen U, arbitrarily large T with N = T² − 2U² such that

    B_N(s; U^(9/8)) = [s ∈ F]      for every integer 1 ≤ s ≤ B.

In fact the successful offsets in this window are exactly z = U√s for s ∈ F. The exponent 9/8 is inessential. The addresses can include the entire finite inspection set, with no density hypothesis. In the unrestricted test the positive bits remain positive.

### Step 1. Private primes for all the unwanted grid squares

For d with d² ∈ X ∩ [1,B] write d = 2^i 3^j with both i,j multiples of e. For each d with d² outside F choose a separate prime p_d > B + 11, congruent to 3 modulo 8, such that the odd parts of the p_d − 1 are pairwise coprime and coprime to e. At each step impose p_d ≡ −1 modulo every odd prime dividing e or a previous p_d − 1, and apply Dirichlet. Each p_d is inert and p_d − 1 has 2-valuation one.

Choose h,k by simultaneous CRT, imposing h ≡ 1 and k ≡ 0 modulo e and, for each d,

    h ≡ i + (p_d − 1)/2   mod (p_d − 1),
    k ≡ j                  mod (p_d − 1).

The parities agree and there are no other common factors between moduli. Take h,k large positive, with h log 2 and k log 3 differing by a bounded amount, by rounding within their fixed progressions. Thus U = 2^h 3^k belongs to Z and both 2^h and 3^k exceed U^(2/5) for sufficiently large U. Euler's criterion gives U ≡ −d modulo p_d. In particular p_d divides no U+d' for a different grid root d' in the window. We will require T ≡ 0 modulo p_d.

### Step 2. A square cannot come from an accidental offset in the window

For s ≤ B and z ∈ Z with z ≤ U^(9/8) put D = U² + s + 2z. If D = (U+d)², then d ≥ 1 and

    2z = 2Ud + d² − s,        d ≤ (B + 2U^(9/8))/(2U) ≤ 2U^(1/8).

Thus z ≥ U/2 once U is large. One of the 2-part and 3-part of z is at least √(U/2). The same prime power in U is at least U^(2/5), so gcd(U,z) ≥ U^(2/5). This divides d² − s, whose absolute value is at most 4U^(1/4) + B. Hence d² = s and z = Ud. Since U and z are in Z, the integral quotient d has both exponents multiples of e, giving s ∈ X. Conversely each grid square in the window has precisely this square-producing offset, since U√B ≤ U^(9/8) for large U.

The use of a common U is helpful here. It allows a single smooth summand z to supply the linear term in the completed square, with no diagonal equality test in the circuit.

### Step 3. Simultaneous exclusions and automatic successes

For a nonsquare D from Step 2 there are infinitely many inert primes p with (D/p) = −1. Indeed, if the squarefree part is 2 this holds at every inert prime away from D. Otherwise choose a residue 3 modulo 8, and prescribe the Legendre symbols of p modulo the odd primes in the squarefree part. By reciprocity one can choose the sign at one such prime to make (D/p) = −1. Apply Dirichlet to the combined unit residue. Choose a fresh such p for every nonsquare pair (s,z), avoiding 11, the p_d, and all prime factors of all U+d' with (d')² ∈ F. Impose T² ≡ 2D modulo p by choosing either root.

At all inert prime factors of the desired U+d' impose T ≡ 1. Step 1 ensures there is no conflict. Take T arbitrarily large in the joint CRT class, so all tested quantities are positive. The quantity tested for membership in V is

    N − 2s − 4z = T² − 2D.

The new primes exclude every nonsquare pair. At a square D = (U+d)² an inert prime divides this quantity exactly when it divides both T and U+d, by quadratic nonresiduosity. Step 1 excludes the unwanted squares and the last congruences protect all requested ones. This proves the finite statement.

## Why one bit suffices for a three-sum reduction

Here is a precise sufficient extension, using the same fixed W throughout. The following arithmetic condition is **open in this argument**. It only needs to hold for sets F encoding accepting diagrams.

Choose m bits sufficient for a finite tile alphabet including absence, coded by zero. Choose g = 8l for a prime l > 3 sufficiently large that 2^(g−5) > 10m+10 and 1 + log_3(2m) < g. Set

    R = {P^t : 1 ≤ t < 2m} ∪ {Q P^t : 0 ≤ t < m},
    S = X ∪ ⋃_{r ∈ R} (X + (r−1)X).

**Sufficient condition.** For every finite F ⊂ X encoding a desired diagram, there is an N with B_N(s) = [s ∈ F] at every s ∈ S. For a route through the finite lemma one could take B containing F and require additionally that no (s,z) with s ∈ S outside F, z ∈ Z, 2s+4z < N and either s > B or z > U^(9/8) gives T² − 2(U²+s+2z) ∈ V.

### Rigidity including mixed directions

For x,y,w ∈ X and r ∈ R,

    x + (r−1)w = y   implies   x = w and y = rx.

For r = P^t the 3-valuation of r−1 is 1+ν₃(t), strictly between 0 and g. Thus x and y must have equal 3-valuations by taking valuations of y−x. Write y/x = P^b with b ≥ 1. Then w/x = (P^b−1)/(P^t−1) is 3 raised to an integer exponent, and its 3-valuation is ν₃(b)−ν₃(t). If b > t the ratio exceeds P^(b−t) and is at most b. This is impossible for b > t since P > t+1 and P^u ≥ P u for u ≥ 1. For t > b invert the ratio. The direction Q follows by the same reasoning with ν₂(Q−1)=5, and the valuation formula ν₂(Q^b−1)=5+ν₂(b). These formulas follow by lifting the exponent.

For r = P^t Q with t ≥ 1, divide x,w,y by gcd(x,w). The normalized x,w are coprime members of X, and r−1 is prime to 6. If the valuations of x,w differ at both primes, y is a unit at both, hence 1, which is impossible. If x=w the claim follows. Otherwise exactly one prime p has differing valuations, and the normalized x,w are 1 and p^(ga) in some order, a ≥ 1. Then y = q^(gb) for the other prime q and some b ≥ 1. When w=1, reducing modulo 3 for p=3 or modulo 4 for p=2 gives 1 ≡ −1, impossible. When x=1 we get

    q^(gb) − 1 = (r−1)p^(ga).

Taking valuations gives ga ≤ 5 + log₂ b since ν_p(q^g−1) is 1 or 5. But y ≤ r p^(ga) gives b ≤ 2(t+1+a), contradicting b ≥ 2^(ga−5) by the choice of g. This proves the claim.

### Reading a tile and its two successors

Forbid N in 2(S ∖ X) + W. At each split N = 2x + y with x ∈ X and y ≥ 0, the test

    y ∈ W + 2(r−1)X

then reads precisely B_N(rx). Indeed a hit comes from an active x+(r−1)w ∈ S, which the guard places in X, and rigidity forces w=x. The reverse implication uses w=x. Read the current bit directly in W.

Use macro positions x = P^(mi)Q^j. The m bits at P^t x, 0 ≤ t < m, specify a tile. The same tests at P^(m+t)x and QP^t x give the next time and next tape tile. These are all direct readings from y. Macro positions beyond N/2 automatically have three absent tiles.

For clarity, use a fixed deterministic universal one-tape machine with a left end, a unary input, and a head on the delimiter following the input. Require the root present. Each occupied tile stores a centered triple of tape letters including possible head, left and right walls and exterior padding, initial and halting row flags, and a finite automaton state verifying the row word. Require the initial flag exactly at time zero. From absence require absence to the right and below. Start the automaton at column zero with a left wall, match overlapping triples, flags and automaton steps horizontally, and require a right wall with an accepting state followed by absence. Every non-right-wall tile must have an occupied right neighbor. The regular row conditions require walls at the ends, exactly one head, halting flag agreeing with its state and the correct initial word form. On the initial row require the delimiter at the specified column n+1 by testing x = Q^(n+1), with column zero the left wall. This uses the varying circuit permitted by uniform membership. Vertically require disappearance after halting and otherwise the prescribed next central letter and fixed walls, rejecting attempted exits. Finite support forces a complete finite run ending in a halt. Conversely the sufficient condition realizes any finite halting run with enough tape columns.

### Gate accounting

All UP sets are free with singleton numeric leaves. Pack UP products inside the positive numbers prime to 11 by tagging each operand with 11 raised to a distinct power of 3 and taking one set square. The output valuation identifies an unordered pair, and constant dilations align the slices. This works since 11 is inert and excluded from V and from all smooth sets used here. On the 11-free domain exclude products of an arbitrary element with an odd divisor congruent to 3 or 5 modulo 8 to get V. The character (2/·) is multiplicative, so such a divisor exists exactly when there is an inert prime factor. For smoothness exclude a divisor greater than one prime to 6. On smooth inputs the split into a factor prime to 3 and an odd factor is unique. Test the separate exponents modulo any required fixed period f by the residue of the pure power of p modulo p^f−1. This gives X, Z and the macro positions.

Layer one forms W and the components of S. Layer two forms all the readings. Layer three forms the guard and each error set by splitting on left and right truth vectors, taking the sums of violating pairs of classes. The paper's tagging lemma packs parallel sums within each layer. Boolean operations, constant shifts and dilations are free at a common encoding scale. A final product with the input 0 tests nonemptiness of the encoded passing set at query 0. No second essential product is used. This is a conditional reduction for uniform membership. A separate fixed-circuit noncoverage result on a varying progression would also immediately give uniform membership by intersecting the progression with the complement and testing nonemptiness.

## What is missing

The offset window is a mathematical restriction in the lemma. The proposed fixed circuit sees every z with 4z < N−2s. The CRT step gives unbounded T and supplies no useful upper bound relative to U. Enlarging B before choosing U and T repeats the same problem. Even a single extra bit off the grid may trip the guard, and a distant grid bit can violate an absence rule. This is why finite interpolation by itself has no undecidability consequence here.

Two tempting shortcuts fail. Dividing by an inert prime detects a common factor of T and the square root, so for the unshifted squares with roots supported on 2 and 3 it cannot separate arbitrary cells. The shift U fixes that problem. Also, at an inert prime the valuation of a nonzero T²−2L² is exactly twice the minimum of the two valuations, even in the equal case. Thus parity at this prime alone cannot distinguish which argument is larger in valuation. At a ramified prime the inert-prime equivalence used to protect the successful pairs is unavailable. I have no suitable uniform cutoff or other argument eliminating the tail.
