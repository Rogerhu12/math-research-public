# The first Fermat quotients determine the two target divided columns needed by the original third coefficient

Use the [three native columns](2026-12-07-the-actual-bell-correction-and-all-three-integral-isogeny-columns.md), the [true marked three-isogeny](2026-12-07-the-ordered-six-mark-laurent-recurrence-and-the-native-kummer-coordinates.md), and the [canonical finite part on the $37$-correspondence](2026-12-07-the-supersingular-finite-part-of-the-ordinary-level-thirty-seven-logarithm.md). Let $p\equiv5\bmod222$ be an admitted prime and $P=p-1$. Use the canonical **target** Hasse lift $A=E_P$. The source multinomial Hasse lift $H_s$ in the original operator is unchanged.

We work first on the target level $\mathcal G=\Gamma(2)\cap\Gamma_1(3)$, so no $37$-pullback or change of the theta derivation is implicit in the next formulas. The target has its actual ordered dyadic points $D_i$, ternary point $R$ and marked scalar $M=m\lambda$. All forms use their invariant differential. At one standard Tate cusp write $Q=q^{1/6}$, allowed even when its minimal width is smaller, and write $[n]$ for the coefficient of $Q^n$. In the bound $10p$ below choose a cusp of width six, for example one where the marked $R$ has nonzero component in the period direction. Put $\theta=q\,d/dq$. Work over the perfect residue field containing the old markings, with integral lifts of the sixth roots of unity.

## The two ordered divisor sums

Write $k_r=1+rP$ and $X_r=m^{k_r}P_{k_r}^{(-1)^r}(\lambda)$ for $r=1,2,3$. The superscript means parity under $\lambda\mapsto-\lambda$. Define $w$ on the level-six marked points as the product of the dyadic weight $w_2(D_i)=\omega^{-i}$, $w_2(0)=0$, and the ternary weight $w_3(R)=1$, $w_3(-R)=-1$, zero elsewhere. In the cusp marking identify $(a,b)$ with the class of $(a\tau+b)/6$ and put
$$
 L(a,b)=\sum_{v\bmod6} w(a,v)\exp(2\pi i b v/6),\qquad
 z=-\delta^{1-p},\quad \delta=\sqrt{-3}.
$$
Then $z\in\mathbf Z_{(p)}^\times$, $z\equiv1\bmod p$. For every positive integer $n$, the exact characteristic-zero nonconstant coefficient is
$$
 [n]X_r={2\over3}\sum_{ab=n}L(a,b)
                \big(b^{rP}-z^r a^{rP}\big).                       \tag{1}
$$

Here are the normalization and switching arguments. Write $A_k=m^kP_k(\lambda)$ without parity. It is $1/6$ of the six marked $D^k\log y$ values weighted by $w$. The duplication identity $D\log y=2\zeta^*(2\,\cdot)-4\zeta^*$ and the zero dyadic weight sum remove the first term on every ternary fibre. On the complex torus with differential $2\pi i\,dz$, the positive-frequency part of $\pi\cot\pi v$ in the upper half-plane is $-2\pi i\sum_{b\ge1}\exp(2\pi ibv)$. Differentiating $k-1$ times and taking the lattice progression with first coordinate $a>0$ gives factor $b^{k-1}$ after division by $(2\pi i)^k$. The negative first coordinates give the same contributions since $k$ is odd and $w$ is odd. Thus $[n]A_k=(4/3)\sum_{ab=n}L(a,b)b^{k-1}$. This also gives the nonconstant coefficients for $k=1$: the linear correction in $\zeta^*$ at a torsion argument changes only the constant part of the cotangent expansion. Equivalently the marked weight-one expansion follows directly from the Jacobi product and the fixed first coordinate of that argument.

Pass to the true three-isogeny with pullback differential $\delta\eta$, with the dual flex oriented by the original Weil pairing. The norm of $y$ over its three-point kernel is a constant times the new $y$: the divisors agree by the description $\operatorname{div}y=\sum_{D\in E[2]}[D]-4[O]$. Thus the dual $A_k'$ is evaluated by the same formula upstairs, replacing $w_3$ by the signed pair of complementary cosets in $E[3]/\langle R\rangle$, and multiplying by $\delta^{-k}$. On the level-six symplectic Fourier transform with kernel $\exp(2\pi i (ad-vc)/6)$, the dyadic vector transforms into $2w_2$: a fixed nonzero point pairs positively with itself and negatively with the other two. The ternary vector transforms into $\pm\delta$ times these complementary cosets (the sign includes the CRT orientation). The transform exchanges $L(a,b)$ with $6L(b,a)$ by summation over $v$. The relative factor in $A'_k$ is therefore $\pm\delta^{1-k}$ on the sum with divisor variables switched. Its sign is positive: the true chart gives $m'=-m$, $\lambda'=-\lambda$, and $P_1=-4/(3\lambda)$, so $A'_1=A_1$. The weight-one series has a nonzero nonconstant coefficient: it is the nonzero holomorphic modular form $-4m/(3\lambda)$, which cannot be a constant Fourier series on the upper half-plane at positive weight. Finally $X_r=(A_{k_r}-(-1)^rA'_{k_r})/2$ since $k_r$ is odd. This proves (1) including the common factor and the three relative signs.

On the target define the integral modular forms
$$
 K=\overline{X_1}={4\over3} M^p,\qquad
 U=\overline{(X_2-A X_1)/p},\qquad
 V=\overline{(X_3-2A X_2+A^2 X_1)/p^2}.
$$
Their weights are $p,2p-1,3p-2$. Integrality follows from the original chart's single and double divided operators with a Hasse lift of odd parity, followed by the integral change of that lift to $A$. The input torsion Eisenstein forms are holomorphic at the cusps, and holomorphy there persists after division by a constant. Equivalently on the smooth compact tame integral modular curve, the operations are integral at the generic point of the special fibre and have no horizontal poles. Set $h=(A(q)-1)/p\bmod p$, a cusp series in the Tate differential. It is used as a series, without declaring it a modular form of weight zero.

For $p\nmid n$ put $q_p(t)=(t^{P}-1)/p\bmod p$ for integral $p$-units $t$, $e=(z-1)/p\bmod p$, and
$$
 u_n={2\over3}\sum_{ab=n}L(a,b)\big(q_p(b)-q_p(a)-e\big),\qquad
 v_n=(q_p(n)+e)u_n .
$$
Then the two simultaneous linear conditions on $U,V$ are
$$
             [n](U+hK)=u_n,\qquad
             [n](V+2hU+h^2K)=v_n,\qquad p\nmid n .                 \tag{2}
$$
Indeed set $\xi=b^P,\ \eta=z a^P$ in (1). For unit $n$, both are $1\bmod p$. In the uncensored first and second differences of $X_1,X_2,X_3$ the per-pair values reduce to $(\xi-\eta)/p$ and $((\xi-1)/p)^2-((\eta-1)/p)^2$, respectively. Their factor is $(\xi\eta-1)/p$ modulo $p$ and $\xi\eta=z n^P$ is independent of the divisor. Expanding $A(q)=1+p h(q)$ in the exact divided expressions gives (2). At $p\mid n$ one or both power bases may be zero modulo $p$. No per-pair identity at such an $n$, or at the constant coefficient, is needed.

## The missing Fourier indices and the supersingular obstruction

It suffices to impose (2) only for $1\le n\le10p$, $p\nmid n$, on holomorphic forms of the indicated weights and the original dyadic rotation type $\omega^{-1}$. The solution has **unique $U$**, while $V$ is unique modulo the one-dimensional space
$$
                            \langle A^2 M^p\rangle.                  \tag{3}
$$

For the geometric bounds, $\mathcal G$ has projective index $24$ and six ordinary cusps. In full level $6$, cusps are primitive vectors modulo simultaneous sign. Their orbits for $\mathcal G$ are the three nonzero dyadic vectors times the two orbits on signed ternary vectors under the three-element unipotent stabilizer of $R$. The group has no elliptic stabilizers in $\mathrm{PSL}_2$ since it is contained in the projective image of $\Gamma(2)$. A negative unipotent cannot fix $R$ modulo three, so there are no irregular cusps. The genus is zero and the Hodge bundle has degree two (the total cusp widths are $24$ and $\Delta$ has weight $12$). In particular a nonzero weight-$k$ holomorphic form has vanishing order at most $2k$ at a cusp in its genuine local parameter. These tame facts persist at the primes under consideration. The three independent weight-one sections $m,M=m\lambda,m/\lambda$ span all of weight one. Their holomorphy follows from $m=-3a_R$ and the two dyadic character sums of the torsion weight-one coordinates $a_{D_i+R}=m(s_i+2/3)$. They have distinct eigenvalues $1,\omega,\omega^{-1}$ for the rotation $\lambda\mapsto\omega\lambda$.

Write $\Theta f=A\mathscr S f+k f\mathscr S A$ for a weight-$k$ form in characteristic $p$. Its weight is $k+p+1$ and its Tate series is $\theta f$. Indeed $\bar A(q)=1$ and the two quasimodular terms cancel in characteristic $p$. Also $C=12\mathscr S A$ has weight $p+1$ and $C(q)=E_2(q)\bmod p$. The canonical Eisenstein and Bernoulli expansion gives
$$
                       12\theta h=C(q)-C(q)^p .                     \tag{4}
$$
In detail $h=-2\sum_{m\ge1}\sigma_{p-2}(m)q^m\bmod p$. At $p\nmid m$ multiplication by $m$ switches the reciprocal divisor sum to $\sigma_1(m)$; at multiples of $p$ the difference between the coefficients of $E_2(q)$ and $E_2(q)^p$ vanishes because $\sigma_1(p^a n)=\sigma_1(n)\bmod p$ if $p\nmid n$.

If $(D,J)$ is a difference of solutions to (2), the first equation through $10p$ makes $\Theta D$ vanish to order greater than $6p$ (the coefficients of $\theta$ at multiples of $p$ are zero). Its weight is $3p$, so $\Theta D=0$. The kernel at weight $2p-1$ consists of $A g^p$ with $g$ holomorphic of weight one. To see this without a choice of cusp primitive, divide $D$ by $A M^p$. The resulting rational function on the smooth curve has zero differential, as its Tate series has only $p$-power exponents and the cusp is tame. It is a $p$th power in the function field over the perfect ground field. At a supersingular point $A$ has a simple zero, so the local order formula $1+p\,\operatorname{ord}(g)\ge0$ forces regularity there; regularity elsewhere is immediate. The residue field Frobenius exchanges $\omega$ and $\omega^{-1}$. Thus rotation type forces $g$ to be proportional to $M$ and
$$
                                  D=c A M^p .
$$
The same proof at weight $3p-2$ gives kernel $A^2g^p$, using $2<p$ in the local order formula.

Now the second equation through $10p$ implies through this same order
$$
                     12\Theta^2 J=-2c\,M^p A^2\Theta C .             \tag{5}
$$
Indeed the $Q$-series of the second equation has vanishing unit coefficients, hence vanishing $\theta^2$ coefficients, and (4) gives $12\theta^2 h=\theta C$. Both sides of (5) have weight $5p$, so their difference vanishes identically by degree. In series this gives $\theta^2(J+2c hM^p)=0$. A series in $Q$ in characteristic $p$ has zero second $\theta$ derivative precisely when its first $\theta$ derivative is zero. Using (4) again and homogenizing this first-derivative identity gives
$$
       12 A^{p-1}\Theta J=-2c\,M^p(A^{p+1}C-C^p) .                 \tag{6}
$$
Both sides have weight $p^2+2p$; this equality follows from the unrestricted series identity just proved. Take a supersingular point with $M\ne0$. Such a point is furnished by every original noneigen $37$-quotient on the admitted progression: the [actual radical and its norm](2026-12-07-the-actual-bell-correction-and-all-three-integral-isogeny-columns.md) show $M$ is a unit there. The target remains supersingular by the separable isogeny, and $C$ is nonzero there because the Hasse zeros are simple and the Serre direction maps nontrivially to the tangent direction by Kodaira–Spencer. Thus (6) forces $c=0$. Now $\theta J=0$ and the kernel at weight $3p-2$ proves (3). Conversely the space in (3) does leave (2) unchanged.

## Return to the two original curves

Pull $U,V,K$ back along each actual, differential-normalized $37$-quotient, and put $\gamma=(A_{\rm target}-H_s)/p$ on this correspondence. Before taking the original central derivative the complete numerator divided by $p^2$ reduces to
$$
                        V+2\gamma U+\gamma^2 K .
$$
This exact change of lift keeps both the original source and the target normalization. The [level-$37$ finite part](2026-12-07-the-supersingular-finite-part-of-the-ordinary-level-thirty-seven-logarithm.md) supplies all three central jets of $\gamma$. Under the ambiguity (3) the central second Serre derivative changes by $2c'\kappa^2\Phi(M)$: the target Hasse reduction is the source Hasse invariant, its central value is zero and its first derivative is $\kappa$. In the actual sextic field $M=7+9d+4d^2+d^4$, $d^6=37$. The odd part of its $p$th power is $9d^p$, a multiple of $d^5$ since $p\equiv5\bmod6$. Thus the ambiguity contributes exactly zero to **both** original Kummer readings, in degrees $1$ and $3$. The bounds and the weight-one uniqueness concern the real target-marked curve before pullback, not a presumed weight-one dimension at level $222$.

Consequently only the first Fermat quotients in (2), the level-one coefficient series $h$, the fixed $K=(4/3)M^p$ and the already evaluated isogeny correction are required for the two original third-coefficient residues. The first divided column itself is recovered by the simultaneous equations. The test still varies with $p$; the uniqueness result supplies no nonvanishing assertion on an infinite set of primes.
