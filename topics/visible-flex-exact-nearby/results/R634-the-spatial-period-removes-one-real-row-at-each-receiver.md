# Removing one real compatibility at each genuine receiving disk

**Proved locally at every existing positive-disk trace, with unrestricted anchor amplitude.** Regard a reflection-threefold positive disk of the [full input receiver](R634-complete-threefold-positive-disks-for-the-nonlinear-middle-traces.md) as a map from its measured projected directional-curvature (or shear) row $x$ to its complete rim shape. Suppose the other side is itself a true spatially closed periodic frame, as on the [two-turn annulus](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md). At each disk one real component of the remaining curvature mismatch can be eliminated near the same receiving trace. This applies on both ends simultaneously when both traces are in their respective local charts. It gives an explicit transverse direction even at an overhanging receiver with arbitrary finite input size.

In an outward polar clock fix the rim metric. Use full physical curvature coordinates $p=(Q,P)$ for the angular and mixed entries times the cut radius. The angular generator has axial vector $(Q,-P,u)$. Let $J(p)$ be the trace of its propagator through a sector $b=2\pi/3$. Every true regular disk with this symmetry has $J=0$: its sector is the rotation through $2\pi/3$ at the regular fixed pole, transported to the rim up to spatial conjugation. The closed-angle body from the cited construction has the same $J=0$ throughout. A periodic scalar without the spatial-period condition would not suffice.

At a genuine disk let $a$ be the unit spatial sector axis oriented with angle $\beta=2\pi/3$, and $U,V,N$ the polar frame along its rim. Write $v=(a\cdot U,-a\cdot V)$, an even/odd pair of sector-periodic functions. For any variation of the physical curvature coordinates, insertion into the differentiated real orthogonal propagator gives
$$
 DJ(p)[\dot p]=-2\sin\beta\int_0^b
 [(a\cdot U)\dot Q-(a\cdot V)\dot P]\,d\theta.
$$
In particular $DJ(p)[v]=-2\sin\beta\int(1-(a\cdot N)^2)\ne0$. Vanishing would force $N=\pm a$ on the entire circle. This is impossible because $N'=-PU-QV$ and $Q>0$. This argument also covers a planar rim. The axis and the variational identity are developed spatially; a prescribed material phase alone would not yield the identity.

Let $\pi(p)$ be the selected measured row, and $R(x)$ the complete true disk trace at that row. Work in the finite Hölder spaces of the receiver or at a smooth input with the required order fixed. Set $p_*=R(x_*)$. Since $\pi R(x)=x$ and $JR(x)=0$, the explicit vector
$$
 e=v-DR(x_*)D\pi(p_*)v
$$
satisfies $D\pi(p_*)e=0$ and $DJ(p_*)e=DJ(p_*)v\ne0$. Thus the correction acts *inside the still unresolved rows*. In the ordinary and rotated curvature charts the unprojected pair $(C_\gamma,B_\gamma)$ are smooth local coordinates, since the other component is recovered as $(K+B_\gamma^2)/C_\gamma$ and $C_\gamma>0$. Write these coordinates as $(x,y)$, with the observed high part in $x$ and all missing coefficients and the complementary full row in $y$. This change has a smooth inverse. Let $e_y$ be the $y$-coordinate tangent corresponding to $e$, and put $\ell=D_yJ(x_*,y_*)/[D_yJ(x_*,y_*)e_y]$ in this chart. Then $\ell(e_y)=1$. By the ordinary implicit function theorem $J(x,y)=0$ determines $\ell(y-y_*)$ uniquely from $x$ and $(I-e_y\ell)(y-y_*)$ on a neighborhood of the anchor. Hence on that neighborhood, for any genuine closed-angle incoming trace with the same $x$ as its actual nonlinear receiver, complete matching is equivalent to
$$
 (I-e_y\ell)(y_{\rm incoming}-y_{\rm disk}(x))=0 .
$$
The common implicit branch recovers equality of the removed scalar. One may use a different chart and different $e_y,\ell$ at the other end. For the full directional-curvature assignment this removes one real component from (one odd function plus one real number) in the south, and one from (one odd function plus two real numbers) in the north. The quotient directions need not be pure arithmetic means. The result does not give a radius or put the actual cut of the two-turn annulus inside that radius. Comparing distinct far-apart zeros of the sector-trace equation on a common affine line would not justify removal of the corresponding scalar.
