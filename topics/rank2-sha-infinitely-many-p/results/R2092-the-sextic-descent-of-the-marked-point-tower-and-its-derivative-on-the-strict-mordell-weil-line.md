# R2092 — The sextic descent of the marked point tower and its derivative on the strict Mordell–Weil line

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-sextic-descent-of-the-marked-point-tower-and-its-derivative-on-the-strict-mordell-weil-line.md)。以下保留全部证明正文。

# The sextic descent of the marked point tower and its derivative on the strict Mordell–Weil line

Let $E=E_1$, $K=\mathbf Q(\sqrt{-3})$, and use the actual point towers $z_i$ and the prime orientation of [the companion Tate line](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md). Write $p=\pi\rho$, with $\pi$ connected at the chosen place over $\pi$. Enlarge the fixed Galois field $F/K$ to contain $d^{1/6}$ for a fixed finite list of rational sextic twists $E_d:y^2=x^3+d$, including $d=225$. Work at the sufficiently large primes splitting completely in the enlarged old field. The construction below projects the *actual global towers*, and retains the separate localization of the unprojected original row at its marked place.

## A twist on the entire disk and its unique geometric specialization

Take $\vartheta=\Psi_\pi(E)/\Psi_\rho(E)$ on $G_K$, $\ell(a)=\log(a^{p-1})/\log(1+p)$, $T_+=(1+p)^{1/(p-1)}-1$. Use the centered variable $X=(T-T_+)/(1+T_+)$. In this variable the family of coefficient representations on $G_F$ is exactly
$$
                T_\rho E\otimes (1+X)^{-\ell(\vartheta)}.              \tag{1}
$$
In fact the removed Teichmüller character times $(1+T_+)^{\ell(\vartheta)}$ is $\vartheta$. The character $\ell(\vartheta)$ cuts out the ordinary anticyclotomic $\mathbf Z_p$-tower over $K$: complex conjugation inverts $\vartheta$, inertia at $\pi$ maps onto the principal units, and the fixed prime-to-$p$ bad inertia of the CM character has zero logarithm. The ordinary split ray fixes all old markings.

Set $h_d=d^{1/6}\in F$ and let $\phi_d:E_d\to E$ send $(x,y)$ to $(x/h_d^2,y/h_d^3)$. Identify the two Tate lines on restriction to $F$ by this actual isomorphism, and define
$$
 Z_{i,d}=[F:K]^{-1}\operatorname{cor}_{F/K}(\phi_d^{-1}z_i)
 \quad\text{with coefficients}\quad
            T_\rho E_d\otimes(1+X)^{-\ell(\vartheta)}.                \tag{2}
$$
Exclude the fixed divisors of $[F:K]$. This is an integral construction, also for combinations of the $z_i$ with the original coefficients embedded at the chosen $\pi$-place. In (2) the target uses the untwisted $\vartheta$ of $E$, so restriction agrees with (1) on all of $G_F$. Restricting (2) back to $F$ is exactly the normalized sum of conjugates with the sextic isomorphism; this specifies the character and its side without selecting a sign convention for Kummer symbols. The tower is unramified outside a fixed finite set and $p$, and has zero localization at $\rho$ since all places above it have zero localization before transfer. Its center $x_{i,d}=Z_{i,d}(0)$ has coefficients $T_\rho E_d$.

Among all points of this disk, $X=0$ is the unique specialization that can be a rank-one subquotient of the rational Tate module of a fixed abelian variety with good reduction at the selected prime, for all sufficiently large primes on the ray. This also holds after a fixed finite extension of the ground field and removing the ramified primes of that extension. Work at $\pi$, where the original $T_\rho E$ and any of the fixed sextic twists on our ray are unramified. At a point of the open weight disk the residual inertia is trivial. A crystalline rank-one character over $\mathbf Q_p$ of abelian-variety Tate type has the inertia of the trivial or the cyclotomic character. This follows from the rank-one crystalline classification, or by removing the integral Hodge–Tate weight by a cyclotomic twist and using that a crystalline line of weight zero is unramified. The same inertia test holds over a finite unramified extension for a restriction of the present character: its inertia is a power of the norm/cyclotomic character, the same algebraic weight on the labeled embeddings. The cyclotomic weight is excluded for $p>2$ by residual inertia. Since $\ell(\vartheta)$ surjects onto $\mathbf Z_p$ on inertia, unramifiedness then gives $1+X=1$, with no finite wild twist left over. Crystalline subquotients of a Tate module at a good place are crystalline. In particular the finite-character nonzero Abel sums at other weights do not specialize to a fixed elliptic Tate line on a fixed base.

## The two local restrictions and the first derivative

Suppose $E_d(K)$ has a nontorsion point $P$. For each $Z=Z_{i,d}$, or a linear combination as above, write $x=Z(0)$ rationally. Then
$$
       \operatorname{loc}_\pi x=\operatorname{loc}_\rho x=0.            \tag{3}
$$
The second equality was established throughout the disk. Pair $x$ with the global Kummer class $\kappa_\pi(P)$ in the Tate dual $V_\pi E_d$ using the CM Weil pairing, where $V_\pi=T_\pi\otimes\mathbf Q_p$ and likewise for $\rho$. At every finite place away from $p$ the rational local $H^1$ of these Tate lines vanishes: $H^0$ of either line vanishes since the local group has finite $p$-primary torsion, and the local Euler formula and Tate duality give the assertion. At $\pi$ the local $H^1$ of either line is one-dimensional. The rational local Kummer class of $P$ on the connected $\pi$-line is nonzero by the elliptic logarithm, which has only torsion in its kernel on local algebraic points. Thus the local Tate pairing there with this point is an injective functional on $H^1(K_\pi,V_\rho E_d)$. Global reciprocity makes its value zero, proving (3). The integral vanishing also follows for sufficiently large primes on the ray: the $\rho$-line has no residual invariants there since the curve is locally isomorphic to $E_1$ and $p\nmid\#E_1(\mathbf F_p)$. The latter follows from its rational two-torsion and Hasse's bound. 

The local Iwasawa module at $\pi$ in (2) is free of rank one, by the residual local calculation in the companion-line proof. In particular the local coefficient
$$
           r_d(Z)=\left.(X^{-1}\operatorname{loc}_\pi Z)\right|_{X=0}
                              \in H^1(K_\pi,V_\rho E_d)               \tag{4}
$$
is well-defined. It depends only on the global central class $x$ among these towers. Indeed a difference with zero global specialization is divisible by $X$ in global Iwasawa cohomology, using the exact coefficient sequence, rationally when the specialization is rationally zero. The divided difference still has zero localization at $\rho$ by torsion-freeness of the local Iwasawa line there. The argument of (3) applies to its specialization and shows that the difference of (4) vanishes.

For the ordinary Bockstein height in the centered $X$ direction, Nekovář's cone convention gives the actual local formula
$$
       \widetilde h_X(x,y)=-\operatorname{inv}_\pi
                     \big(r_d(Z)\cup\operatorname{loc}_\pi y\big)
        \quad (y\in H_f^1(K,V_\pi E_d)).                              \tag{5}
$$
Here the coefficient of $X$ identifies the cotangent line with $\mathbf Q_p$ and the Iwasawa cochains carry the inverse tautological action as in (1). To check (5), apply the derived-local-class formula with the given global lift $Z$. For $V_\rho E_d$ the ordinary local quotient at $\pi$ is the whole line and at $\rho$ it is zero. In the former the actual lift modulo $X^2$ reduces to $Xr_d(Z)$, while in the latter the local derivative in the quotient is zero. All finite non-$p$ groups vanish rationally as above; the ordinary local $H^0$ terms vanish since the unramified Frobenius eigenvalues differ from one. Consequently only the displayed summand survives. This is exactly [Nekovář, Selmer complexes, §§11.3.14–15](https://www.numdam.org/item/AST_2006__310__R1_0.pdf); Theorem 11.3.9 there compares its Bockstein with the classical norm-adapted height, including the cone sign. Equivalently, if $r_d(Z)=0$, the global lift modulo $X^2$ satisfies the ordinary conditions at every place, so the ordinary Bockstein of $x$ is zero. A nonzero (4) is detected by the one fixed algebraic point $P$ in (5).

Take now $d=225$. Let $P_1,P_2\in E_{225}(\mathbf Q)$ be the two independent marked Mordell–Weil points and $l_i=\log_{\rho,E_{225}}P_i$ in the rational Néron differential at $\rho$. These points form a $K$-basis up to isogeny of $E_{225}(K)\otimes_{\mathcal O_K}K$: complex conjugation has rational and anti-rational parts exchanged by $[\sqrt{-3}]$, and the rational rank is two. On the $\rho$-adic Mordell–Weil image the condition (3) picks out exactly the one line
$$
               \mathbf Q_p\,\kappa_\rho(l_2P_1-l_1P_2).                \tag{6}
$$
The connected logarithm at $\rho$ is the single row $(l_1,l_2)$, with both entries nonzero. At $\pi$ the local image of the $\rho$-adic Mordell–Weil Kummer map is zero. Moreover $l_1/l_2$ is transcendental over $\overline{\mathbf Q}$ in the chosen $p$-adic embedding: an algebraic relation between the two elliptic logarithms contradicts their independence over the CM endomorphism field by the $p$-adic analytic subgroup theorem on $E_{225}^2$. One may first multiply both points into a common logarithm neighborhood. Thus no nonzero vector on (6) is an algebraic scalar combination of the two fixed points, even up to a common $p$-adic scalar.

For $x$ in the Mordell–Weil image, (4) is nonzero exactly when $x\ne0$. For the nontrivial implication, the ordinary anticyclotomic height is nondegenerate on the two opposite Mordell–Weil components by [the mixed height of the two fixed rational points](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md). More explicitly write $\delta=\sqrt{-3}$. The mixed entry $h(\delta P_1,P_2)$ is nonzero. The anti-invariance of this height under conjugation kills the rational-rational and anti-rational/anti-rational blocks. CM adjointness gives $h(\delta P_i,P_j)=-h(P_i,\delta P_j)$, so the opposite-idempotent pairing of the two rational bases is a nonzero scalar times the invertible alternating two-by-two matrix of these mixed entries. The direction $\ell(\vartheta)$ is a nonzero multiple of the same anticyclotomic direction. Equation (5) now gives the assertion. Conversely $x=0$ forces (4) to vanish as already proved. If the usual primary of $E_{225}/\mathbf Q$ is finite, all $x$ lie in the Mordell–Weil image: the two rational conjugation components over $K$ are exchanged up to isogeny by $\delta$, and ordinary Kummer then identifies the rational Selmer group with the rational Mordell–Weil group. Without that assumption the strict Selmer group modulo its Mordell–Weil line maps into $V_\rho\Sha(E_{225}/K)$.

## A fixed simultaneous constraint at all the companion places

Choose the single parameter $s$ at $P_0$ as in the companion-tangent formula and set $a_i=(f_i^*\omega_E/ds)(P_0)\in F$. For any fixed finite set $\mathcal D$ of the above twists with a nontorsion $P_d\in E_d(K)$ put
$$
       B=\sum_{d\in\mathcal D}\sum_i K\,h_d a_i\ \subseteq F.
$$
Then $B$ is proper. In fact for each sufficiently large strongly split $p$ there is an element $b_p\in(F\otimes_{K,\pi}\mathbf Q_p)^\times$ satisfying
$$
              \operatorname{Tr}_{F/K}(b_p B)=0                          \tag{7}
$$
after base change in the trace. To see all coordinates in this assertion, use a completion for each $\sigma:F\hookrightarrow\mathbf Q_p$ above the chosen embedding of $K$. At that place the local central classes of the $z_i$ are, by the fixed tangent matrix, $\sigma(a_i)$ times a common nonzero vector $v_{\sigma,p}$ in the one-dimensional $H^1(F_\sigma,V_\rho E)$. Local Kummer on the dual $\pi$-line identifies the rational local group of $E$ with its elliptic logarithm. Pairing with $v_{\sigma,p}$ is therefore some nonzero scalar $b_{\sigma,p}$ times that logarithm. For $\phi_d(P_d)$ its local logarithm is $\sigma(h_d)\log_{E_d}(P_d)$ because $\phi_d^*\omega_E=h_d\omega_{E_d}$. The last logarithm is computed over $K_\pi$ and is nonzero. Global reciprocity over $F$, with zero contributions at $\rho$ and all other places, gives $\sum_\sigma b_{\sigma,p}\sigma(a_i h_d)=0$ for every $i,d$. This proves (7) with every coordinate nonzero and with one common vector for all twists. If $B=F$, the nondegenerate field trace would force $b_p=0$. In particular $B^\perp\subset F$ is a nonzero fixed $K$-space, and any of its nonzero elements also gives an everywhere nonzero algebraic vector of conjugates annihilating the same fixed rows. The arithmetic $b_p$ itself need not be the image of an algebraic vector.

The complete unprojected physical derivative is the single-place ratio of (7) in the companion-line note. The projected class in (2) instead sums all its Galois transports with the actual twist. Formulas (3)–(7) give the unconditional global constraints and the fixed Mordell–Weil test on that full projection. An equality between its first derivative and the unprojected one requires the old-character projection of the marked row.
