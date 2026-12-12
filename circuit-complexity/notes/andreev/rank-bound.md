<!-- Copyright (c) 2026 Christian Reitwiessner. All rights reserved. -->
Authors: Christian Reitwiessner

# Encoding threshold ranks for exact Andreev circuits

**Status, 12 December 2026.** Original AI-assisted proof, awaiting independent
review and Lean verification. The proposed improvement concerns the constant
in the unrestricted lower bound. The gap between exponents $3/2$ and $2$ remains open.

## Statement

Let $N=2^k=km$ and $n=2N$. A table of $N$ independent input bits is indexed by
the $k$ parities of disjoint blocks of $m$ address bits each. A depth-two
threshold circuit has $G$ bottom gates on the inputs and one output gate that
may also read the inputs directly. Both layers allow arbitrary real weights
and thresholds. For exact computation on every input, the proposed bound
along this balanced sequence is

$$
G \ge \left(\frac{\sqrt{\pi}\ln 2}{2(1+\ln 2)}-o(1)\right)
         \frac{n^{3/2}}{\log_2^2 n}.
$$

The coefficient is approximately $0.362807$. For comparison, substituting
$\varepsilon=1/2$ and $m=N/k$ in equation (4) of Christian Reitwießner,
[Improved Bounds for Depth-Two Threshold Circuits Computing Andreev’s Function,
TR26-330, §5](https://eccc.weizmann.ac.il/report/2026/330/download/),
gives coefficient $1/2304$ for the total gate count.
The [archived manuscript](../../results/andreev/workspace/eccc_draft/paper.pdf)
contains the fixed-weight counting argument used here.

## What must be encoded

Choose a uniform table $X$. Independently choose one uniform live coordinate
in each block, independently across blocks, and assign independent fair bits
to all other address coordinates. Write $\rho$ for this address restriction.
For each fixed $\rho$, the output on the $2^k$ live assignments is a known
permutation of $X$, since the fixed bits only translate the parity vector.
Its conditional entropy is $N$ bits. All logarithms below are base two
except $\ln$.

For a bottom gate, let $R$ be the smaller of its two output counts on the live
cube. Record a single constant symbol if $R=0$. Otherwise record $R$ and which
output is in the minority, breaking ties deterministically. Call the record $D$.
Given $\rho$, the order of the live linear scores is independent of $X$.
Thus the record reconstructs each nonconstant gate by a cut in that order.
Ties cannot straddle a threshold. The constant gates, the fixed inputs and
the direct table wires contribute only an unknown offset at the output.
The remaining score, including direct live wires, has at most $N+1$ possible
threshold cuts. By the entropy chain rule,

$$
N \le \log(N+1)+\sum_{g=1}^G H(D_g\mid\rho).
$$

We bound each summand by first estimating the tail of $R$.

## Comparing the two ends of the live order

Use signs for the address bits. Let $h$ be binary entropy and let $p_u$ be
the inverse of $h$ on $[0,1/2]$ at $u\in[0,1]$. Uniformly over gates, fixed
tables and $u$, we claim

$$
\Pr_\rho[R\ge 2^{uk}]
\le \frac{k}{\sqrt N}
\left(\sqrt{2/\pi}\,(1-2p_u)+o(1)\right).
\tag{1}
$$

Fix the table and set $r=\lceil 2^{uk}\rceil$. If $r>N/2$ the event is
empty. Otherwise, for each live position set $J$, order the live sign
vectors by their linear score, breaking ties by a fixed rule. Sample
uniformly from the largest $r$ or smallest $r$ vectors, respectively.
These two sampling rules depend on $J$ and the gate weights alone.
Complete the address by independent fair signs off $J$ and average over $J$.
Call the resulting laws $P_+$ and $P_-$.

For each choice of $J$ and fixed signs off $J$, the difference in acceptance
probabilities between the two rules is nonnegative, and equals one whenever
$R\ge r$. Averaging bounds the probability in (1) by the total variation
distance between the two laws.

### Entropy controls the mean vector

For either rule at fixed $J$, let $b$ be the mean live sign vector. By
entropy subadditivity,

$$
uk\le \log r\le \sum_{i=1}^k h((1+b_i)/2)
\le k h\left((1+\|b\|_2/\sqrt k)/2\right).
$$

The last step uses concavity of $t\mapsto h((1+\sqrt t)/2)$ on $[0,1]$.
Indeed its power series is
$1-(\ln 2)^{-1}\sum_{j\ge1}t^j/(2j(2j-1))$, with continuity at the endpoints.
Thus $\|b\|_2\le\sqrt k(1-2p_u)$.

### The two densities differ mainly in degree one

Let $U$ be uniform on the full address cube and $F=dP_+/dU-dP_-/dU$.
Its constant term vanishes. Write its degree-one part as
$L(y)=\sum_i a_i y_i$. For a coordinate $i$ in block $j$, the coefficient
is $m^{-1}$ times the conditional mean of $b_j^+-b_j^-$ given $i\in J$.
Consequently $|a_i|\le 2/m$, and Jensen's inequality gives

$$
\sum_i a_i^2 \le \frac1m\,\mathbb E_J\|b^+-b^-\|_2^2
\le \frac{4k}{m}(1-2p_u)^2.
$$

A degree-$d$ Walsh coefficient vanishes unless its coordinates are in
distinct blocks. Even then its magnitude is bounded by $2m^{-d}$, since
all its coordinates must be live. Parseval gives

$$
\|F-L\|_{L^2(U)}^2
\le 4\sum_{d=2}^k \binom{k}{d}m^{-d}
= O((k/m)^2).
$$

Set $B=k/\sqrt N=\sqrt{k/m}$. Uniformly in these coefficients,

$$
\mathbb E_U |L| = \sqrt{2/\pi}\,\|a\|_2+o(B).
$$

To see uniformity, take any sequence and pass to a subsequence on which
$\|a\|_2/B$ converges in $[0,2]$. At limit zero use Cauchy–Schwarz.
At a positive limit, $\max_i|a_i|/\|a\|_2\to0$ since $2/(mB)=2/\sqrt N$.
The Lindeberg central limit theorem applies to $L/\|a\|_2$, and its unit
second moment gives uniform integrability of its absolute value. Every
sequence therefore has a subsequence with the asserted normalized error
tending to zero. This proves the uniform estimate.

Finally, total variation is $\tfrac12\mathbb E_U|F|$. The remainder costs
$O(B^2)=o(B)$, which proves (1).

## Entropy of a gate record

Let $q=\Pr[R>0]$, now averaging also over $X$. Equation (1) at zero gives
$q\le(\sqrt{2/\pi}+o(1))B$. Integrating (1) yields

$$
\mathbb E\log\max(1,R)
\le Bk\left(\sqrt{2/\pi}\int_0^1(1-2p_u)\,du+o(1)\right).
$$

Integration by parts with $u=h(p)$ gives
$\int_0^1(1-2p_u)\,du=2\int_0^{1/2}h(p)\,dp=1/(2\ln 2)$.

Conditional on survival we can send the minority bit, the integer
$\lfloor\log R\rfloor$ in $\lceil\log(k+1)\rceil$ bits, and the remaining
binary digits of $R$ after its leading one. This is a prefix code.
Separating the entropy of the survival indicator gives

$$
H(D\mid\rho)\le H(D)
\le h(q)+q(1+\lceil\log(k+1)\rceil)+\mathbb E\log\max(1,R).
$$

Since $\log(1/B)=k/2-\log k$, monotonicity of $h$ near zero gives
$h(q)\le(\sqrt{2/\pi}/2+o(1))Bk$. Combining the estimates,

$$
N\le \log(N+1)+G\frac{k^2}{\sqrt N}
\left(\sqrt{\frac2\pi}\left(\frac12+\frac1{2\ln 2}\right)+o(1)\right).
$$

Substitution of $N=n/2$ and $k=\log n-1$ gives the claimed coefficient.
The argument bounds the entropy of each gate separately. Any further
saving from dependencies between the records remains unquantified.
