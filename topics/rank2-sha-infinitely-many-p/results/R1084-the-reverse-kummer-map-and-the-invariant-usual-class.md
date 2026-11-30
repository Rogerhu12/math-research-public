# The reverse Kummer map on the full original norm-zero lattice and an invariant usual class

**已证明（原 bad-prime 假设下）。** 在原小旧平面上，反向整 Heegner 行的全部早素分量来自同一个相对椭圆点的实际同源 Kummer 映射。此映射在原完整点格上的像有一个长为 $p-1$ 的循环块和一条指定的保护线。反向横截生成元给出 $U$ 上一个非零、被全群固定的通常 $\Sha[p]$ 类。它来自 $C_1$ 上的通常类当且仅当全部早素行在生成元上已经消失。仅在残余层作此断言。

Use the original $E=389{\rm a}1$ and $K=\mathbf Q(\sqrt{-7})$ under the bad ordinary-prime assumption. Use the stronger ordered selection of [the two original axis fields](R1084-both-original-axis-fields-and-the-exact-total-cyclic-cost.md). Work on the small plane $G=\operatorname{Gal}(U/K)=\langle s,t\rangle=C_p^2$ and set $C_0=U^{t}, C_1=U^{s}$. Use the coefficient version of [the complete original integrated orbit](R1084-the-original-integrated-orbit-and-exact-mixed-point-lattice.md) and [its saturated one-sided lattice](R1084-the-original-one-sided-integrated-axis-and-full-point-lattice.md). Thus the old prime depths and ambient full ring field $L$ are taken before specializing to the finite precision required below. The two actual protected Tate--Sha directions are $X_1,X_2$, the negative actual base point is $Z$, and $v_0$ is the compact first-axis generator, normalized by $\operatorname{cor}_{C_0/K}v_0=X_1$. Its augmentation multiples are point Kummers. A subscript $p$ denotes reduction to the first coefficient layer. Put $k=\mathbf F_p$, $x=s-1$, $y=t-1$ and $\mathscr R=k[\langle t\rangle]$. Write $M_F=E(F)\otimes\mathbf Z_p$ for completed points when $F$ is a field.

Use the normalization of [the actual original reverse projection and its earlier local rows](R1084-projection-of-the-original-heegner-class-and-the-earlier-local-rows.md). In the residual reverse transverse module over $C_1$ one has
$$
 \mathcal T=\mathscr R e\oplus k\,\operatorname{res}X_{1,p}
                       \oplus k\,\operatorname{res}Z_p,\qquad
 \operatorname{cor}_{U/C_1}w_p=y h e,\qquad h\in\mathscr R^\times .
 \tag{1}
$$
Here $e$ has core a nonzero multiple of $X_{2,p}$, and every earlier prime $q\mid R_0$ splits in $C_1$. The class $e$ is transverse at $R_0$, zero at $R_1$ after the prescribed high-depth descent, and usual at all other primes, including the splitting marks used to construct the relaxed basis. Let $j$ be the least exponent such that $y^j$ annihilates all its $R_0$ localizations, as in that paper. In particular $j=0$ means the entire earlier array of $e$ is zero. The established test for $yhe$ to be usual is $j\le1$; these are different tests.

## The relative isogeny computes the actual earlier array

Over $C_1$ let $B=\operatorname{Res}_{U/C_1}E$, let $N:B\to E$ be the coordinate sum, and let $A=\ker N$. This kernel is connected, as is seen after splitting the restriction of scalars. We retain the actual deck action $s$ with $\pi=s-1$ on $A$, so $A[\pi]=E[p]$ through the diagonal and $A(C_1)\otimes\mathbf Z_p=I=\ker(N_s:M_U\to M_{C_1})$. The same $x=s-1$ on $B$ factors as $B\to A\hookrightarrow B$. On $B$ write $V_s=(p-N_s)/(s-1)$ for the integral polynomial. On $A$, $V_s\pi=p$. On $B$, $V_s x=p-N_s$, where $N_s$ is diagonal after the coordinate sum.

Take the actual point $z\in I$ congruent to $xw_L$ modulo the required high power of $p$. Shapiro identifies $w$ with the $B$-coefficient finite class over $C_1$. The equality $x_*w=\kappa^A_{p^D}(z)$ holds already in $H^1(C_1,A[p^D])$. Indeed its image in $H^1(C_1,B[p^D])$ is the known equality of actual elliptic Kummers over $U$. The map on $H^1$ is injective because $B[p^D]\to E[p^D]$ is surjective and $E(C_1)[p^D]=0$. The original injection after restriction to $L$ likewise follows from absence of elliptic $p$-torsion in the indicated solvable field. This argument applies with any of the stated high precisions for which the point congruence is required. Reducing to $p$ and applying $V_s$ to the Kummer class gives the Kummer class for division by $\pi$: if $pQ=z$ in $A$, then $\pi V_s Q=z$. Meanwhile $V_s x=-N_s$ on $B[p]$. The sum of coordinates on finite cohomology is precisely elliptic corestriction. Thus, on the stated diagonal identification, the complete signed equality is
$$
                \kappa^A_\pi(z)=-\operatorname{cor}_{U/C_1}w_p=-y h e .
 \tag{2}
$$
This is an equality on every earlier branch, at the actual relative isogeny. Ordinary $p$-Kummer vanishing for a point over $U$ could by itself still leave a nonzero reduction in $E(k_q)[p]$ at these deeply split old marks.

## The extra integral point and the whole Kummer image

Put $O=\mathbf Z_p[\zeta_p]$, acting on $I$ through $s$, and let $N_t=\sum_{i=0}^{p-1}t^i$. The integral one-sided lattice theorem gives, with this very $z$,
$$
 I=O[\langle t\rangle]z+O z',\qquad
 z'=\frac{(N_s-p)N_t}{p(s-1)}z=-\pi^{-1}N_t z .
 \tag{3}
$$
Indeed $(N_s-p)/\pi=-p/\pi$ on $I$. Here $z'$ is integral and fixed by $t$. Reduction of (3) modulo $\pi$ gives the direct sum of a block $\mathscr R/(N_t)$ on $z$ and a block $k$ on $z'$. For example the full defining relations on $O[\langle t\rangle]z\oplus O z'$ are generated over $O$ by $N_tz+\pi z'=0$, since $O[\langle t\rangle]z$ was free of rank $p$ before adjoining $z'$. The resulting quotient is torsion free over $O$ because the relation is primitive.

To identify the second Kummer, keep the actual $z\equiv xw_L$ and $N_s N_t w_L\equiv0$ a minimum of one coefficient place deeper before dividing by $p$ in (3). The latter congruence is the zero bottom of the original complete point at the chosen depth. Multiplying out the numerator first yields
$$
                    z'\equiv- N_t w_L
 \tag{4}
$$
at the required precision in $M_L$. The saturated earlier-axis theorem identifies $N_t w_L$ to high precision with a true $C_0$ point. Its $s$-norm is zero to high precision. Subtracting its norm divided by $p$ makes that point exactly norm zero at the expense of one precision place; the subtracted element is an integral $K$ point because of saturation and the prescribed divisibility. The exact norm-zero $C_0$ point lattice is $x\mathbf Z_p[\langle s\rangle]v_0$. Consequently we can write the point in (4), with its minus sign, as $-x a(s)v_0$ at the required precision. The augmentation $a(1)$ is a unit modulo $p$: on specializing the original group-ring class to the first axis, its constant is zero and its actual first $s$-jet is a nonzero multiple of $X_{1,p}$, while the compact generator has augmentation $X_{1,p}$. The coefficient-ideal injection at the first jet is the one in (1), with $s,C_0,X_1$ in place of $t,C_1,X_2$. Congruence of the two finite global classes over $C_0$ follows from their physical congruence over $L$ and the same absence of $p$-invariants.

Apply the preceding $V_s x$ calculation now to $-a(s)\operatorname{res}_{U/C_0}v_0$ with the point $z'$. The Cartesian square of the independent old axis fields identifies its core from $U$ to $C_1$ by the Mackey formula. Therefore
$$
 \kappa^A_\pi(z')=a(1)\operatorname{res}_{C_1/K}X_{1,p},\qquad
 \kappa^A_\pi(I)=y\mathscr R e\ \oplus\
                       k\operatorname{res}_{C_1/K}X_{1,p}.
 \tag{5}
$$
In particular (5) does not identify $z'$ with an arbitrary second socle line. Each class in (5) has zero core to $K$ in finite cohomology at residual depth. All of (1) satisfies the true $\pi$-Selmer conditions of $A/C_1$: at $R_0$ one has the usual transverse condition of the faithful cyclic norm kernel, at $R_1$ the relative extension $U/C_1$ is split and the classes already vanish, and elsewhere one uses the usual unramified, split or original finite condition. At good unramified places the $\pi$-Kummer is the unramified condition, even if the residue extension is nontrivial. Therefore $e$ and $\operatorname{res}Z_p$ give two independent classes in $\Sha(A/C_1)[\pi]$. This gives two classes, without an assertion that they exhaust that group. The latter class has the explicit additional description as the obstruction to $Z$ being a global norm of an elliptic point from $U$: lift $Z$ by the diagonal of $Z/p$ to the coordinate sum $B\to E$. Its boundary is exactly the image of its $p$-Kummer under the inclusion $A[\pi]\hookrightarrow A$. Thus $Z$ is an everywhere local norm and is not a global norm under the working hypotheses.

## A nonzero invariant usual class in the old plane

Let $\tau$ be the WC image of $\operatorname{res}_{U/C_1}e$. At the earlier marks the tame coordinate is killed by restriction to the genuine degree-$p$ totally ramified extension, with residual coefficients. At $R_1$ the class already has zero localization. All other localizations satisfy the usual condition under restriction. Hence $\tau\in\Sha(E/U)[p]$. It is fixed by $s$ by descent from $C_1$. It is fixed by $t$ because (2) makes $ye$ a relative point Kummer up to a group-ring unit. More explicitly the WC restriction kernel for $U/C_1$ is
$$ H^1(\langle s\rangle,M_U)= I/(s-1)M_U . $$
The WC image of (5) surjects onto precisely that kernel. Indeed for $i\in I$, solve $\pi Q=i$ in $A$ and view the $\pi$-Kummer in the diagonal $E[p]$. Over $U$ the split sequence identifies its image with an elliptic point Kummer. The cyclic cocycle is, up to a common orientation sign, $s\mapsto i$. Explicitly after splitting write $Q=(Q_j)$ and $i_j=Q_{j+1}-Q_j$; for $g$ in $G_{C_1}$ with cyclic component $s^k$, the relative connecting cocycle differs from the coboundary of one chosen $Q_j$ by the partial orbit sum of $i$. In particular its class is the class of $\pm i$ in the displayed cyclic quotient. Equivalently this follows by comparing the exact sequences for coordinate difference and for the norm over the cyclic group. The ignored prime-to-$p$ torsion has zero cohomology for that group, while elliptic $p$-primary torsion over $U$ vanishes.

If $\tau$ were zero, $e$ would therefore differ from an element of (5) by an elliptic $C_1$ point Kummer. Applying corestriction to $K$ gives a true $K$ point Kummer, since both summands in (5) have zero core. This contradicts the primitive $X_{2,p}$-coordinate of the actual core of $e$. Hence $\tau$ is a nonzero usual $G$-invariant class of exact order $p$.

Moreover $\tau$ comes from the restriction of a usual WC class over $C_1$ exactly when $j=0$. If $j=0$, $e$ is already usual over $C_1$. Conversely, suppose such a usual class exists, of any order. Subtract it from the WC image of $e$. The difference splits in $U$, so the cyclic-kernel equality gives a representative from (5). In the earlier local singular coordinates of $e$, this yields
$$                  \partial_{R_0}e=y f(t)\partial_{R_0}e $$
for some $f\in\mathscr R$. Here an elliptic point Kummer or a usual WC class has zero WC singular part, the residual singular $p$-line embeds in the local WC group at each good earlier prime, and $\operatorname{res}X_{1,p}$ is zero at all these places. Since $1-yf$ is a unit, the full array vanishes. This proves the stated equivalence. In particular when $j>0$ this genuine invariant usual class on $U$ does not descend as a usual class even to $C_1$. Its existence alone supplies neither a compatible high-depth usual lift over $U$ nor the required uniform bound on the earlier rows.

For the small transvection compositum of [the unequal-depth kernel calculation](R1084-the-actual-usual-root-and-complete-unequal-depth-original-sha-kernel.md), take the same strengthened prime choice there. The class $\tau$ survives in $M$, for every $j$. Indeed the relative usual kernel from $U$ is generated by $\operatorname{res}_U X_{1,p^2}$. If $\tau$ agreed with a nonzero multiple of this generator, then the difference of the order-at-most-$p$ WC image of $e$ and the corresponding $\operatorname{res}_{C_1}X_{1,p^2}$ would split in $U/C_1$. The latter kernel has exponent at most $p$. Yet $p$ times the difference is a nonzero multiple of $\operatorname{res}_{C_1}X_{1,p}$, since the pure second-axis field kills only the $X_{2,p}$ line over $K$. This contradiction also shows why the two potential testers over $U$ cannot be interchanged.
