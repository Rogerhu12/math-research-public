# Holomorphic two-variable markings and an exact return at the single prime 43

Let $E:y^2=x^3+17$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\lambda=2+\delta$, and let $\sigma(z)=z+\cdots$ use $dz=dx/(2y)$. Put $V_m=H^0(E,\mathcal O(mO))$ in the sigma frame. We use the [actual six-factor source](2026-12-07-six-sigma-factors-and-the-original-exceptional-cones.md) and the [degree-34 inverse-moment theorem](2026-12-07-five-reflected-logarithms-and-a-marked-derivative-of-the-original-source.md).

## Five globally holomorphic markings

Write
$$
 c=(1,\delta,2,2\delta,\lambda,\bar\lambda),\quad
 S(z)=-\frac1{84}\prod_{i=1}^6\sigma(c_i z).
$$
Take $d\in\mathcal O_K^6$ with $\sum\bar c_i d_i=0$ and $D=\sum|d_i|^2>0$. Then
$$
 \mathcal F_d(z,w)=-\frac1{84}\prod_i\sigma(c_i z+d_i w)
 \ \in V_{34}\boxtimes V_D,\qquad
 \mathcal F_d(z,0)=S(z).
 \tag{1}
$$
Indeed the pullback polarizations of the six factors sum to $\operatorname{diag}(34,D)$. On either axis $[a]^*\mathcal O(O)=\mathcal O(\mathrm N(a)O)$ for $a\ne0$: the sum of the kernel points is zero. The only possible obstruction to this sum vanishing is a unique nonzero point of order two, excluded since $2$ is inert in $K$. The restrictions on the axes and the zero cross-polarization determine the line bundle on the product. In the physical sigma frame the same statement follows from sigma quasi-periodicity: for the equianharmonic lattice $\eta(\alpha h)=\bar\alpha\eta(h)$, so the mixed exponential cancels. The axis semicharacters agree by the preceding kernel sum, or directly by reduction modulo $2$ in $\mathcal O_K$. Factors with zero coefficient on an axis pull back a constant line; the identification of the line bundle uses its rigidification, independently of whether the individual section vanishes on the axis. The Taylor coefficients are algebraic. Since each $V_m$ has an algebraic rational-function basis in the sigma frame, finitely many Taylor coefficients recover its coordinates; this also proves algebraicity in the tensor product.

Set $\zeta=D_z\log\sigma$. Differentiating (1) in the second coordinate gives
$$
 H_d=\left.\partial_w\mathcal F_d\right|_{w=0}
    =S\sum_i d_i\zeta(c_i z)\in V_{34}^{(5)}.
 \tag{2}
$$
The superscript denotes the eigenspace $H(uz)=u^5H(z)$ for $u\in\mu_6$. The second tensor factor has a fixed frame around $O$, so the derivative is a genuine first-factor section. The map $d\mapsto H_d$ extends to an isomorphism from the five-dimensional algebraic hyperplane $\sum\bar c_i d_i=0$. Indeed, divide a zero section by $S$. The poles at primitive $\lambda$- and $\bar\lambda$-division points separately kill the last two coefficients. A point of $E[2\delta]$ of exact annihilator $(2\delta)$ then kills the fourth. Nonzero $\delta$-division and $2$-division points kill the second and third, and the pole at $O$ kills the first. Finally $V_{34}^{(5)}=\sigma^{34}xy\langle 1,x^3,x^6,x^9,x^{12}\rangle$ has dimension five.

Fix a good split $p>7$, the ordinary embedding and $\Omega_p$ of [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md). For a section $H$, write
$$
 J_p(H)=\int_{\mathbf Z_p^\times}\frac{\log_p\langle x\rangle}{\log_p(1+p)}\,d\nu_H(x),
 \qquad N_p(H)=\int_{\mathbf Z_p^\times} x^{-1}\,d\nu_H(x).
$$
Then each marked family $t\mapsto J_p(\mathcal F_d(z,tz))$, $t\in p\mathbf Z_p$, is defined by a bounded true additive convolution; its value and derivative at zero are
$$
 J_p(S),\qquad \frac{\Omega_p}{\log_p(1+p)}N_p(H_d).
 \tag{3}
$$
For the measure proof take six copies of the integral ordinary sigma measure, and write $X=\sum c_i x_i$, $Y=\sum d_i x_i$. Both are in $\mathbf Z_p$. The condition $X+tY\in\mathbf Z_p^\times$ is exactly $X\in\mathbf Z_p^\times$. On this set the convergent series for $\log(1+tY/X)$ gives the derivative by integration. Pushing forward $Y$ times the product measure under $X$ has Amice transform $\Omega_p H_d$. This proves (3), including the constant. The unit mass throughout is the original zero unit mass. The five derivatives on the basis are independent: their values on any algebraic basis of the hyperplane are linearly independent over $\overline{\mathbf Q}$, by (2) and the inverse-moment theorem. For integral $t$ the section in (3) is everywhere holomorphic of degree $34+Dt^2$.

## An exact projection with denominator supported at 43

Take $d=(-\delta,-1,0,0,0,0)$, so $D=4$. Since $\sigma(\delta z)/\sigma(z)^3=\delta x(z)$, its logarithmic derivative gives
$$
 H_d=-\frac{S}{\delta}D_z\log x .
 \tag{4}
$$
The division identity follows by comparing its divisor and its leading term $\delta z^{-2}$. For $n\ge1$ put
$$
 A+B\sqrt{-34}=(3+\sqrt{-34})^{2n},\qquad M=43^n,
 \qquad G=\begin{pmatrix}A&-2B\\17B&A\end{pmatrix}.
$$
Here $B$ denotes this integer coefficient, not the coefficient of $E$. Then
$$
 A^2+34B^2=M^2,\qquad G^t\operatorname{diag}(34,4)G=M^2\operatorname{diag}(34,4).
$$
Both $A$ and $B$ are $43$-adic units: at the two places above $43$ the defining power is a unit and a multiple of $43^{2n}$ in opposite order. Take $n$ divisible by a fixed period so that $M\equiv1\bmod 136$, $A\equiv M\bmod136$, $B\equiv0\bmod136$. Such a period exists since the elements are units modulo $136$.

Let $P_z$ be the magnetic average in the first coordinate over all of $E[M]$, with the lift that fixes $[M]^*V_{34}$. Similarly let $P_w$ be the second-coordinate average at degree $4M^2$. For every $F\in V_{34}\boxtimes V_4$ one has
$$
 P_z G^*F=P_zP_wG^*F=\frac1M([M]\times[M])^* F .
 \tag{5}
$$
In particular restricting at $w=0$ gives
$$
 P_{E[M]}[\mathcal F_d(Az,17Bz)]=M^{-1} S(Mz).
 \tag{6}
$$
This is an actual projection in the high degree $34M^2$.

For the first equality of (5), given $u\in E[M]$ choose $v=2BA^{-1}u\in E[M]$. Then $(v,u)\in\ker G$, by the two displayed integer identities. Its magnetic translation fixes $G^*F$. The lifts used on this intersection agree: pullback by $G$ or by the scalar $M$ gives symmetric splittings, uniquely so on odd-order subgroups since their ratio would be a quadratic character. All translations by $E[M]^2$ commute at this high level. Averaging the first coordinate therefore makes the result invariant in the second.

Descending this double old projection gives a scalar endomorphism of $V_{34}\boxtimes V_4$. It commutes with its two full finite theta groups: use $G\equiv M I\bmod136$, including the half-pairing phases. The product of the two irreducible clock-and-shift representations is irreducible. To determine the scalar with its sign, use a real period as the unit of length and the complementary period $\tau$. In the usual theta trivialization (both levels even) test the product of the zero-characteristic sections
$$
 \theta_{m,0}(z)=\sum_{k\in\mathbf Z} e^{\pi i m\tau k^2+2\pi i mk z}
 \qquad(m=34,4).
$$
Set $D_0=\operatorname{diag}(34,4)$. In the product theta basis at high level, $G^*$ and $[M]^*$ of this test vector have coefficients one on the respective frequency sets
$$
 G^tD_0\mathbf Z^2/(M^2D_0\mathbf Z^2),\qquad
 MD_0\mathbf Z^2/(M^2D_0\mathbf Z^2)
$$
and zero elsewhere. Indeed, for a frequency $j=G^tD_0k$ its Gaussian exponent is $j^t(M^2D_0)^{-1}j=k^tD_0k$. The same holds for $M I$, including the quadratic change from the physical sigma frame. Both supports have $M^2$ elements. At $43$, $D_0$ is invertible and $G$ has Smith invariants $(1,M^2)$; away from $43$ both sets have trivial primary part. Thus the two supports intersect in $M$ elements. Orthogonality and equal norms of the finite theta basis give the ratio of the mixed inner product to the old self-inner product as $M/M^2$, proving (5).

For each fixed study prime $p\ne43$, take $n=n_0p^j$ with $n_0$ also making $(3+\sqrt{-34})^2/43$ and $43$ principal units at $p$. Then $u=A/M\longrightarrow1$, $v=17B/M\longrightarrow0$ and $u-1=O(v^2)$; all $v$ are nonzero. These facts also follow from $u^2+(2/17)v^2=1$ and the fact that $(3+\sqrt{-34})^2/43$ is not a root of unity, by its valuations at $43$. The logarithmic functional of the high section equals $J_p(\mathcal F_d(uz,vz))$, since the subsequent $[M]$ dilation adds the logarithm of $M$ times the zero unit mass. Consequently if $J_p(S)=0$ then
$$
 \lim_{j\to\infty} v^{-1}J_p\big((1-P_{E[M]})\mathcal F_d(Az,17Bz)\big)
   =\frac{\Omega_p}{\log_p(1+p)}N_p(H_d)\ne0 .
 \tag{7}
$$
The difference in (7) itself is a globally holomorphic section. Formula (6) accounts for the complete scalar-isogeny old part. The other translation characters at $43$ still occur; their nonvanishing in (7) does not establish nonvanishing of the native derivative in [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md). Translation and multiplicative torus character projections at $43$ are different operations.
