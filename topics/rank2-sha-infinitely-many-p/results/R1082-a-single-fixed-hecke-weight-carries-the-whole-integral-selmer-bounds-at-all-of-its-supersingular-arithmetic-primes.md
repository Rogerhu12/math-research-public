# A single fixed Hecke weight carries the whole integral Selmer bounds at all of its supersingular arithmetic primes

**已证明。** 保持原 $E_{137}$ 的完整 $2,137$ 标记、平滑与周期，允许同一个权 $n+1$ 同时用于所有满足 $p^2-1\mid n$ 的充分大惰素数。每个这样的 $p$ 都给原完整 $p^{1+v_p(n)}$-Selmer 阶的估价下界。无需 $n/(p^2-1)$ 为 $p$ 次幂。另估计这些同一权的强迫因子总量，说明全坏余秩所给的额外因子与原标量阶乘的阿基米德尺寸仍有实际量级差。

Let $h_{n+1}=[z^n]d\log g/dz$ for the original complete smoothed odd Robert function and differential. Let $p\equiv3\bmod4$ be sufficiently large, $q=p^2$, $N=q-1$, and let $n=Nm>0$ with $m$ **any** positive integer. Put $B=1+v_p(m)=1+v_p(n)$. We prove
$$
 v_p(n!h_{n+1})\ \ge\ \frac{pn}{p^2-1}-1
       + \log_p |\operatorname{Sel}_{p^B}(E_{137}/\mathbf Q)|.
                                                               \tag{1}
$$
Each term concerns the very same scalar whenever different $p$ satisfy the condition on $n$. The first summand is an integer prior to adding the Selmer contribution.

### The complete local rows for arbitrary positive indices

Use the original local norm-coherent columns and notation of [the integral-depth comparison](R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md). The [primitive Schneider--Teitelbaum Mellin moment](R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md) of such a column $u$ satisfies $pM_u(0)=(p+1)a_1(u)$, and for every positive $m$
$$
 M_u(m)=(1+p^{Nm-1})(Nm)!\,\Omega^{-Nm}h_{1+Nm}(u).
                                                               \tag{2}
$$
Indeed this identity is evaluation of the same distribution on $x^{Nm}$ and subtraction of its restriction to $p\mathcal O$, using the published one-step distribution identity there; this calculation requires no restriction on the base-$p$ digits of $m$. Here $\Omega$ is the primitive local Lubin--Tate period and $v_p(\Omega)=p/(p^2-1)$. Define $A_m(u)=p^{m-1}h_{1+Nm}(u)/\binom{qm-1}{m-1}$ also for these more general $m$. Then $A_m(u)=J_m M_u(m)$, with
$$
 J_m=\frac{p^{m-1}\Omega^{Nm}}
  {(1+p^{Nm-1})(Nm)!\binom{qm-1}{m-1}},\qquad v_p(J_m)=1.      \tag{3}
$$
For the valuation use $(Nm)!\binom{qm-1}{m-1}=(qm)!/(q m!)$. The ordinary factorial valuation formula gives $v_p((qm)!/m!)=(p+1)m$, since $qm$ and $m$ have identical sums of base-$p$ digits. Unlike the special sequence $m=p^a$, the displayed binomial need not itself be a unit.

Write $pM_u(U)=\sum_{j\ge0} c_j(u) U^j$. Its Fourier transform before restriction to units is the bounded integral power series $f_u=(d\log u/dz)_0$ in the strict formal parameter, the tame component computed with the integral idempotent. In particular $|[w^l]f_u|_p\le1$. We claim
$$
 v_p(c_j(u))\ge j-v_p(j!)-1\qquad(j\ge1).                       \tag{4}
$$
Use K. Bannai and S. Kobayashi, *Integral structures on $p$-adic Fourier theory*, Ann. Inst. Fourier **66** (2016), Theorem 4.3(i), formula (4.8), and its bounded-series form in Theorem 4.3(ii) (also Theorem 4.7(ii)). [Published paper](https://www.numdam.org/item/10.5802/aif.3018.pdf). In their notation the unramified extension has $e=1$. On any residue disk at depth one the norm of the distribution associated to an integral Fourier series is at most $|p/q|_p\bar\rho(0)=p^2$. To check the constant, for $d\ge0$ write $s_p(d)$ for its base-$p$ digit sum. Then
$$
 v_p(d!/\Omega^d)=d/(p^2-1)-s_p(d)/(p-1).
$$
The coefficients of the two lowest digits in this expression are negative, and those of all higher digits are nonnegative. Its minimum is $-1$, attained at $d=p^2-1$. Thus $\bar\rho(0)=p$. The theorem bounds the integral on each disk for monomial Fourier transforms by $p\bar\rho(\lfloor l/q\rfloor)\le p^2$ times the analytic test norm. It extends to a bounded integral Fourier series by convergence on strictly smaller disks, as in the stated theorem, and to all the unit residue disks by the nonarchimedean triangle inequality. The depth-one analytic norm of $(N\log\langle x\rangle)^j/j!$ is at most $p^{-j+v_p(j!)}$: expand at its Teichmüller representative in the coordinate $(x-[\bar x])/p$. Multiplying the integral by $p$ proves (4).

Consequently $c_j(u)\in p\mathcal O_{\mathbf C_p}$ for all $j\ge2$ and $c_1(u)$ is integral, for sufficiently large $p$. If $a_1(u)=0$ we have also $c_1(u)\in p\mathcal O_{\mathbf C_p}$. Indeed the *exact* first-division comparison on $m=p^a$ in the integral-depth theorem gives $v_p(A_{p^a}(u))\ge a+1$. By (3), $v_p(pM_u(p^a)/p^a)\ge1$ for every $a$. Its limit as $a\to\infty$ is $c_1(u)$ since the constant term is zero. Now for arbitrary positive $m$ equations (3)--(4) prove
$$
 A_m(u)\in\mathcal O,\qquad
 a_1(u)=0\ \Longrightarrow\ A_m(u)\in p^B\mathcal O.            \tag{5}
$$
The valuations can be checked after scalar extension to $\mathbf C_p$; the original $A_m(u)$ has coefficients in $\Phi=\mathbf Q_{p^2}$.

### Reduction of the global determinant

The row at character $\theta^{1+Nm}$, $\theta=\psi$, defined by $A_m$ on the chosen two free local columns is integral by (5). To compare it modulo $p^B$ with the arithmetic row, use the arithmetic specialization of this fixed free basis. The integral weight-one row is onto. Every vector of its kernel and a complementary generator can be lifted using just *constant* $\mathcal O$-linear combinations of the two original local columns. Estimate (5) on these fixed lifts shows the numerical $A_m$ row is a scalar multiple of the numerical $a_1$ row modulo $p^B$; the scalar is integral and no unit property is required. The two group characters agree modulo $p^B$, since they agree on the tame part and raising an element of $1+p\mathcal O$ to $Nm$ changes $1$ by a multiple of $p^B$. In particular the entire global matrix and the localization matrix are congruent at both characters.

It follows that the kernel at depth $B$ of the actual arithmetic square matrix injects (as the same vectors) into the kernel at the new weight with the $A_m$ row. By the cited integral-depth result, the former has $\mathcal O$-length $\log_p|\operatorname{Sel}_{p^B}(E/\mathbf Q)|$, with every usual local condition retained. The elliptic-unit minor identity still gives the determinant of the latter square matrix as $A_m(g)$ times a $p$-adic unit. Its determinant is nonzero by (2) and the absolute Euler product for the smoothed value. The elementary-divisor comparison thus proves $v_p A_m(g)\ge\log_p|\operatorname{Sel}_{p^B}(E/\mathbf Q)|$. The factorial identity in (3) says precisely $v_p(n! h_{n+1})=pm-1+v_p A_m(g)$, proving (1).

### Size of the contribution from shared weights

If every sufficiently large inert $p$ had infinite usual $p$-primary group, parity of the Selmer corank would force a Selmer contribution of at least $4B$ at each arithmetic prime in (1). On a common $n$ the logarithm of this specific forced product is
$$
 4\sum_{\substack{p\equiv3\ (4)\\p^2-1\mid n}}
                  (1+v_p(n))\log p
 \ \le\ 2\tau(n)\log(n+1)+4\log n ,                            \tag{6}
$$
where the summation conditions mean that $p$ is inert and $p^2-1$ divides $n$. Indeed distinct $p$ give distinct divisors $p^2-1$, each $\log p\le\tfrac12\log(n+1)$, and $\sum_{p\mid n}v_p(n)\log p=\log n$. Thus this additional guaranteed log-cost is $O_\varepsilon(n^\varepsilon)$ for every $\varepsilon>0$, even though the same weight can test any prescribed finite set of good inert primes by taking a common multiple.

For comparison the scalar in (1) itself has $\log|n!h_{n+1}|=n\log n+O(n)$ in the fixed complex embedding as $n$ tends to infinity through these weights. Indeed its [complete fixed-conductor formula](R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md) gives $h_{n+1}=24 f^{n+1}(n_0^2-n_0^{n+1})(\Omega_{137}^+)^{-n-1}L(\bar\psi^{n+1},n+1)$. The identity ideal contributes $1$ and the other terms of the Hecke series tend absolutely to zero, by domination by the convergent $\sum (N\mathfrak a)^{-2}$ for $n$ sufficiently large. The period, conductor generator and smoothing contribute $O(n)$ and Stirling gives the assertion. The explicit baseline $(pn/(p^2-1)-1)\log p$ over the arithmetic primes in (1) has total $o(n\log n)$. To see this, use $p/(p^2-1)\ll1/p$ and cut off at $n^\varepsilon$. Below this point the classical bound $\sum_{p\le x}(\log p)/p=O(\log x)$ gives $O(\varepsilon n\log n)$ with an absolute implied constant, while above it there are at most $\tau(n)=O_\varepsilon(n^{\varepsilon/2})$ terms each $O(n^{1-\varepsilon}\log n)$. Letting $\varepsilon$ tend to zero shows that the baseline at just these primes is $o(n\log n)$. Consequently (1) at all common arithmetic primes is consistent in size with the Archimedean main term of the raw scalar, even after imposing the extra rank-four lower bounds. Additional arithmetic control of the same values is required for a contradiction; neither (1) nor the size comparison establishes the desired infinite set of primes.
