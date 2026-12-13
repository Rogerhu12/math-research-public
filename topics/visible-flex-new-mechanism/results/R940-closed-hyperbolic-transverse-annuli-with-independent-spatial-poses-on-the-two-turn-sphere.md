# Closed hyperbolic transverse annuli with independent spatial poses on the two-turn sphere

**Proved.** The rigid middle cylinder in the [two-turn construction](R940-two-positive-turns-swap-through-a-thick-marked-sphere-with-both-whole-ends.md) can be replaced by a genuinely moving annulus with one exact metric of constant negative curvature. In fact choose any finite $N\ge1$. One can put **$N$ separate such annuli** across the sphere, retaining the moving equatorial band and both complete terminal caps. Each annulus has a closed material geodesic meeting the equatorial closed geodesic at two right angles. On a neighborhood of either meeting both metrics agree exactly with the same hyperbolic metric. At the $2N$ meetings we may prescribe, independently, the spatial point, oriented tangent frame and one principal curvature, in open neighborhoods of the prepared values. These $14N$ scalar controls are available throughout the two independent arm motions.

All selected labels, including the high labels of each entire transverse annulus, pass the two-end spatial test on all initial paths. The smooth spheres have
$$
    D_0<9.982,\qquad \inf\operatorname{reach}>1,\qquad
    \delta_{\rm mat}>3.022,\qquad \delta_{\rm E}>1.509
$$
with the same last pose for both displacements. They can preserve the area form, volume and integrated mean curvature. The control neighborhoods and annular widths are positive for each fixed construction and may depend on $N$. In particular this result does not assert a uniform density of transverse rings. The $2(N+1)$ intervening disks still need one common metric.

## 1. Local tools for the two crossings

We give details because a flat transverse profile with moving endpoint frames cannot simply be continued by a product. We shall solve two different geodesic Cauchy problems and identify their overlaps.

Use the [balanced negative-curvature equations](R940-more-than-22-units-of-one-negative-metric-including-the-moving-change-of-seam.md), Section 2. For
$$
                 dv^2+\cosh^2(\mu v)\,dx^2,\qquad \mu>0,
$$
give along $v=0$ a unit speed curve $C$ with frame $(T,E,N_*)$, where $E$ is the transverse unit direction and $N_*$ the chosen normal. The initial equations are
$$
        C'=T,\qquad T'=pN_*,\quad E'=b_*N_*,
                        \quad N_*'=-pT-b_*E .                       \tag{1}
$$
The entries of the second form there are $p,b_*,(b_*^2-\mu^2)/p$. For fixed smooth data with $p$ bounded away from zero the Cauchy solution exists on some positive width, depends smoothly on finite-dimensional smooth parameters, and has finite propagation. Indeed put $m=b_*/\mu$ initially and use the two transported quantities $(m\pm1)/p$ of the cited proof. The same frozen characteristic iteration works for fixed $\mu$ and bounded smooth initial values by taking the width small. The speeds, right sides and their derivatives are bounded on the iteration ball and the contraction factor is a constant times the width. The denominator in recovering the second form is initially separated from zero and stays so. Higher derivatives, parameter dependence and frame recovery follow as in that proof. For a fixed solution on a compact rectangle these conclusions hold for small changes of its data through a slightly smaller rectangle by a finite succession of such steps. For periodic data with returning frame and position the recovered immersion is periodic by uniqueness.

On a constant interval with $p=\delta>0$, $b_*=0$ and constant initial $E$, we have explicitly
$$
 C(x)-\frac{J(v)-1}{\delta}N_*(x)
       + E\int_0^v\sqrt{1-(J'(q)/\delta)^2}\,dq ,
                   \qquad J(v)=\cosh(\mu v) .                       \tag{2}
$$
For fixed $\delta$ and sufficiently small $\mu$ this holds through $|v|\le2$. The characteristic speeds in this solution are $O(\mu/\delta)$ and can be made smaller than any prescribed positive number. On its central transverse geodesic $x=0$ the normal curvature in the direction of increasing $v$ is
$$
        -f_\delta(v),\qquad
        f_\delta(v)=\frac{J''(v)}
             {\delta\sqrt{1-(J'(v)/\delta)^2}}>0 .                  \tag{3}
$$
The mixed entry is zero.

For the crossing use Fermi coordinates $(s,w)$ on that second geodesic. Near the crossing let $s$ increase either with or against $v$, writing $\sigma$ for signed distance on that geodesic increasing with $v$. The exact change of charts is
$$
 \begin{split}
 \cosh(\mu v)\cosh(\mu x)&=\cosh(\mu w)\cosh(\mu\sigma),\\
 \cosh(\mu v)\sinh(\mu x)&=\sinh(\mu w),\\
 \sinh(\mu v)&=\cosh(\mu w)\sinh(\mu\sigma).
 \end{split}                                                        \tag{4}
$$
Thus $x=0$ corresponds to $w=0,\sigma=v$ and the metric becomes $dw^2+\cosh^2(\mu w)ds^2$ by direct differentiation. These coordinates depend only on the metric. Give the second Cauchy problem the actual curve and frame on $x=0$ from the first one, with the second normal curvature (3) in the role of its first entry. On a smaller neighborhood the embeddings agree by uniqueness. The nonzero entry in (3) matters for this argument.

### Six end conditions in (1)

On a planar base arc of nonzero constant curvature with $b_*=0$, six controls supported on its interior give full derivative rank in the end pose of (1). Varying $p$ at a point gives infinitesimal rotation about the parallel axis through the point in direction $E$. Three noncollinear points give that rotation and both planar translations. Varying $b_*$ gives infinitesimal rotation about the tangent through the point. Relative to the center of the circle the moment of this axis in direction $E$ is constant and nonzero, up to the common sign convention. Three distinct tangent directions on the circle are affinely independent in its plane and give the other three infinitesimal motions. This description follows by varying the frame equations at the point and applying the resulting infinitesimal rigid motion to the downstream solution. Narrow smooth bumps of integral one at these six sites retain the rank. Positions can be chosen distinct on any prescribed open subarc. Reversal of the integration direction gives the same rank. The implicit function theorem now restores any nearby prescribed end position and frame.

## 2. A stationary preparation with a closed transverse geodesic

Use the two-turn proof through Section 6, with an additional preparation made **before** its small-perturbation and equality-path argument. The central product in that proof has $|x|\le .10$. Choose $N$ distinct centers in $|x|<.08$, and a scale $d_0>0$ so that the intervals of radius $.09d_0$ about them are disjoint and inside $|x|<.09$. Work in each such interval with longitudinal coordinate $x$ translated to its own center. The numerical fractions multiplying $d_0$ below only separate supports. The heights are in the original world units.

The initial product section has vertical sides through absolute height close to $1.91$ and rounded ends of radius close to $1.004$. Use the smooth convex symmetric section of the two-turn construction. Leave exact circular arcs in the middle of its rounded parts and exact vertical lines through height $1.89$. This is possible by smoothing the curvature of its arclength parametrization by a small even kernel preserving both reflections. The total turn is unchanged and central symmetry gives closure. The small resulting change of the half width can be included in the parallel and cap smoothing. Denote the width by $2b_0$.

On the two vertical walls take the constant data in (2) centered at their points at height zero. The $x$ direction is along the positive axis of the cylinder, $E$ points up and $N_*$ points **outwards** on each wall. Take $p=\delta>0$ on both with these normal conventions. This makes a small waist in the longitudinal direction. The choices here are inside a stationary region and require no sign continuation of the outer turn of an arm. The axial preparations there start farther out. Choose $\delta$ small for the section and $d_0$ already fixed, and then $\mu$ sufficiently small compared to $\delta$. The two patches in (2) approach the vertical planes in any fixed derivative order in this successive choice of parameters.

We now prepare a planar unit speed closed profile at $x=0$. It runs from the outer point at height zero up and over to the inner one, then back underneath. Its outward signed curvature is $-f(s)$, strictly negative, and it agrees with (3) on the two vertical portions, through $|v|\le1.86$. It has the same total length and marked half length as the smoothed section. Here is a direct construction. On the upper half of length $S$ denote by $\theta(s)$ the increasing angle from the initial upward tangent toward the inside of the cylinder. Use a curvature symmetric about $S/2$, starting with the magnitude on the smoothed section. Add the small positive curvature $f_\delta$ near the ends, extending it with positive sign through the straight portions and smoothly cutting back inside the rounded part. Keep a nonempty unchanged circular subarc in the middle. Adjust two symmetric pairs of interior curvature bumps so that
$$
       \int_0^S f=\pi,\qquad
       \int_0^S\sin\theta(s)\,ds=2b_0,\qquad
                  \theta(s)=\int_0^s f(q)\,dq .
$$
The remaining vertical displacement vanishes by symmetry. The ratio of the second derivative row to the first for a narrow symmetric pair near $s,S-s$ tends to the negative of the profile height at $s$ since the integral from $s$ to $S$ of $\cos\theta$ is minus that height. Two distinct heights on the initial circle give rank two. Thus smooth small corrections on strictly curved parts suffice and preserve an open circular subarc. For fixed $\delta$ the change tends to zero in every fixed smooth norm with $\mu$. We can require $f\ge\mu^2/(2\delta)$ everywhere by leaving the addition at full strength until the old curvature has passed that threshold. Reflect in height, using evenness of (3) at the two feet. Equation (2) and the new profile agree at $x=0$ through the indicated portions by the planar frame equations.

Apply the second Cauchy problem with this closed geodesic, $p=-f(s)$, $b_*=0$, and constant cross vector in the positive longitudinal direction. Here $\mu$ and $f$ have been fixed. Only a positive, possibly small, width is asserted. The geodesic and frame return, so the resulting immersion is a whole annulus. Use (4) at the two crossings, with $\sigma=s$ near the outer crossing modulo period and $\sigma=S-s$ near the inner crossing. It agrees with both wall solutions on neighborhoods through $|v|\le1.82$ for sufficiently small annular width. Indeed the wall solution written in the second Fermi chart has precisely the prescribed data through $1.86$, and the smaller interval supplies the finite propagation margin.

## 3. Placement in the actual central cylinder

We make the stationary preparation $C^2$-small on the product for each fixed section smoothing. The width in the second Cauchy problem might be much smaller than the displacement of the chosen central profile. Cutting off that displacement directly at the annular width would give insufficient control.

Use material coordinates $(x,s)$ on the product with $s$ arclength around the smoothed section. Near the walls these are the coordinates of (2) after replacing $s$ by its signed version $v$ increasing with height. On a small strip about $x=0$, pull back the annular solution by the coordinate change (4) near the two crossings. Use (4) exactly for $|v|\le1.81$ and interpolate the change back to identity between $1.81$ and $1.84$ in absolute value of the signed coordinate. The interpolation can use smooth cutoffs of the differences in the two coordinate functions since (4) approaches the corresponding identity in smooth norms as $\mu$ decreases. It is the same map of material coordinates in all future poses. It preserves $w=0$ at $x=0$. The derivative in $x$ of the prepared annular embedding on that circle is $j(s)e_x$, where $j(s)$ equals $J(v)$ in the wall charts and equals one away from the interpolations. It differs from one by $O(\mu^2)$ in each fixed derivative order. The second $x$ derivatives of both coordinate functions vanish there by (4) and parity except for the possible even shift of the longitudinal geodesic parameter, whose second derivative is $O(\mu^2)$. In the Fermi chart the normal curvature across the circle is $\mu^2/f\le2\delta$. Consequently the second $x$ derivative of the embedding on the circle has norm at most $2\delta(1+O(\mu^2))+O(\mu^2)$.

Here is a reference on $|x|\le .050d_0$ with the same value and $x$ derivative on the circle. Start with the new planar profile plus $xj(s)e_x$. In the two wall portions substitute the actual solution (2) through absolute signed height $1.79$, interpolating the position back to this reference before $1.81$. This preserves the two stated data at $x=0$. This reference is as close in two derivatives to the original product as desired. Now the difference from the annular solution vanishes with its first jet at $x=0$, and its second derivatives there are $O(\delta)+o(1)$ for the sequential choices above. By continuity they retain a small bound in a sufficiently thin solved strip. Multiply the difference by a smooth cutoff of $x/\eta$ equal to one through $|x|\le\eta$ and zero by $2\eta$, taking $2\eta<.005d_0$ inside this strip. The first derivative and position errors gain factors $|x|$ and $x^2$, so all cutoff errors in two derivatives are still small. This leaves (2) exact through $|v|\le1.79$ on $|x|\le .050d_0$ since there the two descriptions coincide.

Interpolate back to the product by $|x|=.060d_0$. On both sides make one more stationary change. For $.068d_0<|x|<.078d_0$ use exactly
$$
               (x,Z(s))-\delta_1 x^2(0,\nu(s)),                   \tag{5}
$$
where $Z$ is the original smooth convex section in its plane, $\nu$ its outward normal and $\delta_1>0$ is arbitrarily small. Taper this change smoothly to zero before $.064d_0$ and after $.082d_0$. All these preparations lie inside the stationary center. On (5) **no straight line can change $x$**. In fact the coordinates are orthogonal, the mixed second form vanishes, the longitudinal normal curvature is strictly negative with outward sign, and the other normal curvature is nonpositive by convexity and the small parallel offset. On the vertical sides the only possible straight direction is vertical.

We also use the absence of any straight segment on the wall chart (2). This chart is part of a surface of revolution of constant negative curvature. A straight segment would sweep a ruled open piece by rotation about the axis, since a segment cannot be everywhere tangent to positive-radius circles of rotation. In a regular ruled parametrization $C(q)+rD(q)$ with $|D|=1$ the curvature is
$$
            -\det(C',D,D')^2/|(C'+rD')\times D|^4 .
$$
A negative constant would force $D'=0$ by the highest power of $r$, contradicting the numerator.

Take the preparations small enough that the axial world coordinate $X$ relative to this center satisfies
$$
            .99|x|\le |X|\le1.01|x|,\qquad \operatorname{sign}X=\operatorname{sign}x
                                                                    \tag{6}
$$
in the stationary cell. This follows by differentiating in $x$ and using $X(0,s)=0$. On (5) we have $X=x$. The world planes $X=\pm .073d_0$ meet the sphere only in the stated cell in the indicated sections. The rest of the central product lies outside by its coordinate and the separated cells. The arms cannot return to this axial window, by the axis and parallel bounds in Section 1 of the two-turn construction. In the zone $|x|<.050d_0$ all points with absolute world height at most $1.70$ lie strictly inside the two wall charts by closeness to the product. Allow absolute height at most 3 for all points in the cell.

With these changes perform the stationary baseline construction retaining the whole $|x|\le.10$ cylinder in the original coordinate from the middle of the two arms. The metric there is common since the preparation is stationary. The low band and both caps still have common metrics. Perform the original three integral corrections in the four outside disks if needed. The preparations in the middle add the same contributions in every pose. One can defer area registration. All strict geometric estimates and the exact spatial path test of Section 6 of the two-turn proof hold for this baseline, since the changes above are arbitrarily small in two derivatives for each smoothing. In that proof the ideal equality paths all have larger common neighborhoods, retained here. Moreover one may ensure that all equality paths for the **prepared** baseline lie entirely in those common neighborhoods. Otherwise a sequence of such paths outside the neighborhoods would limit to an ideal equality path, a contradiction. In particular every prepared equality path is straight in the target. We now fix such a baseline, including its positive widths and curvature parameters.

## 4. Independent spatial poses on one closed material ring

Choose independently at each wall point of $x=0,v=0$ a position and oriented orthonormal frame close to the prepared data and a new $p$ close to $\delta$. Use $b_*=0$ near each crossing on the equator. First change the horizontal data of (1) on the wall. About the central point of this arc take the new constant $p$ and place the frame and position at the point as specified. Interpolate the coefficients back to the prepared ones within $|x|<.003d_0$. On each side of this little interval use the six corrections of Section 1 in $.004d_0<|x|<.011d_0$ on the old circular arc. They restore the original position and frame exactly on each outer germ. The original data outside then integrate without change. The prescribed motions can be taken so small that $p$ remains positive, and the longitudinal traces need not stay planar in the correction intervals.

Solve the horizontal Cauchy problem for the same $\mu$ and metric as before. In the earlier choice of $\mu$ relative to $\delta$ we can require the propagation distance through $|v|\le1.81$ on the constant solution to be less than $.0005d_0$. Use an initial constant neighborhood through $|x|\le .002d_0$. By compact stability the perturbed solutions exist through this height and their propagation distances stay below $.001d_0$. In particular the changes vanish for $|x|\ge.013d_0$, and at the crossing we have exactly a rigid placement of (2) with the new constant $p$ in its own frame. Equality of embeddings outside the propagation region follows by integrating the frame and position in the height variable from unchanged initial data. This argument uses small changes for a **fixed** solved width and fixed $\mu$.

On the upper and lower halves of the closed transverse geodesic restore the two poses independently as follows. At both ends prescribe the crossing data of the new horizontal solution through $|v|\le1.79$ along the geodesic, using (4) and the chosen orientation of $s$. In particular the signed transverse curvature remains strictly negative. Interpolate the entries of (1) for this second problem back to their prepared values before absolute signed coordinate $1.84$, in the old straight portions. Use the six corrections from Section 1 on the unchanged circular subarc of the half profile. They make the resulting frame and position at the other end exactly the prescribed ones. On the two crossing germs the integrated curve therefore agrees with the actual geodesics from the two walls, by integrating from each respective end. Apply the same construction independently on the other half so that the entire curve and frame close smoothly. The transverse signed curvature stays strictly negative. This gives periodic Cauchy data and hence the true common metric
$$
                         dw^2+\cosh^2(\mu w)\,ds^2                 \tag{7}
$$
on a full annulus. Along both crossing germs the actual solutions coincide through $|v|\le1.75$ after a possible further fixed decrease in width, by finite propagation. No separate identification of a normal after traversing the ring is required, since (1) has returned the whole frame. At a crossing the two principal entries in the wall coordinates are $p,-\mu^2/p$, and the two prescribed geodesics meet orthogonally.

For the placement on the baseline take the moving wall solutions through $|v|\le1.67$ and cut the position changes back to zero before $1.73$. These changes are supported in $|x|<.013d_0$. Retain (7) for $|x|\le\eta_1$ and taper its position changes back to the modified surface outside that interval and before $2\eta_1$. Here $2\eta_1<\eta$ is fixed inside the common solved width, where the baseline used the genuine annular solution. More explicitly in the inner interval use the entire moving annulus, interpolating across the longitudinal cutoff between it and the baseline with the tapered wall changes. In the crossing region below $1.67$ the two descriptions are equal. The cutoffs work in two derivatives by taking the controls sufficiently small after fixing all these widths. All changes in this step, prior to integral corrections, are inside $|x|<.020d_0$.

Keep as marked a closed transverse annulus $|x|\le\eta_1/4$ with the full low band and both end pieces. In each chart along the equator the low data are identified by meridian and axial product labels before the stationary and moving substitutions. The true low-band metric in the active wall window is the same hyperbolic one. In particular the full equatorial curve remains geodesic. On the moving regions it is the initial curve of (1), and through the unchanged regions it is the fixed curve of the height reflection. At the crossings it meets the geodesic $w=0$ of (7). All selected parts have larger common neighborhoods and the selected annulus contains a positive uniform Fermi width around that geodesic. The unused control choices can include small changes of the two coefficients of (1) on additional interior subarcs of the transverse circle, disjoint from the six correction sites and the crossing germs.

## 5. Integral corrections on the smaller disks

Apply the preceding construction in the disjoint cells. Their pose and curvature control neighborhoods can be chosen independently, or restricted to a common sufficiently small radius for convenience. The two exterior upper and two exterior lower disks still contain the same three correction sites per disk as in the two-turn proof. In each gap between successive transverse annuli there is an upper and a lower disk. At the baseline both have areas independent of the arm clocks. The exterior disk areas also remain individually constant since the newly assigned pieces of the stationary center have fixed areas.

For a gap use one of its sections (5). Take two variation points on the vertical part in the free region, at absolute height $.40$ with two distinct positive values of $|x|$ inside that section. The Gaussian curvature is zero and the nonzero principal curvature is
$$
              -2\delta_1(1+4\delta_1^2 x^2)^{-3/2}.
$$
In particular the two mean curvatures differ. Take the third point on the corresponding upper or lower rounded part of (5) with strictly positive Gaussian curvature. Thus the three point values of $(1,2H_{\rm mean},K)$ are independent. Choose small fixed bump supports inside (5), away from the band and the marked annulus. They can be chosen inside $|y|>.30$. The same three integral variations as in the two-turn proof now apply on **each** disk. The inverse bound can depend on the prepared cells. The implicit function theorem corrects each area and the allocated changes of total volume and integrated mean curvature by smooth small controls. Each correction is zero at the baseline and can be made arbitrarily small in two derivatives. Correct before relative area registration. This gives the three integral properties since the density is already common on open buffers of the prescribed sets. The corners can be rounded inside those buffers for the registration on each disk.

## 6. Tests with all marked annuli in motion

For every initial path of length $l$ between selected labels and every target time, write the assigned positions and normal lines as $(X_i,N_i)$ and let $\phi_i=\arcsin|e\cdot N_i|$ for a spatial unit vector $e$. We claim the exact simultaneous bound
$$
    |e\cdot(X_2-X_1)|\le
       \int_0^l\cos\big(\max(0,\phi_1-s,\phi_2-l+s)\big)\,ds.          \tag{8}
$$
The point here is that changing the material metric outside the selected regions can change the shortest path used in the test. We work before the last area registration. The new positions, including all the corrections, converge in two derivatives to the prepared baseline as the controls shrink. The geometric bounds on that baseline therefore persist. For the reach one uses the uniform strict short-chord curvature margin and compact separation away from the diagonal as in the two-turn proof.

Consider equality in the prepared baseline test with endpoints in the **smaller** marked set. Recall that the path is then straight in the target and lies entirely in the earlier common region. The following facts localize such a path.

* A nonconstant equality path cannot touch an exterior correction support since these supports are separated from the earlier common region. If it meets a gap correction support in (5) it has constant axial coordinate. The only possible segment there is vertical. It cannot run between marked points while meeting $|y|>.30$ because the only marked points in that section are in the low band.
* If it touches $|x|\le.020d_0$ in a cell it cannot leave the region between the two world planes $X=\pm.073d_0$. Indeed a straight line changing $X$ cannot cross (5). Hence each endpoint is either on the annulus of that cell or in the low band there.
* A low-band endpoint with $|X|\le.043d_0$ lies in the interior of the stationary wall solution (2), by (6), which has no straight segment. If both endpoints are in the low band but farther out, any straight segment meeting the support must cross $|X|=.041d_0$ at low height, again impossible. With one farther low endpoint and the other on the marked annulus, consider the crossing of $|X|=.041d_0$ on the side of the low endpoint. The latter has $|X|\le.073d_0$ and absolute height below $.10$. The annulus endpoint has $|X|<.002d_0$ and absolute height below 3. Linear interpolation bounds the absolute height at the crossing by
$$
            .10+3\,\frac{.073-.041}{.073-.002}<1.46 .
$$
It lies strictly in (2), also impossible.
* If both endpoints are on the marked annulus, (6) bounds $|X|$ everywhere on the straight segment by $1.01\eta_1/4$. Thus the path stays inside $|x|<\eta_1/2$, in the full moving annulus with metric (7).

These arguments use the actual location of the stationary preparations. In particular the narrow transverse annuli can have different spatial poses on their two sides. Their relative motions need not fix any world plane.

If violations occurred for arbitrarily small control sizes, limit the labels, both clock states, directions and bounded-speed initial paths along a subsequence. Lengths of violating paths are bounded since the two projection losses are bounded. Lower semicontinuity and the baseline test force equality there. A constant limit lies in a larger common neighborhood of a marked point. For a nonconstant limit the preceding alternatives show either that the entire path is in a true common neighborhood inside a new annulus or that it avoids all closed supports of changes and is in the old common region. In the latter case one may use all unchanged portions of the old common region along the path, even if they are no longer among the tested labels. In every case the alleged violating paths eventually use a genuine common metric along their full length. Their transported length is then $l$, and the true normal line has angular speed below one by the shape bound. Integrating the projection of the transported tangent proves (8), a contradiction. Relative area registration fixes the assigned labels and does not change the initial distance test.

All of this holds on a fixed neighborhood of the prepared crossing data. One can start at the baseline and choose smooth controls of time there, independently of the arm clocks. For example varying one positive $p$ at each crossing changes a true second form entry and its negative reciprocal multiple $-\mu^2/p$ on the same metric. The closed transverse pieces are therefore capable of nonrigid motion themselves. This supplies exact intersections and return of the geodesics, as well as the spatial tests on the enlarged collection of independent controls. The common metric problem on the intervening disks remains open.
