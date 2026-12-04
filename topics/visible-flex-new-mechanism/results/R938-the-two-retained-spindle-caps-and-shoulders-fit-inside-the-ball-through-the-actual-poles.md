# The true retained spindle pieces fit inside the ball through the two registered poles

**Proved for the selected input.** Take the turning perturbation $(.12,.004)$, the fixed symmetric shoulder transition below, the analytic spindle $(S,h)=(.35,.94)$, the taper $\delta=2^{-38}$ and its ruled extension to $p=.55$. Write $H$ for the registered positive pole height. The following comparisons hold for $1.205\le H\le1.21$, including the archived $H=1.206068863734574\ldots$. Place the origin at the waist centre. Reflection across the waist plane preserves this one ball $B(H)$. Both shoulder patches and both entire enlarged polar caps lie in the closed ball. Its antipodal poles realize diameter $2H$. Adding both mirror meridians gives the same diameter provided their full radii are also at most $H$. A full interpolating surface requires its own bounds.

## Negative shoulders

The waist support is at most $1.114$. Since the waist bounds a convex planar set, its support upper bound in *all* directions bounds the Euclidean norm of each waist point. The reference shoulder has length $s_1=.24$, $R=2.56/\pi$, $p''=pq^2$, $p<.823$, and positive characteristic variables $r_\pm<13.91$. Its actual meridional normal curvature satisfies
$$
 |n|=pq^2\frac{2r_+r_-}{r_++r_-}<.823(13.91)q^2,\qquad |n|<2.43.
$$
These are the uniform comparisons of the [complete negative shoulder, sections “Inlet and clock” and “True complete shoulder”](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md).

Until $s=.03$ the selected $q$ is the interpolation of $q_*=\sqrt3\,s/[4R^2\sqrt{1+(s/R)^4/64}]$ and $.46$. The cutoff on $[.005,.03]$ is the increasing step $\operatorname{logistic}(-1/y+1/(1-y))$, with normalized coordinate $y$ and constant continuation outside. Its value at the midpoint $s_m=.0175$ is $1/2$. For $s\le s_m$, $q_*\le\sqrt3\,s_m/(4R^2)<.012$, and hence $q\le(.46+.012)/2=.236$. Thus $|n|<.64$ on this first part. This question about the cutoff concerns the selected analytic profile; the exact formula is recorded in the [original shoulder definition, functions cutoff and Meridian.q](../scripts/r938_develop_the_full_relief_waist_in_fixed_turning_labels_and_a_rising_negative_curvature.py).

Write $T=X_s$ with $T(0)=e_z$. The scalar normal acceleration gives $|T_s|=|n|$. Fubini's theorem bounds horizontal motion by
$$
 |X_h(s)-X_h(0)|\le .64(s_1s_m-s_m^2/2)+2.43(s_1-s_m)^2/2<.063 .
$$
All points have $|z|\le .24$ by unit meridian speed. Their norms are therefore bounded by $\sqrt{1.177^2+.24^2}<1.202$.

## Positive disk, transition and ruled part

Use radial arclength $t$ directed **away** from the north pole. The spindle disk at $p=.21$ has $t\le s_c=.35\arcsin(.21/.35)<.22524$. Its outward normal is vertical at the pole; both principal curvatures for the convention $dN$ are positive, have product $S^{-2}$ and are below $3.68$. These facts follow from the [explicit spindle position and its two principal curvatures](R938-three-genuinely-different-spatial-polar-caps-on-one-round-metric-and-their-complete-receiving-traces.md) and the [original wide extension, first two sections](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md).

The normal turns at speed at most $3.68$. It follows that $N_z(t)\ge\cos(3.68s_c)>0$. Each radial material geodesic has $X_{tt}=-\langle dN(T),T\rangle N$, since its intrinsic acceleration is zero. Its initial tangent is horizontal. With
$$
 d_0=\cos(3.68\cdot .22524)/(2S^2\cdot3.68)>.73
$$
we obtain $X_z(t)\le H-d_0 t^2$ by integrating twice. Unit speed gives $X_z(t)\ge H-t>0$ and $|X_h(t)|\le t$. Consequently
$$
 |X|^2-H^2\le t^2(1-2H d_0+d_0^2 t^2)\le0,
$$
with strict inequality for $t>0$ in the stated range.

At the original rim $|X_h|<.2254$ and $.065<H-X_z<.077$. These strict bounds are derived from the full angular spindle formula in “Bounds on the actual circular material rim” of the wide-extension result. Every point of the taper is within $\delta$ of its point on that rim, by unit speed. In particular its positive height is at most $H-.065+\delta$ and its horizontal norm is at most $.2254+\delta$. The sum of their squares is strictly less than $H^2$.

At the **outer end** of the taper write $\gamma$ for the true ring, $P_0=p(\delta)>.21$, $v_0=p'(\delta)>.798$ and $V=T-(m/\ell)e$ where $T$ still points **away** from the pole. The [fixed-width wide extension, including its explicit $2^{-38}$ continuation](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md) gives
$$
 |\gamma_h|<.226,\quad .065<H-\gamma_z<.077,\quad
 |V_h|<.856,\quad -.648<V_z<-.532 .
$$
These bounds express height *differences* from $H$ and persist under axial translation of the same disk and its complete extension. The complete flat part is $X=\gamma+\sigma V$ with $\sigma\ge0$. The developed plane has $(p/v_0)^2=(P_0/v_0+\sigma)^2+((m/\ell)\sigma)^2$, so $\sigma\le(p-P_0)/v_0<.34/.798<.427$. In particular $X_z>H-.077-.648(.427)>0$. For all these nonnegative parameters,
$$
 |X|^2\le (.226+.856\sigma)^2+(H-.065-.532\sigma)^2 .
$$
This convex quadratic takes its largest value on $[0,.427]$ at an endpoint. At each endpoint subtract $H^2$; the result decreases with $H$ and is negative already at $H=1.205$. This proves the whole-donor bound including the reflected half.

## Adding registered mirror arcs

For the physical planar meridians $(r_i(s),z_i(s))$ of the new radius test, the arclength is the same prescribed $s$ at every check. A directed midpoint enclosure of the two coordinates can be widened by half the cell's physical length in both coordinates, using $|(r_i,z_i)'|=1$. If the resulting upper norm on every cell is below $H$, these two entire arcs, their mirror images and all the preceding hard pieces have diameter exactly $2H$. Otherwise the two poles still give the unconditional lower bound $2H$. This last check concerns the represented curves in the archived end data; replacing a finite donor approximation by an exact Cauchy rim requires accounting for its trace errors. The geometric bound above for the analytic two-dimensional pieces uses their actual differential equations throughout.
