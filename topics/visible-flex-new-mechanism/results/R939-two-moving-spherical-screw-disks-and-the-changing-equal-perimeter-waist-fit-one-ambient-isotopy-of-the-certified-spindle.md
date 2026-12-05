# Two moving spherical screw disks and a changing equal-perimeter waist on one closed spindle

**已证明（如下明确的范围）。** The initial sphere is the [closed spindle with exact common radial jets](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md). It satisfies $\operatorname{reach}\ge .2979$, and its [exact diameter](R939-the-exact-diameter-of-the-certified-initial-spindle-is-realized-by-an-antipodal-pair-on-the-retained-circular-receiver-meridian.md) lies between $2.962798186489914$ and $2.962798186489916$. The evolving central cylinder uses the [first equal-perimeter convex waist](R939-a-changing-convex-waist-of-fixed-perimeter-extends-to-a-whole-embedded-spindle-family-with-the-exact-cylindrical-material-metric.md), with Fejér order six, frequency two and zero material phase. Its terminal marked displacement against **all** Euclidean rigid motions exceeds $.89020066595>.3D_0$. Its material metric is constant for the entire cylinder and time interval.

## Two marked caps and their material tube coordinates

Use the [spherical screw-cap equations and two-sided rolling estimate](R939-two-screw-pitches-change-the-complete-second-forms-of-open-spindle-caps-while-preserving-their-one-spherical-metric.md). Write $\omega$ for the original unit material vector, with pole $e_z$ and angular radius at most $.832$. Let $S$ be the exact binary64 input $1.10$. For a given time, let $h>0$ and $\ell=p/S$. If $Q\omega=(\cos\eta\sin v,-\sin\eta,\cos\eta\cos v)$, define
\[
 d_0=\cos^2\eta,\quad r(\eta)=Sh\sqrt{d_0-\ell^2},\qquad
 g(\eta)=\sqrt{1-\ell^2/d_0-h^2(1-d_0)}.
\]
Use primitives $Z,b$ vanishing at zero, with $Z'=Sg$ and $b'=-\ell g/[h(d_0-\ell^2)]$. Put $\theta=v/h+b(\eta)$. For a signed change $d$ of cylindrical radius set
\[
 C_t(\omega,d)=\big(Z(\eta)+p v,\ (r(\eta)+d)\sin\theta,\
             (r(\eta)+d)\cos\theta-r(0)\big),\quad
 F_t(\omega,d)=P_t+O_t\big(C_t(\omega,d)-C_t(e_z,0)\big).
\]
The metric of $F_t(\cdot,0)$ on the full material disk is $S^2$ times the round metric. The rotation $Q$ acts on the unit sphere before taking the screw immersion. The Euclidean rotation $O$ and translation by $P$ act afterwards. The lower cap is its image under reflection in the original equatorial plane.

The straight time path in the stored parameters has $h(t)=.69+t(h_1-.69)$, $p(t)=tp_1$, with $h_1=0.7408117932385969$, $p_1=0.1867124931770527$. The initial pole is $(0,0,1.44)$, the terminal pole $(.20767361391222788,.04823216591473485,1.048103553860426)$, with componentwise affine interpolation. The angles of $O_t=R_xR_yR_z$ are $t(.09760852819460211,.2745736434976036,-.028245880063148175)$. For $(u_0,v_0)=(.238093845349723,-3.9168602832888725\,10^{-10})$ set $a=(1-t^2(u_0^2+v_0^2))^{1/2}$ and
\[
 M=\begin{pmatrix}0&-u_0&0\\u_0&0&v_0\\0&-v_0&0\end{pmatrix},
 \qquad Q=I+tM+\frac{t^2 M^2}{1+a}.
\]
The decimal digits for these fitted constants specify their binary64 values. At $t=0$ this gives the original physical cap, with its original material labels.

For material angles up to $.932$ and $|d|\le .16$ the positive square roots and $r+d$ hold uniformly. Indeed $Qe_z$ differs from $e_z$ by less than $10^{-8}$, so $|\eta|,|v|<.933$. Then $\cos\eta>.59$, $|p|/S<.171$, $.689<h<.742$, $g>.74$, $r>.42$ and $|b'|<.80$. These bounds give $|\theta|<2.2<\pi$. To invert the physical tube, undo the rigid pose, recover $\theta$ as the principal angle of the last two centered cylindrical components, and solve the single equation
\[
 K(\eta)=X_{\rm axial}-ph\theta,\qquad K=Z-phb,\qquad
 K'=Z'(1+p^2h^2/r^2)>0.
\]
Recover $v=h(\theta-b)$, then $\omega$ by $Q^T$, and $d$ as the observed cylindrical radius minus $r(\eta)$. This gives one smooth inverse throughout the indicated open tube, including the material pole in Cartesian unit-vector coordinates.

## An ambient movement of both complete caps

Let $\chi(\omega,d)$ equal one on the retained disk and $|d|\le .010$, and zero outside the material angle $.932$ or $|d|<.16$ tube. Concretely use $s(x)=x^3(10-15x+6x^2)$ on $0<x<1$, continued by zero and one. Use the product of the three factors with arguments
\[
 (\omega_z-\cos(.932))/(\cos(.832)-\cos(.932)),\quad
 (.16-d)/(.16-.010),\quad(.16+d)/(.16-.010).
\]
The prescribed material disk is $\alpha\le .83$ and has an open collar where $\chi=1$. On the upper tube define the Eulerian velocity
\[
 V_t(F_t(\omega,d))=\chi(\omega,d)\,\partial_t F_t(\omega,d)
\]
with the time derivative taken at fixed $(\omega,d)$. Extend by zero, and apply the reflected construction to the lower tube. When the retained upper cap has height greater than $.30628$, the enlarged cap collar has height greater than $.30628-S(.932-.832)$. Enlarging the cylindrical radius by $|d|<.16$ keeps its height above $.0362$. The two cutoff supports are therefore disjoint and avoid the central cylinder. The velocity extends as a compactly supported $C^2$ field, with the spatial derivatives continuous in time. Its time flow is a global $C^2$ diffeomorphism: existence and uniqueness forward and backward hold on the compact time interval, and differentiating the equation twice gives continuity into $C^2$. Where $\chi=1$, the actual path $F_t(\omega,d)$ solves this same ODE and thus is its unique trajectory.

Apply the equal-perimeter waist deformation first and the cap flow second. The first map is the identity on the entire original retained cap and a neighborhood, and the second fixes the entire new central cylinder. Their composition gives one continuous family of embedded closed spheres with the specified changing waist and both true moving screw disks. The true material metrics on all three hard pieces hold simultaneously for every time. The complete free transition keeps its inherited material parametrization, so its two principal stretches, principal curvatures and both ordered tangent-ball signs can be read on this very family.

## Directed hard geometry and the terminal unmarked displacement

Run 47555964662, job 145786135706, certified the entire real $(t,\alpha,u)\in[0,1]\times[0,.832]\times S^1$ domain. It tested 7,624 boxes and accepted 7,471 leaves. The cumulative exact covered fractions were $1581/1600$, $25567/25600$, $409589/409600$, then one. It recovered the actual selected fit from run 47555190458 and used 36 interval-valued time tables for the two analytic meridian primitives. The 0.70146-second calculation saved the full terminal boxes and the empty unresolved list in artifact 15948155942, 148,972 bytes, SHA-256 `de2e9174aba54fcdd375b60be754398aa7c4904659bf5b968d7c0e6eee3b9b0c`. The curvature discriminant margin exceeds $.00889140$ for $B=1.70$. The complete upper cap has $z>.40599952$; for **both** signs its rolling centers have $z>.30709829$ at $r=.29628$. These are all-time lower bounds.

The same-cap ordered balls follow from the preceding screw-cap result since $Br<1$ and $B(2S\alpha)<\pi$. Explicitly, for a unit-speed intrinsic minimizing great-circle segment inside the material disk and either initial tangent-ball center $C$, set $f=(|\gamma-C|^2-r^2)/2$. The curvature bound gives $f''+B^2f\ge(1-B^2r^2)/2$ and $f(0)=f'(0)=0$. The sine kernel is nonnegative through the entire segment, and $f>0$ at every positive length here. The waist cylinder has both ordered balls because its horizontal radius of curvature is the convex interpolation of the original radius (at least $.2979$ by the original reach) and a radius at least $.31$. Each closed planar curve is the boundary of a convex body with a disk of radius $.29628$ as a Minkowski summand. A waist ball center stays at its source height $|z|\le .01$, and a cap ball center stays more than $.29628$ away in height from the entire waist. Reflection and the cap height separate the opposite disk as well. This proves the ordered-ball inequalities on the union of the three hard pieces. The two free connecting annuli participate in further ordered pairs.

At $t=1$ the complete cap radius about the original origin is below $1.277217980$ and the complete terminal waist including its two edges is inside radius $1.344459214$. Therefore the hard pieces and small open collars fit strictly inside the ball of radius $A=1.36$ near the final time. One explicit terminal time interval is $[.999,1]$. For the cap, on the enlarged chart $|\partial_t(Q\omega)|<.25$, $|\partial_t\eta|<.25$, $|\partial_t v|<.43$ at fixed original material point. Differentiating the displayed square roots gives $|\partial_t g|<.16$, $|\partial_t b'|<1.3$ at fixed $\eta$. Together with $|b'|<.80$, $|\dot h|<.052$ and $|\dot\ell|<.171$, the position derivative on the retained disk has norm below 10, including the subtracted pole and rigid rotation. This already bounds its radius there by $1.288$. The support of the waist is a convex interpolation, whose maximum is bounded by the interpolation of the original and terminal maxima. The former is below $1.482$ and the latter below $1.34446$ including the $.01$ edge height. These estimates give strict room for open collars.

With $B_1=1.42$ set $L=B_1-A$. Leave the radius $s$ unchanged through $A$, and send $s>A$ to
\[
 d(s)=A+\frac{s-A}{(1+((s-A)/L)^4)^{1/4}} .
\]
This positive-derivative $C^2$ radial change maps space one-to-one onto the open ball of radius $B_1$; it is the identity near the origin. Multiply $d(s)-s$ by a time cutoff rising from zero to one on $[.999,1]$. Positivity of the radial derivative holds for every intermediate map. This keeps the prescribed hard fields, the entire initial sphere and its material labels. It yields $D_1\le2.84$. At the **same final time**
\[
 \delta_{\rm mat}>.89020066595>.3D_0,\qquad
 \delta_E\ge(D_0-D_1)/2>.061399093 .
\]
The Hausdorff bound follows because diameter changes by at most twice the Hausdorff distance, including after an arbitrary rigid motion. The central curve undergoes a true change of shape, the two polar disks acquire screw pitch, and the complete embedded body changes diameter.

## Finite pose search preceding the directed certificate

Run 47555190458, job 145783698474, compared six actual cap poses on three changing equal-perimeter waist curves. Five poses had positive minimum margins on both original finite layouts for the forward intrinsic path ceilings and ordered cap/waist ball tests. For the chosen pair of caps the finer minimum squared forward margin was $.0001197153656$ and the smaller sampled cap-source/waist ball margin was $.04011907717$. This 25.77-second search is archived in artifact 15947855843, 13,303 bytes, SHA-256 `fc70155a2b252b5ba9e9555a7b5af96ba9d2f9582a5ceaf14f3675f12faa27cb`. A positive forward path margin supplies only one direction of the comparison with a common metric. In particular, the reverse intrinsic distances impose their own cap-to-waist clearance.

[Full hard fit](../scripts/r939_move_the_complete_pitched_polar_rims_agrees_with_the_true_initial_distances_to_the_new_equal_perimeter_waist.py) · [Directed all-time proof](../scripts/r939_enclose_the_two_moving_screw_caps_and_their_rolling_centers_at_every_time_of_the_new_equal_perimeter_waist_motion.py) · [Spatial transport on the actual material tubes](../scripts/r939_extend_the_equal_perimeter_waist_to_the_two_moving_screw_disks_by_an_ambient_flow_in_their_actual_material_tubes.py)

## Consequence of the reverse hard-distance test

The [directed reverse comparison](R939-the-original-gap-between-the-two-spherical-disks-and-the-waist-forces-a-full-diameter-of-rolling-clearance-at-every-new-pose.md) now excludes this particular hardware from a full solution. At the terminal time waist mark 177 and the upper disk point $\alpha=.83$, $u=2\pi(160/192)$ lie at Euclidean distance below $.432263129$. Their initial intrinsic distance exceeds $.94192396527$. If the required whole-surface reach holds at the final time, the terminal intrinsic distance is below $.484462766$, forcing $\varepsilon>.58160449$ for any common reference. This applies to every possible free bridge retaining the same hard data. The complete embedded motion, its two quantitative displacements and the all-time ordered balls on the hard union remain as proved above.
