# R1516 — 原曲线E225的整个通常89主部为零

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md)。以下保留全部证明正文。

# Two independently checked original conductor-90 traces at 89 and the usual 89-primary group

Let $E/\mathbf Q$ be $y^2=x^3+225$, $K=\mathbf Q(\omega)$ with $\omega^2+\omega+1=0$, and use $dx/(2y)$ as invariant differential. At the inert prime $p=89$ the normalized noncentral value $V_{89,1}$ of [the noncentral determinant bound, (1)–(2)](../notes/2026-12-09-a-fixed-derivative-sequence-and-a-noncentral-critical-value-bound-for-the-curve-with-coefficient-225.md) and the unsmoothed holomorphic coefficient $W_1^{\rm raw}$ defined below satisfy
$$
 v_{89}(V_{89,1})=v_{89}(W_1^{\rm raw})=2,\qquad
                       \Sha(E/\mathbf Q)[89^\infty]=0.                 \tag{1}
$$
The arithmetic evidence is the single-prime GitHub Actions run documented below. Preliminary local exploration supplied no evidence for (1).

## The complete marked orbit

The calculation takes place in $\mathcal O_K/89^e$ with its basis $1,\omega$. Let $Q$ be a primitive generator of the free $\mathcal O_K/90$-module $E[90]$. Reduction at 89 is étale on this module. All its points are rational over $\mathbf F_{89^2}$ since the square Frobenius acts by $[-89]$. The script selects its first lexicographic admissible reduction by checking $[90]Q=0$ and that $[45]Q,[18]Q,[30(1+2\omega)]Q$ are all nonzero. These are precisely the three prime-ideal primitivity conditions since 2 and 5 are inert and $90/(1+2\omega)=-30(1+2\omega)$. Here $[\omega](x,y)=(\omega x,y)$. At the chosen point $y\ne0$. With $x$ as étale chart, the derivative of $x([91]Q)-x(Q)$ is $90\bmod89$, by invariance of the differential and $[91]Q=Q$ on the reduction. The script lifts this equation together with the curve equation and verifies the full equality of points.

Let $\eta$ be the finite character of conductor $(90)$ for the arithmetic CM character $\psi_E$. At each of $7,13,19$ the script counts the rational points of the given model over the prime field. For a split prime $\ell$, the two Frobenius generators are the two Eisenstein integers of norm $\ell$ and trace $a_\ell=\ell+1-\#E(\mathbf F_\ell)$. Both are in $\Delta=\ker\eta$ modulo $90$ by the arithmetic CM normalization $\psi_E((a))=a\eta(a)$. The script closes their products in $(\mathcal O_K/90)^\times$ and verifies order $648$. It checks that the six rotations give disjoint cosets exhausting all $3888$ units. Since $\eta$ is faithful on $\mu_6$, the calculated group is exactly $\Delta$. The resulting trace uses every one of the 648 points $A=[a+b\omega]Q$ for $(a,b)\in\Delta$, once. Their $x(A)^3$ are also checked to be distinct modulo 89. If $Q$ differs from the Betti marking $\Omega/90$, its orbit differs by just one global sixth-root rotation. In the two traces these rotations contribute common factors $\xi^{-1}$ and $\xi$ respectively. The valuations in (1) are therefore those of the native markings.

## The two traces and their independent derivatives

Put $c=225$, $k=(p+1)/6$, $u=-\binom{(p-1)/2}{k}c^k/(p+1)$, a $p$-adic unit. For the additive coordinate $z$, use $w=x^{-1/2}=z+O(z^2)$, $t=w^6$ and the series
$$
 D(t)=(1+ct)^{-1/2}=\sum_{i\ge0}d_it^i,\quad
 V(t)=\sum_{i\ge0}\frac{d_i}{6i+1}t^i,\quad
 U(t)=-\sum_{i\ge0}\frac{d_i}{6i-1}t^i.
$$
The formal identities are $z=wV(t)$, $dz=D(t)dw$, $y=-w^{-3}/D(t)$ and $\zeta(z)=w^{-1}U(t)$. Write $Z_A=\zeta(z_A)-\bar z_A/A_\Lambda$ with the hexagonal period lattice and $A_\Lambda=\operatorname{area}(\Lambda)/\pi$. The hexagonal quasi-period satisfies $\zeta(z+\lambda)-\zeta(z)=\bar\lambda/A_\Lambda$. Hence, for $m=91,181$,
$$
        \zeta(m z_A)-m\zeta(z_A)=-(m-1)Z_A .
$$
For each $A$, the left side is computed from the chord or tangent slope using $\zeta(v+w)-\zeta(v)-\zeta(w)=(y(v)-y(w))/(x(v)-x(w))$, with its tangent value for doubling. Starting from powers of two through 64, the first chain finishes with $80,88,89,91$. The other chain doubles through 128 and finishes with $160,176,177,181$. Every addition in either chain uses a slope defined at this marking and has a unit denominator at 89. The terminal torsion points and the two values for $Z_A$ are compared for every $A$. The complete sum $\sum_A Z_A=0$ is verified at both working precisions.

Set $S_A=x_A^3$ and let
$$
 G(t)=\sum_A\frac{Z_A}{1-S_A t},\quad
 H(t)=\sum_A\frac{x_A^2y_A}{1-S_A t},\quad
 H_1(t)=\sum_A\frac{x_A y_A}{1-S_A t}.
$$
The normalization of [the first noncentral trace formula, (4)](../notes/2026-12-09-two-rational-trace-formulas-for-the-first-noncentral-tests-of-the-curve-with-coefficient-225.md) gives
$$
 R=[t^k](G+tDUH)V^{-(p+1)},\qquad V_{p,1}=-(p/u)R .
$$
Here the outer $t$ removes the only nonintegral term of $U$ in the required range. For the unsmoothed holomorphic reading take the coefficient of $z^{p-1}$ in the sum of the translated zeta functions $\sum_A(\zeta(z_A+z)-\bar z_A/A_\Lambda)$. The term of degree class $4\bmod6$ in the zeta addition formula is $-x_A y_Aw^4/(1-S_A t)$. Changing the coefficient residue from $z$ to $w$ therefore gives
$$
                    W_1^{\rm raw}=-[t^{k-1}]D H_1 V^{-p}.
$$
The script also evaluates both coefficients by iterating the invariant derivation on the polynomial algebra
$$
 {\cal D}=2y\,\partial_x+3x^2\,\partial_y-x\,\partial_Z,\qquad
 y^2=x^3+c .
$$
At $(x_A,y_A,Z_A)$ the two resulting sums are
$$
 R=-\frac{\sum_A{\cal D}^{89}(Z^2-x)(A)}{2\cdot89!},\qquad
 W_1^{\rm raw}=-\frac{\sum_A{\cal D}^{87}x(A)}{88!}.
$$
The first equality is the zeta addition calculation of the same trace formula, or its equation (6) in degree 89. The second follows from $\zeta'=-x$. At each output exponent $e=3,4$, all marked points and all traces are computed modulo $89^{e+1}$. The script checks divisibility of both coordinates of the derivative numerator by 89, divides by that factor and inverts the remaining unit of $89!$. The second factorial is already a unit. The polynomial calculations and the two truncated series calculations agree modulo $89^e$. The script also compares the two complete output precisions by reduction. It contains no assertion fixing either valuation in advance.

## Immutable calculation and conclusion

The [verification script](../scripts/verify_original_225_p89_traces.py) was added in commit `8cafca73cec1f68a27d40d56cb1ad35c7f9b58e8`. The [dedicated workflow](../../../.github/workflows/rank2-sha-verify-original-225-p89.yml) ran the single parameter $p=89$ from pinned input commit `980998a4e8bfaa9acbff55304b231643a39064d2`. Its script blob is `99a1800ac1badc2b71caab21a4d860123e5cba64`, with SHA-256 `d465efb56e008a72dfed54e35e189ba816a8c93b36a1b7ef468af23ed060503c`.

[Actions run 48277818655, job 148212090501, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/48277818655/job/148212090501) completed successfully. It partially cloned the topic, pulled with rebase at 2026-12-09 10:07:30 UTC to `b6c00c9657aff2292dde7ddd9d8ff1c47d30dd39`, found an empty diff for the root and topic README against `da5e4363f81adcbf40534f71d8abcbf140abf153`, and then ran the pinned script. The temporary JSON output had SHA-256 `318d06c9eda445bec4d2976df6f2d4f907e8277c49da980a3600975636ef615a`. Its two valuation readings are each 2 at both output precisions. The complete reproducible output is in the job log.

Finally [the determinant bound, (2)](../notes/2026-12-09-a-fixed-derivative-sequence-and-a-noncentral-critical-value-bound-for-the-curve-with-coefficient-225.md) at $a=j=1$ gives $2+\log_{89}\#\Sha(E/\mathbf Q)[89]\le v_{89}(V_{89,1})=2$. Thus there is no 89-torsion in the usual group, which proves its entire 89-primary part is zero.
