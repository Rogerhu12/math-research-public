# R870. An unfolded-distance certificate for every pair on the two full caps, with a new true closed initial metric and a large two-stage motion

This is a new initial embedded sphere, with one fixed intrinsic metric throughout. Each actual rolled shoulder first crosses the level of its eventual cap, turns back and meets the cap tangentially. The extra axial variation supplies a single global intrinsic lower bound for *all* opposite-cap pairs, including unequal longitudinal and transverse material coordinates. Actual full cap maps meet this bound at every phase. The two whole geometric end sectors, including their elliptic portions and a concave-side open collar, are included in their common prescribed rigid poses. Every pair across those two end components even satisfies nonexpansion of its original Euclidean chord. The solved union of the two complete cap/lip sheets and the two complete end components has both signed radius-.201 normal balls. Its two end regions are connected through the cap disks; the right has a fixed area grip of diameter \(>1.38\), and a true left peak lies more than \(1.37>.2D\) beyond the whole initial image. The remaining central and curved-shoulder ports are not yet filled by an isometry. In particular the all-cap estimate below is not being extended to arbitrary pairs on the missing rolls.

## A closed real section with sufficiently large planar inward reach

Use physical planar coordinates \(x,z\) and axial coordinate \(y\). Put \(S=2.30,\ \beta_*=.04,\ R_e=.74,\ e_e=10^{-4}\). On the top half section from the middle towards the right prescribe, in true arclength \(s\in[0,S]\),
\[
           q'(s)=(\cos\beta,\sin\beta),\qquad
           \beta(s)=\beta_* S_5(s/S).
\]
On the next arclength interval \(0\le v\le L_e=R_e(\pi/2+\beta_*)+e_e\), start at angle \(\beta_*\) and use angular speed \(-S_5(\min(v,L_e-v)/e_e)/R_e\), with clipped quintic \(S_5\). Its integral is exactly \(-(\pi/2+\beta_*)\), since the two ends of width \(e_e\) each lose \(e_e/2\) of full speed. Hence the final tangent is vertically down. Choose the height at \(s=S\) to be \(-\int_0^{L_e}\sin\beta(v)\,dv\), making the right tip lie at \(z=0\), and set \(x(0)=0\). Reflect in \(x=0\) and \(z=0\) to obtain the entire simple \(C^2\) closed section. The prescribed curvature tends to zero at each reflection seam; all material frames match.

For the softened circular end its vector integral differs by less than \(3e_e\) from the constant-radius turn through the same angles. Indeed the central angular portion is exactly the corresponding circle, and the two endpoint errors have norm at most \(1.5e_e\) each, comparing the length-\(e_e\) end against the lost length-\(e_e/2\) circular segment. Thus
\[
 x_{\rm tip}< S+.74(1+\sin(.04))+.0003<3.071,\qquad
 |z|<.79 .
\]
For the latter, the join height differs from \(.74\cos(.04)\) by at most .0003 and any increase before the tiny crest is at most \(L_e\sin(.04)<.049\). The whole central graph is at height \(>.69\): its decrease from the right join to the midpoint is at most \(\int_0^S\beta(s)\,ds=.046\). Its signed curvature in the planar inward normal \(j=(\sin\beta,-\cos\beta)\) is \(-\beta'\), strictly negative in the inner intervals and bounded below by \(-.04(1.875)/2.30>-.033\). All outer positive curvatures are at most \(1/.74\). The true positive-curvature end arc begins at original abscissa \(x(S)\ge 2.30\cos(.04)>2.298\) and the negative end is its reflection.

For each \(-.201\le v\le.61\), the upper/lower parallels \(q+v j\) are simple and regular and the planar normal coordinates are injective across this whole range. Their upper right derivatives are \((1-v\kappa)q'\) with positive scalar, and their abscissae increase strictly up to the tip. Their heights remain positive in the inner graph and on the short rising piece of the outer end by the displayed height bounds. After the outer crest the parallel height is strictly decreasing to zero at the tip since its tangent has negative \(z\) component. Thus the two mirror images meet only at the longitudinal tips. At fixed abscissa in the interior of a graph, the derivative of its height in \(v\) is \(-1/\cos\beta<0\). The right and left tip abscissae move inwards at unit speed. These graph comparisons prove the nesting and absence of intersections of distinct levels, including the tips.

## The true twice-turning shoulder and its initial normal radius

Take \(B=.46,\ \rho=.21,\ e=10^{-6},\ \theta=1.2\). Start radially with \(\alpha=0\). First turn by \(+\pi/2\), then by \(+\theta\), then by \(-\theta\), using on each arc of angle magnitude \(\omega\) the arclength \(\rho\omega+e\) and signed curvature \(\pm S_5(\min(v,\rho\omega+e-v)/e)/\rho\). Append a straight lip of length .006 at \(\alpha=\pi/2\). Write \(u\in[0,T]\) for the actual total radial arclength, \(p'=\cos\alpha,\ d'=\sin\alpha,\ p(0)=d(0)=0\). Let \(d_L=d(T)-.006\), \(M=B+\max p\), \(Y=B+p(T)\) and \(E=M-Y\). The cap height is \(Y\), not the outward peak \(M\).

The same elementary endpoint comparison with circular arcs bounds every vector integral's error by \(3e\). For the first arc the \(d,p\) increments are each within \(3e\) of \(\rho\). The next two arcs together have ideal axial drop \(2\rho(1-\cos\theta)\) and ideal inward increment \(2\rho\sin\theta\); their combined error is \(<6e\). Hence
\[
   .66999<M<.67001,\qquad .2677<E<.2680,\qquad
   .4019<Y<.4024,\qquad d(T)<.609 .
\]
The true upper/lower meridians of the reference are the two signs of \((q(s)+d(u)j(s),\,\sigma[B+p(u)])\). A central cylinder \((q(s),y), |y|\le B\) and both entire planar disks inside \(q+d(T)j\) at \(y=\sigma Y\) close the sphere. The whole flat lip joins its respective disk to give the planar region inside \(q+d_Lj\). All first and second derivatives join since the soft angular speeds vanish at the straight boundaries, and each signed ray has the stated exact arclength. Define \(g\) as this actual global first fundamental form. On each roll it is \((1-d\kappa)^2ds^2+du^2\); on the central band it is \(ds^2+dy^2\), and on the cap/lip it is the original Cartesian planar metric. There is no self intersection: the active radial penetration increases strictly until the disk, the two signed curved sides have distinct signs of \(y\), and the true planar parallels are nested. The usual collapsed disk/cylinder description gives a connected closed sphere.

Here are the full initial radius comparisons despite the axial reversal. For \(|h|\le r_0=.201\) the positive-sign meridional offsets have
\[
       D_h=d-h\cos\alpha,\qquad Y_h=B+p+h\sin\alpha .
\]
Their derivatives are \((1+h\alpha')(\sin\alpha,\cos\alpha)\), with strictly positive scalar. Throughout both reverse arcs \(0<\alpha<\pi\); hence \(D_h\) is strictly increasing in the curved interior and continues so along the last flat lip. At fixed \(D_h\) the derivative of \(Y_h\) in \(h\) is \(1/\sin\alpha>0\). These upper offsets do not intersect one another. For \(D_h\le r_0\) any upper point belongs to the initial quarter before its first axial maximum, since that maximum has \(D_h\ge .21-3e>r_0\) at \(\alpha=\pi/2\). Along that part \(Y_h\ge B\), so the central strokes \(D_h=-h,\ |y|\le B\) introduce no extra intersection. The lower sides are reflections and remain separated since \(Y_h\ge\min(B,Y)-r_0>0\). The actual three-dimensional normal has only \(j,e_y\) components. Projection to the \(xz\) plane therefore has unique coordinates \((s,D_h)\) through the rolls since \(-r_0\le D_h\le d(T)<.609\). At fixed \(s\) the meridional nesting just established then gives uniqueness of the signed normal representation. The cap offset disks at height \(\pm(Y+h)\) fill the inner parallel at \(d(T)\), whose boundary is precisely the end of the corresponding offset lip. Nesting of the planar parallels separates their interiors from all curved offsets at smaller penetration. Thus the entire compact reference surface has reach at least .201. Its ordinary diameter satisfies
\[
                   D\le 2\sqrt{3.071^2+.79^2+.67001^2}<6.49,
\]
since all planar projections of the inward parallels and disks lie inside the original Jordan region. In particular \(.201>.03D\).

## An all-material-pairs comparison on the two real cap sheets

There is a global length comparison with *no angular discretization*. Form \(\mathcal U:M\to\mathbb R^3\) by keeping both original planar coordinates at every point. In the central band keep \(y\). On a signed roll use the axial coordinate
\[
                   \widehat y=\sigma\left[B+\int_0^u|\cos\alpha(v)|\,dv\right],
\]
and continue it constantly across the whole corresponding cap disk. At the cap/lip and central seams this is continuous with matching first derivatives. Where \(\cos\alpha\) changes sign, \(|\cos\alpha|\) is still continuous. On each roll its two Gram columns have the same norm and inner product as those of the actual fixed reference: \(d'^2+|\cos\alpha|^2=1\), and the \(s\)-tangent remains orthogonal to \(j,e_y\). On the other charts the claim follows directly. Thus the length of the image of any piecewise \(C^1\) material path is its true material length. Its straight-line chord is a lower bound on that length, whether or not \(\mathcal U\) is globally embedded. The material distance \(d_g\) therefore bounds all chords under \(\mathcal U\).

The actual two cap/lip values of \(\widehat y\) are \(\pm(Y+2E)\): the positive meridian increases in \(y\) up to \(M\), then decreases by exactly \(E\), and is constant on the lip. For *every* opposite-sheet pair \((x,z,+),(x',z',-)\) this proves
\[
         d_g^2\ \ge\ (x-x')^2+(z-z')^2+4(Y+2E)^2 .                    \tag{1}
\]
For same-sheet pairs the identical proof gives \(d_g^2\ge(x-x')^2+(z-z')^2\). It includes arbitrary cap interior points, flat lips, both upper and lower curved-to-flat junctions, unequal angular/meridional labels, and paths winding through either end lobe. No assumption that the shortest route follows an individual material meridian, or even stays on a specified side, enters (1).

## Two-stage actual cap motion, with retained area grip and both end regions

Write a unit-speed planar graph along the original longitudinal coordinate \(x\) as \(G'(x)=(\cos h,\sin h)\) in the \(xy\) plane, extended straight outside the two support intervals. Fix its arbitrary integration constant for each phase, then register the final whole surface by the right-tail translation at that phase. Use the R856 near-linear increasing step \(S\) on \([0,1]\), the normalized integral of \(S_5(v/.02)S_5((1-v)/.02)\). Its integral denominator is .98, \(S(0)=0,S(1)=1,\ S(1-v)=1-S(v)\), \(|S'|\le1/.98\), and \(|S(v)-v|\le.021\). The last estimate follows directly on the two .02 end intervals and from \(S(v)=(v-.01)/.98\) in their complement. In each interval of length \(l=1.85\), use the shape \(P\) which rises with \(S\) over length \(d=.22\), stays at one for length \(l-2d=1.41\), and decreases symmetrically over the last .22.

On the two material intervals \([-1.85,0]\), \([0,1.85]\), set \(h=a_L P\), \(h=-a_R P\), respectively. For \(0\le t\le.45\) take \(a_L=a_R=S_5(t/.45)\); for \(.45\le t\le.9\) keep \(a_L=1\) and take \(a_R=1-S_5((t-.45)/.45)\). On the two entire cap/lip sheets define their true isometries in the original planar coordinates by
\[
                         (x,z,\sigma)\longmapsto (G(x)+\sigma Y e_y,\ z),
\]
where the last coordinate is the physical \(z\). These two maps act on the same two real disks throughout all phases and agree with the initial positions at \(t=0\). The bending support meets only concave-side rim labels, as also follows from the entire rigid-collar estimates below.

Write \(H(a)=\int\sin(aP)\,dx\) and \(D_x(a)=\int(1-\cos(aP))\,dx\) over one support interval. The relative longitudinal shortening is \(\delta=D_x(a_L)+D_x(a_R)\); the final right tail relative to the left has axial translation \(H_{\rm net}=H(a_L)-H(a_R)\). In the first stage \(H_{\rm net}=0\) for all amplitudes. In the second it is nonnegative. At the final phase,
\[
  H(1)\ge(l-d)\sin 1=1.63\sin1>1.37 .
\]
For all phases the *entire common cap graph* has axial oscillation at most \(H(1)<1.40\): along it the ordinate rises by \(H(a_L)\) then decreases by \(H(a_R)\le H(a_L)\). Indeed \(\int_0^1\sin S(v)\,dv\le1-\cos1+.021\), giving \(H(1)\le1.41\sin1+.44(1-\cos1+.021)<1.40\). Also \(D_x(1)>.708\), since \(\int_0^1(1-\cos S(v))\,dv\ge1-\sin1-.021\) and \(1.41(1-\cos1)+.44(1-\sin1-.021)>.708\).

Each cap map is the restriction of a global isometric cylinder development of the whole Cartesian plane, so any two points on the *same* sheet have Euclidean chord bounded by their original planar distance. For an opposite-sheet pair their squared physical separation at any phase is bounded by
\[
       (x-x')^2+(z-z')^2+4Y^2+4Y\,\operatorname{osc}G_y
                        \ \le\ (x-x')^2+(z-z')^2+4Y^2+4Y(1.40).
\]
This uses the actual unit-speed planar curve \(G\) and both signs of the cross term, regardless of which cap point is further along the curve. Since \(Y<.4024,\ Y+2E>.9373\), we have \(4Y^2+4Y(1.40)<2.91<3.51<4(Y+2E)^2\). Equation (1) therefore strictly bounds all these true opposite-cap chords by actual material distances with a uniform *squared-distance* margin \(>.60\). This includes the mixed angular/radial pair that eliminated R862 and all of its alternatives on the true caps. The statement compares spatial chords to intrinsic distances, as required for the necessary tests; it does not prescribe positions on the rest of the surface.

Use on all original central and rolled material with \(|q_x|\ge2.27\) the corresponding original left or right translation. This includes both complete geometric section end sectors, their elliptic portions and section inflections, with an open collar inside the central-section end. (On the middle cylinder, or where \(\alpha'\) switches sign, the curvature follows the actual new metric. The entire chosen end *section sectors* are rigid regardless of that sign.) On this material every projected original end coordinate has magnitude at least 2.27: for each actual depth \(0\le v\le d(T)\) use the monotonic parallel and the true comparison at \(q_x=2.27\), where \(j_x\ge0\) on the positive side. The mirror argument applies on the negative side. The cap sheets are already exact rigid translations at every such cap overlap, matching positions, ordered tangent frames and second jets on open sets. The right end can be held by the common registration throughout. It contains open patches around original central points with \(q_x=2.28\) on the upper and lower graph and \(y=0\), whose distance is greater than \(2(.69)=1.38>.2D\). The left rigid region contains an actual negative axial peak \(y=-M\) over the left tip label at the end of the first outward quarter. Its final registered \(y\) is \(-M-H(1)\), and \(-M\) is the minimum of the *whole* original sphere. Hence the point is farther than \(1.37>.2D\) from the entire initial image.

There is a separate all-pairs check for one arbitrary point in each of these two whole rigid end components. Let their original differences be \(X\ge4.54,\ |A|\le2M<1.341\) in \(x,y\). The new differences are \(X-\delta,A+H_{\rm net}\), with their original \(z\) difference unchanged. In the first stage \(H_{\rm net}=0\) and \(0\le\delta\le3.70(1-\cos1)<1.71\), so the resultant chord does not increase. In the second stage \(.708<\delta<1.71\) and \(0\le H_{\rm net}<1.40\). Since \(2X\delta-\delta^2\) increases on this interval,
\[
   2X\delta-\delta^2\ \ge\ 2(4.54)(.708)-(.708)^2
                 >2(1.341)(1.40)+(1.40)^2
                 \ \ge\ 2A H_{\rm net}+H_{\rm net}^2 .
\]
Thus even the original Euclidean chord bounds every final or intermediate cross-end Euclidean chord. Within each rigid end the original Euclidean chord is preserved. This proof is distinct from (1); the variation accumulated between a cap and the axial peak cannot be indiscriminately assigned to two noncap peak points.

The last-phase left cap pulse contains an open planar plateau whose normal makes angle one radian with the fixed right cap plane. In the initial sphere the only planes containing a two-dimensional open patch are normal to \(e_y\): the actual cap/lips have that direction, the meridians on the curved rolls have nonzero normal curvature on a dense open subset and the section has no open straight angular portion on the central cylinder. Thus the two final patches cannot both lie in any rigid transform of the original image. Compactness of the orthogonal group and boundedness of translations in a convergent Hausdorff matching sequence imply strictly positive quotient displacement, also for any complete extension that retains these actual cap patches.

## Full physical normal pairs on the solved cap/end union

Each cylinder has \(|h'|\le1/(.22\cdot.98)<4.64\). Its two signed offsets up to .201 have positive longitudinal derivative \((1\pm r h')\cos h\), and at any fixed longitudinal projection their signed transverse heights are strictly ordered, with derivative \(1/\cos h>0\). Hence it admits both signed radius-.201 balls. The two infinite cylinders are translates by \(2Y e_y\); their separation is at least \(2Y\cos1>.43>2(.201)\) by the common graph Lipschitz constant \(\tan1\). This pays all same-cap and cross-cap surface-normal inequalities, including the whole true flat lips.

Every point in a rigid component has original longitudinal projection at least 2.27 in magnitude. A point of either cap within the variable part of the profile has projected distance from either corresponding moved end of at least \(2.27-1.85=.42>2(.201)\), by the monotonicity of the common physical cap projection and the exact terminal translation. Opposite-tail comparisons and the two different rigid components are still farther apart, with cross-end longitudinal gap at least \(4.54-1.71\). For a cap point in the same rigid tail as a given end point the original signed radius-.201 sphere gives the bound directly in their shared rigid pose. Thus the entire compact constructed domain stays embedded with both signed surface-normal balls of radius .201 at every phase. It is connected via the two real complete cap disks, which meet both full end regions on genuine area overlaps.

## Extent and new boundary data

The new radial geometry has three true soft turns followed by its flat lip. Its actual source Gauss curvature on the curved rolls is
\[
                     K=\kappa(s)\alpha'(u)\cos\alpha(u)/(1-d(u)\kappa(s)).
\]
Consequently some interior signed regions have a different elliptic/hyperbolic classification than the R846 quarter. On the final return-to-cap arc \(\alpha'<0,\ \cos\alpha<0\) before the terminal lip, so active cap bends enter true *negative*-curvature regions where the central section is concave, and have planar rigid rim jets on the convex section ends. The middle turning arc has \(\alpha'>0,\cos\alpha<0\), so a central concave sector contains a genuine elliptic layer there. Its full two-dimensional filling has not been established. The exact Cauchy data on any terminal rim are obtained by the physical cap differential \(D\Psi(e_x)=G',\ D\Psi(e_z)=e_z\) and \(D^2\Psi(e_x,e_x)=G''\), all other Cartesian second columns zero, applied to the true material parallel and its ordered inward derivative, precisely as in R853. On either open end overlap they give the one common true rigid pose.

The new result supplies the complete true closed initial sphere and metric, both full real cap sheets, the full specified end components, genuine all-phase radius on that solved union, and simultaneous arbitrary-label cap-pair and cross-end-pair length certificates. Mixed material pairs with one point on a cap and another on a different noncap rigid end or missing moving region are not settled by those two distance certificates, although all signed normal balls between caps and included rigid ends were paid above. The remaining central material and full sign-changing rolled regions require a common isometric field and complete material-distance and physical-radius checks. No complete solution is asserted.


The reference parameterization and the moving caps and rigid end maps are implemented in `scripts/resume_20261126/r870_twice_turning_closed_reference_and_short_caps.py` using the stated material arclengths and angles. The analytic bounds above concern the continuous maps.
