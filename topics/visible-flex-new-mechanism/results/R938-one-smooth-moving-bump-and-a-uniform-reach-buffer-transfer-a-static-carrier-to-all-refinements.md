# One smooth transported bump changes the volume moment of an otherwise sliding closed surface

**已证明（静态解到全相位的充分条件，所有加密层共用同一标记）。** The unmarked carrier must already have the required global metric and geometric control. The construction applies to the registered relieved hairpin at both the full-shoulder polar cut and the moving spindle cut. It uses a single smooth perturbation. The middle annulus on either input remains to be constructed.

## Exact time dependence and a fixed metric

Let $g$ be a fixed metric on the material sphere and $\rho_t$, $0\le t\le T=\pi/2$, its smooth angular isometries, extended by ordinary rotations in regular Cartesian pole charts. Let $X_j$ be embedded $C^2$ static surfaces on this same material. An exact solution is included by taking one index. Suppose their unmarked images $S_j$ are centrally symmetric about the origin. On a fixed open disk $V$ and its entire sweep the maps have the *same* registered physical patch $P$:
$$
 X_j(\rho_t x)=A_tP(x)\qquad (x\in V,\ 0\le t\le T),
$$
where $A_0=1$ and the $A_t$ are continuous ambient isometries. Take a compact smaller disk $K\Subset V$. The patch here is smooth and its outward unit normal has the same registration for every carrier. Add one nonnegative smooth normal graph supported in $\operatorname{int}K$, positive on a smaller disk. Denote the modified patch by $P_*$. The marks and their physical amplitude are chosen once.

On $V$ put $Y_{j,t}=A_tP_*$, elsewhere put $Y_{j,t}=X_j\circ\rho_t$. The formulas agree on an open collar. They define a strongly $C^2$-continuous family in $t$. Define $g_*=P_*^*e$ on $V$, $g_*=g$ outside the mark, assuming $P^*e=g$ on the original patch. These coincide on the overlap. The final target is chosen *after* fixing the mark. It is independent of $j,t$; it need not have a global circle action. If $X_j^*e=g$, then $Y_{j,t}^*e=g_*$ at all times. More generally,
$$
 \sup_{t,x}\|Y_{j,t}^*e-g_*\|_{g_*}
 \le \sup_x\|X_j^*e-g\|_g .
$$
On the mark the left error is zero. Off it this is pullback by an isometry of the unmarked $g$. The construction uses actual shifted values in the pole and belt charts. It introduces no time discretization error in this identity. [Single-static transfer](R938-a-single-thick-spindle-bridge-with-a-quarter-turn-hairpin-waist-suffices-at-every-phase.md)

## A volume moment distinguishes the two endpoint images

Write $\Omega_j$ for the bounded component inside $S_j$, of volume $V_j>0$ and centroid zero. Assume the mark is small enough for the normal graph to add precisely the outward lump $C$ of volume $v>0$, with centroid $c$ in the initial pose. The reach argument below permits this uniformly. The whole bounded region in phase $t$ is $\Omega_j\cup A_t C$ up to measure zero. For any such region define its central second moment $J(\Omega)=\int_\Omega |x-\bar x_\Omega|^2\,dx$. The parallel-axis identity gives
$$
 J(\Omega_j\cup A_t C)=J(\Omega_j)+J(C)+\frac{vV_j}{v+V_j}|A_t c|^2 .
$$
Thus $|A_Tc|^2\ne|c|^2$ forces noncongruence under every translation and orthogonal map, including reflections. A zero infimum of the registered Hausdorff distance between two compact unlabelled endpoint images would be attained: translations in a minimizing sequence are bounded and $O(3)$ is compact. Hence $\delta_{\rm E}>0$ for every $j$. This argument requires neither individual identifiable curvature singularities nor uniform bounds on higher derivatives of the unknown exterior. The unmarked image alone is identical in every phase.

For the [relieved shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md), the circular waist sector has $9<\varrho<9.94,\ |\theta-\theta_*|<.09$, physical radius $a=(2.56/\pi)\varrho>7.32$ and horizontal center $b$ on the short symmetry axis. The short-axis point is at distance at most $1.114$ from the origin, so $|b|>6.20$. The radial direction through that point is collinear with $b$. On the swept sector the material quarter shift acts by an ambient rotation about $b$ through $\Delta=T/\varrho$. Choose a starting waist point so the midpoint turning direction of its sweep differs from $\theta_*$ by $+.001$ radians. It has strict room since $.001+\pi/(4\varrho)<.089<.09$. The negative shoulder supplies a full open swept neighborhood. For this starting point $x$,
$$
 \big||A_Tx|^2-|x|^2\big|=4a|b|\sin(\Delta/2)\sin(.001)>.014 .
$$
The bound follows from $\sin(\pi/(4\cdot9.94))>.0788,\ \sin(.001)>.000999$. The function $|A_Ty|^2-|y|^2$ is affine in $y$. Choose the material support and the bump height small enough that its values have the same sign throughout the lump. Its mean is the value at $c$, of that same strict sign. A fixed smooth cutoff in tangent-plane or material coordinates suffices. Choose the support away from the four equatorial axial witnesses; the two endpoint chord lengths still give $\delta_{\rm mat}>.7518$.

When the absolute pole height is at least $1.14$, the mark also leaves **the exact diameter** unchanged. In $|s|<.005$ the true waist bound and unit meridian speed give $|X|\le1.114+.005$. The moved patch and lump can be held strictly inside $B(1.14)$ for every phase. For a centrally symmetric compact $S_j$ the diameter is twice its maximum radius. An antipodal pair at that maximum lies outside all marks, since the poles already reach $1.14$. Both points are retained while no marked point exceeds the old maximum radius. This uses central symmetry only for the unmarked surface.

## A common mark can retain the full normal tube at every level

Assume all unmarked static carriers have reach at least $r_1>r>0$. Choose $K\Subset V'\Subset V$. The intrinsic distance, in the fixed physical patch, from $K$ to $\partial V'$ is bounded below by some $\delta>0$. Every path from a mark to a point outside the moving $V'$ traverses this buffer before leaving it. The reach–distance theorem then gives the following uniform lower bound for the *unperturbed spatial* chord across that buffer:
$$
 c_0=2r_1\sin\big(\min(\delta,\pi r_1)/(2r_1)\big)>0 .
$$
For a chord shorter than $2r_1$, apply the theorem's upper bound $2r_1\arcsin(|D_0|/(2r_1))$ on intrinsic distance. Longer chords already satisfy the claim. [Boissonnat, Lieutier and Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces* (2019), Theorem 1](https://doi.org/10.1007/s41468-019-00029-8)

Let the maximum position change be $\mu$ and the maximum change of outward unit normal be $\eta$. These depend only on the one physical mark. For an ordered pair with $|D_0|\ge c_0$, the new chord $D$ satisfies $|D|\ge(1-2\mu/c_0)|D_0|$. The original normal-ball inequality gives explicitly
$$
 \frac{2|N_{\rm new}\cdot D|}{|D|^2}
 \ \le\ \frac{1/r_1+2\eta/c_0+4\mu/c_0^2}{(1-2\mu/c_0)^2}.
$$
All far pairs therefore pass the radius $r$ for one sufficiently small nonzero marking. When an affected pair is shorter than $c_0$, both labels lie in the copy of $V'$ where the whole marked geometry is the same up to a rigid motion at every level and time. On its compact closure take any one unmarked representative. Small $C^2$ changes there preserve the radius $r$ bound for all such pairs. Indeed a failing sequence either has distinct limits, when the original bound is at most $1/r_1$, or coalescent limits, when the second-order Taylor formula bounds the limit by the original absolute normal curvature, also at most $1/r_1$. The identical local patches give uniformity in $j,t$. The positive normal graph can be chosen inside the original embedded normal tube, so the modified surfaces are embeddings and the added region used above is on their exterior. Unaffected pairs preserve their original bound. Federer's ordered-pair formula now gives reach at least $r$ for the *whole* marked family. [Federer, *Curvature Measures* (1959), Theorem 4.18](https://doi.org/10.1007/S0002-9947-1959-0110078-1)

This proves uniform marking stability without requiring compactness of the second derivatives on the unknown outer annuli. It still needs the uniform unmarked reach reserve $r_1-r>0$ or a separately proved clearance on all affected pairs. In particular for diameter at most $2.42$ the protected pieces have only local $.25$ certificates; an entire carrier with a uniform reach reserve above $.242$ would suffice. A closure using one approximate spatial shoulder array pays its difference from the exact target on that shoulder as well. Reusing the array forever does not make a nonzero error converge to zero.

For a numerical delivery, select a single unmarked $g$, a single material parametrization, the fixed patch and the final $g_*$. At each refinement save an evaluable whole static position, certify or estimate the static relative metric error, the entire unmarked tube and the mark's uniform budget. Use the same formula $Y_{j,t}$ to produce several different material meshes and report the spatial derivative and interpolation errors, including at both poles and all joins. A mesh file is a sampling of this $C^2$ map; its flat faces do not themselves carry the smooth normal-tube certificate. A finite error plateau or a weak limit with only $C^{1,1}$ regularity still leaves a gap to an exact $C^2$ realization.

## A reproducible positive height and a geometric lower bound for the image displacement

The unmarked carrier is still required. The following choice makes the amount of marking depend explicitly on its **actual** reach reserve. For the registered shoulder above use $r_1>r\ge .2$ and the displaced waist point $x_0$ already chosen. Write $e_0$ for its outward unit normal and $a_0=2^{-12}$ for a world support radius. At every phase the fixed-chart rectangle $|s|<.001,\ |u-u_0|<.002$ around that point lies in the rigidly swept patch. Indeed its turning-angle cost, including the two sweep endpoints, is bounded by
$$
 .001+\pi/36+.002/9+.001(.46)/\sqrt{1-(9.94\cdot .042)^2}<.09 .
$$
This uses the proved characteristic speed on the true shoulder, in both reflected halves. Leaving this rectangle from its center costs at least $\min(.001,.002R)=.001$ in intrinsic length because $p\ge R$. The reach–distance bound therefore excludes every other part of the surface from the world ball $B(x_0,a_0)$, uniformly at all phases and levels. Within the ball the outward normal has dot product greater than $.99$ with $e_0$: its angle changes by at most the short intrinsic distance divided by $r_1$.

Use the following fixed smooth ambient displacement as the marking of the material disk. Transport both its center and its vector rigidly:
$$
 F(y)=y+\mu e_0\psi\!\left(|y-x_0|^2/a_0^2\right),\qquad
 \psi(z)=\begin{cases}\exp(1-1/(1-z)),&z<1,\\0,&z\ge1.\end{cases}
$$
For $0\le z<1$, maximizing powers of $1/(1-z)$ times the exponential gives $|\psi'|<1.48$, $|\psi''|<21$. Consequently $F$ has Lipschitz constant at most $1+\ell$, lower Lipschitz constant at least $1-\ell$, and second derivative bounded by $100\mu/a_0^2$, where $\ell=3\mu/a_0$. At $x$ the new normal is perpendicular to $DF_x(T_xS)$. Taylor expansion of $F(y)-F(x)$ and the original ordered normal-ball inequality bound the **full** new inverse reach by
$$
 \frac{(1+\ell)/r_1+100\mu/a_0^2}{(1-\ell)^2}.
$$
In particular the single positive world height
$$
 \mu=\min\!\left\{\frac{a_0}{12},
 \frac{1/r-1/r_1}{2[100/a_0^2+(3/a_0)(1/r_1+2/r)]}\right\}
$$
preserves reach at least $r$ for every level and phase. The estimate uses $2|\operatorname{proj}_{N_x} D_0|\le |D_0|^2/r_1$ for the original chord $D_0$ and a global second-order Taylor remainder for $F$. It puts no derivative bound on the second form of the exterior annulus. On the common material disk this is a fixed smooth patch replacement, so its induced metric is used in $g_*$ just as in the first section.

This deformation adds a body of positive volume $v$. During the interpolation from zero to $\mu$ its velocity is outward wherever the cutoff is positive. Its flux at the moving surface, pulled back to the original area, equals $\psi\, e_0\cdot N$: the cofactor of the rank-one derivative change preserves this dot product. In physical waist coordinates $(s,R(u-u_0))$ a disk of radius $a_0/4$ has surface area at least $\pi a_0^2/16$ and lies within world distance $a_0/2$ of $x_0$, since $1\le p/R<2$. It follows that
$$
 v\ \ge\ .99\,e^{-1/3}\,\mu\,\pi a_0^2/16 .
$$
The lump lies in $B(x_0,a_0+\mu)$. The gradient of the affine function $|A_Ty|^2-|y|^2$ has norm $4|b|\sin(\Delta/2)<4$, using $|b|\le a+1.114<9.22$ for the original circular radius $a=R\varrho$. Thus the absolute difference at its centroid is greater than $.007$. The endpoint volume-moment difference obeys
$$
 |\Delta J|>.007\,vV/(v+V),
$$
where $V$ is the unmarked enclosed volume. An inward rolling ball also gives the simple bound $V\ge (4\pi/3)(3r_1/4)^3$.

Finally let $A$ bound the surface area at the initial marked phase, and let $D$ be the diameter shared by the two marked endpoints. If a rigid registration of their boundaries has Hausdorff error $h<r/4$, the second boundary lies in the closed $h$-tube of the first. The portions of the original interior and exterior further than $h$ from the boundary are each connected. To join points in either deep component, start with a path on that side and push its shallow part along the unique normal to a level between $h$ and the lesser of the two endpoint depths and $r$. The exterior deep component is outside the second body. If its interior deep component were also outside, the whole second bounded body would be in the closed tube. It contains a ball of radius $3r/4$. From that ball's center in the tube, move along the same nearest normal on the same side to depth $r/2$. This costs at most $r/2$ and leaves the tube, a contradiction. The symmetric difference of the bodies therefore lies in the tube and has volume at most $2h(1+h/r)^2 A$ by the normal-coordinate Jacobian. The joint convex hull has diameter at most $D+h$, since each boundary is within $h$ of the other. Each volume centroid lies in that hull. Testing each body's minimizing center in the other body's central moment gives
$$
 \boxed{\ \delta_{\rm E}\ \ge\
 \min\!\left\{\frac r4,\ \frac{8|\Delta J|}{25 A(D+r/4)^2}\right\}. \ }
$$
The endpoint supplies a lower bound for the maximum over time. For an exact marked solution its area is the area of $g_*$. Both displaced surfaces also lie within $\mu$ of the unmarked surface, so $2\mu$ is an upper bound on their unregistered Hausdorff distance. The explicit height is deliberately small. Reporting the certified lower bound and increasing the support and height under the actual complete tube check remain different tasks; a tiny nonzero lower bound does not establish a visibly large change of the unlabelled image.

## The free annulus needs no Euclidean half-turn symmetry

For either relieved-waist input the enclosing ball and the true waist already suffice. Suppose the unmarked body has its boundary inside $\overline B(1.25)$ and retains two points at distance at least $2.28$ outside the swept disk (the two poles at heights $\pm H$, $H\ge1.14$, suffice). The waist, the fixed angular metric and its genuine rigid sweep are as above. Its four material witnesses still give the same quarter-phase displacement. In this variant the unmarked body need not have any Euclidean symmetry.

Let $g_0$ now denote the unmarked **volume centroid** and write $V$ for the volume. The time-dependent term in the parallel-axis formula is $vV|A_t c-g_0|^2/(v+V)$. The centroid lies in the convex hull of the unmarked body. Its horizontal distance $b_c$ from the waist rotation axis is therefore at least $|b|-1.25>4.95$. The volume centroid of the added lump has horizontal distance $a_c>7.319$ from that same axis. The variable part of $|A_tc-g_0|^2$ is a sinusoid of amplitude $2a_cb_c$. Write $\alpha=\pi/(4\varrho)$, half the full rotation angle. At times $0,T/2,T$ the three cosine factors have the form $\cos(\theta-\alpha),\cos\theta,\cos(\theta+\alpha)$. Their range is at least
$$
 \max\big\{2|\sin\theta|\sin\alpha,\ |\cos\theta|(1-\cos\alpha)\big\}
 \ \ge\ (1-\cos\alpha)/\sqrt2.
$$
The first term uses the endpoint difference and the second the midpoint minus the average of the endpoints. At least one of the last two observations differs from the first by half the range or more. It follows that at one of these **two fixed nonzero phases**
$$
 |J_t-J_0|\ \ge\ \frac{vV}{v+V}\frac{a_c b_c(1-\cos\alpha)}{\sqrt2}
 \ >\ .078\,\frac{vV}{v+V}.
$$
Here $\varrho<9.94$ and $1-\cos(\pi/(4\cdot9.94))>.00311$. The earlier Hausdorff estimate applies at that phase. The material lower bound is evaluated at $T$ within the same family. The two suprema in the problem allow different witnessing phases.

For the diameter, let $B$ be the physical short axial support of the relieved waist, after applying the normalization $R=2.56/\pi$. The common bound $1.114$ and their difference greater than $.7518$ give $B<.363$. The short-axis point is collinear with the circular center. A waist point deviating by turning angle $|\delta|\le.09$ along that true arc thus has
$$
 |x|^2\le B^2+2a|b|(1-\cos\delta)
 <.363^2+2(8.2)(9.22)(1-\cos .09)<.745 .
$$
The swept support of radius $2^{-12}$ and its displaced copy both remain inside $B(.87)$. Every chord with one changed endpoint is shorter than $.87+1.25=2.12$ or, for two changed points, $1.74$. The old maximum chord, at least $2.28$, has both endpoints outside the swept region and remains a maximum chord at every time. This gives the identical $D$ without assuming antipodal extremizers.

It is consequently legitimate to vary the unprescribed annulus without imposing an extrinsic half-turn, provided the true swept patch, the enclosing ball, the long retained chord, the rotational material isometries and the full tube reserve survive. A separate Gauss–Codazzi uniqueness argument may force symmetry on part of a chosen metric. Arbitrary changes of the annulus still have to be tested on its actual complete image.


## The complete reflected relief shoulder allows equality and does not require a centered ball

**Proved for both full-$0.24$ shoulder inputs.** Suppose the unmarked, embedded closed carrier retains the entire registered true shoulder on $-.24\le s\le .24$, including its rigidly swept circular neighborhood. Its horizontal reflection must exchange the two material hemispheres bounded by $s=0$. Suppose $2\le D\le2.5$ and the unmarked whole surface has reach at least $r=D/10$. Use the same fixed metric, coordinates, angular motion and exact patch on every refinement. These hypotheses suffice for a single mark giving the same diameter and at least $D/10$ reach throughout the motion on every level. No vertical reflection plane, central inversion or bound on distance from a chosen world origin is required. The part of each closing annulus outside the true shoulder may attain the limiting reach. [The true complete shoulder, including injectivity of its closed signed normal strip](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md)

**The free surface is separated from the marking region by height.** Any path from a material point outside the complete shoulder to its mirror crosses the waist and traverses the true shoulder on both sides. Each traversal costs at least $.24$ because $ds^2+p(s)^2du^2\ge ds^2$ there. Its spatial chord has length $2|z|$. For $|z|<r$ the reach distortion bound gives $2r\arcsin(|z|/r)\ge .48$. Since $.2\le r\le.25$, this gives $|z|\ge r\sin(.24/r)\ge .24-.24^3/[6(.2)^2]>.18$. The case $|z|\ge r$ already gives the same height bound. This argument uses the induced length on the actual carrier, including on approximate levels. It applies even if its exterior folds back in height. On the true shoulder the signed vertical height increases at speed $T_z>.83$. In particular its two outer rims have $|z|>.19$. [Reach and intrinsic distance, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8)

**A fixed inward mark preserves $D$.** Write the actual sweep in the circular solution as $b+a(s)e_r(\theta)+Z(s)e_z$, with $a(s)=\varrho p(s)>7.32$, $\theta_u=1/\varrho$ and $Z'(s)>.83$. Here $b$ denotes the horizontal rotation center and $e_r$ the horizontal radial direction from this axis. In the true rectangle of the preceding construction take $s_c=.0005$, $d_s=.00025$, $d_u=.0005$ and use
$$
 \Psi(s,u)=\psi\big((s-s_c)^2/d_s^2\big)\psi\big((u-u_0)^2/d_u^2\big)
$$
with the smooth cutoff $\psi$ already defined. Replace $a(s)$ by $a(s)-\mu\Psi$ there and transport this *same* patch physically at every phase. All four waist witnesses are unchanged since its support is above the waist. With $\delta=2^{-15}$, the two same-height neighbors at turning angles $\theta\pm\delta$ stay inside the true swept rectangle: the extra material angle is at most $9.94\delta<.00031$. Choose $0<\mu<7.32(1-\cos\delta)$. The modified point lies between the original and the midpoint of these neighbors, which puts it in the original convex hull. Conversely no changed original point $x$ can be an endpoint of a diameter chord to any $y$ on the carrier. Along its actual circular latitude, for fixed $y$,
$$
 \partial_\theta^2 |x-y|^2
 =2a(s)^2-2a(s)(x-y)\cdot e_r
 \ \ge 2a(s)\big(a(s)-D\big)>0 .
$$
Thus some unchanged pair still realizes $D$ and the convex hull bound prevents any increase. The material displacement exceeds $.7518\ge .3D$.

**Strict room for the affected ball inequalities.** Let $K$ be the compact sweep of the closed support on the fixed true shoulder $C$, with outward normal $N$. On $K$, $|z|\le.001$ and $|N_z|\le2.43(.001)$. Its neighborhood has $|\mathrm{II}|_{\rm op}<3.48<1/.25$. By compactness and the second-order Taylor formula, the normalized ordered normal-chord quotients for two sufficiently close *material* labels in this neighborhood remain strictly below $4$, uniformly after a sufficiently small fixed $C^2$ change. A spatially close chord from the mark cannot come from another part of the surface: apply the reach distortion bound to its fixed intrinsic buffer as above, with the common lower radius $.2$. After shrinking the spatial cutoff again if necessary, compact injectivity on the true shoulder reduces all such pairs to the local Taylor estimate. Fix one resulting $c_0>0$ for both orders.

For longer affected pairs work with the original coordinates, a point $x\in K$, $.2\le r\le.25$, $c_0\le|y-x|\le2.5$ and a unit normal candidate $n_y$. Impose the closed condition $y\in C$ or $|y_z|\ge.18$. For every $w$ on the true shoulder impose its four old-ball inequalities against $(y,n_y)$, namely $|y-w\pm rN_w|\ge r$ and $|y-w\pm r n_y|\ge r$. Additionally impose $|w-x\pm rN_x|\ge r$ for every such $w$. This is a compact finite-dimensional set, with possibly infinitely many closed constraints. Every relevant pair on every allowed unmarked complete carrier belongs to it.

If $y$ touches the sphere centered at $x\pm rN_x$, varying this center through the open true shoulder makes its squared distance to $y$ stationary. Both eigenvalues of the center's tangent derivative $I\pm rS$ are nonzero. Thus $y-x$ is normal at $x$ and $y=x\pm2rN_x$ because the chord is nonzero. For a ball centered at $y\pm r n_y$ which touches $x$, varying $x$ instead forces this center to equal $x\pm rN_x$. It is also at distance $r$ from $y$, which reduces to the previous case. Either equality would give $|y_z|\le .001+2(.25)(.00243)<.00222$. Hence $y$ belongs to the known shoulder, away from both of its rims. At $y$ the same ball is tangent to the true shoulder by the additional inequalities in $w$. Its center consequently has two representations by signed normals, at $x$ and $y$ with offset magnitudes $r$. This contradicts injectivity of the *whole reflected true shoulder's* signed normal map on the **closed** interval $[-.25,.25]$.

By compactness the four squared ball gaps at $x$ have a common minimum $m>0$, unless this far set is empty. The mark on its fixed patch has position displacement at most $\mu$ and normal displacement at most $C_1\mu$ for all sufficiently small $\mu$, where $C_1$ depends only on this specified nondegenerate patch and cutoff. Every old center-to-target vector has norm at most $2.75$ and changes by at most $(2+.25 C_1)\mu$. Its squared norm decreases by at most $5.5(2+.25 C_1)\mu$. Choose the fixed positive $\mu$ also smaller than $m/[11(2+.25 C_1)]$ when the set is nonempty, and within the uniform near-pair and immersion neighborhoods. The distant chords remain nonzero when $2\mu<c_0$, and the nearby points stay on a single regular embedded fixed patch. Both orders of the ball inequalities therefore hold on the entire embedded marked surface, including unaffected pairs already at equality. This establishes the original reach $r$ for all levels and phases. The minimum is a uniform choice determined by the true shoulder and the stated diameter interval. Its numerical value has not been computed.

**The image difference is positive at a fixed physical mark size.** The inward bump removes a region of volume $v>0$ rigidly carried by the circular patch. In its cylindrical coordinates its volume is
$$
 v=\int \big(a(s)\mu\Psi-\mu^2\Psi^2/2\big)\frac{Z'(s)}{\varrho}\,ds\,du
 >4\,10^{-8}\mu .
$$
For the lower bound integrate over the middle half-widths, where $\Psi\ge e^{-2/3}$, $(a(s)-\mu/2)/\varrho>.813$ and $Z'(s)>.83$. Each swept lump has horizontal centroid radius $a_c>7.319$, using its angular halfwidth $d_u/\varrho$. The unmarked volume centroid is within distance $D$ of any point on the surface, since the convex hull has the same diameter. Its distance from the rotation axis is consequently $b_c\ge a(0)-D>4.82$. The three-phase calculation above, now for a **removed** lump, yields
$$
 \max_{t=T/2,T}|J_t-J_0|
 \ \ge\frac{vV}{V-v}\frac{a_c b_c(1-\cos(\pi/(4\varrho)))}{\sqrt2}
 \ > .077\,v .
$$
The previous Hausdorff bound applies and is uniform: the marked area is at most $4\,\mathrm{Vol}(B(D+r/2))/r$, by integrating the injective signed tube over $|d|<r/2$ where its area factor is at least $1/4$. Thus this single bump gives a fixed positive image-distance lower bound, the same diameter and the same target metric throughout refinement. It is small by construction. Achieving a substantially larger image change and building the globally thick, common-metric unmarked carrier are separate tasks.
