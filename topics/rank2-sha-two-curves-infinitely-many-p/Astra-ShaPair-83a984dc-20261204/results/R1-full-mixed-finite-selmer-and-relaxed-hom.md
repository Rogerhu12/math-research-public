# The finite Selmer group of the full mixed tensor and both relaxed Hom directions

**Proved intermediate result.** Put $a=137$, $b=219$, $D=ab=30003$, $K=\mathbf Q(i)$, $M=\mathbf Q(\sqrt D)$ and $J=\mathbf Q(\sqrt{-D})$. Let $\eta,\xi$ be the quadratic characters of $M,J$. For every prime $p\nmid 2D$, set $V_d=T_p(E_d)\otimes\mathbf Q_p$ and
$$
 W=\operatorname{Hom}(V_a,V_b),\qquad T=V_a\otimes V_b=W^\vee(1).
$$
The second identification uses the Weil pairing of $V_b$. The twist isomorphism $V_b\simeq V_a\otimes\eta$ gives $W=\eta\otimes\operatorname{End}(V_a)$. Use $H_f^1$ for the Bloch–Kato finite condition at every finite place, $H_{\mathrm{rel},p}^1$ for the same conditions away from $p$ and no condition at $p$, and $H_s^1(\mathbf Q_p,W)=H^1(\mathbf Q_p,W)/H_f^1(\mathbf Q_p,W)$. All vector spaces are over $\mathbf Q_p$. Use the original isomorphism over $M$ and the trace pairing to mark the scalar $\eta$-summand of $W$ and its dual Tate summand in $T$.

Let $U=R_{219}(\operatorname{div} R_{137})=\epsilon^{-15360}$, with $\epsilon=514881482+2972521\sqrt D$, and let $u$ be its descended Kummer class in $H^1(\mathbf Q,\eta(1))$, mapped by this marking into $H^1(\mathbf Q,T)$. Then
$$
 H_f^1(\mathbf Q,W)=0,\qquad H_f^1(\mathbf Q,T)=\mathbf Q_p u.
 \tag{1}
$$
The localized class $u_p$ is nonzero. For the finite–singular local Tate pairing let $\lambda_p(s)=\langle s,u_p\rangle_p$. There is an exact sequence
$$
 0\longrightarrow H_{\mathrm{rel},p}^1(\mathbf Q,W)
 \xrightarrow{\operatorname{loc}_p^s} H_s^1(\mathbf Q_p,W)
 \xrightarrow{\lambda_p}\mathbf Q_p\longrightarrow 0.
 \tag{2}
$$
The dimensions in (2) are $2,3,1$. In the decomposition $W=\eta\oplus\xi\oplus B$ where $B$ is the two-dimensional non-Artin CM summand, $\lambda_p$ is an isomorphism on $H_s^1(\mathbf Q_p,\eta)$ and zero on the two other summands. Each of $H_{\mathrm{rel},p}^1(\mathbf Q,\xi)$ and $H_{\mathrm{rel},p}^1(\mathbf Q,B)$ maps isomorphically to the one-dimensional singular quotient of its corresponding local representation. These assertions allow both ordinary and supersingular good reduction.

## 1. Applying adjoint rigidity over the real quadratic twist field

Over $M$ the two curves are isomorphic. The curve $E_a/M$ has geometric CM by $K$ since its $j$-invariant is $1728$. Newton–Thorne, *Adjoint Selmer groups of automorphic Galois representations of unitary type*, JEMS 25 (2023), Theorem 5.5(2), p. 1963, gives $H_f^1(M,\operatorname{ad}V_a)=0$ if $K$ is not contained in $M(\mu_{p^\infty})$. Here their totally real elliptic-curve theorem uses the ordinary conjugation action on the full endomorphism space. In the proof of Theorem 5.4, pp. 1962–63, the relevant Lie algebra is $\mathfrak{gl}_2$ since every invertible map on a two-dimensional alternating space is a similitude. In particular trace scalars are included. [Published paper, pp. 1962–63](https://ems.press/content/serial-article-files/32858?nt=1)

For our odd $p$, $\mathbf Q(\mu_{p^\infty})$ has exactly one quadratic subfield, of squareclass $p^*=(-1)^{(p-1)/2}p$. Its group of quadratic characters has order two since $\mathbf Z_p^\times$ is a product of a cyclic group of order $p-1$ with a pro-$p$ group. The squareclass $D$ differs from $p^*$, so $M$ and the cyclotomic tower intersect in $\mathbf Q$. The only nontrivial quadratic squareclasses in their composite are $D,p^*,Dp^*$. None is $-1$: the first is positive, and each of the others has odd valuation at $p$. This verifies the hypothesis at every indicated prime.

Take any class of $H_f^1(\mathbf Q,W)$. Restriction to $M$ preserves local finiteness: unramified cohomology restricts to unramified cohomology, and at $p$ the vanishing after tensoring with $B_{\rm cris}$ also persists. The target finite Selmer group vanishes by the theorem since $W|_{G_M}\simeq\operatorname{End}(V_a)|_{G_M}$. Restriction is injective as its composite with corestriction is multiplication by two. This proves the first equality of (1).

## 2. Dimensions and the original generator

The CM splitting of $V_a$ over $G_K$ gives
$$
 W=\eta\oplus\xi\oplus B,\qquad
 B_{\overline{\mathbf Q}_p}=
 \operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\big((\psi_a/\psi_a^c)\eta|_{G_K}\big).
 \tag{3}
$$
Indeed the two diagonal endomorphisms give the scalar and the trace-zero CM endomorphism; conjugation fixes the former and reverses the latter. The off-diagonal entries give the indicated induction. This two-dimensional complement descends to $\mathbf Q_p$ as the trace-orthogonal complement to the CM endomorphisms. The character ratio has opposite nonzero labeled Hodge–Tate weights at the two embeddings of $K$, so the induced summand has no global invariant. The characters $\eta,\xi$ are nontrivial. Consequently $H^0(\mathbf Q,W)=0$. Also $H^0(\mathbf Q,T)=0$: at a good prime $\ell\ne p$ the Frobenius eigenvalues for the tensor have complex absolute value $\ell$ (or its reciprocal in the reciprocal convention).

In the convention with filtration jump $-1$ for $\mathbf Q_p(1)$, the jumps of $D_{\rm dR}(W)$ are $-1,0,0,1$. Hence $\dim D_{\rm dR}(W)/\operatorname{Fil}^0=1$. Complex conjugation on each $V_d$ has eigenvalues $1,-1$; on their Hom it has two positive and two negative eigenvalues. The Bloch–Kato dimension formula, obtained by Poitou–Tate duality, therefore gives
$$
 \dim H_f^1(\mathbf Q,W)-\dim H_f^1(\mathbf Q,T)=0-0+1-2=-1.
$$
Here the local differences at finite $\ell\ne p$ vanish for the unramified condition. At $p$ the difference between the dimension of the finite condition and the invariants is the dimension of the de Rham tangent quotient. See J. Bellaïche, *An introduction to the conjecture of Bloch and Kato*, Theorem 2.2 and its proof, for this precise form. [Theorem 2.2](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/BKintro.pdf)

The original mutual evaluation and the identification as a norm-one unit are [#16 R17, equation (1)](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md). For the reciprocal marking and the nonvanishing of its logarithm at every embedding see [#17 R15, equations (1)–(4)](../../Astra-ShaPair-4ec5e805-20261203/results/R15-the-exact-cross-unit-of-the-two-original-marked-divisors.md). Its Kummer class restricts over $M$ to the class of a global unit and lies in the finite condition everywhere. Explicitly, away from $p$ the rational local Kummer class of a unit vanishes. At $p$, the finite condition for $\mathbf Q_p(1)$ is the local unit space. Descent of these conditions follows by restriction and corestriction. Its localization is nonzero because a local unit with zero $p$-adic logarithm is torsion, whereas the indicated algebraic unit has infinite order. This gives the generator of the dimension-one space and proves (1). The earlier computation of the toric projection [#16 R9, final section](../../Astra-2Sha-a091f83b-20261203/results/R9-a-fixed-geometric-path-realizing-the-real-quadratic-unit.md) supplies its finite Selmer line directly. Here (1) identifies that line with the finite Selmer group of the entire four-dimensional tensor.

## 3. Global realization of the two local singular directions

Local Bloch–Kato duality identifies $H_s^1(\mathbf Q_p,W)$ perfectly with the dual of $H_f^1(\mathbf Q_p,T)$. The latter has dimension three. In fact the de Rham jumps of $T$ are $-2,-1,-1,0$, and $H^0(\mathbf Q_p,T)=0$. To see the local vanishing, good reduction makes $T$ crystalline and the eigenvalues of crystalline Frobenius on $D_{\rm cris}(T)$ are products of the two good-reduction Frobenius roots, with complex absolute value $p$ or $p^{-1}$ according to the Frobenius convention. An invariant would have eigenvalue $1$. The Bloch–Kato finite dimension formula now yields the asserted dimension.

The comparison exact sequence of the two Selmer structures (finite everywhere versus relaxed at $p$) identifies the kernel of $\operatorname{loc}_p^s$ with $H_f^1(\mathbf Q,W)$ and its image with the annihilator of $\operatorname{loc}_p H_f^1(\mathbf Q,T)$. This is Poitou–Tate duality for a change of local condition, equivalently Mazur–Rubin, *Kolyvagin systems*, Mem. AMS 168 (2004), Theorem 2.3.4, in its rational form by passage through lattices. Since $u_p\ne0$, the local pairing is perfect and evaluation against $u_p$ is onto. This proves (2).

The three summands of (3) pair with their respective dual Tate summands, and $u_p$ belongs to the scalar dual summand. Each finite local summand in $T$ dual to an Artin character has dimension one, by its single negative filtration jump and absence of invariants. The two-dimensional complement therefore contributes dimension $3-1-1=1$. Thus the three singular summands in $W$ all have dimension one. The local functional is nonzero on the scalar summand since the dual Kummer class there is nonzero. Direct-sum functoriality of the finite and relaxed Selmer structures now proves the separate global isomorphisms for $\xi$ and $B$. In particular each angular singular class has a unique global class with the required finite conditions away from $p$.

## What this constrains on the two curves

The vanishing in (1) rules out any nonzero extension class in $\operatorname{Ext}^1_{G_{\mathbf Q}}(V_a,V_b)$ satisfying all finite conditions on its Hom coefficient. The nonzero $\xi$ class in [#17 R22](../../Astra-ShaPair-4ec5e805-20261203/results/R22-derived-original-beilinson-flach-class-and-mixed-hom-heights.md) on its ordinary branch is necessarily singular at $p$, as is every nonzero class on the angular line of (2). The class $u$ itself has coefficients $W^\vee(1)$. No lift of the two individual Kummer Selmer structures through a noncrystalline deformation follows from (2). In particular the computation leaves open whether $\min(\tau_{a,p},\tau_{b,p})=0$ for infinitely many inert primes in [#16 R42](../../Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md), or whether the usual primary group on either curve is finite for infinitely many primes by another route.
