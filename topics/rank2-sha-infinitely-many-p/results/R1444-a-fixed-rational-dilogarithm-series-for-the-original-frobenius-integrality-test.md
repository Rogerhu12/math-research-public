# R1444 — 原完整导数的固定有理双对数级数判据

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-a-rational-dilogarithm-series-whose-frobenius-integrality-tests-the-entire-hamilton-derivative.md)。以下保留全部证明正文。

# A rational dilogarithm series whose Frobenius integrality tests the entire Hamilton derivative

Let $K=\mathbf Q(\sqrt{-3})$. For every $N$ prime to $30$, use the exact norm-one element $U_N\in K^\times$ attached to the original rank-two curve $E_{225}$ with reference $E_{400}$. At indices without an inert prime factor this means the same fixed-shell product, omitting the zero-weight axial terms, as in [the rational Hecke source](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md). We construct a single rational power series, independent of the study prime. At every sufficiently large good inert prime $p$, its order-two Frobenius integrality condition is equivalent to the vanishing of the **entire** original principal Mellin derivative. The series also has the complex unit circle as a natural boundary.

## The input from the quaternionic products

Use the fixed normalization in [the primitive norm shells](../notes/2026-12-08-global-norm-one-products-for-every-depth-of-the-principal-hamilton-derivative.md). Denote the original derivative in that normalization by $A_p$, and use the unnormalized Hecke sphere eigenvalue $c(M)$, with $c(1)=1$. For every $N=p^{2m}M$ with $m\ge1$ and $(M,p)=1$, that result gives
$$
 U_N\equiv1\bmod p,\qquad
 \delta\log_p U_N \equiv -24(-p)^m c(M)A_p \pmod {p^{2m}},
 \qquad \delta^2=-3.
 \tag{1}
$$
This use of (1) retains the unrestricted complementary integer $M$. At any inert $p$, the rational norm-one condition alone gives $v_p(U_N)=0$ for all $N$: the unique place over $p$ is fixed by conjugation. Put
$$
 t_N=2-\operatorname{Tr}_{K/\mathbf Q}U_N
     =-\frac{(U_N-1)^2}{U_N}\in\mathbf Q.
 \tag{2}
$$
The complex absolute value of $U_N$ is $1$, hence $0\le t_N\le4$ and $t_N=0$ if and only if $U_N=1$. For inert $p$, (2) gives $t_N\in\mathbf Z_p$. If $p$ is also good and $v_pN=2m>0$, then (1), the isometry of the logarithm on $1+p\mathcal O_{K,p}$ and (2) yield
$$
 A_p=0\ \Longrightarrow\ v_p(t_N)\ge4m.
 \tag{3}
$$
Conversely, applied at $M=1$ for all $m$, this bound gives $A_p=0$ by (1). More precisely, for $A_p\ne0$, write $\nu=v_p(A_p)$. Once $m>\nu$, with $p>3$, (1) gives the exact value $v_p(t_{p^{2m}})=2m+2\nu$. A fixed integral rescaling of the original finite table is harmless after exclusion of its prime divisors.

There are unbounded $N$ for which $t_N>0$. Indeed [the private split prime](../notes/2026-12-08-a-private-split-prime-in-the-principal-hamilton-product-on-every-prescribed-progression-of-even-depths.md) gives infinitely many $N$ with $v_\lambda V_N=18D_*\ne0$ at a split prime, where $U_N=V_N^2$. In particular the original products used here are nontorsion on this sequence. This is a characteristic-zero input to the complex assertion below.

## A fixed rational coefficient at each integer

For $n\ge1$ define
$$
 O(n)=\prod_{\ell:\,v_\ell n\ {\rm odd}}\ell^{v_\ell n},\qquad
 u_n=\begin{cases}
 \dfrac{O(n)^2 t_n}{(n^2+n+1)^2},&(n,30)=1,\\[4pt]
 0,&(n,30)>1,
 \end{cases}
 \qquad B_n=\sum_{d\mid n}u_d .
 \tag{4}
$$
The full exponent at each odd valuation is included in $O(n)$. The polynomial in the denominator is the norm of $n-\omega$ for $\omega=(-1+\sqrt{-3})/2$. It is a $p$-adic unit for every integer $n$ at every inert $p>3$, since an element of $\mathbf F_p$ cannot be a nontrivial cube root of unity. Also
$$
 0\le u_n\le4n^{-2},\qquad 0\le B_n\le4\sum_{d\ge1}d^{-2}.
$$
For a fixed good inert prime with $A_p=0$, we claim that
$$
                          v_p(u_n)\ge2v_p(n)\qquad(n\ge1).
 \tag{5}
$$
When $v_p(n)=0$, this follows from integrality in (2). When $v_p(n)>0$ is odd, $O(n)^2$ supplies all the indicated factors and the trace is still integral. When $v_p(n)=2m>0$ is even, $t_n$ supplies them by (3). Thus (5) uses exactly the original mixed norms wherever an even exponent is tested. It imposes no parity hypothesis on the complementary factor.

Define
$$
 \Phi(z)=\sum_{n\ge1}\frac{B_n}{n^2}z^n
        =\sum_{d\ge1}\frac{u_d}{d^2}\operatorname{Li}_2(z^d)
        \in z\mathbf Q[[z]] .
 \tag{6}
$$
Both expressions are equal as formal power series by division of $n$ by $d$. The first converges absolutely and uniformly on the closed complex unit disk. The second expression specifies the rational dilogarithm multiplicity at each index. The terminology of a local order-two Frobenius condition is the rational case of the criteria for $2$-functions in A. Schwarz, V. Vologodsky and J. Walcher, [*Integrality of framing and geometric origin of 2-functions*](https://arxiv.org/abs/1702.07135). All the equivalences needed here follow directly from coefficients.

For each sufficiently large good inert prime one has
$$
 \boxed{\ A_p=0\quad\Longleftrightarrow\quad
       \Phi(z)-p^{-2}\Phi(z^p)\in\mathbf Z_p[[z]]\ } .
 \tag{7}
$$
In fact for $(n,p)=1$ and $r\ge1$, the numerator of the coefficient of $z^{np^r}$ in this difference, when one uses denominator $(np^r)^2$, is
$$
 B_{np^r}-B_{np^{r-1}}=\sum_{d\mid n}u_{dp^r}.
 \tag{8}
$$
Under (5) every summand is divisible by $p^{2r}$. At an index prime to $p$ the coefficient is integral already. Conversely the coefficient at $n=1$, $r=2m$ reads $u_{p^{2m}}/p^{4m}$, since $O(p^{2m})=1$. Its integrality for every $m$ forces (3) at every pure level and hence $A_p=0$. In the nonzero case its valuation for all sufficiently large $m$ is exactly $-2m+2\nu$. Thus (7) distinguishes any finite valuation of the original derivative. It does not impose a unit condition on that derivative.

## The boundary at the complex place

Let $\Theta=z\,d/dz$. On $|z|<1$ one has the convergent identity
$$
   \Theta^2\Phi(z)=\sum_{n\ge1}B_n z^n
                  =\sum_{d\ge1}u_d\,\frac{z^d}{1-z^d}.
 \tag{9}
$$
For every root of unity $\xi$ of order $e$, its radial limit obeys
$$
 \lim_{\rho\to1^-}(1-\rho)(\Theta^2\Phi)(\rho\xi)
                  =\sum_{e\mid d}\frac{u_d}{d}.
 \tag{10}
$$
The $d$th summand after multiplication by $1-\rho$ is bounded in absolute value by $u_d/d$ uniformly for $0<\rho<1$, because $\rho^{-d}-1\ge d(1-\rho)$. The majorant is summable by (4). Its termwise limit is $u_d/d$ for $e\mid d$ and zero otherwise. This proves (10) without analytic continuation or an exchange of unbounded sums.

Whenever $t_N>0$ and $(N,30)=1$, the right side is strictly positive for **every** $N$th root of unity. Such $N$ are unbounded by the split-prime theorem used after (3). The union of their complete root sets is dense in the complex unit circle. At each of those points (10) prevents a holomorphic continuation of $\Theta^2\Phi$. A continuation of $\Phi$ through any point would give a continuation of its two Euler derivatives on a disk meeting this dense set. Thus the unit circle is a natural boundary for both power series. In particular neither is D-finite: the possible finite singular points of a solution to a nonzero polynomial-coefficient linear differential equation lie among the zeros of its top coefficient. This conclusion also holds though the values of $\Phi$ itself converge absolutely on the circle.

At the real point $1$ the convergent value $\Phi(1)$ is positive. Equation (7) and the boundary behavior apply to the same fixed series. They leave open whether (7) fails at infinitely many of the original inert primes.


## 补证：两个固定Euler乘积的精确惯素半径与真实分裂损失

完整补证原稿见 [来源笔记](../notes/2026-12-08-exact-inert-radii-of-two-rational-euler-products-and-the-loss-at-split-primes.md)。以下保留全部证明正文。

# Exact inert radii of two rational Euler products and the loss at split primes

Let $U_N,t_N,u_N,A_p$ be the fixed quaternionic product, trace difference, smoothed trace and normalized derivative for $E_{225}$ with reference $E_{400}$ in [the dilogarithm criterion](../notes/2026-12-08-a-rational-dilogarithm-series-whose-frobenius-integrality-tests-the-entire-hamilton-derivative.md). Write $|p|_p=p^{-1}$. Set
$$
 a_n=u_n/n^2,\quad I(n)=\prod_{p\ {\rm inert\ in}\ K}p^{v_p(n)},\quad
 b_n=\begin{cases}t_{nI(n)}/n^4 &(n,30)=1,\\0&\text{otherwise},\end{cases}
 \quad F(z)=\prod_{n\ge1}(1-z^n)^{a_n},\quad
 G(z)=\prod_{n\ge1}(1-z^n)^{b_n}.
 \tag{1}
$$
Both products lie in $1+z\mathbf Q[[z]]$, using the binomial expansion at zero. The index $nI(n)$ doubles every inert exponent and preserves every split exponent. Every sample $P^2q$ of [the simultaneous-prime theorem](../notes/2026-12-08-simultaneous-prime-values-with-a-nonzero-hecke-multiplier-in-the-principal-hamilton-product.md), with $P$ supported at inert primes and $q$ split, occurs at the index $Pq$ of $G$.

## Exact radii at the original primes

At a sufficiently large good inert prime $p$ let $R_p(H)$ be the Taylor convergence radius of $H$. Then
$$
 \begin{aligned}
 A_p=0 &\ \Longrightarrow\quad R_p(F),R_p(G)\ge1,\\
 0\ne A_p,\quad \nu=v_p(A_p)&\ \Longrightarrow\quad
 R_p(F)=p^{-(2+1/(p-1))/p^{2(\nu+1)}},\qquad
 R_p(G)=p^{-(2+1/(p-1))/p^{\nu+1}} .
 \end{aligned}
 \tag{2}
$$
Here $\nu$ is a nonnegative integer. The pure-shell congruence expresses $A_p$ as the limit of $-\delta\log_p U_{p^{2m}}/(24(-p)^m)$, each term in $\mathbf Q_p$ by conjugation. Integrality follows from the bounded original signed coefficient and fixed finite-table normalization after its fixed exceptions.

At $p^{2m}\parallel N$ the mixed-shell logarithm congruence and integrality of $c(N/p^{2m})$ imply
$$
 v_p(t_N)\ge 2\min(2m,m+\nu),
 \tag{3}
$$
with $\nu=+\infty$ if $A_p=0$. At $N=p^{2m}$ there is equality when $m>\nu$ since $c(1)=1$. Also $t_N$ is integral at this $p$ for every $N$. Consequently $a_n$ is integral when $v_p(n)$ is odd or zero. When $v_p(n)=2m$ one has $v_p(a_n)\ge -2\max(0,m-\nu)$. Likewise $v_p(b_n)\ge-2\max(0,m-\nu)$ when $v_p(n)=m$. At pure indices both bounds are equalities for $m>\nu$. These statements allow every complementary factor, even when its scalar vanishes. For $\nu=+\infty$ the exponents are all in $\mathbf Z_p$, and all binomial series have integral coefficients.

For $v_p(a)<0$ the series $(1-X)^a$ and its inverse have radius $p^{v_p(a)-1/(p-1)}$, as $v_p\binom{a}{k}=kv_p(a)-v_p(k!)$. In $G$ the greatest possible loss of log radius at $v_p(n)=m>\nu$ is
$$
 \frac{2(m-\nu)+1/(p-1)}{p^m}\log p .
$$
This decreases strictly for $m\ge\nu+1$. At $m=\nu+1$ only $n=p^m$ attains the maximum, since every other such $n$ is at least $2p^m$. At the pure index (3) gives equality. For $F$ use the same argument with $p^{2m}$ in the denominator. All remaining factors and their reciprocals converge on a disk of strictly larger radius than the exceptional factor. Indeed take a closed radius $r$ strictly below that common larger bound and below one. For integral exponents the difference from one has norm at most $r^n$. For negative valuations its binomial terms are bounded by successive powers of $p^{-v_p(a)+1/(p-1)}r^n$, tending to zero with $n$ because $-v_p(a)\ll\log n$. Multiplication by the remaining invertible germ cannot remove the extremal factor's radius. This proves (2).

Both products are bounded and holomorphic in the complex unit disk, since $0\le a_n,b_n\le4/n^4$ and $|1-z^n|^{a_n}\le2^{a_n}$, with the same bound for $b_n$. For a positive exponent at $n$ the product tends radially to zero at every $n$th root of unity; the complementary factors obey the same uniform upper bound. For $F$ positive indices are unbounded by [the private split prime](../notes/2026-12-08-a-private-split-prime-in-the-principal-hamilton-product-on-every-prescribed-progression-of-even-depths.md). For $G$ the simultaneous-prime theorem supplies unbounded $Pq$. The dense radial zeros, constant coefficient one and identity theorem prove both natural boundaries.

## An upper bound for each split valuation

For all split $\ell$ outside a fixed finite old set and all $N$ prime to $30$ one has
$$
 |v_\lambda U_N|\ll_\epsilon N^{2/3+\epsilon},\qquad \lambda\mid\ell .
 \tag{4}
$$
Use the two finite-character slots in [the rational Hecke source, (8) and (9)](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md). A nonzero orientation term at depth $h\ge1$ requires that the two character values at $\lambda,\bar\lambda$ have different $h$th powers. The ray character in that slot differs from its conjugate. Its weight-one Hecke theta series is cuspidal by the dihedral theta-series criterion. Removing old Euler factors gives finite combinations of fixed dilations of these cusp forms. In the other slot use the full weight-one modular form, subtracting its constant coefficient to get the positive-norm series whenever necessary. Thus up to bounded coefficients use the coefficient at $n=d^2 N$ of
$$
 C(Dz)E(z),\qquad D=\ell^h,
 \tag{5}
$$
and possibly a constant multiple of $C(Dz)$. Here $d$ is fixed and $C,E$ run through fixed finite lists of holomorphic modular forms with $C$ cuspidal. Formula (5) uses the upper half-plane variable. All fixed dilations, including the relative factor two between slots, are incorporated into $C,E$. The unary correction has coefficients $\ll_\epsilon n^\epsilon$ by the binary norm count.

For $D\le n^{1/3}$ the coefficient of (5) is $\ll_\epsilon D^{1/2+\epsilon}n^{1/2+\epsilon}$. Indeed (5) is cuspidal of weight two with fixed baseline level times $D$. Its Petersson norm, with the group index divided out before taking the square root, is $\ll D^{-1/2}\sqrt{\log(2D)}$. Split the integral into translates of the standard level-one domain. For each $\gamma\in\mathrm{SL}_2(\mathbf Z)$ reduce $\mathrm{diag}(D,1)\gamma$ by an integral left matrix to upper triangular form $(A,B;0,C_0)$ with $AC_0=D$, $A,C_0>0$. The weight-one transform of $C(Dz)$ is $C_0^{-1}C_\gamma((Az+B)/C_0)$ for a transform of the fixed cusp form, uniformly bounded as below over the finite classes up to unitary characters. On $\sqrt3/2\le y\le D$ use the global cusp bound $|C_\gamma(w)|\ll(\Im w)^{-1/2}$ to obtain $\ll(Dy)^{-1/2}$. On $y\ge D$ retain the full bound $\ll C_0^{-1}\exp(-c D y/C_0^2)$ for fixed $c>0$. Its squared integral in $y$ is at most $O(D^{-1})$, uniformly in $C_0$. The lower portion contributes $O(\log(2D)/D)$. The transformed undilated $E$ is uniformly bounded throughout the standard domain, including its cusp. Integrating the square with weight $dx\,dy$ and averaging proves the norm estimate. Apply [Schulze-Pillot and Yenirce, Theorem 12](https://arxiv.org/pdf/1602.01803), the dimension bound $\dim S_2(\Gamma_0(M),\chi)\ll_\epsilon M^{1+\epsilon}$ and the divisor bound. The square roots of the dimension and the level together cost $D^{1+\epsilon}$. All implied constants are uniform in $\ell,h$.

For $D>n^{1/3}$ the two positive-norm slots contribute $\ll_\epsilon(n/D)n^\epsilon$. There are at most $n/D$ choices of the positive norm in the dilated slot and for each choice the product of the two representation numbers is $\ll_\epsilon n^\epsilon$ by ideal factorization. Terms with $D>n$ vanish. The sum over $h$ costs $O(\log(2n))$. Both ranges give the exponent $2/3+\epsilon$ after decreasing intermediate epsilons. The primitive Möbius sum over $k^2\mid N$ preserves this bound since $\sum k^{-4/3}$ converges. This proves (4).

## The divergent split contribution for the first product

For each good split $\ell$, (4) gives $v_\ell(a_n)\ge-O_\epsilon(n^{2/3+\epsilon}+\log(2n))$. Indeed $v_\ell(t_n)\ge-|v_\lambda U_n|$ and the other denominators are fixed-degree polynomials. Thus
$$
 zF'(z)/F(z)=-\sum_{n\ge1}L_n z^n,\qquad
 L_n=\sum_{d\mid n}d a_d
 \tag{6}
$$
has radius at least one at each such $\ell$, taking $0<\epsilon<1/3$. Consequently $F$ has no zero in any open disk about zero of radius at most one on which it converges. A zero away from the origin gives a pole in the logarithmic derivative, contradicting (6).

The private-prime construction with fixed $k$ gives a positive-density set of split rational primes $\ell$ with $N=(\ell+2k)/3$ prime to $30$, $\ell>3N/2$, and $v_\lambda V_N=18D_*\ne0$ for a specified prime above $\ell$. Indeed it suffices that one degree-one prime of $K$ belong to a single fixed ray class. Its rational primes contain a Chebotarev conjugacy class in the normal closure. Since $U_N=V_N^2$, the trace in $t_N$ gives $v_\ell(t_N)=-36|D_*|$. Here $\ell>N$, so $\ell\nmid O(N)N$. A factor in the denominator $N^2+N+1$ can only decrease the valuation. Hence $v_\ell(a_N)\le-36|D_*|$.

Take $r<\min(1,R_\ell(F))$ in the value group of $\mathbf C_\ell$. The Newton polygon for a zero-free function with constant coefficient one gives Gauss norms one for $F$ and $1/F$ on the closed disk of radius $r$. Thus $|L_d|_\ell\le r^{-d}$ by (6), using the bound for $zF'$ on this disk. Möbius inversion and $\ell\nmid N$ give $|a_N|_\ell\le r^{-N}$. Consequently on this positive-density set
$$
 R_\ell(F)\le\ell^{-36|D_*|/N},\qquad
 \sum_{\ell\ {\rm split}}\log^+(1/R_\ell(F))=+\infty .
 \tag{7}
$$
Here $N=(\ell+2k)/3$ and on a positive-density set of primes the sum of $(\log\ell)/\ell$ diverges. This split-place loss is unconditional. Formula (2) places the entire physical valuation in a convergence radius. These estimates leave open an upper bound for $v_p(A_p)$ at infinitely many inert primes.
