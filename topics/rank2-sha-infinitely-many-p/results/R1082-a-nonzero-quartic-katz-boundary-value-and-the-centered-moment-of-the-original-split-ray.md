# A nonzero quartic Katz boundary value and the centered moment of the original split ray

**已证明。** 在原 $K=\mathbf Q(\sqrt{-7})$、$E_{137}$ 的分裂辅助射线上，固定导子 $685$ 的四次 Katz 边界值非零。用此真值及原固定椭圆对数平方归一化后，四次 Katz 测度的一个整中心化二阶矩与原椭圆对数一阶矩的平方在完整精度 $p^a$ 相等，差一个指定的单位。本文没有得到该矩随辅助素数变化的非零下界。

Write $I=\mathbf Q(i)$, $K=\mathbf Q(\sqrt{-7})$, $F=\mathbf Q(\sqrt7)$ and $H=KF=KI$. Use the ordinary type $\Sigma$ induced by the chosen embedding of $K$. Let $f$ be the actual weight-two newform on $X_0(32)$, $\psi$ its primary Gaussian character and $\varepsilon=\gamma\delta_5$ the primitive genus character of conductor $c_0=685$ on $K$. Keep the study and auxiliary conditions, Artin convention, differentials and full class sums of [the single quartic measure comparison](R1082-the-second-angular-coefficient-of-a-single-quartic-katz-measure-on-the-original-split-ray.md). In particular $p>137$, $p\equiv7\bmod8$ splits in $K$ and $\chi_{137}(p)=-1$. The elliptic and quartic boundary values at the reference conductor will be denoted by
$$
 B_0=\big((1+1/p)\log_\omega Y_{685}\big)^2,\qquad
 K_0=\int\widehat{\lambda}_{-1,\varepsilon}\,d\mu_{H,\Sigma}.
$$
The first number is nonzero by the [actual conductor-$685$ genus point](R1082-two-nonzero-fixed-genus-periods-with-the-original-upper-theta-character.md). All fixed prime-to-$p$ modular parametrization factors are taken as in the comparison. The quartic measure has the interpolation normalization of Hara–Ochiai, Theorem 2.19. The calculation below establishes nonvanishing of the second number at the specified point outside interpolation.

## A fixed conductor comparison in raw period coordinates

Use the weight $n=j+1>0$ anticyclotomic character $\xi$ on $K$ whose ideal values are $(z/\bar z)^{-n}$ on principal ideals. This is type $(n,-n)$ in the idelic convention of Burungale–Castella–Skinner–Tian (BCST). Their tame character $\chi$ is $\varepsilon=\varepsilon^{-1}$. Thus $L(f,\chi\xi,1)=L_H(\lambda_{j,\varepsilon},0)$ including the finite conductor factors, as in the preceding comparison. Take $n$ divisible by $p^2-1$ and tending to zero $p$-adically. These characters do factor through the anticyclotomic $\mathbf Z_p$ extension in §3.1: the field $K$ has class number one, and the tame torsion of the two split $p$-unit factors is killed by $p-1$. We write their values with the same choice of reciprocity at both places.

In §3.1 of their author version BCST start with arbitrary weight-two $f$, $p\nmid N$, a split study prime, an oriented cyclic ideal of norm $N$ and a finite central-critical character of conductor $c$ prime to $Np$. At $N=32$ take one prime above 2 to the fifth power. The fixed genus character at $5\cdot137$ is primitive and trivial on rational ideals. There is no ordinary assumption on $f$ in this assertion. Their Theorem 3.1.1 specifies a nonzero fixed scalar multiple of the BDP function in this fixed character family (take its square for the squared convention). At $\xi=1$, the squared value therefore differs from $B_0$ by a nonzero fixed scalar. In particular it is nonzero, by the BDP elliptic logarithm formula. This step uses the published identification with the actual BDP function at the fixed conductor. Use only the theorem for general $f$. The later two-quadratic-character factorization in that paper assumes a different CM source. [BCST, published Theorem 4.1 and following remark](https://doi.org/10.1007/s40316-022-00203-y). [Author version, §3.1, Theorem 3.1.1 and Remark 3.1.2](https://web.math.ucsb.edu/~castella/CM-Q.pdf). [BDP, Pacific J. Math. 260 (2012), Theorem 3.12](https://msp.org/pjm/2012/260-2/pjm-v260-n2-s.pdf).

Use the raw complex elliptic period $\omega_A/dw$ of $A=\mathbf C/\mathcal O_K$. This is $2\pi i$ times the elliptic period in BDP (5.1.16) with the maximal-order framing, and passage to the $685$-order framing uses a fixed prime-to-$p$ isogeny. BCST Remark 3.1.2 performs this change in its entire interpolation formula. With $\vartheta=(7+\sqrt{-7})/2$, their factor at positive $n$, apart from the raw period quotient to power $4n$, is
$$
 \frac{\Gamma(n)\Gamma(n+1)(2\pi)^{2n-1}}
 {4(\operatorname{Im}\vartheta)^{2n-1}}\,
 \xi(\mathcal N^{-1})\,\mathcal E_p(n)\,L_H(\lambda_{j,\varepsilon},0).
$$
Here $\mathcal E_p(n)=(1+p\,\chi_{j,\varepsilon}(\bar{\mathfrak p})^{-2})^2$ is the same Euler factor as in the quartic packet. Indeed take $v=\mathfrak p$ inside $\Sigma$. At $\bar v=\bar{\mathfrak p}$ one has $(\chi\xi)(\bar v)=\varepsilon(\bar{\mathfrak p})\Lambda_n(\bar{\mathfrak p})^{-1}$ and $\chi_{j,\varepsilon}(\bar{\mathfrak p})=p\,\Lambda_n(\bar{\mathfrak p})\varepsilon(\bar{\mathfrak p})$. Since $\varepsilon$ is quadratic, $p^{-1}(\chi\xi)(\bar v)^2=p\,\chi_{j,\varepsilon}(\bar{\mathfrak p})^{-2}$, with the same depleted place on both sides. The factor $\xi(\mathcal N^{-1})$ is a $p$-unit.

For the quartic construction one may compare the underlying polarized test objects in characteristic zero and their ordinary formal groups as follows. The lattice $\mathcal O_K\otimes_{\mathbf Z}\mathcal O_F$ lies in $\mathcal O_H$ with cokernel supported at $2,7$, by the discriminant of the tensor product order. On choosing the basis $1,\sqrt7$ of $\mathcal O_F$, the two complex coordinates of the Serre tensor of $A$ with $\mathcal O_F$ are $(z_1+\sqrt7 z_2,z_1-\sqrt7 z_2)$. They are precisely the $\Sigma$-coordinates on the source of the inclusion-of-lattices isogeny to $X(\mathcal O_H)$. This is a prime-to-$p$ isogeny. It induces an isomorphism of integral Lie modules and formal groups at the study prime. The basis-change matrix has determinant $-2\sqrt7$, a $p$-unit. The $\mathcal O_F$-linear algebraic differential obtained by tensoring $\omega_A$ and transporting across this isogeny has raw complex periods equal to the same elliptic raw period in each of the two component coordinates. A different algebraic $\mathcal O_F$ basis multiplies the two periods by algebraic scalars $u_\sigma$. The same $u_\sigma$ multiply both $p$-adic periods. On the formal side the transported elliptic multiplicative trivialization and the Hilbert one differ by an element of $(\mathcal O_F\otimes\mathbf Z_p)^\times$ after identifying the inverse different at $p$. Indeed both are $\mathcal O_{F,p}$-linear isomorphisms from a rank-one tensor of the height-one formal multiplicative group. The inverse different is a unit ideal at $p$; the chosen generators of the two underlying lattices change by a $p$-unit. No inverse elliptic period occurs after using the same algebraic basis on both sides. [Hida–Tilouine, (4.4a,b)](https://www.numdam.org/article/ASENS_1993_4_26_2_189_0.pdf). [Hara–Ochiai, Kyoto J. Math. 58 (2018), §2.3.2, Remark 2.18, Theorem 2.19 and Lemma 2.24](https://arxiv.org/pdf/1507.07309).

The Hilbert period exponents are $2n+1,2n-1$. Their sum is $4n$. Its two gamma factors are $\Gamma(n+1),\Gamma(n)$, and its archimedean $\pi$-power is $2n-1$ in the same raw-period convention. The powers of $2$, the discriminants, $|\operatorname{Im}\delta^\sigma|$, the unit index, and $\operatorname{Im}\vartheta$ in the comparison are $p$-units. For the polarization constants this follows from the $p$-unit different condition, since $p$ is unramified in $H$ and $2\delta$ is a $p$-unit in every component. The finite field $H$ has unit index a power of 2. At the actual fixed conductor every removed tame Euler factor in the quartic formula is one and $W_p=1$. This proves that for every $n$ in the chosen progression at which the squared BCST value is nonzero, the quartic integral and the squared BCST value have the same valuation. Indeed the $L$-value, $\mathcal E_p(n)$ and both factorials cancel inside the algebraic interpolations. The period calculation cancels the raw transcendental elliptic period to the exact same power and leaves only $p$-adic units. Thus this is a comparison of fixed-conductor scalar values over $\mathbf C_p$.

Along that progression the analytic squared BCST values tend to their nonzero value at $\xi=1$. Hence for all sufficiently large members their valuations equal that of the limit. The continuous quartic integrals tend to $K_0$. A convergent sequence whose valuation is eventually a fixed finite number has nonzero limit of that same valuation. In particular
$$
 K_0\ne0,\qquad c_p:=v_p(K_0)-v_p(B_0)\text{ is finite.}
$$
There is no requirement that the normalization used by BCST be a $p$-unit, and the assertion about $c_p$ is for each fixed study $p$. The argument does not pass to the value at $n=0$ of an individual gamma function or of a complex $L$-value.

## An exact centered comparison in the moving conductor

Let $\mathcal O[C]$ be the full group ring of $C=\langle Z\rangle$, $m=p^a$, with the actual bounded quartic array $\mathcal K_q$, elliptic array $A_q$, and integral unit $U_q$ from the preceding comparison. Use the representatives $0,\ldots,m-1$ to define an integral functional
$$
 L_m(T)=\sum_{i=0}^{m-1}\left(\binom i2-
                 \frac{(m-1)(m-2)}6\right)t_i,\qquad
 T=\sum_i t_iZ^i .
$$
The coefficient is integral since $p>3$. Since $\sum_i\binom i2=\binom m3$, this functional kills $\sum_i Z^i$ exactly in characteristic zero, including integral or fractional scalar multiples. The identity after multiplication by $Z-1$ therefore gives
$$
 \frac{B_0}{K_0}L_m(\mathcal K_q)=L_m(U_q A_q^2)\ \in\mathcal O.   \tag{1}
$$
Write $M_1(A_q)=\sum i[Z^i]A_q$. The augmentation of $A_q$ is zero. With $X=Z-1$, the relation $(1+X)^m-1$ vanishes modulo $(m,X^3)$ because $m$ is odd. Consequently the ordinary $X^2$ coefficient of $U_q A_q^2$ modulo $m$ is $U_q(1)M_1(A_q)^2$. Its augmentation is zero exactly, so its centered coefficient is its ordinary coefficient. Thus
$$
 \frac{B_0}{K_0}L_m(\mathcal K_q)\equiv U_q(1)M_1(A_q)^2
                                     \pmod{p^a}.                     \tag{2}
$$
The division in (1) is justified by the fixed nonvanishing theorem and (1) itself proves integrality after division. This operation never divides by $q-1$ or by $m$. It treats the whole prime-to-$p$ orbit and the $136$ fixed marks with their original multiplicities.

For example, if $v_p(L_m(\mathcal K_q))< a+c_p$, then the first elliptic log moment is nonzero to the required precision, and the [split regular-prime theorem](R1082-a-split-regular-ring-prime-and-two-single-prime-theta-characters-for-the-class-number-one-input.md) excludes infinite usual $p$-primary Tate–Shafarevich group of $E_{137}$. If $2v_p(M_1(A_q))<a$, (2) even gives the exact valuation $c_p+2v_p(M_1(A_q))$ of the quartic centered moment. The test requires the actual moving quartic moment. Nonvanishing of $K_0$ supplies the calibration in (2); no lower bound on $M_1(A_q)$ follows from this fixed nonvanishing alone.
