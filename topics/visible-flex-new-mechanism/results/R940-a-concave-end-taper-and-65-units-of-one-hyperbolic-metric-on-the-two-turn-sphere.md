# A concave end taper and 65 units of one hyperbolic metric on the two-turn sphere

**Proved.** Change the actual initial shoulder and the terminal caps in the [two-turn construction](R940-two-positive-turns-swap-through-a-thick-marked-sphere-with-both-whole-ends.md). Keep the full equatorial strip through absolute height parameter $.70$, all inner walls through $1$, and the entire central transverse cylinder of width $.20$ on one connected open region with the same exact constant curvature $-\mu^2$. The area of this common region is greater than **65.1**. The terminal caps beyond the final straights are whole rigid pieces with a common metric as well.

The smooth embedded spheres allow independent clocks on the arms, and at the same last pose have
$$
       D_0<9.964,\qquad\inf\operatorname{reach}>1,\qquad
       \delta_{\rm mat}>3.022,\qquad\delta_{\rm E}>1.517 .
$$
The area form, volume and integrated mean curvature can be fixed. There are four disks still requiring the common metric. These assertions give the physical carrier and the common regions. In particular a new check of the spatial length conditions is needed on the new carrier.

The change is motivated by the [affine tangent plane test](R940-transport-of-the-tangent-planes-rules-out-the-initial-outer-product-of-the-two-turn-sphere-at-one-ppm.md). Merely retaining the former initial filling and changing later disks cannot work even with an outer assignment through $.10$. Here the central shoulder is raised by $.59$, and a profile with nonzero slope at the terminal stations makes room for this increase.

## 1. Reach of a concave height profile

The following observation allows quite fast changes of the height. Let $\gamma(s)$ be a unit-speed planar arc on a compact interval. Use the normal cone convention at its ends, with the extra outward tangent ray. Suppose a point at distance less than $r$ along any of these unit normals projects uniquely to the base, and the curvature is bounded by $1/r$. A piecewise $C^2$ arc with continuous tangent is sufficient. For any positive continuous concave function $h$ on the interval put
$$
           K_h=\{(\gamma(s),y): |y|\le h(s)\}.
$$
Then $\operatorname{reach} K_h\ge r$.

In fact take any spatial point $(x,y)$ of distance less than $r$ to this set. The planar sublevel $|\gamma(s)-x|<r$ is an interval. Otherwise each component has a minimum in that component, with the point on a normal or in an end cone at distance below $r$, which is impossible for two distinct minima under the hypothesis. The function $|\gamma(s)-x|^2$ is strictly convex on that interval, by its second derivative and continuity of its first derivative through the joins. The function
$$
          |\gamma(s)-x|^2+\bigl(|y|-h(s)\bigr)_+^2
$$
is still strictly convex there. This gives a unique closest station and the height at the closest point is then unique.

Consequently the level at distance $b$ from $K_h$, for $0<b<r$, has two-sided normal radius at least $\min(b,r-b)$. One proof is to use the continuous distance gradient on $0<d_{K_h}<r$, given by the unique projection. Its integral curves are lines: the distance increases at unit speed and the function is 1-Lipschitz. This extends each normal out to distance $r$ from the core, and the inward segment to the projection is already minimizing. On either segment the level foot is nearest by the Lipschitz bound, and unique by equality along a straight segment and differentiability at the center under consideration. The level is $C^{1,1}$, also seen by writing its $C^1$ charts as graphs and using the two tangent balls to bound the first-order remainders of the graph functions quadratically.

## 2. Actual dimensions

Use the planar arcs of the two-turn construction in coordinates $(x,z)$, with the remaining coordinate $y$ vertical. In each half start from the origin with a straight $.97$, turn along two arcs of length $3.25$ each through angles $t,1.95-t$, and end with a straight $.78$. On the right start in the positive $x$ direction and take both turns positive. Reflect this description on the left and allow separate clocks. Each clock decreases from $1.605$ to $.345$. The signed station coordinate runs from $-8.25$ to $8.25$ with the right half positive. Use the level in Section 1 with
$$
        h(s)=\min(2.50,1.25+(5/9)(8.25-|s|)),\qquad b=1.004 .
$$
The shoulders are level until station $6$ in each half. Let $B=3.25/1.605$, $C=3.25/.345$.

We record the planar normal check with $r=2.012$. The curvature is at most $1/B$. For two stations on one arm whose tangent angles differ by $\beta>0$, project their chord onto the tangent direction at the mean angle. The projection is at least $2B\sin(\beta/2)$, by integrating the tangent and using the rate bound on the angle and $\beta<\pi$. The corresponding difference of two normal displacements of lengths below $r$ can cancel at most $2r\sin(\beta/2)$. At the outer endpoint a positive outward tangent contribution only increases the separation. Two stations with the same tangent angle are separated by projection along their common tangent. To compare the two arms, both signed parallels of any radius below $r$ on the right arm advance in $x$ up through angle $\pi/2$. After that angle the axis has $x$ bounded below by its endpoint coordinate, which exceeds $2.0412$ for every clock by the two-turn calculation. Thus the right arm normals and the right endpoint cone stay on their own side except at the middle section. This proves all the hypotheses of Section 1 and yields the normal radius $1.004$.

For the initial diameter, it is enough to compare stations on opposite arms, by reflection. At a pair of stations on the first straights or first turns the horizontal distance is at most $2(.97+B)$, as in the two-turn calculation. With one station fixed, the squared spatial distance at the opposite vertical extremes is convex on each of the intervals $[4.22,6]$ and $[6,8.25]$ of the other station in absolute value. Indeed the horizontal distance is below $C$, using the rough bound $\sqrt{4(.97+B)^2+5.984^2}$. The squared horizontal distance therefore has positive second derivative on the last turn and the final straight, with matching derivative at the join. The vertical term is the square of an affine function on each interval.

For a remaining station on the first part use its disk of radius $B$ centered at $(-.97,B)$ when comparing to a right station. The upper bounds on horizontal distance from this disk to the stations at $4.22,6,8.25$ are $5.990,6.186,6.999$, respectively. For example for the middle one the axis position is
$$
  \left(.97+(B-C)\sin(1.605)+C\sin\omega,\ 
          B+(C-B)\cos(1.605)-C\cos\omega\right),\quad
  \omega=1.605+1.78/C,
$$
in $(2.76565,2.76567)\times(3.85682,3.85684)$. Use $\omega=1.605$ for $4.22$ and $\omega=1.95$ with the final $.78$ along that tangent for $8.25$. The extreme heights there are $2.50,2.50,1.25$. Direct comparison among the three stations on opposite arms gives distances below $7.81$ before adding the ball. Consequently
$$
       D_0\le 2b+\max(\sqrt{6.186^2+5^2},\sqrt{6.999^2+3.75^2},7.81)
               <9.963 .
$$
The equatorial section is unchanged. Thus the same labeled cap pair increases separation by more than $6.04426$ and the last outer parallels have points with $|x|>6.5000$. These strict bounds imply the asserted two displacements, with room for smoothings. All numerical trigonometric bounds here also follow from the Taylor sums through degree 24 with remainder at most $2^{25}/25!$ for the indicated angles.

## 3. Invariants and a smooth carrier

For the ideal plates the volume of the entire $\lambda$ neighborhood is independent of both clocks for $0<\lambda<r$. The same is true separately on each arm cut at the middle. Here are details for the nonsmooth core. Round the two corners of the graph of $h$ preserving concavity, keeping the linear slope near the endpoints and leaving $h$ unchanged away from an arbitrarily short interval about each corner. We may first take a smoothed axis by the angle smoothing of the two-turn construction. Normal integration is valid through radius $r$ by the same strict planar bounds. Each of the normal rays used below starts as a nearest ray by the local smooth charts or the corner tangent sectors. It stays nearest through this radius by Section 1.

* In the interior of the plate, use signed planar normal displacement $u\in(-\lambda,\lambda)$. The density in the variables $s,y,u$ is $1-u\kappa(s)$ up to the choice of normal sign, where $\kappa$ is the planar curvature. The odd term integrates to zero.
* On the upper open edge write $T=\gamma'$, let $n$ be the planar normal and let $D_h=(e_y-h'T)/\sqrt{1+h'^2}$. The outward directions are $\cos\theta\,n+\sin\theta\,D_h$ for $0\le\theta\le\pi$. For edge arclength, radius $\rho$ and angle, the density is $\rho(1-\rho\,k_{\rm edge}\cdot(\cos\theta\,n+\sin\theta\,D_h))$, with $k_{\rm edge}$ the spatial curvature vector of the edge. This follows by taking the determinant after differentiating the normal polar map. The $n$ term again integrates to zero. The $D_h$ term depends only on $h$: it is $h''/(1+h'^2)^{3/2}$. Use reflection for the lower edge.
* The vertical end edges and the four vertex sectors are fixed in the translated end frames. The middle cut is in a product and contributes no end sectors.

These pieces exhaust the tube up to boundaries of measure zero by nearest point projection. This proves the volume assertion, also in the ideal limit by uniform convergence of distance functions and zero volume of the level boundaries. Normal integration around the level at $b$ now gives constancy of area and integrated mean curvature there, again also on each half. Indeed on the $C^{1,1}$ level the Lipschitz normal map has the usual parallel Jacobian $(1+u k_1)(1+u k_2)$ almost everywhere with the outward derivative convention. Integrate in $u$ on a short interval about zero and compare polynomial coefficients. The upper and lower portions have equal values by reflection.

We use smoothing with convergence in position and first derivatives, retaining a uniform strict curvature margin below one. One explicit method is to convolve the signed function $d_{K_h}-b$ near its zero level with a smooth nonnegative radial kernel of small support. Its gradient there has length one before convolution and varies uniformly continuously in these compact families. On a sufficiently small common neighborhood its almost everywhere Hessian norm is bounded strictly below one. Indeed the distance levels there have normal radii at least $\min(b+u,r-b-u)$ at signed distance $u$ and the normal is constant along the rays. The quadratic tangent-ball estimates give the corresponding Hessian bound at almost every point, using the local $C^{1,1}$ charts. Thus the convolved function has its shape bound strictly below one after division by the gradient length. One may smooth the axis and the core heights first with the same uniform margins. On the new levels reach remains strictly above one. For separated pairs use convergence in first jets and the strict old normal-chord inequalities. On short chords use graphs in the tangent planes with slopes uniformly small by the same convergence. Their Hessian norms are below one, by the strict shape bound and the small slopes. Integration gives the normal-chord inequalities there too.

This smoothing is continuous in the clocks with all spatial derivatives for fixed smoothing. To identify the surfaces in material coordinates one can use the usual product coordinates on the marked product portions, true rigid translations on the ends and fixed coordinates in the middle. On the unassigned parts use smooth extension of these collars. More explicitly, the convolved defining functions for a fixed smoothing can be taken smooth in the clocks: an integral of any translated smooth kernel against $d_{K_h}-b$ near the level can be written in the normal coordinates just described, with smooth dependence on the smoothed axes. One can restrict the radial integral to a fixed compact interval about $b$, since the kernel support is small. Along a path of clocks from the initial ones integrate a smooth velocity with the required normal velocity from the level equation. Prescribed tangential velocities on product collars can be extended by cutoffs. Using straight paths in the clock square gives a family of identifications depending on both clocks. The same argument works on the remainder after modifying collars. All normal-chord estimates concern the physical image.

## 4. The assigned material

The following product portions are available before the final local modifications.

1. Through absolute height $1.20$ the ideal surface is a vertical product with exactly the old planar perimeter. In fact $h\ge1.25$ everywhere, so all planar nearest feet can use the same height. There is space for smoothing in this gap. The planar perimeter and its joins can be smoothed just as in the two-turn proof. For the convolution smoothing above, if a particular equatorial smoothing is wanted, identify the two smooth products near the limiting perimeter in a fixed smooth transverse graph chart. Interpolate positions by a height cutoff above $1.14$ and below $1.20$. The first-jet differences tend to zero, so that the second forms are convex combinations up to $o(1)$ and retain the strict bound. This observation also applies to the later substitutions on product collars.
2. About the central cut the whole section is the old product with half height $2.50$. It is stationary. For instance the straight lead extends to $.97$ and the height is constant for a still larger distance. For a fixed station on the lead all corresponding section normals are normal rays from the plate, including at the two horizontal edges. They give the genuine product by Section 1. Convolution with small support preserves an open product about the center. The section there is a symmetric smoothed stadium. It is convex since on the product the defining function is distance to a segment minus $b$, a convex function. The vertical portions can be kept through absolute height $2.46$; the curvature is nonnegative and below $.997$ and circular subarcs remain by rotational invariance of the local convolution.
3. Full rigid end neighborhoods remain. In the last straight $7.47<s\le8.25$ the axis has fixed direction and the height is a fixed linear function. The portion whose nearest core stations satisfy $s\ge7.85$ is consequently a rigid translate, with a buffer, before the remaining substitutions. It includes the whole terminal cap at the endpoint and fixes the end marks. Equivalently one can take all of the end beyond the transverse plane at $s=8.10$ on that straight after restricting to the local end chart. The projection station of any upper or lower shoulder point there is at least
$$
                   8.10-b\,(5/\sqrt{106})>7.61
$$
unless its projection is already on an end edge. In using this description the cut is in the local straight product with its linear height profile. On the low walls the end can be prescribed from $s=8.15$ onwards.

Use the equatorial prescription and the two sign changes of [the connected constant-curvature construction](R940-one-hyperbolic-metric-through-both-complete-crossing-geodesics-and-all-four-moving-walls.md), Sections 1–3. The axis lengths, parallel arclengths, two turns and the placement of all controls are identical. Only the **transverse** preparation has the longer perimeter
$$
                  S=4(2.50)+2\pi(1.004)+o(1)>16.30 .
$$
For completeness, in Sections 1–2 of the [transverse annulus proof](R940-the-entire-middle-cylinder-is-one-moving-hyperbolic-annulus-on-the-raised-wall-sphere.md) use the inward curvature $.20\mu+O(\mu^3)$ from its equation (4) along the extended vertical parts, compensating the $O(\mu)$ total integral on the circular parts as there. The period remains the length of this section. All propagation inequalities (5) there still hold, since only vertical parts through $1.86$ are used to obtain the overlap. The bounds $\mu/.998<|z_\pm|<5.04$ for the transverse data and evolution, and $\mu/.999<|z_\pm|<.204$ for the ordinary signed horizontal solutions, use no upper bound on the vertical length other than its being fixed. The same central horizontal extraction through $.355$ and taper by $.36$ work. We may use the stationary transverse preparation throughout this proof.

Insert the full horizontal prescription through $1.075$, with cutoffs back to the product by $1.14$. It converges in first jets to the intended perimeter products in the successive choices of the connected-curvature proof, with the same strict shape bounds. Along the ends the prescription is rigid in the end frame through distance $.12$ back on the straight: the moving data are far enough away for the stated propagation speed, and the sign change in the end frame and its pose controls are static. On the center use the common solution on the full transverse annulus through axial coordinate $.107$ and interpolate by $.114$ as there. It agrees with the horizontal solution on their required common part. The smooth substitutions preserve the bounds by the same short- and long-chord argument as in Section 3.

Thus keep the entire equator through $.70$, both inner walls through $1$, the whole central cylinder through axial width $.10$ on each side of its center, and the terminal neighborhoods including the caps. For example the terminal rim may be cut on nearest stations at $8.15$ on the smoothed last straight, using that boundary and its collar transported with the rigid region. The cut through the shoulder and the vertical product can be rounded inside this buffer. The central cylinder and both ends have one material coordinate system on their overlaps with the equatorial prescription by the constructions just cited. The complement consists of four disks. One can see this before the small changes by following the two side walls and the intervening upper or lower rounded shoulder from the central product to a terminal station. The normal parameter along each curved plate edge goes from one wall to the other and is injective by the normal radius. Rounding, changing overlaps inside the open buffers and the indicated first-jet small modifications preserve this description.

The limiting area counted on the constant-curvature pieces alone is at least
$$
   2(1.40)(10.2078+6.2922+\pi b)
      +2(.60)(6.2922)+.20(10+2\pi b)-.20(1.40+2)>65.16 .
$$
The last term removes the two overlaps. The positive widths have open buffers, so the claimed lower bound follows.

## 5. Restoring all three integrals

The area of each ideal complementary disk is constant. Indeed each arm has constant area and reflection divides it equally in height. The pieces removed in the assignment have constant areas separately on that arm and side. On the vertical products the outer and inner parallel lengths are constant since both the total axis length and the angle sum are constant. The central and terminal pieces removed are rigid. The chosen overlaps of the products are fixed collars in those frames.

Consequently any changes in these four areas, in the total volume and in the total integrated mean curvature tend uniformly to zero under the smooth modifications. For the last integral one can use fixed local graph charts with a partition of unity. The integrand is linear in the second derivatives with coefficients continuous in the first jet. Freeze the coefficients at the limiting first jet. The uniformly bounded second derivatives of the graphs converge weakly to those of the limiting graphs by integration by parts. This works also along any convergent sequence of clocks and proves the asserted uniformity. For area use convergence of the boundaries of the chosen portions as well.

For each of the four disks choose three normal bumps in compact subpatches of the following regions, on the corresponding arm and side.

* The flat outer lead at axial distance $.60$ from the middle and absolute height $1.65$.
* The outer circular cylinder at the middle of the first turn at the same absolute height.
* The rounded shoulder there, at angle $\pi/4$ going from the outer wall towards the inner wall.

Here the first point is on the actual straight lead of the carrier at that height. The horizontal equatorial modifications have ended, and the transverse cylinder modifications stop by $.114$. In the limit the second point has one nonzero principal curvature, bounded away from zero on the whole clock interval. The third has nonzero Gaussian curvature, again uniformly. All three regions are smooth with convergence in at least two derivatives on sufficiently small closed neighborhoods. Thus the variation columns of volume, area and integrated mean curvature, proportional up to fixed row factors to $(1,2H_{\rm mean},K)$ for localized unit-mass bumps, have uniform rank. These first variations follow by differentiation of normal graphs and integration of the Laplacian term for a compactly supported variation. Use sufficiently small fixed supports.

Allocate the volume and integrated mean curvature discrepancies equally among the four disks, and correct each area separately. The implicit function theorem gives vanishingly small corrections depending smoothly on the clocks, with uniform neighborhoods by compactness and the smooth local bump charts. The strict geometry estimates persist. The resulting area forms agree on the prescribed collars and have equal integrals on each remaining disk. Relative area registration can therefore be made inside those disks. For example interpolate the densities linearly, solve for a compactly supported primitive of their difference and contract the interpolated area form with a vector field to cancel that primitive. The primitive can be taken by identifying each open disk with the plane: subtract a product of a unit-mass bump in one coordinate with the integral in that coordinate, then integrate the zero-integral differences in their respective coordinates. This gives compact supports uniformly for the family. The flow fixes the prescribed regions and realizes the common area form.

The unchanged equatorial diameter witnesses still give the claimed strict displacements. The common area form is only a scalar part of the unresolved full metric on the four disks.
