# R9. Isogeny differences raise the native Mellin order and the original marked unit is primitive for each such difference

**已证明。** 对每个固定整数 $a>1$，同一个有理运算把一个严格 Coleman 单位的原始 Mellin 阶在每个充分大惰素数恰好提高一。迭代可造任意高阶的固定有理变体。另一方面，原联合单位 $R_*$ 的真实权一 Mellin 函数在每一个允许惰素数都不能由此运算作用在任何同载体有理严格单位上得到，即使该单位允许随 $p$ 变化。此处判别的是完整函数的有理来源，没有给出原函数二阶或三阶系数的非消失。

Use the fixed $E_1:y^2=x^3-x$, $L=\mathbf Q(i,\sqrt{137},\sqrt{219})$, and
$$
 R_*=R_{137}R_{219}([i]^*R_{219})
$$
from [Astra-ShaPair R6](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). In this result the joint unit is specifically that of R6. In R6 notation the native combined Mellin function is $M_J=-M_{R_*}/4$. Its finite moments use $d^{k/2}c_k(d)$ with multipliers $1,1+i$. No equality with the different common-conductor statistic $\mathcal J_m$ of R8 is used. Write $p\equiv3\bmod4$, $p\ge7$, $p\nmid a$, outside the fixed exceptional set in R6, $N=p^2-1$, $\Phi=\mathbf Q_{p^2}$. Use a single choice of primitive Fourier period on this same carrier $E_1$ throughout.

## Exact norm and Fourier transform

For a rational function $R$ regular and invertible at the origin, normalized by $R(O)=1$, define
$$
 \mathcal D_a R=\frac{[a]^*R}{R^a},\qquad
 L_aD=[a]^*D-aD .
$$
Their divisors satisfy $\operatorname{div}(\mathcal D_aR)=L_a\operatorname{div}R$. Pullback and multiplication are taken on the actual elliptic curve.

Suppose $\operatorname{Norm}_{[-p]}R=R$ as a literal identity. Then $\operatorname{Norm}_{[-p]}\mathcal D_aR=\mathcal D_aR$. Indeed $[a]$ permutes $\ker[-p]$, so for an indeterminate point $P$ the product of $R([a]P+[a]T)$ over $T\in E_1[p]$ is $(\operatorname{Norm}_{[-p]}R)([-p][a]P)$. This proves commutation of the norm with this pullback, with no multiplicative constant. R6 proves exactly this norm for $R_{137},R_{219},R_*$, with $\sigma_{-p}=1$ on $L$. For the general prime-to-marking distribution relation with an additional $[\alpha]$, commutation holds when $[a]$ is a bijection on $\ker[\alpha]$; the coefficient Galois action commutes with $[a]$. Only the literal norm for $[-p]$ is needed. The pullback, powers and quotient of the original integral formal-disk units are again integral units with constant one. Their displayed rational sources are fixed independently of $p$.

Take the scalar weight-zero function obtained by taking the weight-one component of $d\log R$ and dividing by the original invariant differential $dZ$, with $Z=\bar\lambda z_E$ as in R6. Let $\mu_R$ be the resulting additive Schneider–Teitelbaum distribution on $\mathcal O_\Phi$. Multiplication by $[a]$ acts on the scalar function as $f(z)\mapsto a f(az)$ in the logarithm. The leading factor is the pullback of the differential. This commutes with the tame projection, since all unit scalar multiplications commute. In the Fourier correspondence the substitution $f(w)\mapsto f([a]w)$ corresponds to the pushforward of $\mu$ by $x\mapsto ax$, by evaluation against the character kernel. Uniqueness of the transform gives
$$
 \mu_{\mathcal D_a R}=a\big([a]_*\mu_R-\mu_R\big).
$$
The equality uses the same Fourier coordinate, also for a quotient of rational functions. The map $x\mapsto ax$ preserves $\mathcal O_\Phi^\times$ since $p\nmid a$. For
$$
 M_R(U)=\mu_R\!\left(1_{\mathcal O_\Phi^\times}
                \exp(NU\log\langle x\rangle)\right)
$$
we consequently have on the closed unit disk
$$
 \boxed{\quad M_{\mathcal D_aR}(U)=a\bigl(\exp(NU\log_p\langle a\rangle)-1\bigr)M_R(U).\quad} \tag{1}
$$
In finite weight $k=1+Nm$ the corresponding derivative coefficient is multiplied by $a^k-a$, independently checking the tangent factor. The integer $a>1$ is not a root of unity. Since the $p$-adic logarithm on $1+p\mathcal O_\Phi$ is injective, $\log_p\langle a\rangle\ne0$ for every admissible $p$. The analytic factor in (1) has a simple zero at $U=0$, with derivative $aN\log_p\langle a\rangle$. Its quotient by $U$ is a nowhere zero analytic unit over $\Phi$ on the closed unit disk, by the convergent exponential series (after division by its nonzero constant, the other coefficients have positive valuation).

R6 proves $M_{R_*}(1)\ne0$ and finite order $e_{*,p}\ge2$. Iterating (1), the fixed rational function
$$
 \mathcal D_a^r R_*=
 \prod_{j=0}^r ([a^j]^*R_*)^{\binom rj(-a)^{r-j}}
$$
has native order exactly $e_{*,p}+r$ at every admissible $p$. It remains nonconstant since its $k=1+N$ moment is $(a^k-a)^rh_k(R_*)\ne0$. Its torsion support remains prime to $p$ and the Galois action separating the two twist components commutes with the construction. The two original component functions likewise have nonzero high moments after the change. This changes the actual divisor, a necessary distinction from any statement about the original usual Selmer groups.

## A divisor obstruction for all integers $a>1$

Let $D\ne0$ be a finite divisor in characteristic zero, allowing characteristic-zero scalar coefficients, all of whose support points have the same exact positive additive order $M$. Then
$$
 D\notin L_a\operatorname{Div}(E)\quad\text{for every }a>1.       \tag{2}
$$
Suppose $D=L_a C$. First $C$ is supported on torsion. Otherwise choose a class $v\ne0$ of a support point in $E/\operatorname{tors}$ such that $v/a$ is absent from the finitely many classes of that support; such a class exists since repeated division has distinct classes. Every $[a]$-preimage of the chosen point then has nonzero coefficient in $L_aC$, contradicting torsion support. Here $E$ is over an algebraically closed characteristic-zero field.

For $\ell\mid a$ put $s=v_\ell(a)>0$ and let $r$ be the maximum exponent of the $\ell$-primary orders in the support of $C$. A point attaining $r$ has an $[a]$-preimage of $\ell$-primary order exactly $\ell^{r+s}$; this follows on the two copies of $\mathbf Q_\ell/\mathbf Z_\ell$, also when $r=0$. This preimage is outside the support of $C$. Its coefficient in $D$ equals the nonzero coefficient of its image since $[a]$ is étale. Hence $v_\ell(M)=r+s$. Starting from any point $T$ of the support of $C$, the whole forward $[a]$-orbit has $\ell$-primary exponent at most $r$. Thus $D$ vanishes everywhere on that orbit. Writing $c(T)$ for the coefficient in $C$, one gets $c([a]^nT)=a^n c(T)$ for every $n$. This contradicts the finite set of coefficients of $C$ in characteristic zero. This proves (2).

In the [fixed marked orbital calculation](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md), all retained points $P_{d,b}$ have exact Gaussian annihilator $d\bar\lambda$, $\lambda=(1+i)^3$. Their additive order is $4d$, since $\mathbf Z\cap(d\bar\lambda)=4d\mathbf Z$. The other points of each displayed divisor are obtained by sign and addition of $T_0=(0,0)$, which is killed by $1+i$. These operations preserve the exact dyadic Gaussian exponent three and the full odd part, hence preserve the order $4d$. The action of $[i]$ also preserves the order. In particular the nonzero divisor $D_{137}=\operatorname{div}(R_{137})$ has pure additive order $548$. If $D_*=\operatorname{div}(R_*)=L_a C$, extend to the full coefficient field an automorphism $\sigma$ fixing $i,\sqrt{219}$ and negating $\sqrt{137}$. R6 shows $(1-\sigma)D_*=2D_{137}$. Since $L_a$ commutes with $\sigma$, this contradicts (2). This also excludes the representation up to a constant and a nonzero integer power of $R_*$.

## The analytic quotient cannot come from any rational strict unit

For every individual admissible $p$, $M_{R_*}(U)$ is analytically divisible on the closed unit disk by the multiplier in (1). Nevertheless there is no rational strict norm-fixed unit $S$ on the same $E_1$, even chosen separately at that $p$, whose native Mellin function is this quotient. Here rational means a rational function on the elliptic curve, with the usual coefficients allowed in a field of characteristic zero embedded into $\mathbf C_p$; assume its native Fourier construction is defined and uses the same original invariant frame and Fourier generator.

Suppose such $S$ existed. The actual rational unit $H=R_*/\mathcal D_aS$ would have $M_H\equiv0$ by (1). At every integer $m\ge1$, the native Fourier identity for a strict unit gives
$$
 0=M_H(m)=(1+p^{Nm-1})(Nm)!\,\Omega_p^{-Nm}\,h_{1+Nm}(H).
$$
This is the distribution formula of the [primitive supersingular Mellin theorem](../../../rank2-sha-infinitely-many-p/results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md); it follows for each positive $m$ by applying the norm decomposition to the exponent $Nm$. All displayed scalars are nonzero. Thus all these Taylor coefficients of the rational differential vanish. We use formal series with algebraic operations: the finitely generated field of definition of these rational functions and of $\mu_N$ can be embedded in $\mathbf C$, respecting the chosen algebraic marking. All of the coefficient equalities transfer. A change from $Z=\bar\lambda z_E$ to $z_E$ is a fixed nonzero scaling and does not change these vanishing statements.

In complex uniformization put $f(z)=d\log H(\exp_{E_1}z)/dz$. The functions
$$
 H_N(z)=\tfrac1N\sum_{\zeta\in\mu_N} f(\zeta z),\qquad
 f_4(z)=\tfrac14\sum_{\epsilon\in\mu_4} f(\epsilon z)
$$
satisfy that $H_N$ is constant, by its full Taylor series and meromorphic continuation. Then $f_4$ is constant as well. Indeed, if it had a pole, a whole translate of $\Lambda=\beta\mathbf Z[i]$ would be poles. Distinct cosets of $\mu_4$ in $\mu_N$ give rotated lattices with zero intersection, since the ratio of two nonzero elements in $\Lambda$ belongs to $\mathbf Q(i)$. Any two translates of the distinct rotated lattices therefore meet in at most one point. There are finitely many pole cosets for each of finitely many rotations. Hence the sum of those rotations, which is $(N/4)H_N$, cannot cancel the infinitely many poles of that first coset. This argument also allows non-torsion poles of $S$.

Taking residues of $f_4(z)\,dz$, the elliptic divisor operator
$$
 \Pi_1D=\tfrac14\sum_{\epsilon\in\mu_4}\epsilon^{-1}[\epsilon]^*D
$$
gives $\Pi_1\operatorname{div}H=0$; its coefficient $\epsilon^{-1}$ comes from the differential under pullback. Thus
$$
 \Pi_1 D_* = L_a \Pi_1\operatorname{div}S.
$$
Apply $1-\sigma$ as above, extending $\sigma$ to an automorphism of the algebraically closed coefficient field (one may take $\mathbf C$). The result places $2\Pi_1D_{137}$ in the image of $L_a$. This divisor is supported entirely at exact order $548$ and is nonzero: otherwise the four-term averaged logarithmic differential of $R_{137}$ would have zero residues. It has at most simple poles, so it would be holomorphic, hence constant after division by the invariant differential. Its coefficient of positive degree $N$ equals the original nonzero $h_{1+N}(R_{137})$ by R6 equations (8)–(10) in the 137 component. This contradicts (2).

The operation (1) therefore supplies actual arbitrarily high-order strict units, and (2) and the Mellin quotient argument establish an arithmetic distinction for the specific $R_*$. The conclusion about the entire analytic function cannot determine whether its single quadratic or cubic coefficient vanishes at any chosen $p$. To infer an upper-order bound from the geometric primitivity proved here would require a new horizontal theorem forcing a rational-source relation from high central order at a set of primes. No such implication is established.
