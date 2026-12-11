# R2121 — General closed points, periods and gonality of the curves that split the original angular class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-general-closed-points-periods-and-gonality-of-the-curves-that-split-the-original-angular-class.md)。以下保留全部证明正文。

# General closed points, periods and gonality of the curves that split the original angular class

Use the elliptic curves $D=E_1,E=E_{225},C=E_{1/225}$ and the actual conjugate-linear anti-isometry $u_n:E[n]\to C[n]$ of the fixed modular K3 construction. Put $n=p^m$, $p>5$, and take a number field $F$ containing $L_m=K((\psi_D/\bar\psi_D)\bmod n)$ and unramified over the old place five of $K$. Work with the curves and torsors in [the horizontal Brauer pullback](../notes/2026-12-11-the-horizontal-brauer-pullback-of-a-strict-class-and-the-minimal-cyclic-cover-which-principalizes-its-original-cm-component.md). Explicitly, $f:A=E\times C\to A/\Gamma=J$ is the graph quotient for $u_n$, $H\subset J$ is the symmetric genus-two theta divisor, and $V=f^{-1}H$. The smooth connected genus-$n^2+1$ curve $V$ has numerical divisor class $nL$ for the product principal polarization $L$ on $A$. For $x\in H^1(F,E[n])$ twist by translation through $(x,u_n x)$ to obtain $V_x\subset X\times Y$. Here $X,Y$ are elliptic torsors of classes $\alpha=[x]$ and $\beta=[u_n x]$ up to simultaneous sign. In the period computations assume both are locally soluble, as for the original strict image when its source satisfies the usual local condition.

When $p=\pi\bar\pi$, choose the $\pi$ direction on $C$. Put $U=\{(j,u_n j):u_nj\in C[\bar\pi^m]\}$, let $q:A\to B=A/U$, and let $W=V/U\subset B$. Then $q^*W=V$, $|U|=n$, $W^2=2n$ and $g(W)=n+1$. The twist $W_x$ is a divisor on the corresponding torsor $B_x$. The complete cover is used at inert $p$.

## All zero-cycles and all ambient divisors

Every closed point of $V_x$ of degree $d$ has $\operatorname{per}X\mid d$ and $\operatorname{per}Y\mid d$ by projection and corestriction. Its two ambient projections have degree $n$ each. All classes in $\operatorname{NS}(\bar X\times\bar Y)^{G_F}$ have bidegrees $(r,s)$ with no cross homomorphism. Indeed the cross map must be in $\operatorname{Hom}_F(E,C)$, zero by the fixed nontrivial cubic inertia at five. A geometric bundle of those bidegrees is the product of classes of degrees $r,s$ on the two curves, with both factors unique in their geometric Picard groups. Invariance therefore gives invariant classes on both factors. Since the curves are everywhere locally soluble, their invariant geometric bundles descend by Brauer reciprocity: each obstruction injects into the sum of local Brauer groups and is locally zero at a point. Consequently the actual bidegrees of ambient line bundles are exactly $r\in(\operatorname{per}X)\mathbf Z$ and $s\in(\operatorname{per}Y)\mathbf Z$, where degree $d$ geometric Picard torsor has class $d[X]$ or $d[Y]$. Thus the gcd of *ambient intersection degrees* is exactly
$$
                 n\gcd(\operatorname{per} X,\operatorname{per} Y).
$$
All zero-cycles include further divisors on the curve itself. Their index lies between $\operatorname{lcm}(\operatorname{per}X,\operatorname{per}Y)$ and the displayed integer in the divisibility order.

For the ordinary cover one has a stronger intersection statement even over the algebraic closure. Identify both geometric factors with $D$ using the cubic scalings, which commute with $\mathcal O_K$. Via $L$, the homomorphism attached to $q^*M$ for an arbitrary line bundle $M$ on $B$ has a Hermitian matrix
$$
                  \begin{pmatrix}r&s\\ \bar s&t\end{pmatrix},
            \qquad r,t\in\mathbf Z,\quad s\in\mathcal O_K .
$$
It kills $U$ by functoriality of the polarization homomorphism. An additive generator of $U$ has first coordinate of order $n$ in $D[\pi^m]$ and second coordinate of order $n$ in $D[\bar\pi^m]$. These two subgroups meet trivially and are each preserved by every entry of the matrix. Applying the two rows gives $n\mid r,t$. Intersecting $q^*M$ with $q^*W=nL$ and dividing by $\deg q=n$ proves
$$
                  W\cdot\operatorname{NS}(\bar B)=n\mathbf Z.
$$
Equality follows from a pullback of an origin on the elliptic quotient $B\to E/E[\pi^m]$, whose pullback to $A$ has bidegree $(n,0)$. In characteristic zero this statement survives every twist geometrically. Over $F$ the self-intersection $W_x^2=2n$ shows that the gcd of all rational ambient intersections has $p$-part exactly $n$ for all twists.

For arbitrary zero-cycles on $W_x$ put $\alpha_{\bar\pi}=e_{\bar\pi}\alpha$, $\beta_\pi=e_\pi\beta$. Each degree is divisible by both periods and hence by their lcm. Indeed the quotient maps to $X/E[\pi^m]$ and $Y/C[\bar\pi^m]$, preserving precisely these components up to units. More precisely, equip $A$ with $\mathcal O_K$ acting by $(\bar a,a)$. Then $q$ is an isomorphism on the oriented $\pi$-primary $p$-divisible groups since $U$ lies in the complementary component. The primary Galois-cohomology summand in the Weil--Châtelet group is also preserved: the dual transfer isogeny can be taken from a scalar annihilating $U$ and a unit at $\pi$. Its composites are that scalar on source and quotient. Consequently the order of the oriented component of $[B_x]$ is exactly $\operatorname{lcm}(\operatorname{per}\alpha_{\bar\pi},\operatorname{per}\beta_\pi)$. The total index divides the canonical degree $2n$. Where either of the two original components has period $n$, the $p$-part of the index over *all* general points is exactly $n$. This includes non-Weierstrass points and does not assume an equality for the opposite summand of $[B_x]$.

## Gonality independent of the arithmetic period

For all the ordinary twists one has
$$
             (n+1)/2\ \le\ \operatorname{gon}_{\bar F}W_x\
                    \le\ (n+3)/2 .
$$
For the upper bound use the classical universal gonality bound $\lfloor(g+3)/2\rfloor$. The lower follows from the extension criterion of Serrano in the effective-divisor form of Castryck--Cools, Theorem 6.4. A pencil of degree $d<n/2$ on $W$ has $W^2>4d$. If it extends to $B$, the class of a fiber has intersection $d$ with $W$, divisible by $n$. Otherwise the criterion gives a nonzero effective $T$ with $0<T^2<T\cdot(W-T)\le d$, hence $0<W\cdot T<2d<n$. Both alternatives contradict the integral intersection computation. Over the algebraic closure the twisted curves are isomorphic to $W$.

For the full $V_x$ the geometric gonality is exactly $2n$. Both projections give an upper bound by composition with a degree-two function on the elliptic factor over $\bar F$. Here is the lower bound for every smooth divisor $V\equiv nL$ on this product. Suppose there is a basepoint-free pencil of degree $d\le2n-1$, and form its rank-two Lazarsfeld--Mukai bundle $\mathcal E$, the dual of the kernel of the evaluation from the two sections on the surface to their line bundle on the curve. Thus $c_1(\mathcal E)=V$, $c_2(\mathcal E)=d$. Each of the two dual sections and each of their nontrivial linear combinations has finite zero locus. Locally away from $V$ they form a basis; on the generic point of $V$ the kernel in the two-space is the moving pencil evaluation line and no constant nonzero vector is in it. Because $V^2=2n^2>4d$, Bogomolov's instability theorem gives a saturated sequence
$$
 0\longrightarrow M\longrightarrow\mathcal E
       \longrightarrow I_Z(D)\longrightarrow0,\qquad
       M+D=V,\quad M-D=V-2D\in\mathcal C^+,\quad
       d=M\cdot D+\operatorname{length}Z .
$$
Here $\mathcal C^+$ is the positive cone containing $V$. Both section generators stay linearly independent in $H^0(D)$. Otherwise a nonzero combination is a section of $M$ without a divisorial zero. This would make $M$ trivial, whereas $M\cdot V=(V+(V-2D))\cdot V/2>0$. Hence $h^0(D)\ge2$ and $D$ is an effective nonzero nef class. If $D^2=0$, its effective linear system comes by pullback from the quotient by the elliptic stabilizer, and $h^0(D)\ge2$ entails $D$ is numerically at least twice the elliptic fiber. Then $d\ge V\cdot D\ge2n$. If $D^2>0$, $D$ is ample and $D^2=2h^0(D)\ge4$ by Riemann--Roch and vanishing. The positive cone gives $(V-2D)\cdot D>0$, so $V\cdot D<2d<4n$. Hence $L\cdot D\le3$, and the Hodge index theorem with $L^2=2$ forces $L\cdot D=3$, $D^2=4$. This gives $d\ge3n-4>2n-1$. The contradiction proves the claim.

Over each number field of definition, Frey's bounded-degree theorem now makes the set of points of $V_x$ of degree $<n$ finite. For $W_x$ the same holds for degrees $<(n+1)/4$. These bounds are uniform in $x$ and apply separately to every depth. They control moving families. Individual sporadic points, their degrees as $x$ varies, and the index of an arbitrary arithmetic torsor require the separate period calculation above. The surviving norms in the original strict tower do not acquire an upper bound from gonality alone.

References: W. Castryck and F. Cools, *Linear pencils encoded in the Newton polygon*, Theorem 6.4, [paper](https://arxiv.org/abs/1402.4651); F. Serrano, *Extension of morphisms defined on a divisor*, Math. Ann. 277 (1987), 395–413; G. Frey, *Curves with infinitely many points of fixed degree*, Israel J. Math. 85 (1994), Proposition 2.