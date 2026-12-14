# R4300 — The original pure second height is the full-precision Cassels–Tate pairing of two affine torsors on the actual Heegner tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-pure-second-height-is-the-full-precision-cassels-tate-pairing-of-two-affine-torsors-on-the-actual-heegner-tower.md)。以下保留全部证明正文。

# The original pure second height is the full-precision Cassels–Tate pairing of two affine torsors on the actual Heegner tower

Use one of the two pure anticyclotomic directions of [the common mixed-height radical](../notes/2026-12-14-exactly-two-heegner-directions-carry-point-norms-and-the-common-mixed-height-radical-is-the-original-usual-tate-module.md). The construction also applies to the ordinary $225$ curve and a split rank-one Heegner companion as in [the full invariant-primary theorem](../notes/2026-12-14-the-full-dihedral-invariant-usual-primary-of-the-rank-one-companion-is-exactly-the-actual-point-trace-quotient-killed-by-one-height.md). Write $M$ for this imaginary quadratic field, $A=E^{\epsilon_M}$, $M_n/M$ for its anticyclotomic layer of degree $N=p^n$, and $F_n$ for the reflection-fixed degree-$N$ field over $\mathbf Q$. Fix a large split ordinary nonanomalous $p>2$, outside the fixed old exceptions including the finite group $\Sha(A/\mathbf Q)$.

Take integral, rational-reflection-invariant Selmer classes $u,v$ of $T=T_pE$ over $M$ lifting to first order with their ordinary local conditions along the marked direction $b$. In particular one may take any classes in the original rational common radical from the cited theorem, after multiplying by a fixed power of $p$ to clear the denominators of the class and its first-order lift. The construction also admits any genuine point in the integral kernel of the rank-one height row, after fixed denominator clearing if necessary.

There are actual torsors $Z_n(u),Z_n(v)\in\Sha(A/F_n)[N]$ independent of the choices of first-order lift. Use the standard normalization of the ordinary second derived height $h_b^{(2)}$ over $M$ in the additive parameter with $\gamma=\exp X$. With the orientations below, for every $n$,
$$
 \operatorname{CT}_{F_n}(Z_n(u),Z_n(v))
        =\frac{h_b^{(2)}(u,v)}{2N}\quad\text{in }\mathbf Q_p/\mathbf Z_p .              \tag{1}
$$
Here division by two means multiplication by the inverse of $2$ in $\mathbf Z_p$. On the cyclic field, identify $A$ with $E$ using the chosen twist isomorphism and put $\bar u_n$ for the usual torsor image of the bottom class modulo $N$. The shift is measured on the actual torsors:
$$
 (\gamma-1)\operatorname{res}_{M_n}Z_n(u)
        =-\operatorname{res}_{M_n}\bar u_n.                              \tag{2}
$$
For an original rational point $P$ satisfying the lift condition,
$$
 D\phi_* Z_n(\kappa P)=2\delta_{n,E}(P),                                \tag{3}
$$
where $\phi$ is quotient by the diagonal of the restriction of $A$, $D=\gamma-\gamma^{-1}$ is the dual trace marking, and $\delta_{n,E}$ is the locally soluble point-trace fiber used in the invariant-primary theorem. Consequently the second argument in (1) at its kernel point $P^0$ is precisely twice the uniquely specified invariant torsor attached to $P^0$. The identity applies with a genuine lift of an arbitrary original Tate–Shafarevich direction in the first argument.

## A finite-level computation in the ordinary Selmer complex

Let $C$ be the integral Selmer cochain cone over $M$ for $T$. Use unramified conditions away from the old places and the ordinary plus complex and its local comparison maps at $p$. Keep the local homotopies in the cone. The self-dual finite conditions on $T/N$ and $T/N^2$ are the usual Kummer conditions. The verification for these cyclic layers, including residual invariants and the old local exclusions, is in [the ordinary-cone comparison](../notes/2026-12-14-crossed-heegner-point-traces-detect-the-actual-dihedral-invariant-torsor-in-the-kernel-of-its-own-height.md). In particular no hypothesis about the original usual primary is used in the finite comparison. Choose global continuous cochains, their local counterparts and comparison homotopies. Through degree two the scalar deformation by $\exp(bX)$ has integral cochain differential
$$
 d_X=d+XB+X^2C_2 \pmod{X^3}.
$$
The denominator $2$ is a unit. For the unramified conditions one can use the corresponding quotient group cochains, and at exceptional old places use the acyclicity; these choices commute with restriction. Additive parameters guarantee that after restriction to $M_n$ the two coefficient operators are exactly $NB'$ and $N^2C'_2$, for $b'=b|_{M_n}/N$.

Choose first-order lifts with $du_1=-Bu$ and $dv_1=-Bv$. Average the full lifts by the reflection, acting by $X\mapsto-X$, so the first coefficients have the opposite character. The second derived height convention is
$$
 h_b^{(2)}(u,v)=\langle Bu_1+C_2u,\ v\rangle_M.                         \tag{4}
$$
This is the obstruction pairing for the next coefficient of the ordinary cone. Changing $u_1$ by a closed degree-one cochain adds a first height against $v$, which vanishes by first-order liftability of $v$ and symmetry. It agrees with the ordinary second Bockstein definition; see [Howard, *Derived p-adic heights and p-adic L-functions*](https://arxiv.org/abs/1202.6343) for the derived-height convention and [Nekovář, *Selmer complexes*, Chapters 10–11](https://www.numdam.org/item/AST_2006__310__R1_0/) for the duality. Reversing the convention for the finite linking pairing reverses the corresponding displayed pairing sign.

Over $M_n$, $u_1\bmod N$ is an ordinary Selmer cocycle, including its local components, since $du_1=-NB'u$ there. Its torsor image in $\Sha(E/M_n)[N]$ is reflection-anti-invariant, so it descends uniquely to the $A$-torsor $Z_n(u)$ over $F_n$ by quadratic restriction and corestriction. Any change of invariant lift changes its first coefficient by a class of the negative integral Selmer group at the bottom, up to a coboundary. This group is the completed Mordell–Weil group of $A/\mathbf Q$, because the companion has analytic rank one. Such changes are genuine point Kummer classes on every layer and vanish in the usual torsor group. If the chosen representative of $u$ changes by a coboundary, lift that whole coboundary through the deformation; after restriction its first coefficient modulo $N$ is again a coboundary.

Let $\iota_N:\mathbf Z_p/N\longrightarrow\mathbf Q_p/\mathbf Z_p$ be $a\mapsto a/N$. First use finite Poitou–Tate duality on $M_n$. The finite Cassels–Tate formula for $0\to E[N]\to E[N^2]\to E[N]\to0$ sends the first-order coefficient $v_1\bmod N$ to the connecting class $-B'v\bmod N$: lift $v_1$ with its ordinary local cochains and homotopies and divide the full cone differential by $N$. The same holds for $u_1$. Hence, with the ordering of [Morgan–Smith, Example 1.4 and Section 3](https://arxiv.org/abs/2103.08530),
$$
 \operatorname{CT}_{M_n}(Z_n(v),Z_n(u))
             =-\iota_N\langle B'v,u_1\rangle_{M_n,N}.                   \tag{5}
$$
Restrictions of the two torsors are understood here. For any two finite Selmer classes the first-height operation $\langle B'a,b\rangle$ is symmetric. This is the finite self-duality of the character extension with $X\mapsto-X$ and the alternating Weil pairing; equivalently exchange the two degree-one inputs in the relative cup product defining the height. The cohomological interchange sign cancels the sign of the Weil pairing. This finite identity does not require the input $u_1\bmod N$ to lift integrally on $M_n$.

Restrict the closed first input of (4). Its restriction divided as a cochain by $N$ is $B'u_1+NC'_2u$ and is closed, since the coefficients of the cone are torsion-free. The restriction–trace formula in degree three multiplies (4) by $N$. Cancel $N$ over $\mathbf Z_p$ before reducing modulo $N$, to get
$$
 h_b^{(2)}(u,v)\bmod N
    =\langle B'u_1,v\rangle_{M_n,N}
    =\langle B'v,u_1\rangle_{M_n,N}.                                   \tag{6}
$$
The finite pairing in (5) is alternating at odd $p$. Equations (5) and (6) give $\iota_N(h_b^{(2)}(u,v)\bmod N)$ in the order $Z_n(u),Z_n(v)$ over $M_n$. Restricting both torsors from $F_n$ multiplied their Cassels–Tate pairing by two, proving (1).

## Identification of the actual affine class and its invariant point input

At exponent $N$ use labels $j\in\mathbf Z/N$ of the reflection field and write $\gamma[j]=[j+1]$. The additive character $b$ is marked by $b(\gamma)=1$ and changes sign under the reflection. There is a coefficient homomorphism from the reflection-equivariant first-order extension to the permutation coefficients for $A[N]$:
$$
 (a,a_1)\longmapsto\sum_{j\bmod N}[j]\otimes(a_1-ja).                 \tag{7}
$$
Under a cyclic translation the new coefficient is $a_1+b(g)a$. The reflection reverses $j$ and also multiplies the coefficients on the $A$ side by $-1$ under the twist identification. This verifies equivariance, and the map preserves the ordinary filtrations. Shapiro evaluation at $j=0$ recovers exactly the class just constructed. Over the splitting field the value at label $1$ is the translate of the value at $0$. The difference is $-u$, giving (2).

Modulo the diagonal the table depends only on $-ju$. Applying $\gamma-\gamma^{-1}$ gives the constant tuple $2u$, interpreted in the augmentation coefficients at exponent $N$. If $u=\kappa_N(P)$, the constant tuple of an $N$-division point has trace $P$. Its connecting class in the augmentation abelian variety is exactly $\delta_{n,E}(P)$, proving (3). The map $\phi_*$ on the usual primary is injective by the invariant-primary theorem, using the locally surjective traces and $\Sha(A/\mathbf Q)[p^\infty]=0$. Thus (3) identifies $Z_n(\kappa P)$ with twice that theorem's actual torsor. For a general $u$ the affine term on the right of (2) must be retained.

The integral construction also gives exact transition laws. Restriction of $Z_n(u)$ is $pZ_{n+1}(u)$, since the same $u_1$ is used at the two exponents. In the induced tables the corestriction from $pN$ to $N$ sums the labels $j+kN$. Their linear coefficients sum to $p(a_1-ja)-Np(p-1)a/2$, which equals $p(a_1-ja)$ modulo $pN$. This is the natural inclusion of the table at exponent $N$, proving $\operatorname{cor} Z_{n+1}(u)=Z_n(u)$ without any assumption on capitulation.

In the second point-norm case the reduced order of $Z_n(\kappa P^0)$ is $p^{n-O(1)}$. Perfectness on the reduced primary supplies partners of corresponding order, while (1) specifies exactly which partners measure the pure second obstruction on the original common radical. Establishing that a partner of maximal order lies in this specified image is an additional arithmetic question. An independent upper bound on these specified pairings instead imposes a vanishing relation on the second derived height. Neither conclusion follows merely from the order of the invariant torsor.
