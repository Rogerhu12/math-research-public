# A normalized norm-compatible circular class cutting out the actual ramified ring class tower

**会话核验：2026-11-30。** 对[原 D4 子射线](R1082-genuine-quartic-class-character-and-two-inductions-through627.md)给出真实 p-ramified 环类方向的整坐标；其第一层点范数另见[实际 wild Kummer 控制](R1082-actual-wild-study-prime-axis-and-finite-kummer-control.md)。根直接核全 corestriction、完整单位 norm、有限次数形式展开及原文整测度 (1.1),(2.3)–(2.5)。这里没有在根单位上套无限对数，也没有以连续性代替 modp 整同余。

Fix a sufficiently large study prime on the dihedral progression and put $D_0=2508$, $L=\mathbf Q(\sqrt{-627p})$, $\chi=\chi_{D_0}$, $m=(p-1)/2$, $k=m+1$, and $\lambda=\chi_L=\chi\omega^m$. Here $\omega$ is the Teichmüller character on the $p$-cyclotomic factor, and $k$ is even and less than $p-1$. The characters and the fields below are unrelated to a choice of ordinary refinement. We give a signed normalization for the wild coordinate that occurs in the full ring-class periods at $p$.

**U1. The integral cyclotomic class.** Choose primitive roots $\xi_r\in\mu_{D_0}$ and $\zeta_r\in\mu_{p^r}$ with $\xi_{r+1}^p=\xi_r$, $\zeta_{r+1}^p=\zeta_r$. Write $\xi=\xi_1$, $C_r=\mathbf Q(\xi_r,\zeta_r)$. Fix the basis $e_\lambda$ of $\mathbf Z_p(\lambda)$ and the basis $\zeta_r^\vee$ dual to $\zeta_r$ of $\operatorname{Hom}(\mu_{p^r},\mathbf Z/p^r)$. Define
$$
 a_r=\operatorname{cor}_{C_r/\mathbf Q}
 \left(\kappa_{p^r}(1-\xi_r\zeta_r)\otimes\zeta_r^\vee\otimes e_\lambda\right)
 \ \in H^1(\mathbf Q,(\mathbf Z/p^r)(\lambda)).                      \tag{U1}
$$
The element is a global unit since $D_0p^r$ has more than one prime factor. The character $\lambda$ is trivial on $G_{C_1}$. On reduction from level $r+1$ the dual basis reduces to $\zeta_r^\vee$, and it is fixed by $\operatorname{Gal}(C_{r+1}/C_r)$. The full norm of $1-\xi_{r+1}\zeta_{r+1}$ over these $p$ conjugates is $1-\xi_r\zeta_r$. The projection formula proves exact compatibility of (U1). The finite coefficient classes are unramified after restriction to $L$ at all finite places of residual characteristic different from $p$: at places over $D_0$ restriction to $C_r$ incurs only prime-to-$p$ ramification (the higher cyclotomic factors are unramified there), and at the remaining places the fields are unramified and the original units have zero valuations. Equivalently the inertia Mackey formula for corestriction sends each restriction of an unramified unit class to zero. These compatible classes give $a\in H^1(\mathbf Q,\mathbf Z_p(\lambda))$, with no inverse-limit correction since the finite degree-zero groups satisfy Mittag–Leffler.

**U2. The first nonzero local coefficient.** Over $C_1$ the residual restriction of (U1), in its displayed scalar frame, is the Kummer class of
$$
 U=\prod_{a_0\in(\mathbf Z/D_0)^\times}\prod_{d\in\mathbf F_p^\times}
 (1-\xi^{a_0}\zeta_1^d)^{\chi(a_0)n_d},\qquad
 n_d\equiv d^{-k}\pmod p,\qquad\sum_dn_d=0.                         \tag{U2}
$$
Choose the integer lifts with this exact last equality by changing one lift by a multiple of $p$. Indeed on the dual cyclotomic and quadratic frames the restriction-of-corestriction coefficient is $\lambda(a_0,d)d^{-1}=\chi(a_0)d^{m-1}=\chi(a_0)d^{-k}$ in $\mathbf F_p$. There is no division by a group order. Use $X=\zeta_1-1$ as a uniformizer after the unramified extension adjoining $\xi$. The constant terms cancel in (U2). Work with the formal change $Y=\log(1+X)$ **only through degree $k$**. This is permissible over the unramified integer ring since $k<p$, and avoids evaluating the infinite logarithm at a root of unity. In degree $r=1,\ldots,k$ one has
$$
 [Y^r]\log\frac{1-\xi^{a_0}\exp(dY)}{1-\xi^{a_0}}
   =-\frac{d^r}{r!}\operatorname{Li}_{1-r}(\xi^{a_0}),
$$
where $\operatorname{Li}_{1-r}$ is the rational function obtained by applying $(z\,d/dz)^{r-1}$ to $z/(1-z)$. The sum of the $d$-weights is zero modulo $p$ for $r<k$ and equals $-1$ modulo $p$ for $r=k$. Terms divisible by $p$ at lower positive degrees exceed degree $k$ in the $X$-valuation since $v_X(p)=p-1$. Reversing the formal logarithm and the coordinate change therefore yields
$$
 U\equiv 1-\frac{G(\chi) B_{k,\chi}}{k\,k!}X^k\pmod {X^{k+1}},
 \quad G(\chi)=\sum_{a_0}\chi(a_0)\xi^{a_0}.                        \tag{U3}
$$
Indeed $\sum\chi(a_0)\operatorname{Li}_{1-r}(\xi^{a_0})=G(\chi)L(1-r,\chi)$, by the finite primitive Gaussian Fourier identity followed by the rational continuation of the generating function. In particular $G(\chi)^2=D_0$.

In the integral Kubota–Leopoldt branch $\chi\omega^k$, the moments at $s=1-k$ and $s=0$ agree modulo $p$. One direct check uses the integral measure attached to $\sum_{a_0=1}^{D_0-1}\chi(a_0)T^{a_0}/(T^{D_0}-1)$: the apparent simple pole at $1$ cancels, with remaining denominator a unit. In the integral on $\mathbf Z_p^\times$ the two exponent factors differ by $\langle x\rangle^{k-1}\equiv1\bmod p$. The interpolation formula gives
$$
 (1-\chi(p)p^{k-1})\,B_{k,\chi}/k
  \equiv B_{1,\chi\omega^{k-1}}=B_{1,\lambda}=-h_L\pmod p.         \tag{U4}
$$
The last sign is from $L(0,\lambda)=2h_L/|\mathcal O_L^\times|=h_L$. The class number is positive and $h_L<p$ for sufficiently large $p$ by the imaginary quadratic class number bound $h_L\ll\sqrt{D_0p}\log(D_0p)$. Thus the coefficient of $X^k$ in (U3) is the nonzero residue $G(\chi)h_L/k!$. A $p$th power of a unit congruent to $1$ modulo $X$ lies in $1+(X)^p$ after its Teichmüller part is removed. This proves genuine local and global Kummer nontriviality with the indicated physical residue.

For the integral measure and interpolation used here see *Sum expressions for Kubota–Leopoldt $p$-adic $L$-functions*, equations (1.1), (2.3)–(2.5), with prime-to-$p$ conductor $N=D_0$: https://www.cambridge.org/core/journals/proceedings-of-the-edinburgh-mathematical-society/article/sum-expressions-for-kubotaleopoldt-padic-lfunctions/1DF77ECEC0EE657089F2E26C0F8AA351 .

**U3. Equality of the fields at every level.** Restriction identifies the classes with anti-invariant additive characters of $G_L$ unramified away from $p$, since $2$ is a $p$-unit. The $p$-part of the ordinary class group vanishes. Global class field theory thus identifies the anti-invariant abelian pro-$p$ quotient, unramified away from $p$, with the anti-invariant factor of the local units, the global finite units $\{\pm1\}$ having no effect. With $\varpi=\sqrt{-627p}$ and the ordinary local logarithm, this factor is $\varpi\mathbf Z_p$: the log maps $1+\mathfrak m_{L_p}$ onto $\mathfrak m_{L_p}=\varpi\mathbf Z_p\oplus p\mathbf Z_p$, and conjugation is negative on its first summand. The local subgroup for the order $\mathbf Z+p^j\mathcal O_L$ has anti-component $p^j\varpi\mathbf Z_p$, by the same logarithm on $1+p^j\mathcal O_{L_p}$ and the rational scalar units. Hence $a$ is a generator of this integral character line by (U3)–(U4), and every $a_r|_{G_L}$ cuts out exactly the $p$-primary quotient of the proper ring class field of conductor $p^r$. In particular $a_1$ is the wild character of the concrete $p$-layer in (T1)–(T3), up to the signed normalization specified in (U1)–(U3). This conclusion identifies the full tower; the integral norm calculation for local elliptic points in (T1)–(T3) used its first layer.
