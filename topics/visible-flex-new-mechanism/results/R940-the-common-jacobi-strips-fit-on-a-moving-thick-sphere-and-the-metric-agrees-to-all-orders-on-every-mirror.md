# The common Jacobi strips fit on a moving thick sphere and the metric agrees to all orders on every mirror

**Proved.** The [positive Jacobi profile, its two mirror geodesics and the local isometric strips](R940-a-single-positive-jacobi-profile-pays-both-planar-mirrors-the-codazzi-moment-and-the-six-coordinate-hull.md) can all be used on one smooth embedded sphere and throughout a genuine motion. The intrinsic comparison metric $g$ is fixed throughout. In addition to the exact open waist, flat strips, positive collars and two whole polar disks, the full metric agrees with $g$ to all orders on each of the moving mirror curves. On each positive meridian of length $1.824$ the agreement can be made exact in open strips about all but arbitrarily short total length. Both types of mirrors satisfy the same angular Codazzi moment and strict joint rotation-translation hull conditions throughout the motion.

As before $D<2.908$ and reach is at least $.291$ throughout, the two material displacement bounds exceed $.882$, and the terminal unmarked displacement is positive. Both total area and total mean curvature can be kept fixed. Pointwise area in the open sectors is not asserted here. In particular the construction leaves the full common metric between the strips unsolved.

## How the center curves compare

Work first in the limit of the preceding profile calculation, before the small changes of the original negative waist, the smoothing of the piecewise controls or the addition of the positive collar. Use $r=.292$, $H=1.3162$. Write $Y=X-rN$ on the old upper rim, and use $Y_i$ for the corresponding inward centers on each planar meridian. In its vertical plane the center curve, starting from the pole, has coordinates
$$
 R_i=x_i-r\sin\alpha_i,\qquad Z_i=H-z_i-r\cos\alpha_i,
 \qquad (R_i',Z_i')=(1-r n_i)(\cos\alpha_i,-\sin\alpha_i).
$$
The same outward normal $(\sin\alpha_i,\cos\alpha_i)$ applies. Since $0<n_i<1/r$ and $0<\alpha_i<\pi$, each plane arc is strictly supported at every point by its own normal. Indeed the difference between any two angles on the arc is less than $\pi$, giving the strict sign upon integrating along the tangents. Its height decreases. Its radius first increases and then decreases to a positive value. Put $(a_i,b_i)=(R_i(L),Z_i(L))$ at the rim and $\beta_i=\alpha_i(L)$.

We use the following bounds, valid uniformly on the solutions in the small control box. They follow from the same formulas and interval propagation as in the profile proof.
$$
 \begin{array}{c|ccc}
  i&a_i&b_i&\beta_i\\\hline
  1&(1.1027,1.1030)&(.3573,.3576)&(1.6594,1.6596)\\
  2&(.529189,.529190)&(.529281,.529283)&(2.6735,2.6736)
 \end{array}
$$
On the weak arc $R_2<.629$. On its final part $28(.057)\le s\le L$ we have
$$
 \alpha_2(28(.057))<1.894,\qquad n_2>3.422,\qquad
 0<\frac1{n_2}-r<.00023.                           \tag{1}
$$
For details, the maximum horizontal radius is at $\alpha_2=\pi/2$ in the twentieth constant interval, where $n_2>3.422$. In the center calculation the midpoint of that interval has $1.5369<\alpha_2<1.5371$ and $.62812<R_2<.62815$. The resulting increase is $(1/n_2-r)(1-\sin\alpha_2)<.000001$. The angle at the end of the twenty-eighth interval is in $(1.8929,1.8931)$. These numbers can be obtained by applying the function named **evolve** of the [interval script](../scripts/r940_certify_a_common_jacobi_solution_for_the_two_mirror_arcs.js) to the first 19 complete steps and one half step, and to the first 28 complete steps. The previously proved variation bounds for angle and center position are below $.00002$ here. The final four weak controls are unchanged in that box.

All the mirror arcs strictly support one another off the common points. For nonnegative vertical normal component use the pole center against the other axes. For a negative component at the strong mirror its own terminal center lies below all the weak centers. At the weak mirror compare with the lowest strong height by
$$
 a_2\sin\beta_2+(b_2-b_1)\cos\beta_2>.08 .
$$
The same inequality holds from $\pi/2$ to $\beta_2$ by division by the sine. The reflected copies on the opposite sides of the same axes only decrease the horizontal term. At the common pole all these comparisons use a single point.

## The entire old rim

Measure auxiliary $x$ in units of $h=2.6/8192$ when referring to column numbers. On the quarter from the weak to the strong ray the signs are $Y_x\ge0,Y_y\le0,N_x\ge0,N_y\le0,N_z<0$. Thus the worst tests against either mirror occur on the same side as the chosen ray. The [additional verifier](../scripts/r940_verify_both_directions_of_support_between_the_two_meridian_center_curves_and_the_entire_waist.js) uses the old column boxes, including the full between-node and rounding allowances of the [constant negative waist proof](R940-a-constant-negative-waist-with-four-long-geodesic-mirrors-and-a-supported-curve-of-inward-centers.md). It imports the same V8 verification, with the same mesh and no arguments. All reported cuts include the neighboring half-step. In the formulas below write $u$ for arclength on the rim from the weak endpoint and $Y_0,N_0$ for its data. The mirror radius at that endpoint is $a_2$ along $-e_y$.

### Tests by meridian normals

The strong comparison follows from
$$
 Y_x+2.3\max(0,Y_z-b_1)\le a_1.
$$
Through column 5349 the script gives a gap greater than $.0059$ using $1.1027,.3573$ for $a_1,b_1$. Thereafter $\xi>1.351$ and the exact strong rotation model has $Y_z=b_1$, $Y_x\le a_1$. Thus when $0\le\cot\alpha_1\le2.3$ the strong terminal center already dominates the whole rim. When $\cot\alpha_1>2.3$ use the pole instead, since $Y_x<1.1034$, $Y_z<.5301$ and $.5301+1.1034/2.3<1.0242$. For angles from $\pi/2$ to $\beta_1$ use the nonnegative combinations of the horizontal normal and the old terminal normal. The latter supports the rim by the waist proof.

For the weak meridian we claim $-Y_y\le a_2$. The gap after column 499 exceeds $.018$ and on columns 90 through 499 the derivative $dY_y/du$ exceeds $.022$. Near zero this derivative can vanish, so we give the local comparison explicitly. In the old sine wave notation $a=\alpha/2$, $\nu$ is the angle from the rim tangent $E$ to the principal direction $T$. On the level
$$
 \frac{d\nu}{du}=\frac{J_0'}{J_0}+a_y\frac{dx}{du}+a_x\frac{dy}{du},
 \qquad
 \frac{dy}{dx}=-\cot a\tan\nu .
$$
These follow from the two expressions for the connection of $T$ in the principal and level frames. Throughout $0\le x\le90h$ we have $\nu\ge0$. To prove this start at $\nu=0$ and consider a possible zero after positive values. Up to that zero $y$ does not increase, so $y\le .332/\sin(.273)$ and $x+y<1.261$. In this cone $a_y\ge0$. Indeed its initial value is zero and its initial velocity is $(f''-d^2\sin f)/2\ge0$, where $f$ here is the initial sine wave angle. This vanishes on the weak part. On the blend through $1.261$ use the scaled argument $0\le v\le .19$ and
$$
 S_0''(v)\ge29v,\qquad 0\le S_0'(v)\le5.7v,\qquad S_0(v)\le .37v .
$$
The term $(b-f_*)S_0''/.11^2$ dominates the derivative losses from the product rule and the change of the sine, using $b-f_*>1.3$, $|f_*'|<1.17$. Reflection gives the negative half. For the linear wave equation of $a_y$ with coefficient $-d^2\cos\alpha$, the free solution at every point of the cone is between zero and the free value at its apex by nested initial intervals. The sum of absolute values of all subsequent integral iterates is bounded by that apex value times $\cosh(dy)-1<.74$, from the repeated time integrals with kernel $d^2(y-t)$. This proves the sign at the apex. At each possible zero of $\nu$ the displayed connection formula now gives $d\nu/du>0$, including the starting point. This proves the claim.

Consequently $m\ge0$ near this end. The script gives $D_y<-.87$, $N_y<-.44$ there, where $D$ is the unit direction toward the pole. Hence
$$
 \frac{d E_y}{du}=-(J_0'/J_0)D_y-kN_y>0,\qquad
 \frac{d Y_y}{du}=(1-rk)E_y-rmD_y\ge0 .
$$
This proves the horizontal bound. The weak terminal normal and the horizontal normal thus suffice on $[\pi/2,\beta_2]$. On $[0,\pi/2]$ the point of maximum radius on the weak center curve has **both** coordinates larger than those of the rim in the weak projection, since its radius exceeds $.628$ and its height exceeds $.89$ by the twentieth interval calculation.


### Tests by old rim normals

At the strong end $-N_z\ge \tan(\beta_1-\pi/2)N_x$. Indeed through column 5349 the script gives $-N_z-.089 N_x>.0269$, and the remaining rotation part satisfies the inequality directly. Since $\tan(\beta_1-\pi/2)<.089$, the projected linear functional attains its maximum on the strong arc at its terminal center. The old strict rim support applies.

For the weak arc, columns from 4020 onward have
$$
 N\cdot(Y-Y_2(s))>.084 .
$$
The script tests this by using the earlier interval support against the plane points $(0,\pm.53,1.024)$ and subtracting $.099|N_y|+.495|N_z|$. These losses suffice by $R_2<.629$, $Z_2>.529$.

On the preceding columns $-N_z\ge .34(-N_y)$. Let $M=(-N_y,N_z)$ and take $\beta$ to be the angle of this vector from the upward vertical. Thus $\beta\ge\pi/2+\arctan(.34)>1.898$. For $\beta\ge\beta_2$ the weak arc maximum is at the terminal center $Y_0$. Otherwise it is at the center with angle $\beta$. Its gain over $M$ applied to the terminal center is at most
$$
 .00023\,|M|(1-\cos(\beta_2-\beta))
 \le .00023(1-N\cdot N_0).
 \tag{2}
$$
In fact the intervening centers are all on (1), with arclength element $(1/n_2-r)\,d\alpha_2$, and the tangent projection has absolute value $|M|\sin(\alpha_2-\beta)$. The second inequality uses $|M|\le1$ and that $N_0$ lies in this plane.

From columns 600 through 4019 the old support gain $N\cdot(Y-Y_0)$ exceeds $.00324$, more than sufficient for (2). Up to column 600 the verifier tests all pairs of eight-column blocks, finding $N'(u_1)\cdot Y'(u_2)>.162$ for any two points on this subarc. Since $N\cdot Y'=0$, integration on the triangle gives
$$
 N(u)\cdot(Y(u)-Y_0)\ge .081 u^2 .
$$
The right side of (2) is at most $.00023(3.38u)^2/2$, proving strict support away from the common endpoint.

## From limiting inequalities to open pieces of one surface

The strict comparisons off the common points pass to the actual data on compact subsets by uniform convergence. For this statement one may take subsequences of the small control box and use the limiting endpoint equations. The controls may jump in the limit, but positions and normals on the plane arcs converge uniformly. We give the local argument at the endpoints because the final meridian curvature at the actual collar is very different from the last piece in (1).

Use $u$ for signed arclength from either terminal point along its rim, and denote the rim data by $Y_b(u),N_b(u)$. The following uniform facts hold in fixed sufficiently short neighborhoods of those ends.

1. Each of the two directed rim comparisons with $u=0$ has gain at least $c u^2$ for some $c>0$. Indeed the mixed integrand $N_b'(u_1)\cdot Y_b'(u_2)$ stays strictly positive there, by the old positive diagonal value and convergence of the first derivatives.
2. The orthogonal projections of $Y_b(u)-Y_b(0)$ and $N_b(u)-N_b(0)$ on the mirror plane are bounded by $C u^2$. The first transverse derivatives vanish by reflection and the second derivatives are uniformly bounded.

Here is justification for the uniformity in these facts. In small neighborhoods of the two ends on the level graph none of the changed characteristic inputs is met at the **endpoint** of the wave formula, including the displaced B visit, which has a positive limiting distance from the weak end. The half-cone formulas therefore give convergence of the angles there. Their first derivatives are bounded, since the initial angle derivatives at the two arguments are bounded and the integrals differentiate to bounded endpoint integrals. Their second derivatives are bounded as well. Differentiating a sloping-edge integral once more requires the integral of $\alpha_x$ along a characteristic. The initial argument constant along that characteristic is separated from the pulses and the varying one has uniformly bounded total variation. The remaining integral terms for $\alpha_x$ are bounded by the first-derivative calculation. The level angle $\nu$ in the Fermi frame can also be obtained from the level connection in the preceding formula for $d\nu/du$, starting at a mirror. This gives bounds through two derivatives by the same estimates and the uniform lower bound on $\cos\nu$. Consequently $k,m$ converge in value and have bounded first and second angular derivatives on these end neighborhoods. During the flat strip the characteristic flow derivative tends to one there, and its next derivative is bounded by the explicit flow formula. It follows that the transported $k,m$ also converge in value and have bounded first angular derivatives there. At each fixed pulse width the analytic approximations and very short curvature transitions in the profile proof can be taken as close as necessary in these norms. The frame equations on the rim now imply both facts.

For a center $Y_m$ with normal $N_m$ on the corresponding planar arc the comparison by $N_b(u)$ is the sum of the rim gain, the planar gain $N_b(0)\cdot(Y_b(0)-Y_m)$ and an error of modulus at most $Cu^2|Y_b(0)-Y_m|$. The reverse comparison is the other rim gain plus $N_m\cdot(Y_m-Y_b(0))$ and an error of modulus at most $Cu^2|N_m-N_b(0)|$. Both planar gains are nonnegative and strict off the common point. The errors are absorbed by the rim gains for points sufficiently close to that point. This excludes failures along every convergent sequence, with no lower bound on the scale of the final meridional smoothing. At the pole the plane comparisons already apply to all the actual arcs.

We thus have one supported union of center curves. Around them use the actual smooth positive collar, the nonumbilic disk and the strips with all-order agreement from the profile proof. They agree on overlaps at the ends. After shrinking their widths each of these open pieces has $0<S<I/r$, by continuity and the strict bounds on the curves. Their center surfaces have positive shape $S(I-rS)^{-1}$. We can take compact subpieces around the entire union on which all the centers are strictly supported at their own normals. For otherwise failed comparisons with widths tending to zero have either distinct limiting points of the curves, excluded above, or one limiting point. In the latter case the two points lie in the same regular neighborhood of a strictly convex center surface, also impossible. At an intersection of the curves this uses the exact overlap on the positive collar or on the common polar patch. These choices are made at fixed small positive parameters.

## A common metric throughout the variation

The waist motion now keeps **all** of $K(s)$ and $J(s)$ fixed. Use the small variation
$$
 \kappa_t=(1-\varepsilon t)\kappa+\varepsilon t\,\bar\kappa
$$
of the analytic plane curvature from the [four-mirror motion](R940-equal-meridian-lengths-on-all-four-mirrors-of-a-thick-sphere-with-the-exact-negative-waist.md), at fixed arclength period and with the same flat and transition intervals. Only seven of the nine scalar equations still require adjustment. They are the six planar endpoint data and the moment. At the positive join the endpoint normals, positions and the contribution of the preceding band to the moment vary smoothly. Match the actual short collar meridian curvatures by a smooth correction near that end. The polar metric and nonumbilic polar patch stay fixed.

To restore the remaining seven numbers vary $n_1,n_2$ independently away from the ends, always using $k_i=K/n_i$. On either mirror the derivatives of the three endpoint quantities against a test change in $n_i$ have weights
$$
 1,\qquad -\int_s^L\sin\alpha_i\,dv,\qquad \int_s^L\cos\alpha_i\,dv .
$$
These weights are independent on every interval with nonconstant angle, by differentiation. The additional moment weight is $\pm J$. It is independent of the other three on an interior constant piece where $K\ne n_i^2$. Otherwise $J'$ there would be a constant linear combination of $\sin\alpha_i,\cos\alpha_i$, giving $J'''=-n_i^2J'$ in contradiction with $J'''=-KJ'$ and $J>0$. For instance on the first constant piece $K<.002$ and both $n_i>.5$, with room in the small box. Take four small bumps on one such interval of the first mirror and three on a constant interval of the second. Independence permits an invertible derivative, by first choosing evaluation points and then smooth bumps approximating point masses. The implicit function theorem supplies continuous smooth-profile changes for sufficiently small fixed $\varepsilon>0$. All seven bump intervals can have arbitrarily short total length. This keeps all previously stated strict inequalities as well as the common $J$ and $K$.

The formal strips and the exact circular pieces can be chosen continuously in the variation. Indeed the jet recursion is smooth in its data, the cutoff radii in the convergent jet sum may be chosen uniformly by compactness, and the constant pieces outside the short perturbation intervals have the same local formulas as before. In particular for any prescribed positive bound on the sum of omitted lengths there is one choice working throughout $[0,1]$. This does not provide uniform angular strip widths as that bound is decreased.

## Real caps, reach and the two motions of labels and shape

At the initial pose let $\mathcal C$ be the compact union of the supported center subpieces just obtained, with both horizontal reflections. On the normal sphere use
$$
 h(n)=r+\max_{Y\in\mathcal C} n\cdot Y .
$$
On open neighborhoods of the prescribed curves this gives precisely the old physical pieces, by strict support and the regular local normal parametrizations. In particular two different prescribed points cannot have the same normal. Convolve by a small smooth invariant approximate identity on rotations and restore those pieces by smooth symmetric cutoffs in the regular neighborhoods. The convex homogeneous extension of $h-r$ gives radius tensor at least $r I$ after convolution. Restoration changes this lower bound arbitrarily little, so one may keep the lower bound $.2918 I$. The disk north of the rim normal graph agrees with the positive waist collar. At later poses use the varied pieces in their common normal neighborhoods, interpolating to this fixed smooth support off slightly larger neighborhoods. All changes can be made arbitrarily small in smooth norms by reducing the genuine waist variation. Thus the exact prescribed pieces persist on slightly smaller neighborhoods throughout. The lower cap is the reflected copy.

Here are the size and tube checks. The compact centers can be chosen to have norm below $1.162$, since the checks on the curves have strict room. The same holds of the convex hull, and $1.162+.292=1.454$. Testing the support in the direction of the position gives $|X|<1.454$ with room, preserved by the smoothing and the later small changes. The centers have positive heights below $1.025$ before the smoothing. In the weighted test $P_*=\operatorname{diag}(1,1,.015)$ of the four-mirror proof, every maximizing center $Y$ satisfies
$$
 Y\cdot P_* n>0
$$
on the upper cap. For $n_z>0$ use horizontal symmetry and positive height. From the rim to the equator write $n$ in the direction $(e,\lambda)$ with unit horizontal $e$, $\lambda_0\le\lambda\le0$, where $\lambda_0$ is its rim value. At that rim point $Y^0$ the band estimate gives $e\cdot Y_H^0>.19$. Comparing the supports at the two tilts gives $Y_z\ge Y_z^0$ and $e\cdot Y_H\ge e\cdot Y_H^0$, with coincident centers at equal tilt. The vertical loss is bounded by $.015(2.1)(1.025)$ in the unnormalized direction. The inequalities are uniform on the compact maximizing relation and persist upon smoothing by convergence of the supports. They also hold on the extended waist.

Consequently all offsets $X+\lambda N$, $|\lambda|\le .291$, are immersions and have positive weighted transversality. As in the four-mirror proof projection along $\exp(\tau P_*)$ trajectories is a local diffeomorphism and hence a global diffeomorphism from each of these closed spheres to the unit sphere. At fixed projected direction the trajectory parameter increases in $\lambda$, with derivative $1/(P_*(X+\lambda N)\cdot N)$. The normal cylinder is injective and reach is at least $.291$.

For the two scalar integrals take two bump supports off the protected strips, one where the original positive collar has curvature $.001$, the other near the nonumbilic pole where the trace of the radius tensor is close to $.600$. There is room by first restoring larger patches and then retaining slightly smaller prescribed ones. The support derivatives of area and integrated mean curvature against a bump $\varphi$ are respectively $\int\operatorname{tr}(R_h)\varphi$ and $\int\varphi$ in normal area measure, with $R_h$ the radius tensor. At the first bump $\operatorname{tr}(R_h)\ge2/\sqrt{.001}$. Use all reflected copies. The two derivatives are independent, hence small continuous changes fix both integrals to their initial values as in the four-mirror proof. At this stage all global tube tests are strict at radius $.291$.

Use the intrinsic metric of the profile proof on the reference sphere. In unshifted labels prescribe the given strip and end maps on smaller neighborhoods. The Gauss maps identify the four intervening sectors with disks, since the rim normal graph meets the four planar normal rays and each ray proceeds monotonically to the pole. Use collar extension over each remaining disk as in the four-mirror proof, reflecting the maps and using small continuous changes from the first pose. This prescribes the exact strip maps, including their full jets along the meridians. Finally precompose by $u\mapsto u+t\mathcal L$. This is an isometry of the reference metric, so the full metric agreement and the all-order comparisons hold on the corresponding moving sets.

The half-chord change at the central waist gives the same lower bound $>.882$ for either orthogonal sign. The only closed geodesic image in the negative locus is the waist by the radial extremum test there. Its maximal planar curvature decreases strictly during the waist variation. A congruence would preserve this maximum, so the two unmarked endpoints have positive distance after registration. Thus the entire construction concerns one closed motion with a fixed reference metric. What remains is the full sector equation. In particular fixing total area with two bumps does not show that this total equals the integral of the reference area element.
