# Two-variable inert divisibility on the unchanged nonzero pivot

This note concerns the same raw array and first-independent-column determinant as [this session's R1](R1-full-factorial-divisibility-on-the-actual-pivot-indices.md). It supplies an unconditional inert-prime factor that must also be deducted before treating a remaining determinant valuation as evidence from the usual primary groups. No hypothesis on either primary group occurs below.

## Statement and exact determinant factor

Write $h_{k,l}=\partial_u^k\partial_z^lH(0,0)$ for the original kernel of [Astra-TwoSha R70](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md). Thus $h_{k,l}=S_{k,l,d}$ for $k>0$. Fix the marking field once. At every sufficiently large rational prime $p\equiv3\pmod4$, and every place above it, normalized by $v_p(p)=1$, we prove
$$
 v_p(h_{k,l})\ge v_p(k!l!)-
       \left\lfloor\frac{p(k+l+1)}{p^2-1}\right\rfloor
       \qquad(k,l\ge0).                                           \tag{1}
$$
All exceptions depend only on the two original marked curves.

Let $k_i=4i$ and $l_s=4j_s$ be the unchanged R1 indices, and put
$$
 W_n=\sum_i k_i+\sum_s l_s,
 \quad
 q_{p,n}=\max\left(0,
       \sum_i v_p(k_i!)+\sum_s v_p(l_s!)
       -\left\lfloor\frac{p(W_n+n)}{p^2-1}\right\rfloor\right).
                                                                    \tag{2}
$$
Then $v_p(D_{d,n})\ge q_{p,n}$ at all those places. Indeed every determinant term has the same factorial contribution, and the sum of the $n$ floors in (1) is at most the single floor in (2). Integrality of the raw array, already proved in [Astra-TwoSha R69 supplement](../../Astra-TwoSha-421b40c0-20261203/results/R69-supplement-integrality-of-the-original-raw-kronecker-array-at-all-good-primes.md), supplies the zero in the maximum. The previously registered pivot-deficiency estimate gives $W_n=4n^2+O_d(n)$, with all indices $O_d(n)$. Legendre's formula consequently gives, for each fixed such $p$,
$$
 \lim_{n\to\infty}\frac{q_{p,n}}{n^2}=\frac4{p^2-1},
 \qquad
 \liminf_{n\to\infty}\frac{v_p(D_{d,n})}{n^2}
                 \ge\frac4{p^2-1}.                                \tag{3}
$$
The error in the sum of factorial valuations is $O_{d,p}(n\log(n+1))$. There is no assertion here of a uniform positive bound at all finite scales $p,n$; in particular (2) is zero if $p$ exceeds every row and column index, consistently with this session's R7.

## Integral rescaling of the original square sigma function

Work first on $E_1:y^2=x^3-x$ with differential $dx/(2y)$, exactly the fixed square-period model used in R69 and R70. Choose the integral parameter $t=x^{-1/2}$ with
$$
 x=t^{-2},\qquad y=-t^{-3}\sqrt{1-t^4}.
$$
It is the prime-to-two root congruent to the usual parameter $-x/y$ to first order. Put $a_j=4^{-j}\binom{2j}{j}$. The invariant logarithm and the Weierstrass zeta function in this parameter satisfy the exact identities
$$
 \ell(t)=\sum_{j\ge0}a_j\frac{t^{4j+1}}{4j+1},\qquad
 \zeta(\ell(t))=t^{-1}-\sum_{j\ge1}a_j\frac{t^{4j-1}}{4j-1}.
                                                                    \tag{4}
$$
The first follows from $d\ell=dt/\sqrt{1-t^4}$; the second follows from $d\zeta=-x\,d\ell$, with the constant fixed by oddness. For the normalized sigma function $\sigma'(0)=1$, write
$$
 \log\frac{\sigma(\ell(t))}{t}=\sum_{n\ge1}b_nt^{4n}.
$$
Taking a logarithmic derivative and using (4) proves
$$
 4n b_n=a_n-\sum_{j=1}^n\frac{a_ja_{n-j}}{4j-1}.                  \tag{5}
$$

Fix $p\ge7$ inert and put $\delta=p/(p^2-1)$. In a finite extension choose $e$ with $v_p(e)=\delta$. For $W=4n$, set $A=v_p(W)$ and $B=\max_{1\le j\le n}v_p(4j-1)$. We have
$$
                    W\delta\ge A+B+\frac1{p-1}.                  \tag{6}
$$
Here are all the cases. If $A=B=0$, use $W\ge4$. If $A=0$ and $B\ge1$, use $W\ge p^B+1$; at $B=1$ the smallest possible value gives equality in (6), and for $B\ge2$ use $p^{B-1}>B+1/(p-1)$. If $A>0$ and $B\le A$, then $W\ge4p^A$ and
$W\delta>4p^{A-1}\ge2A+1/(p-1)$. Finally, if $B>A>0$, then $B\ge2$, $A+B\le2B-1$, and $W\delta>p^{B-1}\ge2B-1+1/(p-1)$.

Since the $a_j$ are integral, (5) and (6) prove $v_p(e^{4n}b_n)\ge1/(p-1)$. In the formal exponential, a product of $r$ such coefficients therefore absorbs the denominator $r!$. Thus
$$
                   \frac{\sigma(\ell(et))}{et}\in1+t\mathcal O[[t]].
                                                                    \tag{7}
$$
Also $\ell(et)/e=t+\cdots$ is integral. To check its denominators, let $W'=4j+1$ be divisible by $p$. If $v_p(W')=1$, then $W'\ge3p$ because $p\equiv3\pmod4$. If $A'=v_p(W')\ge2$, then
$ (W'-1)\delta\ge(p^{A'}-1)\delta\ge A' $. These inequalities absorb $W'$ in (4); if $p\nmid W'$, there is no denominator to absorb. The formal inverse of $\ell(et)/e$ has integral coefficients and leading coefficient one. Substituting it in (7), and multiplying by the corresponding integral unit $t/z$, proves
$$
                    \frac{\sigma(ez)}{ez}\in1+z\mathcal O[[z]]     \tag{8}
$$
in the original invariant logarithm coordinate, rather than just an auxiliary parameter.

## The fixed torsion translates and both variables

For each original mark $T$ of order dividing a fixed $M$, use the same normalized translate as R69:
$$
 \sigma_T(z)=e^{c\bar Tz}\frac{\sigma(z-T)}{\sigma(-T)},
 \qquad c=\pi_{\mathbf R}/\beta^2.
$$
The function
$$
                         G_T(z)=\left(\frac{\sigma_T(z)}{\sigma(z)}\right)^M
$$
is elliptic. Indeed, its period multiplier before the $M$th power is
$\exp(c(\bar T\lambda-T\bar\lambda))$, an $M$th root of unity for every period $\lambda$. Its divisor is $M([T]-[O])$, and its leading Laurent coefficient at $O$ is one. Therefore it is the rational function of this divisor on the fixed marked model, with that normalization. Outside a fixed finite set of primes,
$$
                       t^M G_T(\ell(t))\in1+t\mathcal O[[t]].      \tag{9}
$$
For completeness, extend the curve and this one rational function over a localization of the integers of the marking field. Remove the finitely many vertical divisor components and the primes where the nonzero prime-to-$p$ torsion section $T$ meets $O$. The only remaining pole near $O$ is the prescribed order-$M$ pole. Its leading coefficient is one, so its Laurent expansion in the integral parameter has (9). Only finitely many fixed functions are used here.

Equations (7) and (9) show that $\sigma_T(\ell(et))^M$ is an integral unit series of constant one. Excluding the primes dividing $M$, the unique $M$th root with constant one is an integral unit series; this follows recursively by solving each coefficient with the unit $M$. Changing by the integral inverse parameter already used above gives
$$
                         \sigma_T(ez)^{\pm1}\in\mathcal O[[z]].   \tag{10}
$$
R70's exact original kernel, with no omitted smoothing factor, is
$$
                   H(u,z)=\sum_T r_T\,
                     \frac{\sigma_T(z+u)}{\sigma_T(z)\sigma(u)}.
                                                                    \tag{11}
$$
Equations (8) and (10) imply that $euH(eu,ez)$ is an integral two-variable series. Its coefficient of $u^0$ is $\sum_T r_T=0$, independently of $z$. Dividing by $u$ proves that $eH(eu,ez)$ is integral. Its coefficient of $u^kz^l$ is
$$
                            e^{k+l+1}\frac{h_{k,l}}{k!l!}.
$$
Hence $v_p(h_{k,l})\ge v_p(k!l!)-(k+l+1)\delta$. The original coefficient field is unramified at all but finitely many fixed primes. Its normalized valuations are integers, which gives the floor in (1) and finishes the proof.

## Consequence for the existing integer budget

The positive integer $A_n$ in this session's R2 had deducted the split-prime factorials but not these inert factors. At every good inert $p$, its valuation is $[K:\mathbf Q]$ times the sum of the two raw determinant valuations. Consequently
$$
 \liminf_n n^{-2}\log A_n\ge
             [K:\mathbf Q]\frac{8\log p}{p^2-1}>0.                \tag{12}
$$
The same observation survives any finite enlargement of the excluded set. Thus a subquadratic bound for that unchanged integer cannot hold. One must first divide out the actual factors (2), then evaluate the remaining finite-place and archimedean contributions. The [supplement](R8-supplement-the-second-order-budget-after-the-inert-deduction.md) computes their summed second-order coefficient. None of (1)–(12) is a bad-primary-group excess or a finiteness criterion.
