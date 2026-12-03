# Axial placement of a complete polar cap and a single physical bridge with both true rim jets

This construction keeps the upper J12 waist and the genuine shoulder, and reflects them across the waist plane. The meridian coordinate increases from the shoulder toward the north pole. Angular half-turn is realized by the same spatial half-turn on waist, bridge and donor. The [first independent polar developments](../notes/2026-12-03-five-short-bridges-with-independent-complete-expanding-physical-polar-donors.md) provide whole disks in pole-centered Cartesian coordinates. The following statements concern the exact mathematical models. Their archived floating point representatives and finite placement samples give the separate numerical measurements in the experiment.

## Two coupled size conditions for all rigid placements

Let $D$ be the actual diameter of the contemplated closed assembly, and let $r\le\operatorname{reach}$. Center the waist in $z=0$. Combining its horizontal mirror and its spatial half-turn gives inversion through the origin. Hence $D=2\max|X|$. Write $D_*= (A-B)/.3$ for the largest diameter guaranteed by the [specified four true equatorial witnesses](a-finite-turning-angle-waist-for-a-thick-whole-sphere-with-a-rotational-polar-marker.md). This is a construction target; a different full material certificate could give a larger ceiling.

The donor's axial half-turn is fixed by its polar point and normal line. Register it by $(x_h,z)\mapsto (Q_h x_h,\ h+\epsilon z)$, with $Q_h\in O(2),\ \epsilon=\pm1$. Every rigid registration intertwining these two nontrivial spatial half-turns has this form, because the set of fixed points is their axis. Let $N$ be a unit normal of the donor. An embedded upper material open half cannot meet or pass through its mirror plane, since a distinct reflected label would have the same image. At a point of height $Z>0$ its distinct reflected mate gives the Federer inequality $Z\ge r|N_z|$; it follows by substituting the chord $-2Ze_z$ into $|x-y|^2\ge2r|(y-x)\cdot N_x|$. The diameter gives $|x_h|\le D/2$. Therefore every donor point simultaneously imposes
$$
 r|N_z|-\epsilon z\ \le h\ \le \sqrt{(D/2)^2-|x_h|^2}-\epsilon z .
$$
An empty intersection excludes the specified target on that registered branch. For a diameter interval $D\in[d_0,d_1]$ with required $r\ge .1D$, use $.1d_0$ on the left and $d_1$ on the right for a relaxed necessary test. The exact waist already implies $D\ge2A$. All restrictions on $h$ persist for general angularly invariant metrics on the bridge.

A material reflection $u\mapsto\sigma u+\alpha$ must be included consistently. If the incoming scalar shapes are kept in the convention $N=T\times E$ with $E=X_u/|X_u|$, then $\sigma=\det(\operatorname{diag}(Q_h,\epsilon))$ makes the coorientation transform by the same spatial matrix. It multiplies the mixed component by $\sigma$, and preserves each pure component. Different angular phases may define genuinely different attaching data; a finite phase grid tests only its own phases.

## Additional constraints for a Fermi bridge

Suppose the desired bridge metric is exactly $dt^2+p(t)^2du^2$ on $0\le t\le L$. Each constant-$u$ curve then has unit speed, is geodesic, and satisfies $|X_{tt}|\le1/r$. Thus its two true positions at the ends must be within $L$, and the angle between its two prescribed unit tangents is at most $L/r$. A stronger constraint uses projections along any fixed unit vector $e$. Let $a,b$ be the unsigned angles between $e$ and the initial and terminal tangents. At time $t$, the angle lies in
$$
 a_-(t)=\max(0,a-t/r,b-(L-t)/r),\qquad
 a_+(t)=\min(\pi,a+t/r,b+(L-t)/r).
$$
Consequently the displacement projected on $e$ lies between $\int_0^L\cos a_+(t)\,dt$ and $\int_0^L\cos a_-(t)\,dt$. This follows from the spherical triangle inequality for the unit tangent and integration of $e\cdot X_t$. Each integrand is $1/r$-Lipschitz, so midpoint quadrature with $n$ equal panels may be enlarged at each endpoint by $L^2/(4nr)$. Taking $e=e_z$ yields two more bounds for $h$ that include both true end tangents. The horizontal chord bound at each labelled pair further shortens the same interval. These tests use an assigned arclength $L$ and Fermi parameter. For a general angle-independent $E(t)\,dt^2+2F(t)\,dt\,du+G(t)\,du^2$ in an uncorrected material chart the displayed geodesic tests do not follow for its original constant-$u$ curves.

## Closed positions and all spatial two-jets before any metric fit

Let $X_0(u),T_0(u),Q_0(u)$ be the registered true position, inward meridian velocity and meridian acceleration at the shoulder outlet. Define $X_1,T_1,Q_1$ at the chosen donor rim, after the **one** constant ambient registration and material reindexing. In a Fermi chart of the exact donor $Q_1=nN$. The true angular data on each side are smooth, single-valued and have the required half-turn. For each $u$ take the unique vector quintic polynomial $Y(t,u)$ with
$$
 (\partial_t^jY)(0,u)=(X_0,T_0,Q_0)_j,\qquad
 (\partial_t^jY)(L,u)=(X_1,T_1,Q_1)_j,\qquad 0\le j\le2 .
$$
Uniqueness follows because the homogeneous interpolant is divisible by $t^3(t-L)^3$. The coefficients are fixed linear combinations of the input functions, hence have their true smoothness and angular equivariance. Differentiating the equality of the position with respect to $u$ twice gives both angular jets. Differentiating the equality of the velocity once gives the mixed jet. Thus the assembled map on the whole abstract sphere is $C^2$, including both seams, waist reflection and the donor's regular pole. A polynomial interior displacement whose first three radial Bernstein coefficients at each end vanish preserves the same six physical seam data. This construction removes path dependence of the **position** for these trial maps. Immersion, global embedding, all-time thickness and isometry remain separate requirements.

The induced first and second forms are measured from the single map. A candidate designed in this way may fail the Fermi metric while being closer to a different fixed angularly invariant metric. For the latter test one may compare all $2\times2$ positive Gram matrices at a fixed $t$ with their angular mean. This gives one admissible target on a nonsingular ring. For every fixed nonzero direction $q$, put $R_q=\max_u(q^TGq)/\min_u(q^TGq)$. Any single angularly independent positive comparison matrix satisfying $(1-\varepsilon)g\preceq G\preceq(1+\varepsilon)g$ on that ring must have $\varepsilon\ge(R_q-1)/(R_q+1)$. Taking finitely many directions gives valid sampled necessary readings. Consistency of the entire fixed metric with the end pieces and a convergent family requires further proof. The pole donor and original shoulder have their own exact angularly invariant metrics. A bound on a finite interpolant alone does not prove smooth norm convergence or positive reach of the assembled surface.

For a new shallow donor with inward $V<0$, the sampling code can vary its candidate support center along the polar normal by $O_\beta=X(0)-\beta N_{\rm out}(0)/c$. Each choice requires its own support and curvature measurement. The [uniform positive support theorem for expanding rims](R938-a-common-radial-center-through-three-tenths-of-the-rim-radius-on-the-whole-expanding-Smyth-cap.md) applies under $V\ge0$ and provides no parameter-free constant for the negative-$V$ families.
