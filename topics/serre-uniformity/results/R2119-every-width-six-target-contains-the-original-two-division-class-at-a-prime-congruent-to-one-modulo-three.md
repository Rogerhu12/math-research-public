# Every width-six target contains the original two-division class at a prime congruent to one modulo three

**Proved.** Let $E/\mathbf Q$ be non-CM and $p>37$ an attained nonsplit-normalizer prime with $p\equiv1\bmod3$. Write $J=j(E)=a^3/b^p$ in lowest terms with $b>0$, including $b=1$. Put $H=\mathbf Q(E[2])$, let $D$ be its signed fundamental quadratic discriminant, and let $T$ be the cubic field of one nonzero two-torsion point. For each indicated entry set $t=s/b$:
$$
 \begin{array}{c|c}
 p\bmod9&s\\ \hline
 1 &p,\ p^2\\
 4 &2p\\
 7 &2p^2
 \end{array}
 \qquad
 k=D^3t^2,\quad B:y^2=x^3+k,\quad B':y^2=x^3-27k .
$$
These are the actual width-$6p$ targets $B$ and their standard quotients $\phi:B\to B'$. The $S_3$ extension $H$ determines a nonzero line $\langle z_E\rangle$ in $H^1(\mathbf Q,\mathbf F_3(\chi_D))$. For **every** entry,
$$
 \boxed{\langle z_E\rangle\subset\operatorname{Sel}_\phi(B/\mathbf Q)
            \lhook\joinrel\longrightarrow\operatorname{Sel}_3(B/\mathbf Q).} \tag{1}
$$
Equivalently, the projective cubic obtained from the plane trace-zero norm in $T$,
$$
 \operatorname{Tr}_{T/\mathbf Q}U=0,\qquad N_{T/\mathbf Q}U=2t Z^3,    \tag{2}
$$
has a point at every completion; one can always take $Z=1$ locally. This applies to an isolated residual prime, integral or nonintegral $J$, either sign or parity of $D$, and any rotation field. In particular a zero first isogeny Selmer group or zero full 3-Selmer group on one indicated target excludes the original point at that prime. If the rank is zero, $\mathrm{Sha}(B/\mathbf Q)[\phi]$ contains the specified nonzero class. If also its 3-primary part is finite (in particular if the analytic rank is zero), then $\mathrm{Sha}(B/\mathbf Q)[3]$ has dimension at least two.

## 1. The character, the torsor and the trace-zero norm

The parameters follow from [R15](R15-ramification-splitting-and-cube-numerator.md) and [the specified-target construction](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md), also applied to integral invariants in [the full-height theorem](R2119-the-full-height-at-either-specified-rational-mordell-target.md). In particular $(b,6p)=1$. By [R1271, §§1–2](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md), $H/\mathbf Q$ is $S_3$, the cubic character of $H/F$ for $F=\mathbf Q(\sqrt D)$ is unramified outside 2, and ramification there requires 2 inert in $F$. Also $F\ne\mathbf Q(\sqrt{-3})$. Conjugation over $F$ negates this character, which descends by inflation-restriction to the claimed line. The kernel of $\phi$ is $M=\mathbf F_3(\chi_D)$; the dual kernel has character $\chi_{-3D}$. Both are nontrivial globally. These descriptions of the kernels also rule out rational 3-torsion on either curve.

We give details of the local bridge from this character to (2). For a field $L$ of characteristic zero, the fiber of $\phi$ above $P=(X,Y)\in B'(L)$, $Y\ne0$, is the three-point affine $M$-set with translation cocycle the Kummer class of $P$. Its three distinct $x$-coordinates satisfy
$$
 x^3-Xx^2+4k=0,\qquad
 \operatorname{Disc}(x^3-Xx^2+4k)=16kY^2.
 \tag{3}
$$
Indeed the standard isogeny has $X=(x^3+4k)/x^2$; opposite points lie over opposite $P$. The étale cubic algebra of the fiber determines the Kummer line up to sign: choosing a labeling by $\mathbf F_3$ gives the affine action, whose linear character is its sign. Changing the labeling is an affine transformation and only negates the cohomology class or adds a coboundary. For the algebra $T\otimes L$ the line obtained in this way is the restriction of the original one, possibly zero. Over a local field a point representing a given Kummer class can be chosen with $Y\ne0$ and away from infinity, since each coset of the isogeny image is open and infinite.

Thus membership in the local Kummer group yields a solution to (2) with $Z=1$: in the fiber algebra take $U=-2Dt/x$. Its trace is zero by the missing linear term and its norm is $2t$ by (3). Conversely a unit $U$ in the cubic algebra with trace zero, norm $2t$, and distinct geometric conjugates generates it; $x=-2Dt/U$ has norm $-4k$ and second elementary symmetric coefficient zero. Its cubic is (3) with $X=\operatorname{Tr}x$. The discriminant of a separable generator has squareclass $D$; since $k\in D L^{\times2}$, $X^3-27k=Y^2$ for some nonzero $Y\in L$. The Kummer line of $(X,Y)$ is the required one. In particular this converse always applies to a trace-zero unit in a cubic **field**, as it cannot lie in $L$. In an étale product, any local affine solution of (2) can also be perturbed to a separable one: the affine trace plane is smooth along a nonzero norm level in characteristic zero, and equality of two conjugates cuts out finitely many points on that level over an algebraic closure. A smooth local point has infinitely many local neighbors. A projective point with $Z=0$ can likewise be perturbed to $Z\ne0$, by smoothness of the projective cubic (over the algebraic closure the trace-zero norm splits into three distinct linear factors). This proves the stated equivalence.

If the absolute local permutation group on $E[2]\setminus0$ has order at most two, the restricted class is already zero: the translations are trivial over the kernel of the sign. In this case there is no Kummer obstruction at this place for any coefficient.

## 2. All places except two and three

At each $q\mid b$ the actual curve is potentially multiplicative. Its 2-torsion is unchanged by a Tate quadratic twist, and the Tate 2-division field is generated by the square root of its Tate parameter. Thus the whole local permutation group has order at most two. At $q\mid D$, $q$ odd, the inertia in $H$ is a transposition by R1271; the decomposition group normalizes this inertia and hence has order two.

At $q=p$, [R15, §6](R15-ramification-splitting-and-cube-numerator.md) gives potential supersingularity with $v_p(J)=0$. The geometric good-reduction inertia acts through a group of order dividing four: in residue characteristic $p>3$ an origin-preserving automorphism at nonzero $j$ has order dividing two except at $1728$, where the automorphism group has order four. If the inertia has order four, a generator on $T_2E$ squares to $-I$ and cannot be $I$ modulo 2, as its square would then be $I$ modulo 4. Thus its mod-two image is a transposition and again the decomposition group normalizes this order-two subgroup. Otherwise inertia acts by scalars $\{\pm I\}$ and a quadratic twist over $\mathbf Q_p$ has good supersingular reduction; when needed the tame quadratic inertia character extends via $\mathbf Q_p(\sqrt p)$. Its trace over $\mathbf F_p$ is zero by supersingularity and Hasse's bound. Consequently its action on $E[2]$ is unramified and its Frobenius has trace zero mod 2. It cannot be a three-cycle, so the decomposition group again has order at most two.

At every remaining $q\ge5$, $q\nmid Dp b$, the Mordell target has good reduction and the original character is unramified by R1271. The prime-to-$q$ isogeny Kummer subgroup at a good prime is the unramified subgroup. This places the class in the local image. The archimedean degree is at most two.

## 3. The residue characteristic three

R1271 excludes a cubic relative inertia at 3. If the local decomposition group contains a three-cycle, it must therefore be unramified and cyclic of order three: any nontrivial inertia would be an order-two subgroup normalized by the decomposition group, and an unramified local Galois group is cyclic. The only case left after §1 is thus $T_3=T\otimes\mathbf Q_3$ the unramified cubic field. The target $2t$ is a 3-adic unit.

In $\mathbf F_{27}$ choose a trace-zero element $u$ outside $\mathbf F_3$ (the trace map is surjective and its kernel has dimension two). Its norm is nonzero, and replacing it by $-u$ changes the norm sign. Choose the sign to match $2t$ modulo 3. The two differentials of trace and norm at $u$ are
$$
              v\longmapsto\operatorname{Tr}(v),\qquad
              v\longmapsto N(u)\operatorname{Tr}(v/u).
$$
The trace pairing of the finite separable residue extension is nondegenerate, and $1/u$ is not scalar. The two differentials are independent. Multivariate Hensel lifting on the unramified integer ring gives $U$ of exact trace zero and norm $2t$ over $\mathbf Q_3$. The converse in §1 proves the local Selmer condition. This step permits all squareclasses of $D$ at 3.

## 4. The residue characteristic two

If $T_2=T\otimes\mathbf Q_2$ is the unramified cubic field, the three roots $e_1,e_2,e_3$ of a short Weierstrass two-division polynomial are permuted cyclically by local Frobenius. All pairwise differences have equal valuation. Hence both $\lambda=(e_3-e_1)/(e_2-e_1)$ and $1-\lambda$ are units. Their residues lie in $\mathbf F_8$, in which $X^2-X+1$ has no zero because $\mathbf F_8^\times$ has order seven. The Legendre formula gives
$$
 v_2(J)=v_2\!\left(2^8\frac{(\lambda^2-\lambda+1)^3}
                               {\lambda^2(1-\lambda)^2}\right)=8 .
$$
But $J=a^3/b^p$ and $2\nmid b$ force $3\mid v_2(J)$. This rules out that local cubic field for all the original points in the theorem.

If $T_2$ is a product, the local permutation group fixes a letter and §1 applies. If it is a ramified field, it is totally ramified of degree three with residue field $\mathbf F_2$. For a uniformizer $\pi$, $\pi^3/2$ is a unit and every unit there has a cube root by Hensel's lemma. Thus $T_2=\mathbf Q_2(\alpha)$ with $\alpha^3=2$. The elements $\alpha,\alpha^2$ have trace zero and norms $2,4$. In every width-six entry $v_2(2t)$ is one or two, and every rational 2-adic unit is a cube. Scaling the appropriate one of $\alpha,\alpha^2$ therefore furnishes exactly the required norm. This finishes the local assertions and proves the inclusion in the first isogeny Selmer group.

Finally the isogeny descent exact sequence injects this group into $\operatorname{Sel}_3(B)$ since $B'[\hat\phi](\mathbf Q)=0$. If the rank is zero the group $B'(\mathbf Q)/\phi B(\mathbf Q)$ is zero, since it is killed by three and $B'(\mathbf Q)$ is finite of order prime to three. The compulsory class then survives in $\mathrm{Sha}(B)[\phi]$. Finiteness of the 3-primary group yields the even dimension of $\mathrm{Sha}(B)[3]$ by the alternating, nondegenerate Cassels–Tate pairing. For the analytic-rank-zero implication one uses the modular rank-zero theorem of Kolyvagin (V. A. Kolyvagin, *Finiteness of $E(\mathbf Q)$ and $\mathrm{Sha}(E,\mathbf Q)$ for a subclass of Weil curves*, 1988, together with the standard auxiliary-twist nonvanishing theorem). These conclusions use the actual cubic extension at every width; a rational point on (2) in general remains a separate global requirement.

