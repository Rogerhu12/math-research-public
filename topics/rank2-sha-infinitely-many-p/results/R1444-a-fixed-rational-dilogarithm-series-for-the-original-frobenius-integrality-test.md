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
