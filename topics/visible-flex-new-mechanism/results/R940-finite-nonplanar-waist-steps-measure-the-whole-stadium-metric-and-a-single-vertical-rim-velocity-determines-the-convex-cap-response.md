# Actual finite four-mark waists and the velocity boundary condition on the convex cap

The focal-constrained phase $.005$ sphere has maximum sampled absolute curvature $1.004975$, minimum sampled radial support $1.28469$, and signed rolling-ball gaps at least $-4.7\,10^{-15}$ on 125622 tested sites. Its maximum relative metric error is $.0147412$. These readings concern an actual finite nonplanar waist, return, asymmetric cap, and regular pole on the original $.18$ material sphere. They do not satisfy the common-metric tolerance.

## Finite continuation after a whole-label minimax fit

The starting span contains the new ruled-return initial velocity and six complete Cartesian velocity fields from the [initial response calculation](R940-the-complete-initial-asymmetric-stadium-cap-has-a-measured-three-component-instantaneous-strain-response-to-nine-independent-four-mark-waist-controls.md). Every field has the original prescribed natural waist speed. The nine four-mark waist controls may vary. Even the fields fitted using normal relaxation enter this fit with their actual Cartesian derivatives, before the independent normal-speed relaxation.

A cutting-plane linear program checks the eigenvectors of both signs of the actual strain on all 139699 free labels. Optimizing its peak gave $1.4619345$ after 19 iterations. An additional objective bounds the first variations of the two focal inequalities at phase $.025$ and of the positive-cap signed shape operator. It gave peak strain $2.9374610$ and predicted focal excess $.102912$ in ten iterations. The program uses coefficients in $[-2,3]$ with sum one, and normalized physical waist coefficients in $[-50,50]$. These finite spaces do not describe all permissible surface velocities.

For each trial phase the solver rebuilds the actual waist by normalizing its tangent and solving six nonlinear chord equations. The four marked material positions retain their natural stadium values including their registered phase. A fresh fourteen-variable Cauchy development supplies the entire required negative belt. Its actual spatial derivatives enter the ruled part of the return. The displacement reduces to zero with its two spatial derivatives at the static cap edge, and the globally defined free Cartesian velocity is then added at its physical amplitude. This construction evaluates the nonlinear hard motion at each successful phase. Positive lower-half and upper-half orientations use the material orientation.

| Fit | Phase | Full relative metric error | Peak absolute curvature | Minimum support | Minimum opposite-ball gap |
|---|---:|---:|---:|---:|---:|
| Metric | .005 | .00733761 | 1.093393 | 1.285627 | $-1.6014\,10^{-5}$ |
| Metric | .025 | .03727160 | 2.602119 | 1.343094 | $-.023392$ |
| Metric and focal bounds | .005 | .01474118 | 1.004974 | 1.284693 | $-4.67\,10^{-15}$ |
| Metric and focal bounds | .025 | .07533408 | 1.160717 | 1.340227 | $-.001666$ |
| Metric and focal bounds | .10 | .39325810 | 2.432248 | 1.342252 | $-.157813$ |

For the metric-only input at $.10$, the actual waist reached $|m|=125.6162$ against the Cauchy condition $|m|<.18$. That direction stops before the corresponding full surface can be computed. On the five completed frames the four-mark position error stays below $10^{-14}$. On the focal-constrained $.025$ frame, the ordinary cap, extra transition and pole metric errors are $.00091721$, $.00451428$, and $.00001313$, respectively. The return attains the full $.07533408$. Its actual negative-belt metric error is $1.82\,10^{-9}$. Thus the large whole-surface error already has a location outside the independently computed negative belt.

## A boundary datum for the actual cap at phase zero

Let $D$ be the upper convex portion above $y_*=1.34$ of the original asymmetric cap. It has a true vertical open collar
$$
X(s,t)=\Gamma(s)+t e_y
$$
in translated vertical coordinates, where $\Gamma$ is the strictly convex arclength-parametrized stadium profile in the horizontal plane. Write $T_s=k N$ with $k>0$ and inward planar $N$. For a $C^2$ infinitesimal isometry $Z=A T+B e_y+C N$, the three collar equations are
$$
B_t=0,\qquad A_t+B_s=0,\qquad A_s-kC=0 .
$$
In consequence the vertical speed is one function $B(s)$ on the whole open collar.

**Boundary uniqueness.** If two $C^2$ infinitesimal isometries of this upper cap have the same vertical speed $B(s)$ on its rim, their difference agrees on the complement of all open planar faces with one horizontal translation plus one rotation about the vertical axis. In particular their entire horizontal rim responses agree modulo these three degrees of freedom. This statement determines at most one response to a given $B$. It does not assert the existence of a response for an arbitrary $B$.

Here is a direct proof for this cap, including its flat face and cylindrical parts. Subtract the two bending fields. Use horizontal coordinates $u=(x,z)$ and let $\Omega$ be the interior of the convex footprint bounded by $\Gamma$. The convex cap is the upper graph $y=h(u)$ over $\Omega$ together with the vertical outer wall above $\partial\Omega$. At every graph point above $\Omega$ its outward normal has positive vertical component. A horizontal normal there would put a vertical support plane through an interior point of the footprint. Therefore $h$ is concave and $C^2$ locally in $\Omega$.

For the actual body the wall has complete vertical fibers and a continuous upper endpoint. In the notation of the [cap construction](../scripts/r940_evaluate_the_complete_asymmetric_plane_cut_stadium_caps_with_physical_six_jets_and_two_regular_material_charts.py), let $(d_x,d_z)=\Gamma-.996\,n_{\rm out}$ be the inward horizontal core foot, $B_0=3.72$, $\epsilon_0=10^{-5}$ and $\delta_0=.002$. At this foot the first core gauge equals one. The smoothed maximum with the second gauge stays at one exactly while the second gauge is at most $1-\epsilon_0$. The maximum with the cutting plane stays at one while its level is at most $1-\delta_0$. Consequently the upper wall height is
$$
h_*(s)=\min\!\left\{\sqrt{ B_0^2(1-\epsilon_0)-d_x(s)^2},
\ 3.77(1-\delta_0)-.4d_x(s)-.2d_z(s)\right\}.
$$
The horizontal outer offset adds no vertical component there. On $1.34<y<h_*(s)$ the cylinder equations above give $B=0$ and both horizontal components independent of $y$. Continuity gives $B=0$ at its upper edge. Equivalently every point of the closed cap above a footprint boundary point lies on a vertical fiber through the original rim; the vertical component of an infinitesimal isometry is constant along each such fiber. Thus the graph component $B(u)$ extends continuously by zero to $\partial\Omega$, without any global bound on $\nabla h$ at that boundary.

Write the graph velocity as $(V(u),B(u))$, with $V$ a horizontal two-vector. The first variation and its two-dimensional compatibility are
$$
{\rm sym}\, DV=-{\rm sym}\,(\nabla h\otimes\nabla B),\qquad
 {\rm div}\bigl({\rm cof}\,D^2(-h)\,\nabla B\bigr)=0 .
$$
For the second equation apply $\partial_{22}e_{11}+\partial_{11}e_{22}-2\partial_{12}e_{12}$ to the first. The third derivatives of either scalar cancel in distributions. Equivalently one can mollify both $C^2$ scalars in interior charts before computing the compatibility. The cofactor of a Hessian is divergence free. The matrix $C={\rm cof}\,D^2(-h)$ is positive semidefinite. For every $\varepsilon>0$ the tests $(B-\varepsilon)_+$ and $(-B-\varepsilon)_+$ have compact support in $\Omega$. The weak identity gives zero energy on each of $\{B>\varepsilon\}$ and $\{B<-\varepsilon\}$. Hence $C\nabla B=0$ throughout $\{B\ne0\}$ by continuity.

Take any point with $B(u)>0$ and a regular value $t\in(0,B(u))$; this use of Sard's theorem requires only $C^2$. The level $B=t$ is a compact union of smooth simple closed curves inside $\Omega$. Take the exterior boundary circle of the component of $\{B>t\}$ containing $u$. With $J$ a right-angle rotation, its tangent is parallel to $J\nabla B$. Since $D^2 h\,J=J\,{\rm cof}(D^2 h)$, $\nabla h$ is constant along the circle. The same plane supports the concave graph at every point of that circle. Its contact set is convex and contains the whole convex hull of the circle, hence a neighborhood of $u$. Thus $h$ is affine around $u$. Apply the same argument to $-B$ at a point with $B(u)<0$. In particular $B D^2h=0$ on the entire projected interior, including possible zero-curvature transition points.

The vector field $V+B\nabla h$ now has zero symmetric gradient throughout the connected domain $\Omega$, since its symmetric gradient equals $B D^2h$. It is a single planar infinitesimal rigid motion. Outside planar open sets $B=0$, so the full velocity there is exactly that same horizontal motion. On a planar face the residual is normal to that face and may be supported in its interior. To recover the physical wall trace, approach each $u_0\in\partial\Omega$ through nonplanar graph points. Such a sequence exists: otherwise a small connected interior footprint neighborhood would be locally planar everywhere, hence one plane; its constant normal has positive vertical component while every limiting surface normal above $u_0$ is horizontal by smoothness and the vertical supporting plane. Along the sequence the horizontal velocity tends to the planar rigid value at $u_0$. Every cluster point is on the vertical fiber where the velocity is constant. This identifies the same value at every material rim point.

If $B(s)$ is the restriction of an affine function of $x,z$, subtract a spatial infinitesimal rigid motion with that vertical component. The preceding proof then makes the entire nonplanar response rigid. For the unmodified natural planar waist carried unchanged to the cap rim, $B=0$. The horizontal half-separation derivative of the two weak-axis material points has magnitude $A-b=3.068409\ldots$, where $A,b$ are the two initial stadium half-widths. The phase registration contributes a tangent perpendicular to this diameter at both ends. No horizontal rigid motion changes that half-separation. Thus this particular rim velocity cannot extend to an infinitesimal isometry of the actual complete initial cap. A freely moving return can deliver a nonaffine $B(s)$ instead.

### Planar faces of a one-sided differentiable exact motion

There is a stronger conclusion when the velocities are derivatives of two actual one-sided, fixed-metric cap motions in the spatial $C^2$ topology. Suppose both branches start from this same cap, share the vertical rim velocity and have nonpositive outward second form throughout the cap for positive time. This sign condition on realizations of the original upper metric is the one established for the cap in the [nonpositive second-form theorem](https://github.com/Rogerhu12/math-research-public/commit/0a2471f675371c9755187af72247c1b366d60f77). Then the two complete velocities differ by the same infinitesimal horizontal rigid motion **also inside every initial planar face**.

To see this, compensate that common infinitesimal rigid velocity by a true ambient rigid motion of one branch. The two derivatives then coincide on every nonplanar point and on the boundary of each planar face by continuity. Each maximal planar face is a compact convex contact set in its supporting plane. Its interior is away from the rim, where the circumferential curvature of $\Gamma$ is positive. Use ordinary orthonormal planar coordinates and the fixed initial outward normal $\nu$. On the initially planar material the derivative of the outward second form of branch $i$ equals $D^2(\nu\cdot Z_i)$ because $X_{jk}(0)=0$. There $K=0$ at every time. Divide each principal minor inequality by the appropriate power of positive time and use the $C^2$ first derivative. The functions $u_i=-\nu\cdot Z_i$ have positive semidefinite Hessians and $\det D^2u_i=0$. Their boundary values agree.

For completeness, take $C>\max_{\bar D}|x|^2$. Then $u_1+\varepsilon(|x|^2-C)$ is below $u_2$ on the boundary of the planar face $D$. A positive maximum of their difference in the interior would give $D^2u_2\ge D^2u_1+2\varepsilon I>0$, contradicting $\det D^2u_2=0$. Letting $\varepsilon$ decrease to zero and interchanging the functions yields $u_1=u_2$. The tangential difference is a planar Killing field by the first metric equation and it vanishes on the face boundary. This proves the assertion. In particular an infinitesimal normal bump compactly supported inside such a face can obey the linear metric equation, while a nonzero isolated bump cannot arise as the difference of these actual one-sided velocities. No temporal second derivative is used. The assertion only concerns branches for which the indicated spatial $C^2$ difference quotient converges.

The proof uses the projected strongcut body and the displayed weak energy identity directly. For historical context, the English edition of Pogorelov's *Extrinsic Geometry of Convex Surfaces* treats general infinitesimal rigidity in chapter IV, §7, pp. 260–265. [Pogorelov, AMS monograph](https://doi.org/10.1090/mmono/035).

## Reproduction

[Source](../scripts/r940_integrate_the_actual_finite_four_mark_verified_waist_motion_after_a_whole_material_minimax_metric_and_focal_velocity_fit.py), [exact input](../computations/r940-finite-minimax-waist-steps-on-the-complete-smooth-strongcut-material-reference.json), and [run 47723955354](https://github.com/Rogerhu12/math-research-public/actions/runs/47723955354). Job 146317781590 used source blob `ca453d4c9453e2cb6490f05a0b12cb17be1daeaa` and input commit `695a683d4658680e2723f45d894fb25ab8f6133e`. Artifact 16019400844 contains 199313864 bytes with SHA-256 `37c6d7fd7980708131ddf820f033f879f8a708c7fe1d28aa8a1a42c653a91e48`. The five `*-whole-upper.npz` fields include all physical six jets, consistently oriented normals, actual hard rims, and the retained hard-belt samples.
