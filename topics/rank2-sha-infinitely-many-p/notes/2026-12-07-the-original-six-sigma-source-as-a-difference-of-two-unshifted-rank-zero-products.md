# The original six-sigma section is a difference of two unshifted products of a rank-zero section

On $E_1:y^2=x^3+1$ use $x(z)=\wp(z)$, $\sigma(z)=z+\cdots$, $\delta^2=-3$, $\gamma=(7+\delta)/2$, and $\bar\gamma=(7-\delta)/2$. Let $H(z)=\sigma(z)^2x(z)$ and let $S$ be the degree-$34$ source of [R297, (2)](../results/R297-jzero-actual-cm13-mass-kernel-cm7-product-and-angular-source.md) in the $B=1$ coordinates, normalized by $[z^6]S=1$. Then there is an identity of full holomorphic sections
$$
 \boxed{\,H(2z)\big(H(\gamma z)-H(\bar\gamma z)\big)=-336\delta\,S(z).\,}       \tag{1}
$$
Here $H$ is the fixed auxiliary section with nonzero central mass attached to the level-$36$ rank-zero curve. Both arguments in each product start at the origin.

## Exact coefficient proof

The matrix $\left(\begin{smallmatrix}2&\bar\gamma\\ \gamma&-2\end{smallmatrix}\right)$ has Hermitian norm $17I$, since $4+13=17$. Its two marginals on $H(2z+\bar\gamma w)H(\gamma z-2w)$ differ by the left side of (1); $H$ is even. A direct univariate proof suffices. Write $x=z^{-2}\sum_{m\ge0}x_m z^{6m}$ and $\log(\sigma/z)=\sum_{m\ge1}\ell_m z^{6m}$. With $x_0=1$, $x_1=-1/7$, the differential equation $x''=6x^2$ and the sigma equation give
$$
 ((6m-2)(6m-3)-12)x_m=6\sum_{j=1}^{m-1}x_jx_{m-j}\quad(m\ge2),
 \qquad \ell_m=-\frac{x_m}{6m(6m-1)}.
$$
Define $D_s=(\gamma^s-\bar\gamma^s)/\delta$, so $D_0=0,D_1=1$ and $D_{s+2}=7D_{s+1}-13D_s$. If $H=\sum h_m z^{6m}$, the coefficient in the left side of (1) divided by $\delta$ at $z^{6n}$ is
$$
 r_n=\sum_{l=0}^n 2^{6(n-l)} h_{n-l}h_l D_{6l}.
$$
In particular $h_1=-2/15$, $D_6=2520$. The complete determining list for $0\le n\le5$ is
$$
 (0,-336,15808/5,-265516336/75075,\ 
        201708913984/34563375,\ 26899680239188256/8166934400625).
$$
For verification define $e_j=4^{-j}\sigma^{34}x^{2+3j}$ for $0\le j\le5$. The coefficients $r_n$, expressed in that basis using the two recurrences above, are
$$
 (6144,15360,9216,162816,-86016,0)
 =-3072(-2,-5,-3,-53,28,0).
$$
From R297 the latter vector in parentheses represents $7S/64$. Indeed the coefficient polynomials for $S$ there are $x^2(7x^{12}-53x^9-12x^6-80x^3-128)/7$. For completeness, the coefficient conversion may be performed by taking $Z=z^6$, $X(Z)=\sum_{m=0}^5x_mZ^m$, $L(Z)=\sum_{m=1}^5\ell_mZ^m$, and using $h_m=[Z^m]\exp(2L)X$. The $e_j$ column at $n$ is $4^{-j}[Z^{n-5+j}]\exp(34L)X^{2+3j}$; negative indices are zero.

Both sides are in the same $\mu_6$-invariant degree-$34$ theta space: $\eta_{\alpha\lambda}=\bar\alpha\eta_\lambda$ for a CM endomorphism $\alpha$, so pullback of $H$ has the theta multiplier of degree $2N(\alpha)$, and $8+26=34$. Division by $\sigma^{34}$ identifies that invariant space with the six displayed monomials in $x$; they have distinct leading orders $30,24,18,12,6,0$. The coefficient comparison proves (1) to all orders. Duplication also gives $H(2z)=\sigma(z)^8 x(x^3-8)$, hence (1) implies the individual difference formula
$$
 H(\gamma z)-H(\bar\gamma z)
 =-48\delta\,\sigma(z)^{26}x(x^3+1)(7x^6-4x^3+16).
$$

There is also a certificate using only integer polynomial arithmetic, independent of these six series coefficients. In R297 (4) write $Q_{13}=\gamma(A+\delta B)/13$ with $A=13x^6+26x^3+40$ and $B=78x^3+24$. Let $P=(A+\delta B)/13$ and $X=x^3$. R297 (7)–(8) yield
$
 H(\gamma z)/\sigma(z)^{26}
 =13xP^2-4(X+1)(P''P-(P')^2)-6x^2P'P.
$
Subtract the conjugate, use $H(2z)/\sigma^8=x(X-8)$, and multiply out. The [standalone CM13 polynomial certificate](../scripts/certify_unshifted_cm13_rank_zero_products.mjs) checks both the difference formula and (1) as polynomial identities over $\mathbf Z$ after clearing $13^2$.

## A single unit condition in the ordinary transform

Take any good ordinary split prime on which the native six-sigma Amice measure of [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md) is defined and the displayed fixed sections are integral after a common scaling. Choose compatible formal generators in the $B=1$ and $B=17$ coordinates, using $S_{17}(z)=S_1(17^{1/6}z)/17$. Write $\nu_H$ for the measure of the normalized $H$ in the common frame and $L_p(S)=\int_{\mathbf Z_p^\times}\log_p x\,d\nu_S(x)$. The ordinary formal group intertwines a scalar $\alpha\in\mathcal O_K$ with multiplication by its chosen $p$-adic embedding in the Amice variable. Multiplication of two transforms is additive convolution. Thus (1) gives the exact single-unit formula, when $p>13$,
$$
 \begin{aligned}
 -336\delta L_p(S)=\int_{\mathbf Z_p^2}
 \big[&{\bf1}_{2u+\gamma v\in\mathbf Z_p^\times}\log_p(2u+\gamma v)\\
     -&{\bf1}_{2u+\bar\gamma v\in\mathbf Z_p^\times}\log_p(2u+\bar\gamma v)\big]\,
 d\nu_H(u)d\nu_H(v).
 \end{aligned}                                                     \tag{2}
$$
At a nonunit argument the corresponding summand is defined to be zero. The masks in the two summands are independent; intersecting them would change the integral. There is no condition on the separate source variables. No full-$T_p$ scalar or level-$68$ split ray was used. The coordinate conversion above preserves nonvanishing of the normalized native ordinary derivative.

An explicit one-variable symmetry of the remaining comparison is as follows. For a $p$-adic unit $d$ put
$$
 F_p(d)=\int{\bf1}_{u+dv\in\mathbf Z_p^\times}\log_p(u+dv)\,d\nu_H(u)d\nu_H(v),
 \qquad m_p(d)=\int{\bf1}_{u+dv\in\mathbf Z_p^\times}\,d\nu_H(u)d\nu_H(v).
$$
Since the two measures are identical, swapping $u,v$ gives $m_p(d)=m_p(d^{-1})$ and $F_p(d)=F_p(d^{-1})+m_p(d)\log_p d$. By (1) and the native zero unit mass, $m_p(\gamma/2)=m_p(\bar\gamma/2)$, so the factors $\log_p2$ cancel from (2). Writing $a=\gamma/2$, $a'=\bar\gamma/2$, one gets exactly
$$
 -336\delta L_p(S)=F_p(a)-F_p(a')
 =m_p(a)\log_p a+F_p((4/13)a')-F_p(a').
$$
The last difference is the change of the same integral when its slope is multiplied by the fixed rational $4/13$. On the strong split ray of the degree-$34$ scalar Hecke action the common mass is $1-\bar\pi^{-1}$, using the unscaled section $H(2z)H(\gamma z)$ of value one at zero. The nonzero fixed logarithm on that ray does not determine the full difference. The two slopes have product $13/4$, so swapping the two identical input measures does not identify them. This argument supplies (2) at native ordinary primes, and still leaves nonvanishing at infinitely many primes open.

## An algebraic point accounts exactly for the part antisymmetric under inversion of the slope

Put $a=\gamma/2$, $a'=\bar\gamma/2$ as before and let
$$
 R=\frac{H(\gamma z)}{H(\bar\gamma z)}\in K(E_1)^\times.
$$
The theta multipliers of numerator and denominator agree, so this is an elliptic rational function. Its value at $O$ is $1$. The zeros of $H$ are the two nonzero points of $E_1[\delta]$, each simple. The preimages of these two points under $[\gamma]$ and $[\bar\gamma]$ have exactly these same two points in common: a point in the intersection is killed by both $\delta\gamma$ and $\delta\bar\gamma$, whose ideal greatest common divisor is $(\delta)$. Consequently the reduced support $D$ of the divisor of $R$ consists of 24 zeros and 24 poles. For $T=(0,1)$ the common simple factors cancel. In the notation of the direct polynomial proof the coefficients of $x$ in $H(\gamma z)/\sigma^{26}$ and $H(\bar\gamma z)/\sigma^{26}$ are $640-384\delta$ and $640+384\delta$, respectively. Thus
$$
 R(T)=\frac{5-3\delta}{5+3\delta}
 =\frac{1-\delta}{1+\delta}\frac{\gamma}{\bar\gamma}.
$$
The first factor on the far right is a root of unity. The second has nonzero valuations at the primes over $13$. The map $R:E_1-D\to\mathbf G_m$ induces a character of the generalized Jacobian $J_D$ based at $O$. Concretely it evaluates a divisor $\sum n_i[P_i]$ on $R$ by $\prod_i R(P_i)^{n_i}$; Weil reciprocity makes this trivial for divisors of functions congruent to one along $D$. Hence the fixed point $[T-O]\in J_D(K)$ has toric image $R(T)$ of infinite order, and its $p$-adic logarithm in this quotient is $\log_p(\gamma/\bar\gamma)\ne0$ at every good split $p>13$.

Set $F_p^+(d)=(F_p(d)+F_p(d^{-1}))/2$. The swap formula and the equality of the two masses give the full decomposition
$$
 -336\delta L_p(S)=\tfrac12m_p(a)\log_p R(T)
                         +F_p^+(a)-F_p^+(a').
$$
This identifies an exact summand of the original logarithmic integral with the logarithm of a fixed generalized-Jacobian point. To identify the whole integral with an algebraic point, the two inversion-invariant values on the right still require a comparison.

A small direct check can be made without choosing a CM period. Let $s_{p-1}=[z^{p-1}]S$ and $f_{\gamma,p-1}=[z^{p-1}]H(2z)H(\gamma z)$. Put $\ell(x)=\log_p(x)/\log_p(1+p)$. On units $\ell(x)\equiv(1-x^{p-1})/p\bmod p$. The zero unit mass of $S$ lets one replace its log moment by minus its full $(p-1)$st moment divided by $p$ modulo $p$. The complement contributes $0\bmod p^2$ to this full moment. Also $m_p(a)$ modulo $p$ is the full $(p-1)$st moment of $H(2z)H(\gamma z)$, since $2^{p-1}\equiv1\bmod p$. Thus whenever the denominators are units the ratio of $-336\delta L_p(S)$ to $\frac12m_p(a)\log_p R(T)$ reduces to
$$
 \frac{672\delta (s_{p-1}/p)}{f_{\gamma,p-1}\ell(\gamma/\bar\gamma)} \pmod p.
$$
The common factor $(p-1)!\Omega^{p-1}$ from the two moments cancels. The six-coefficient recurrence in this note gives $(\delta,s_{p-1}\bmod p^2,f_{\gamma,p-1}\bmod p,\ell(\gamma/\bar\gamma)\bmod p)=(4,57,12,4)$ at $p=19$, and $(11,806,3,1)$ at $p=31$. The ratios are respectively $16\bmod19$ and $18\bmod31$. In particular the inversion-invariant remainder cannot simply be discarded.

## An obstruction for an algebraic family of these integrals as the slope varies

Fix a prime on the strong ordinary ray above and $d_0\in\mathbf Z_p^\times$. Put $U=\mathbf Z_p^\times$. On $d_0+p\mathbf Z_p$ the unit condition in $F_p$ is constant. Push the restricted product measure forward by $w=v/(u+d_0v)$ and denote the resulting bounded measure on $\mathbf Z_p$ by $\lambda$. Termwise differentiation of the convergent logarithm gives
$$
 F'_p(d_0+h)=\int\frac{w}{1+hw}\,d\lambda(w),\qquad |h|_p<1 .
$$
Write $e$ for the scalar of the normalized $\pi$-core on the unique $\mu_6$-invariant line of degree two. The two transverse Fourier lines give the unnormalized scalar complex absolute value $\sqrt p$, as in the [ordinary toric calculation](https://github.com/Rogerhu12/math-research-public/commit/4976909ac8d01099377aff6622b3d4d525b1e2de). Thus $e$ and $1-e$ are both nonzero. Iterating the core at the origin gives $\nu_H(p^n\mathbf Z_p)=e^n$ since $H(0)=1$. When $v\in p^n U$ with $n\ge1$, the mask is exactly $u\in U$ and $v_p(w)=n$. Consequently $\lambda(p^n U)=e^n(1-e)^2\ne0$ for every $n\ge1$.

For completeness the Cauchy transform $C(z)=\int(z-w)^{-1}\,d\lambda(w)$ of any bounded measure of infinite support on $\mathbf Z_p$ is transcendental over $\mathbf C_p(z)$. It is analytic on the complement of $\mathbf Z_p$ in the projective line, including infinity. That rigid domain is connected: exhaust it by complements of the finitely many disjoint open disks covering the residue classes modulo $p^n$, with radii strictly between the adjacent absolute values $p^{-n}$ and $p^{1-n}$. These complements are connected rational domains containing infinity. Thus any polynomial relation valid near infinity holds on the whole domain. Take a separable irreducible relation and a point of $\mathbf Z_p$ away from its finite discriminant and leading-coefficient locus. On a sufficiently small $\mathbf C_p$-disk around this point all its roots are analytic functions by the implicit function theorem. For each smaller $\mathbf Z_p$-ball $y+p^n\mathbf Z_p$ there is a connected annulus $p^{-n}<|z-y|_p<p^{1-n}$ inside this disk. There $C$ must be one of the analytic roots, so its Laurent residue is zero. Expansion of $(z-w)^{-1}$ on the annulus gives that residue exactly as $\lambda(y+p^n\mathbf Z_p)$, by separating $w$ inside and outside the ball. All small balls away from finitely many points then have mass zero, contradicting infinite support.

The rational substitution $z=-1/h$ identifies algebraicity of $F'_p$ with that of $C$ (up to rational functions and factors). Also $(F^+_p)'=F'_p-m_p(d_0)/(2d)$ on the disk. This rules out realizing the varying slope primitive, even on an algebraic finite cover of the slope line, as the integral of an algebraic differential. The two isolated CM slope values in the original formula remain outside this obstruction.
