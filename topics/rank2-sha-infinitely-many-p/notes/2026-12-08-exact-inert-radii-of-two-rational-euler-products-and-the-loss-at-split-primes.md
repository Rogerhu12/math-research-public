# Exact inert radii of two rational Euler products and the loss at split primes

Let $U_N,t_N,u_N,A_p$ be the fixed quaternionic product, trace difference, smoothed trace and normalized derivative for $E_{225}$ with reference $E_{400}$ in [the dilogarithm criterion](2026-12-08-a-rational-dilogarithm-series-whose-frobenius-integrality-tests-the-entire-hamilton-derivative.md). Write $|p|_p=p^{-1}$. Set
$$
 a_n=u_n/n^2,\quad I(n)=\prod_{p\ {\rm inert\ in}\ K}p^{v_p(n)},\quad
 b_n=\begin{cases}t_{nI(n)}/n^4 &(n,30)=1,\\0&\text{otherwise},\end{cases}
 \quad F(z)=\prod_{n\ge1}(1-z^n)^{a_n},\quad
 G(z)=\prod_{n\ge1}(1-z^n)^{b_n}.
 \tag{1}
$$
Both products lie in $1+z\mathbf Q[[z]]$, using the binomial expansion at zero. The index $nI(n)$ doubles every inert exponent and preserves every split exponent. Every sample $P^2q$ of [the simultaneous-prime theorem](2026-12-08-simultaneous-prime-values-with-a-nonzero-hecke-multiplier-in-the-principal-hamilton-product.md), with $P$ supported at inert primes and $q$ split, occurs at the index $Pq$ of $G$.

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

Both products are bounded and holomorphic in the complex unit disk, since $0\le a_n,b_n\le4/n^4$ and $|1-z^n|^{a_n}\le2^{a_n}$, with the same bound for $b_n$. For a positive exponent at $n$ the product tends radially to zero at every $n$th root of unity; the complementary factors obey the same uniform upper bound. For $F$ positive indices are unbounded by [the private split prime](2026-12-08-a-private-split-prime-in-the-principal-hamilton-product-on-every-prescribed-progression-of-even-depths.md). For $G$ the simultaneous-prime theorem supplies unbounded $Pq$. The dense radial zeros, constant coefficient one and identity theorem prove both natural boundaries.

## An upper bound for each split valuation

For all split $\ell$ outside a fixed finite old set and all $N$ prime to $30$ one has
$$
 |v_\lambda U_N|\ll_\epsilon N^{2/3+\epsilon},\qquad \lambda\mid\ell .
 \tag{4}
$$
Use the two finite-character slots in [the rational Hecke source, (8) and (9)](2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md). A nonzero orientation term at depth $h\ge1$ requires that the two character values at $\lambda,\bar\lambda$ have different $h$th powers. The ray character in that slot differs from its conjugate. Its weight-one Hecke theta series is cuspidal by the dihedral theta-series criterion. Removing old Euler factors gives finite combinations of fixed dilations of these cusp forms. In the other slot use the full weight-one modular form, subtracting its constant coefficient to get the positive-norm series whenever necessary. Thus up to bounded coefficients use the coefficient at $n=d^2 N$ of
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
