# R1147 — 原 projective 矩阵的完整高度与不等块的整除预算

**状态：已证明。** 本结论给同一个非零整数的双侧高度和已登记有限处因子的准确首阶；没有把局部下界当实际估值，也没有排除其它未计算的因子。主目标尚未完成。

# The full height and the ordinary lower bound for unequal positive projective blocks

Astra-rank2-Sha-68e7525a-20261206, 2026-12-06. Proven estimates for the projective matrix, with the remaining arithmetic gap specified below.

Let $B\equiv6\pmod {12}$ be fixed and positive. Take $r,e\ge1$, $s=r+e$, $1\le u\le Cs$, $N=u+s-1$, and $a=3^{B/2}$. Use the [original two sources, multiplier and ordinary estimate](../notes/2026-12-05-a-nonzero-projective-minor-retaining-the-central-four-digits-and-both-alternants.md)
$$
 R_n^\sharp=(1-7^{-Bn})^4 b_{-,Bn/6},\qquad P_n=-2(-64)^{Bn/6}b_{+,Bn/6}.
$$
The $r$ columns of the first block at $1\le i\le r$ are $R_n^\sharp (i^B)^{N-n}$. The $e$ columns of the second block at $1\le j\le e$ are $(-a)^nP_n(j^B)^{N-n}$. Rows run from $u$ to $N$. Write $\Delta_m=\prod_{1\le i<j\le m}(j^B-i^B)$.

There are explicit positive row clearings $L_n$ for which the determinant after clearing rows and dividing by $\Delta_r\Delta_e$ is a nonzero integer $Q$. Write $S=\sum_{n=u}^N n=us+s(s-1)/2$. Uniformly in $r,e,u$ as above,
$$
 \log |Q|=\big((B/2)S+Bre\big)\log s+O_{B,C}(s^2).                                      \tag{1}
$$
On the same integer the ordinary packet differences, after the two alternants have been removed, contribute a proved lower-bound term of size
$$
 C_Bre\log s+O_{B,C}(s^2),\qquad
 C_B=\sum_{b\mid B}\frac{\varphi(b)}{\varphi(\operatorname{lcm}(3,b))}.
                                                                                              \tag{2}
$$
The true whole-primary assumption at all sufficiently large split places increases the stated central lower bound by $2C_Bs\log s+O_{B,C}(s)$. The height minus those stated lower-bound terms is therefore
$$
 \left((B/2)S+(B-C_B)re\right)\log s+O_{B,C}(s^2).                                        \tag{3}
$$
Formula (3) compares a two-sided height estimate with an explicitly evaluated lower bound. The actual valuations of $Q$ may have additional factors, including at the same split primes.

## The row lattice and both alternants

Fix a finite set $F$ including bad primes, the previously excluded fixed primes, and $2,3,7,17$. At every good split $q\notin F$ take $v_q(L_n)=v_q((Bn)!)$. At good inert $q\notin F$ take $v_q(L_n)=\sum_{l\ge2}\lfloor Bn/q^l\rfloor$. At $q\in F$ take $v_q(L_n)=c_q n$ for a sufficiently large fixed integer $c_q$. These prescriptions define a positive integer.

Indeed, at an unexcluded prime the two raw derivatives are integral. At an inert prime the Hasse scalar vanishes, so $D_E^q/q$ preserves the integral formal ring at the origin. Iterating gives at least $\lfloor Bn/q\rfloor$ factors of $q$ in each raw derivative, precisely the first Legendre term being removed here. The argument applies to each rational function on its own elliptic curve. At fixed exceptional primes use an integral rescaling of a local parameter and the derivation on that disk as in the [positive Gram estimate](../notes/2026-12-05-a-positive-gram-integer-for-the-five-original-hankel-rows.md), enlarging $c_q$ for the displayed scalar factors including the powers of $7$. In the local-parameter estimate one can take $D_E^k g(O)$ integral after multiplication by $q^{c(k+1)}$ for a fixed $c$; $v_q(k!)=O_q(k)$ gives the asserted Taylor bound. Thus every row-cleared coefficient is an integer, even before specializing the column variables. Alternation in the independent variables of each block gives exact polynomial divisibility by both Vandermondes. This proves integrality of $Q$.

At every good split place the change from the former full factorial to $L_n$ multiplies the row by a $q$-unit. One can apply the former packet argument to the full-factorial matrix at that place, then multiply its determinant by the product of these units. No packet differences of the changed row units are required.

The inert part costs $O_B(n)$ in logarithm since $\sum_{q,l\ge2}\log(q)/q^l<\infty$. The exceptional part also costs $O_B(n)$. Legendre's formula and the prime number theorem in the two fixed classes modulo three give
$$
 \log L_n=\tfrac12 Bn\log(2n)+O_B(n).
$$
Here the floor errors at the first prime level cost $O(Bn)$ by Chebyshev, and all higher levels contribute $O(Bn)$. Each $n\log(2n)=n\log s+O_C(s)$ for $1\le n\le(C+1)s$. Thus $\sum\log L_n=(B/2)S\log s+O_{B,C}(s^2)$.

## Absolute size of this integer

Write $\rho_n=P_n/R_n^\sharp$. The positive Euler quotient gives $\rho_n>0$ and $\log(\rho_n\sqrt3)=O_B(\vartheta^n)$ for some $\vartheta<1$. Its swap for $1/\sqrt3$ in the Laplace expansion changes every term by a relative factor between $\exp(-K_B\vartheta^u)$ and $\exp(K_B\vartheta^u)$. The proof of equal signs for consecutive rows works for any chosen number $e$ of negative-sign columns. All terms are nonzero before the swap, so these bounds apply to the total. Evaluating the comparison Vandermonde on $1/i^B,-a/j^B$ exactly as in the [equal-block comparison](../notes/2026-12-05-the-exact-archimedean-comparison-for-the-positive-projective-minor.md) gives
$$
 |Q|=\exp(O_B(\vartheta^u))\,3^{-e/2}
      a^{eu+e(e-1)/2}\prod_{n=u}^{N}|L_nR_n^\sharp|
      \prod_{i\le r,j\le e}(j^B+a i^B).
$$
For example, an original $i^B$ in the first block has denominator exponent $u+(r-1)+e=N$, which cancels its clearing. The second block gives $u+(e-1)+r=N$.

The [critical Hecke formula](../notes/2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) gives $\log |R_n^\sharp|=O_B(n+1)$ on both sides. Indeed its $L$-factor tends to one by absolute convergence after an initial shift and is nonzero at the finitely many initial indices; the explicit period and conductor supply a fixed exponential. Each real cross factor is between fixed multiples of $\max(i,j)^B$. If $r\ge e$, then
$$
 re\log r-O(re+e\log(2r))\le e\log(r!)\le\sum_{i,j}\log\max(i,j)\le re\log r,
$$
and $\log r=\log s+O(1)$. Interchanging $r,e$ covers the other case. The remaining scalars have logarithm $O_{B,C}(s^2)$. This proves (1).

## Computing the guaranteed finite part

For $q\le s$ split outside $F$, write $g=\gcd(B,q-1)$, $h=(q-1)/g$. In each packet of $M$ rows use the same nested intervals and bounds $b_k$ from the original single-prime estimate. They depend only on the rows, and $b_k\le k$. From that estimate and $\sum_{\rm packets}\binom{M}{2}=s^2/(2h)+O(s)$ one gets
$$
 \sum b_k=s^2/(2h)+O_B(s+s^2/h^2).
$$
In a block of $m$ columns denote the numbers of labels in the classes of $i^B\bmod q$ by $m_c$. There are $h$ nonzero power classes; for each such class $m_c=gm/q+O_B(1)$, and $m_0=m/q+O(1)$. Thus
$$
 \sum_c\binom{m_c}{2}=\frac{g m^2}{2q}+O_B(m^2/q^2+m+q).
$$
A divided-difference column of order $j$ removes at most $j$ units of row divisibility; the two blocks contribute the last expression separately for $m=r,e$. Both full specialized alternants have already been divided out in $Q$. Consequently the guaranteed noncentral term at $q$ is the positive part of $\sum b_k-\sum_{m=r,e}\sum_c\binom{m_c}{2}$, equal to
$$
 \frac{g re}{q-1}+O_B(s^2/q^2+s+q).
$$
The positive-part operation preserves this error bound since its principal term is nonnegative. Sum with weight $\log q$. The errors cost $O_B(s^2)$, and $\sum_{q\le s,\,\mathrm{split}}g\log q/(q-1)=C_B\log s+O_B(1)$ by fixed progressions. This yields (2); it evaluates the formula for the guaranteed factor, rather than the valuation of $Q$ itself. The central rows and their prior division by $((1+q)^{Bn}-1)^t$ are unaltered by the block sizes. The same count gives $tC_Bs\log s+O_{B,C}(s)$ for $t=2,4$. Removing any fixed finite number of successful primes under a finiteness counterhypothesis costs only $O_{B,C}(s)$ in this central count. This proves (3).

For the balanced original $r=e=s/2$, $u=1$, the coefficient in (3) is $9/4$ at $B=6$ and $27/2$ at $B=30$. In every admissible $B$, $C_B\le B/2$ since $g\le B$ and the split primes have density one half in the weighted sum. Even taking $\min(r,e)=o(s)$ and $u=1$ leaves $B/4$ in the coefficient of $s^2\log s$. Within this choice of labels, clearings and finite-place estimates the smallest such coefficient is $3/2$, attainable at $B=6$ with one block fixed. This identifies what uncomputed finite factors, or a different lattice, would have to supply to compare on the $s\log s$ scale.
