# The first fixed Gaussian weight from four actual 3-isogenies and Tunnell's 411 coefficient

**已证明。** 令 $\psi$ 是曲线 $E_1:y^2=x^3-x$ 的 Gaussian Hecke 特征，$\gamma=\chi_{137}\circ N_{\mathbf Q(i)/\mathbf Q}$。在原 $137$ 二次属特征及固定最小 $2$ 导子的模型上，有
$$L(\theta(\psi^3)\otimes\chi_{137},2)\ne0.$$
在反射负号的权四本原模符号周期下，其整中心扭结符号甚至是 $3$ 处单位。由此原单个 Katz 因子的比较可无条件取固定 $k=1$。证明不使用中心值小数近似。

## The residual line on the two modular curves

Write $f=\theta(\psi)$ and $F=\theta(\psi^3)$. They are normalized newforms of weights two and four at level $32$ with trivial character. The cubic power retains the same dyadic conductor, since the unit character has order four. At every odd prime $l\ne3$ their eigenvalues are congruent mod $3$: at split primes this is Frobenius conjugation $\alpha^3=\bar\alpha$ in $\mathbf F_9$, and at inert primes both traces vanish. Write $\mathfrak m$ for this away-from-$6$ system.

The curve $E_1$ has good supersingular reduction at $3$. Its residual representation on inertia has two characters $\omega_2,\omega_2^3$, exchanged by arithmetic Frobenius, where $\omega_2$ has order eight. One can see the full order in this example directly. The CM by $\mathbf Z_3[i]$ is defined over the unramified quadratic extension, so inertia acts by $\mathbf F_9^\times$. A nonzero $3$-division point satisfies $3x^4-6x^2-1=0$, hence $v_3(x)=-1/4$, $v_3(y)=-3/8$ and $v_3(-x/y)=1/8$. Inertia therefore has order divisible by eight. Frobenius conjugates the two embeddings of the Cartan, so the local and global two-dimensional residual representations are absolutely irreducible.

Use compactly supported degree-one cohomology, or equivalently relative modular symbols, and the involution $J=\mathrm{diag}(-1,1)$ on divisors and coefficient polynomials. Work in its minus part. The groups at levels 32 and 96 have no elliptic stabilizers modulo their central sign. For constant $\mathbf Z_3$ coefficients the compactly supported degree-two group is a torsion-free orientation line, so reduction gives all mod-$3$ relative symbols. Degree one is torsion-free. The cusp-boundary systems are Eisenstein and do not occur at $\mathfrak m$, by absolute irreducibility.

At level $96$ in weight two, the $\mathfrak m$-localized minus group has rank two. Indeed the two degeneracies of $f$ give two independent characteristic-zero symbols of this sign, and $S_2(\Gamma_0(32))$ has dimension one. Every possible remaining form is new at $3$, possibly old at $2$. The weight-two newform at $3\parallel N$ has $U_3=\pm1$ and its $3$-adic representation has an unramified one-dimensional quotient (equivalently the $3$-new Jacobian has toric reduction). Its residual inertia semisimplification has an invariant line with trivial character. This excludes $E_1[3]$ even after extending the residue field. Equality of away eigenvalues would force equal residual semisimplifications by Chebotarev. This dimension argument uses the full localization of a finite torsion-free integral module: localize the completed away Hecke algebra at its residual maximal ideal, or take its idempotent factor before reduction. It does not diagonalize $U_3$ on the two old degeneracies.

Put $k=\mathbf F_3$. On the four projective lines $L\subset k^2$, each binary quadratic $P$ has a well-defined value $P(L)$ at either of its two nonzero vectors. Evaluation is injective and its image consists of the vectors of sum zero. Indeed the sums of $X^2,XY,Y^2$ over $(1,0),(0,1),(1,1),(-1,1)$ vanish. The constant line has nonzero sum $4=1$ in $k$. Thus the permutation module is the direct sum of its constant line and this three-dimensional space. The sum-zero space is self-dual for the permutation pairing. The covering $Y_0(96)\longrightarrow Y_0(32)$, forgetting its $3$-line, gives precisely this permutation local system by Shapiro. Both summands are compatible with $J$ and with prime-to-$6$ Hecke correspondences: such an isogeny transports the $3$-lines bijectively. For the usual polynomial convention on a correspondence matrix $u$, $P$ is composed with $\operatorname{adj}(u)$, and $\det(u)^2=1$ in $k$. Thus the Hecke identification has the stated normalization. The constant summand contributes the single level-$32$ weight-two minus dimension. Its complement, the weight-four residual minus symbol group at $\mathfrak m$ on level $32$, has dimension one.

In particular this complement contains the reduction of a primitive integral minus symbol of $F$. To be explicit, Eichler–Shimura gives a rational eigenspace of that sign, and intersection with the relative-symbol lattice supplies a primitive representative. Its reduction is nonzero: degree one compact cohomology has no $3$-torsion (use vanishing of compact degree zero in the coefficient sequence), and its quotient mod $3$ injects into mod-$3$ cohomology regardless of any degree-two terms. Equivalently use primitive integral values of the classical relative symbol. All eigenvalues away from $6$ have the required reductions. Thus it suffices to evaluate any element of this residual line and obtain a nonzero value on the desired twisted divisor. [Ye Tian, Congruent numbers and Heegner points (2012), Proposition 2.1 and the level-$32$ parametrization](https://arxiv.org/pdf/1210.8231) · [Andrew Wiles, On ordinary $\lambda$-adic representations associated to modular forms, Inventiones 94 (1988), 529–573](https://doi.org/10.1007/BF01394275)

## Four actual isogenies on the central divisor

Let $\phi$ denote the minus weight-two symbol of $f$ obtained by integrating $2\pi i f(z)\,dz$ and taking its anti-real projection divided by the imaginary period $i\beta$, with $\beta=\int_1^\infty dx/\sqrt{x^3-x}$. This is a $3$-integral symbol. Indeed $X_0(32)$ is the elliptic curve $y^2=x^3+4x$ with its degree-two isogeny to $E_1$. The normalized differential and the pullback of the Néron differential differ by a $3$-adic unit: the isogeny is étale in the good special fiber, and the normalized $q$-differential generates the line of invariant differentials of this genus-one integral model at the cusp (its $dq$ coefficient is $1$). Equivalently take the invariant differential of the good model: its value at infinity generates the cotangent line, $q$ is a parameter there, and comparison with $f$ gives a unit. On $E_1$, $\beta$ is the period of the real identity component for $dx/(2y)$, and multiplication by $i$ makes $i\beta$ the primitive pure imaginary period. Projecting to the anti-real part costs at most a factor two. The differences of cusps are torsion by Manin–Drinfeld and are defined over $\mathbf Q(i)$, since the cusp fields at level 32 have cyclotomic modulus dividing four. There is no $3$-primary torsion in these differences: good reduction at a prime above $5$ has eight points (the two curves are isogenous and $a_5=-2$). Thus even relative cusp paths only introduce denominators prime to $3$. This argument establishes the integral period normalization used below, rather than relying on an arbitrary complex scaling of the eigenform.

For a divisor $D$ and quadratic $P$ form the following explicit symbol with values in $k$:
$$
 \Psi(D,P)=\sum_L P(L)\,\phi(\delta_L D),\qquad
 \delta_\infty=\begin{pmatrix}3&0\\0&1\end{pmatrix},
 \quad \delta_b=\begin{pmatrix}1&b\\0&3\end{pmatrix},\quad b=0,1,2.
$$
The respective kernel lines are $(1,0)$ and $(-b,1)$. This is the second degeneracy pullback of $\phi$ at level $96$, paired with the sum-zero polynomials via Shapiro. The equality also follows from $\delta_L\gamma=\gamma'\delta_{\gamma^{-1}L}$ for $\gamma,\gamma'\in\Gamma_0(32)$, with integral unimodular $\gamma'$ obtained by the equality of kernels, and the tame $32$ condition preserved since $3$ is a unit there. In that identity $\gamma'$ depends on $L,\gamma$. The construction preserves the minus sign and the away eigenvalues. It involves no projection along a $U_3$ eigenvalue.

For $d=137$, $0\le a<d$, put $D_a=\{\infty,a/d\}$ and $P_a=Y(dX-aY)$. These are the actual central Mellin cycles, since $P_a(z,1)=d(z-a/d)$. The line at infinity contributes zero. The other three coefficients are $-(a+bd)$ mod $3$, which are exactly $-\chi_{-3}(a+bd)$ including zero. Their transformed endpoints are $(a+bd)/(3d)$. Thus
$$
 \sum_{a\bmod137}\chi_{137}(a)\Psi(D_a,P_a)
 =
 -\sum_{n\bmod411}\chi_{-411}(n)\phi\{\infty,n/411\}
 \quad\text{in }\mathbf F_3 .
$$
The twist is the primitive character of discriminant $-411$. The weight-four divisor lies in the minus sign, since $a\mapsto-a$ and $J$ on $X$ negate $P_a$ together, modulo the integral translation of the cusp representative. The right side already has the minus sign by oddness of $\chi_{-411}$.

## The period and the integer test

For the unscaled integral $\int_\infty^{n/411}2\pi i f(z)\,dz$, the finite character sum is $\tau(\chi_{-411}) L(f\otimes\chi_{-411},1)$. This follows directly by the Mellin integral, or from the convergent radial limit of the additive twists. The sum is imaginary, so the anti-real projection leaves it unchanged. The twist of the curve is $y^2=x^3-411^2x$ since the sign of the twisting parameter disappears from this model. The Gauss sum is $i\sqrt{411}$ with the standard additive character. Consequently the right-hand sum before its displayed minus is exactly $\sqrt{411}L(E_{411},1)/\beta$ in this period normalization.

Tunnell's Theorem 2 and the coefficient comparison in the proof of Theorem 3 give for odd squarefree $n\equiv3\bmod8$
$$
 \frac{\sqrt n\,L(E_n,1)}{\beta}
 =\frac14\left(r_{32}(n)-\tfrac12r_8(n)\right)^2,
 \qquad
 r_j(n)=\#\{(x,y,z)\in\mathbf Z^3:x^2+2y^2+jz^2=n\}.
$$
Indeed the constant for this residue class is $\beta_3^2=4/\beta$, as the original proof shows using $n=3$. The coefficient of $g\theta_2$ is the signed count over $z$ with $x>0$, weighted by $(-1)^z$, which is exactly the stated difference. This formula cancels the full $\sqrt{411}$ from the odd Gauss sum before reduction. [J. B. Tunnell, A classical Diophantine problem and modular forms of weight 3/2, Inventiones 72 (1983), pp. 327 and 329](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf)

For completeness the positive $(x,y)$ at each $|z|=0,\ldots,7$ for $r_8(411)$ are respectively
$$
 (19,5),(13,11);\quad \varnothing;\quad (19,3);\quad
 (17,5),(1,13);\quad (11,9);\quad(7,9);\quad
 (11,1),(5,7);\quad(1,3).
$$
Checking the odd $1\le y\le\sqrt{(411-8z^2)/2}$ suffices. Both $x$ and $y$ are odd. This gives $r_8=72$, and restricting to even $z$ gives $r_{32}=40$. The normalized odd period is therefore **$4$**. The residual evaluation above is $-4\ne0$ mod $3$. The actual primitive weight-four minus eigensymbol is a nonzero scalar multiple of $\Psi$ on this residual line.

Finally the characteristic-zero evaluation on $\sum_a\chi_{137}(a)(D_a,P_a)$ is a nonzero fixed scalar times $L(F\otimes\chi_{137},2)$ divided by the chosen minus period: substitute $z=a/137+iy$ and take the Mellin transform $y\,dy$ together with the primitive even Gauss sum. Hence the critical value is nonzero. Since $L(\psi\gamma(\psi/\psi^c),1)=L(\psi^3\gamma,2)$, this fixes $B_1\ne0$ in the single-family comparison. Its own study-prime Euler and algebraic-period factors retain precisely the normalizations of that comparison. The order of the weight-zero derivative for a varying split study prime remains a separate question.
