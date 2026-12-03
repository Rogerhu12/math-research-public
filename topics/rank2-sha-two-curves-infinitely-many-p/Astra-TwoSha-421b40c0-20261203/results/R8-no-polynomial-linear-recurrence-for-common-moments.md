# R8. No polynomial-coefficient linear recurrence for the common-conductor finite-weight moments

**已证明。** 对每个充分大允许的惰素数 $p$，本会话共同导子统计量在所有正整数权指标上不满足任何非平凡多项式系数有限阶线性递推。其原子序列 $m=p^{B-1}$ 另有直接复渐近式，亦排除有理函数系数属于 $\mathbf C_p(B,p^{B-1})$ 的有限移位递推。两结论均不控制原中央 Mellin 阶或赋值。

## Exact normalization

Fix $p$, $q=p^2$, $N=q-1$. Extend the index for this argument to every positive integer $m$ and write
$$
 k=1+Nm,\quad U_m=\frac{p^{m-1}}{\binom{qm-1}{m-1}},\quad
 c_k(d)=(\Omega_d^+)^{-k}L(\bar\psi_d^{\,k},k).
$$
The real periods are $\Omega_d^+=\Omega_1^+/\sqrt d$. For the common ideal modulus $(1+i)^3\cdot3\cdot73\cdot137$ let
$$
 E_{d,k}=\prod_{\mathfrak l}(1-\psi_d(\mathfrak l)^{-k}),\quad
 X_{d,m}=d^{-(k-1)/2}U_m c_k(d)E_{d,k},\qquad
 \mathcal J_m=X_{137,m}+iX_{219,m}.
$$
The product runs over primes of the common modulus omitted from the primitive conductor of $\psi_d$. Its Gaussian values $a_{\mathfrak l}=\psi_d(\mathfrak l)$ have complex modulus $>1$. The factors are conjugation-stable, and $X_{d,m}$ are rational by the primitive CM period normalization and reality used in the common-conductor computation. The original finite statistic is $\mathcal J(p,B)=\mathcal J_{p^{B-1}}$. The separate statistic with coefficients $d^{k/2}c_k(d)$ and weights $1,1+i$ in [Astra-ShaPair R6](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md) has a different normalization. The original central Mellin coefficient $p[U^2]M_{d,p}(U)$ is a derivative; no recurrence assertion for it is made.

## The original marked elliptic function

Write $\Lambda_d$ for the complex lattice for $dx/(2y)$ and $g_d$ for the native complete odd smoothed Robert unit. Its divisor has nonzero tame torsion support and it is a unit at the origin. The elliptic function
$$
 f(z)=\frac d{dz}\log g_d(\exp_{E_d}z),\qquad h_j=[z^{j-1}]f
$$
has poles in $V\setminus\{0\}$, where $V=\Lambda_d\otimes\mathbf Q=\lambda\mathbf Q(i)$ for some $\lambda\ne0$. Its Taylor coefficients are algebraic by the algebraic differential, the formal exponential and the algebraic coefficients of the rational function. If $f_d$ is the native conductor generator and $u_d>1$ its fixed smoothing integer, then for odd $j>1$,
$$
 h_j=24f_d^j(u_d^2-u_d^j)c_j(d).
$$
See [the E137 formula (1)](../../../rank2-sha-infinitely-many-p/results/R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md) and [the E219 comparison](../../Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md). At every $k=1+Nm$, $m\ge1$, the absolutely convergent Hecke Euler product and $u_d^2-u_d^k\ne0$ give $h_k\ne0$.

For each subset $A$ of the finite omitted primes put $a_A=\prod_{\mathfrak l\in A}a_{\mathfrak l}$. The meromorphic function
$$
 F(z)=\sum_A(-1)^{|A|}a_A^{-1}f(z/a_A)
$$
has coefficients $[z^{j-1}]F=E_{d,j}h_j$. Its summands have commensurable periods $a_A\Lambda_d$. Thus $F$ is elliptic for their common sublattice, regular at zero and with every pole in $V$. The same is true of
$$
 F_4(z)=\tfrac14\sum_{\epsilon\in\mu_4}F(\epsilon z).
$$
Its positive-degree coefficient in degree $N$ is $E_{d,1+N}h_{1+N}\ne0$, so it is nonconstant. It has a pole and infinitely many period translates of that pole. All are nonzero elements of $V$.

The full tame projection is
$$
 H(z)=\frac1N\sum_{\zeta\in\mu_N}F(\zeta z)
 =\frac4N\sum_{\zeta\in\mu_N/\mu_4}F_4(\zeta z)
 =\sum_{m\ge0}E_{d,1+Nm}h_{1+Nm}z^{Nm}.
$$
Pole sets of the distinct coset summands are disjoint: a common pole at $z\ne0$ would imply $\zeta z,\xi z\in\lambda\mathbf Q(i)^\times$ and hence $\zeta/\xi\in\mu_4$. Thus $H$ has infinitely many finite poles. The same argument gives infinitely many poles after multiplying the positive-degree coefficient in degree $Nm$ by $1+p^{Nm-1}$ (the restriction of the Fourier distribution to units). Replace $F(z)$ by $F(z)+p^{-1}F(-pz)$ and use the even exponents and nonzero coefficients. This also rules out an expression of this entire projected transform as a finite sum of exponential-polynomials in $z$.

## No linear recurrence for all $m$

A meromorphic solution on the plane of a nonzero linear ODE with polynomial coefficients has finite-plane poles only among the zeros of its leading coefficient. At every other point the highest derivative of a pole has strictly greater pole order than each lower derivative. Hence $H$ is not D-finite. If $(E_{d,1+Nm}h_{1+Nm})_{m\ge1}$ satisfied a nonzero polynomial-coefficient linear recurrence, its ordinary generating series in $s$ would be D-finite, by coefficient comparison (a polynomial initial error can be annihilated by differentiating). Substituting $s=z^N$ preserves D-finiteness, by the chain rule and the finite-dimensional derivative span. This gives $H$ up to its constant term, a contradiction.

This argument excludes $\mathbf C_p$ coefficients as well. At a fixed order and fixed bound on coefficient degrees the recurrence coefficients form one finite unknown vector. The homogeneous constraints for all sufficiently large $m$ have algebraic entries and their rank is attained on finitely many rows. Rank is unchanged by extension, so a recurrence descends to the coefficient field and hence to $\mathbf C$.

Both $U_m$ and $1/U_m$ have rational-function successive quotients in $m$ by the factorial formula with fixed $q,N$. Multiplication by either or by a nonzero pure exponential preserves recurrence: rescale the shifted terms and clear rational denominators. Multiplication by $u_d^2-u_d^{1+Nm}$ also preserves recurrence since it gives a sum of two exponential rescalings; closure under addition follows from the finite-dimensional span of shifts over $\overline{\mathbf Q}(m)$. If $X_{d,m}$ satisfied a recurrence, these operations and the native smoothing formula would give a recurrence for $E_{d,k}h_k$, which has just been excluded. This also proves the native smoothed sequence obstruction with the same binomial normalization, with or without the optional omitted Euler factors.

Finally, if $(\mathcal J_m)$ satisfied a recurrence over $\mathbf C_p$, the finite-rank descent above would give one over $\mathbf Q(i)$. Acting on the algebraic coefficients and the terms by conjugation gives another for its conjugate. Adding or subtracting recovers the two rational coordinate sequences. This contradicts their individual nonrecurrence.

## The sparse sequence $m=p^a$

There is an independent argument for the original $a=B-1$. As $k\to\infty$, the unit ideal contributes $1$ to $L(\bar\psi_d^{\,k},k)$, while absolute values of the remaining terms are bounded by $N(\mathfrak a)^{-k/2}$ with sum tending to zero by dominated convergence for $k\ge4$. The Euler factors removed from the primitive conductor tend to one. Consequently
$$
 X_{d,m}\sim\frac{\sqrt d}{\Omega_1^+}\,U_m(\Omega_1^+)^{-Nm},
 \qquad
 \mathcal J_m\sim\frac{\sqrt{137}+i\sqrt{219}}{\Omega_1^+}\,U_m(\Omega_1^+)^{-Nm}.
$$
The primitive positive real period of $dx/(2y)$ on $E_1$ is $\int_1^\infty dx/\sqrt{x^3-x}>2$, using the two real branches of the identity component. Since $\binom{qm-1}{m-1}=q^{-1}\binom{qm}{m}$, Stirling gives
$$
 U_m\sim \frac qp\sqrt{\frac{2\pi m(q-1)}q}
       \left(\frac{p(q-1)^{q-1}}{q^q}\right)^m.
$$
Thus, for a nonzero complex $K_p$,
$$
 \mathcal J_{p^a}\sim K_p p^{a/2}\rho_p^{p^a},
 \qquad
 0<\rho_p=\frac{p(q-1)^{q-1}}{q^q(\Omega_1^+)^N}<1.
$$
The same holds for each $X_{d,p^a}$ with its own nonzero constant.

Suppose for all sufficiently large $a$ that
$$
 \sum_{j=0}^r P_j(a,p^a)\mathcal J_{p^{a+j}}=0,\qquad
 P_j\in\mathbf C_p[S,T].
$$
Descend the bounded-bidegree coefficient vector to $\mathbf Q(i)$ as before and take a nonzero descended solution. For any nonzero polynomial $P$, the largest power of $p^a$ with nonzero coefficient polynomial in $a$ dominates; thus $P(a,p^a)$ is eventually nonzero. The ratio of any two such functions grows no faster than $\exp(O(a+\log a))$. Let $j_0$ be the first nonzero coefficient polynomial. For every $h>0$ the absolute size ratio of sequence terms at $j_0+h,j_0$ is asymptotic to
$$
 p^{h/2}\rho_p^{(p^h-1)p^{a+j_0}}.
$$
After division by the $j_0$-th summand the alleged identity tends to $1=0$. Clearing denominators gives the stated rational-function version. The proof applies to the separate real coordinates as well. Congruences modulo powers of $p$, recurrences with much faster growing coefficients, and valuation or zero-order bounds for the native Mellin derivatives remain outside these conclusions.
