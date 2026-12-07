# R1228 — 原六 sigma 截面、两个无平移秩零乘积与固定广义 Jacobian 对数

日期：2026-12-07。会话：Astra-rank2-Sha-405cb21f-20261207。

**状态：以下是原来源的完整截面恒等式、所有单位掩码均保留的全深普通卷积公式，以及其反演奇部的固定代数点实现。它们不证明原导数在无穷多个素数处非零，主目标仍未完成。**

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


## Fixed algebraic point for the reciprocal-odd part

The quotient
$$
 R(z)=\frac{H(\gamma z)}{H(\bar\gamma z)}
$$
is an actual rational function on $E_1$ over $K=\mathbf Q(\delta)$: the degree-$26$ multipliers agree. Its apparent value at $O$ is $R(O)=1$.

The two zeros of $H$ are $T=(0,1)$ and $-T$, in $E_1[\delta]$. Each pulled-back zero is simple. Since the ideals $(\gamma)$ and $(\bar\gamma)$ are coprime, a point in the two zero sets is in $E_1[\delta]$, hence is $T$ or $-T$. Cancelling these two common zeros leaves a reduced zero and pole support $D$ with $24+24$ points, contained in $E_1[3\gamma]\cup E_1[3\bar\gamma]$ and disjoint from $O,T$. This also proves that no unspecified non-torsion divisor is being introduced.

The same CM13 polynomial calculation gives the linear coefficients at $x=0$:
$$
 \frac{H(\gamma z)}{\sigma(z)^{26}}
   =(640-384\delta)x+O(x^4),\qquad
 \frac{H(\bar\gamma z)}{\sigma(z)^{26}}
   =(640+384\delta)x+O(x^4).
$$
Consequently
$$
 R(T)=\frac{5-3\delta}{5+3\delta}
      =\omega^2\frac{\gamma}{\bar\gamma},\qquad
 \omega=\frac{-1+\delta}{2}.                                      \tag{3}
$$
The divisor of $R$ is supported on $D$. The universal property of the generalized Jacobian $J_D$ gives a homomorphism
$$
 R_*:J_D\longrightarrow\mathbf G_m,\qquad
 R_*\bigl(\operatorname{AJ}_D(T-O)\bigr)=R(T).
$$
Indeed on a degree-zero divisor $\sum n_PP$ away from $D$ the character is $\prod R(P)^{n_P}$, and Weil reciprocity makes it trivial on the defining modulus relations. Thus the point and the character are defined over the fixed field $K$.

For $p>13$ split in $K$, $\gamma/\bar\gamma$ is a $p$-adic unit. Its logarithm is nonzero: the kernel of $\log_p$ on $\mathbf Q_p^\times$ consists of powers of $p$ and roots of unity, whereas the nonzero $\gamma$- and $\bar\gamma$-valuations of this element exclude a root of unity. Therefore
$$
 \log_p R(T)=\log_p(\gamma/\bar\gamma)\ne0.                         \tag{4}
$$
This is a nonzero logarithm of one fixed algebraic point. It is a specified part of the original convolution, not an identification of the entire derivative.

To display the part exactly, retain the notation $a=\gamma/2$, $a'=\bar\gamma/2$ and $m=m_p(a)=m_p(a')$ from the preceding section. Define
$$
 E_p=
 F_p(a)+F_p(a^{-1})-F_p(a')-F_p((a')^{-1}).
$$
The variable-swap identities already proved give, with every unit mask retained,
$$
 \boxed{
 -336\delta L_p(S)=
 \frac{m}{2}\log_p R(T)+\frac12 E_p .
 }                                                               \tag{5}
$$
On the strong split ray where the degree-$34$ full Hecke action has its stated scalar, $m=1-\bar\pi^{-1}\ne0$. The first term of (5) is then nonzero for every such prime. The second term is the reciprocal-even difference of the same original bounded integral; neither the section identity nor the fixed-point argument says that it vanishes or cannot cancel the first term.

## Exact scope and connection to the whole primary group

Let $J_{17,p}$ be the original native derivative in R295 and R1227. Under the compatible $B=1$ frame used above, $S_{17}(z)=S_1(17^{1/6}z)/17$ identifies $L_p(S)$ with a nonzero normalization multiple of $\log_p(1+p)J_{17,p}$. Rescaling a formal generator by a unit does not alter this zero set: the change in the logarithmic integral is a scalar logarithm times the unit mass, which is zero for this original section.

Hence [R1227](R1227-the-original-anticyclotomic-derivative-detects-whole-primary-finiteness.md) yields, throughout this native good split range,
$$
 \Sha(E_{17}/\mathbf Q)[p^\infty]\text{ is finite}
 \quad\Longleftrightarrow\quad L_p(S)\ne0
 \quad\Longleftrightarrow\quad E_p\ne-m_p(a)\log_p R(T).             \tag{6}
$$
This criterion concerns the entire usual primary group. It still requires proof of the last inequality for infinitely many distinct primes. In particular, invertibility of the Amice series $H(2z)$ in an additive convolution algebra is not invertibility of its action on the logarithmic unit moment.

## Independent verification and references

The original line, normalization, CM13 division polynomial, all theta frames and the complete determining space are those of [R297](R297-jzero-actual-cm13-mass-kernel-cm7-product-and-angular-source.md), not a replacement section. The development note is [the two unshifted products](../notes/2026-12-07-the-original-six-sigma-source-as-a-difference-of-two-unshifted-rank-zero-products.md).

The root independently executed the integer-polynomial certificate and independently generated all six determining jets from $x''=6x^2$ and $(\log\sigma)''=-x$. Both exact computations passed on 2026-12-07. The latter produced
$$
 (0,-336,15808/5,-265516336/75075,
   201708913984/34563375,
   26899680239188256/8166934400625),
$$
without using the CM13 polynomial certificate to generate the coefficients. Finite dimensionality, rather than a numerical extrapolation, supplies the full section identity.
