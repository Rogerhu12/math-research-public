# Two isometric corridors on a tall closed moving U

**Proved.** A smooth closed sphere has a smooth motion with
$$
 D_0<5.20,\quad \operatorname{reach}>.53,\quad
 \delta_{\rm mat}>1.61,\quad \delta_{\rm E}>.10 .
$$
One common metric is realized exactly on a connected annulus containing both full rigid end caps, whole cylindrical collars and **two** positive-width passages all the way between them. One passage changes its negative Gaussian curvature shape operator on an open set while keeping the intrinsic metric. The other is flat. Together they surround two remaining disks interchanged by one fixed spatial reflection. The motion preserves the material area form everywhere, enclosed volume, total signed mean curvature and the intrinsic distance of the two actual poles. A fixed-metric completion needs only one of the reflected disks. We do not establish its existence. The disks used here for the geometric and integral bounds have metric error.

The [sliding elbows](R940-sliding-two-fixed-bends-in-a-closed-thick-U-shaped-sphere-keeps-the-pole-distance-the-area-form-and-one-whole-Gram-component-exact.md) suggest the common longitudinal labels. The ordinary round section has too little transverse length for simultaneous hard inner and outer data. We change the section, the elbows, the collars and the metric across the hard passages. The limiting dimensions below are also useful for intrinsic distance tests.

## A fixed spatial scale and a smooth reference motion

Take
$$
 B=1.10,\quad b=.55,\quad H=1.34,\quad A=.045,\quad F=3.225,\quad
 L=2A+F+\pi B .
$$
In the $xz$ plane use the arclength $s\in[0,L]$ of the axis. Write $h=Ft$ and $\ell=A+(F-h)/2$. The limiting axis has a downward leg of length $\ell$, a quarter turn of radius $B$, a straight length $h$, another quarter turn of radius $B$, and an upward leg of length $\ell$. The middle bar lies on $z=0$, centered at zero. Write $T$ for the unit tangent, $N$ for its left normal in the plane, $W=e_y$, $C$ for the axis, $\kappa$ for its nonnegative curvature and $\alpha(s)=\int_0^s\kappa$. Use the reflection exchanging its halves.

For actual axes convolve the curvature on the line with a smooth even nonnegative mollifier of very short support and take a convex combination, with a small positive weight, with a fixed smooth symmetric density of integral $\pi$ on $[0,L]$. Use one vanishing near the endpoints and strictly positive on $[.005,L-.005]$. This gives exact turning $\pi$, smooth dependence even when the two quarter turns meet, and common end intervals of length $.04$ up to rigid motion. We may ensure $\kappa<.911$. All limits here are uniform in time. Reflection preserves equality of the two end heights.

Start with a round tube of radius $b_*$ tending to $b$. To be explicit, for a small $\sigma>0$ let $\phi(0)=0$ and $\phi'(v)=S(v/\sigma)/b$, where $S$ is a smooth step from 0 to 1 flat at both ends with $S(u)+S(1-u)=1$ on $[0,1]$. Use $v_c=\pi b/2+\sigma/2$ and revolve the radial and axial pair
$$
 f(v)=\int_v^{v_c}\sin\phi(w)\,dw,\qquad z'(v)=\cos\phi(v),\quad z(0)=0 .
$$
Then $b_*=f(0)$, $f\ge b\cos\phi$ and the cap is exactly spherical near its pole. This gives a smooth join to the straight end. Both normal curvatures in magnitude are at most $1/b$ on the cap. On the tube they are bounded by $\max(1/b_*,\kappa/(1-b_*\kappa))$. The ordinary tube has normal radius $>.54$ for small smoothing. Indeed the full extended axis with straight end continuations has reach at least $1/.911$ by the convex parallel argument of the linked construction, taking the finite continuations long enough for the offset caps. The endpoint separation is greater than twice $1/.911$ for small smoothing. Every normal offset of size through $.54$ uses radii below this axis reach, and each cap offset is still strictly increasing in its axial parameter before the pole. At fixed axial coordinate the radius increases strictly with outward offset, by differentiation. These are the same one-sheet normal coordinates as for the round sliding elbows.

## Creating height without a loss of normal radius

Stretch the single ambient coordinate $y$ by an odd increasing smooth function $P$ which is $y+H$ for $y\ge\eta$, with $\eta$ small. To keep full curvature control put $p=P'$ and choose
$$
 p^{-2}=1-(1-\Lambda^{-2})\chi(|y|),\qquad
 0\le\chi\le1,\qquad |y\chi'(y)|\le\varepsilon .
$$
The cutoff is nonincreasing, one near zero and zero past $\eta$. It is obtained by a long transition on the logarithmic scale. Choose $\Lambda>1$ to have $\int_0^\eta(p-1)=H$ by continuity and the nonzero central plateau. Thus $p\ge1$ and $|y p'/p|\le\varepsilon p^2/2$.

On the old tube or cap its unit normal $n$ has $|n_y|\le |y|/b$. For an old tangent $V$ the new squared length and signed second form, with the convention of pairing second derivatives with the normal, are
$$
 |V|^2+(p^2-1)V_y^2,\qquad
 \frac{{\rm II}(V,V)+n_y(p'/p)V_y^2}
      {\sqrt{1-(1-p^{-2})n_y^2}} .
$$
Hence all absolute curvatures can be kept strictly below $1.85$. The limit at fixed smooth round geometry consists of the two half surfaces translated to $\pm H$ and their common planar profile extruded vertically between them. It has injective normal coordinates through $.54$. Indeed the upper half offsets stay in $y\ge H$, strictly above except at their boundary, by $|n_y|\le |y|/b$. The same holds below. Offsets on the vertical faces are the original offsets of the plane profile, translated to each level. They agree on the common edges.

For clarity on uniformity, the stretched surfaces converge to this extrusion in $C^1$ as local graphs. Near the middle one can use the new $y$ as a coordinate with inverse derivative bounded by one. The old plane coordinates have $y$-derivatives $O(|y|)$ there by reflection and their other derivatives converge uniformly. This proves convergence including at the two joins. The limit has no distant obstruction to a normal radius $.535$, by compact injectivity of the larger offset tube. On a small uniform neighborhood of the diagonal the curvature bound proves the two-point normal inequality with radius greater than $.535$. For a shortest surface arc of length $d$ its normal displacement at the start is bounded by $1.85d^2/2$ and chord length is $d(1-O(d^2))$ by integrating its tangent. The local graphs ensure uniformly small $d$ for nearby pairs. This also explains the later use of $C^1$ convergence with a strict curvature margin.

In the ideal initial model the axis diameter is at most $B+\sqrt{B^2+(A+F/2)^2}$, by comparing two elbow points, two leg points and one of each. Extrusion adds the perpendicular interval $[-H,H]$, and the remaining round offset costs $2b$ in diameter. Therefore
$$
 D_0\le\sqrt{(B+\sqrt{B^2+(A+F/2)^2})^2+4H^2}+2b+o(1)<5.20 .
$$
At the two aligned poles the separation increases by $F+o(1)$ and ends at $2B+F+o(1)>5.40$. These yield both stated displacement bounds, including after reflections.

The new transverse profile on the side has fixed arclength coordinate $v$ and coordinates $(a(v),d(v))$ in the $(N,W)$ plane. Its embedding is $C+aN+dW$, with metric
$$
 (1-a\kappa)^2ds^2+dv^2.
$$
All total areas, volumes and integrals of signed mean curvature are constant before the following surgeries. Indeed the side area factor is $1-a\kappa$, the filled-section volume factor is the same, the transverse principal curvature depends only on the fixed profile, and the longitudinal curvature times the area factor is proportional to $\kappa$ with a coefficient from the profile. Integrating uses only $L$ and total turn $\pi$. The two end regions move rigidly.

## Two true passages and a calibrated pole distance

On the inner plane curve take $x=s-b_*\alpha(s)$. Its length is $L-\pi b_*$, its tangent is $T$, its curvature is
$$
 k_t(x)=\kappa_t(s)/(1-b_*\kappa_t(s)),
$$
and its initial transverse direction is $W$. On a compact subinterval starting in the common left end and ending in the common right end, choose the endpoints in the region of strictly positive axis curvature and well before the varying data. For instance work from the stations $.01$ and $L-.01$ with endpoint neighborhoods. Use a smooth common function $j(x)>0$ bounded by every $k_t(x)$, equal to them on shorter end neighborhoods. This is possible using a positive constant smaller than the uniform minimum and cutoffs in the common regions.

Take $v$ signed arclength from this inner curve on the transverse profile. There
$$
 a(0)=b_*,\quad a'(0)=0,\quad a''(0)=-q_0<0,\qquad d'(0)=1 .
$$
The small curvature $q_0$ is positive for every finite stretch. Prescribe the **same** metric at all phases,
$$
 dv^2+J(x,v)^2dx^2,\qquad J=1+(b_*-a(v))j(x).
$$
It has $K=-J_{vv}/J<0$ on a sufficiently small strip. Prescribe the actual plane curve with frame $T,W,N$ and second form entries $k_t,0$ in the first row. The other diagonal entry equals $-q_0j/k_t$ on the central line. The negatively curved Cauchy construction of [the full-time attachment](R940-exact-full-time-attachment-on-arbitrarily-many-open-arcs-of-one-negative-annulus.md) gives a smooth isometric immersion $Y_t$ on a uniform positive width. In these coordinates the two Gauss–Codazzi speeds are $(M\pm\sqrt{-K\det g})/L_{11}$ for the first row $(L_{11},M)$ of the covariant second form. Here $L_{11}=k_t>0$ uniformly at the data. Compactness supplies a common strip without any smallness assumption on the change of the central data. Uniqueness gives reflection in $y=0$ and agreement with the original surface on shorter end neighborhoods, since there $J$ is the actual tube factor in $x$. Curvature varies on the central line at interior stations, so the new common metric has genuinely different normal forms.

On the outer plane curve take $z=s+b_*\alpha(s)$, $v$ now signed from that curve. Over the central part replace the profile by its tangent, giving exactly $P_t(z)+vW$, where $P_t=C-b_*N$. This is a flat isometric passage. At the ends taper this replacement in $s$ strictly inside the common rigid regions, still where $\kappa$ is positive. Use a smooth cutoff equal to one between $.02$ and $L-.02$ and zero outside $(.01,L-.01)$. The two caps and both complete side collars through $.025$ from their ends are common rigid material, including the parts of the passages in them.

In each passage multiply the displacement from the old surface by an even smooth transverse cutoff equal to one near zero and supported in a sufficiently small interval. Require $|v\chi'|+|v^2\chi''|$ arbitrarily small by logarithmic cutoff. The two maps being joined agree to first order on the central line. Consequently the second derivatives stay arbitrarily close to a convex interpolation of their central values, using the product rule and the $O(v^2)$ position difference. Their norms there in the second form are bounded by $\max(k_t,q_0)$ on the inside and the old curvature bound outside. The changes are small in $C^1$. The preceding near and far argument keeps the normal radius strictly greater than $.53$.

There is a genuine calibration through the changed region. On the entire side use $x=s-b_*\alpha(s)$, extended constantly to the caps. The old gradient norm was at most one. Across the inner splice, writing $Q=(1-\chi)q_0+\chi q_0j/k_t$, the position is
$$
 C+b_*N+vW-\tfrac12 Q N v^2+O(v^3).
$$
The remainder estimates persist for $x$ derivatives and lose at most one power for a $v$ derivative. Thus $g_{xx}=1+k_t Qv^2+O(v^3)$, $g_{xv}=O(v^2)$, $g_{vv}=1+O(v^2)$. Since $k_tQ$ has a positive minimum on the modified interval, $|dx|\le1$. At the outer modification strict slack was available throughout its support. A path from pole to pole pays at least $v_c$ in each end cap by the unstretched radial coordinate, since stretching does not shorten. It pays at least $L-\pi b_*$ on the side. The entire inner plane path attains their sum.

## Keeping all three integrals and the area form

The surgeries can be made arbitrarily small in all three integrals by shrinking their supports. We give details ensuring that the available corrections are independent. Before the surgeries one may make a fixed tiny normal perturbation at a station between $.03$ and $.038$ from the left end, in a round part of the profile away from the height stretch and both passages, and its mirror. These stations have the same strictly positive curvature at all times. Keep the value and first jet zero at the chosen point but change the transverse curvature there by a small nonzero amount. Keep the mixed and longitudinal entries unchanged. Both the calibration and the reach have strict slack on this support. This perturbation moves rigidly at all phases and adds the same corrections to the three integrals.

With principal curvatures in the outward sphere-positive convention, the round part satisfies $K=(2\mathcal H-1/b_*)/b_*$ with $\mathcal H$ the mean curvature. Choose two untouched nearby points with distinct longitudinal curvatures by choosing different angles. The changed point is off the line since its longitudinal curvature differs from $1/b_*$. Thus the vectors $(1,2\mathcal H,K)$ at the three points are independent. Small smooth normal bumps of integral one near them, paired with their mirrors, have nonsingular differential for volume, area and integrated mean curvature. Indeed for outward speed $f$ the three first variations are the integrals of $f$, $2\mathcal H f$ and $Kf$ respectively. The last follows by integrating $-\Delta f/2+(2\mathcal H^2-|{\rm II}|^2/2)f$. The implicit function theorem therefore restores the same three values at all times by uniformly small smooth coefficients after the surgeries. Their supports are away from the designated rigid collars and passages. All strict margins and the calibration persist. One can take the fixed preliminary perturbation as small as desired before choosing the passage widths.

For material labels on the side, choose a smooth function $\widehat a(v)$ equal to $b_*$ near the inner seam and $-b_*$ near the outer seam with $|\widehat a|\le b_*$, reflection symmetric. Use
$$
 s_t-\widehat a(v)\alpha_t(s_t)=s-\widehat a(v)\alpha_0(s).
$$
It is a smooth registration fixing the rigid ends and realizing the exact labels of both passages. Use the fixed cap labels. The full common region contains a narrower closed annulus around the plane profile and both whole caps. The two open complements are disks. The area density difference in each is supported in its interior and has integral zero by reflection and total area.

In the two side coordinates use an interior rectangle containing the support, after choosing the common annulus with narrow constant strip widths and the end collars as above. For a compactly supported difference $f$ of integral zero put $m(v)=\int f(s,v)\,ds$ and choose a smooth interior bump $\rho(s)$ of integral one. A compactly supported vector density with divergence $f$ has components
$$
 \int_{-\infty}^s[f(w,v)-\rho(w)m(v)]\,dw,\qquad
 \rho(s)\int_{-\infty}^v m(w)\,dw .
$$
Take the difference to be initial minus current density, divide the vector density by their positive linear interpolation and flow in interpolation time. Differentiating the pulled-back density proves exact material area. Reflect this adjustment onto the other disk. It fixes a neighborhood of the entire prescribed region. This completes the claimed construction.

## A single scalar disk problem for a further completion

Take a slightly smaller closed upper free disk $D$ in the sense of trimming an already prescribed collar from its boundary, retaining the common data on a neighborhood of its new boundary. Equivalently use a side rectangle from a station inside each rigid collar and from one narrow passage to the other, rounding the corners inside the prescribed material. At every phase one can use a projection direction $U_t$ with strictly positive normal component on this entire compact disk. Indeed near the inner splice the outward normal has strictly positive $W$ component for $v>0$ small. This follows from the positive $Q$ expansion and the cutoff derivative chosen smaller than the minimum curvature margin. At the outer profile the corresponding sign is nonnegative, since the new flat face cuts out the center and the old radial increment grows monotonically away from it. More explicitly the resulting radial increment is the old nonnegative increasing increment multiplied by $1-\chi(v)\zeta(s)$ with $\chi$ nonincreasing on $v>0$ and $0\le\zeta\le1$. On the outer flat part the normal is $-N(s)$ and the axis turn between the chosen end stations is strictly less than $\pi$. Thus $U_t$ may be the normalization of $W-\epsilon N(L/2)$ for small positive $\epsilon$, uniformly by compactness. The other bumps are in regions of strict positivity.

For the actual initial metric $g$ the question of exact immersion of this one disk with positive projection and prescribed collar reduces to a single height $h_t$ agreeing with $X_t\cdot U_t$ throughout the collar and satisfying
$$
 |dh_t|_g<1,\qquad
 \det(\nabla^2_g h_t)=K_g\det(g)(1-|dh_t|_g^2).
$$
Indeed the latter equation is flatness of $g-dh_t^2$ by the graph curvature identity. A parallel orthonormal coframe of this positive flat metric integrates globally on the disk. Its placement on the connected collar fixes it uniquely. Adding the height recovers the immersion with the full prescribed open data. Smooth dependence follows by frame integration, and the lower disk is its reflection. For the original problem the height family would also have to give global embedding and the two-sided normal radius. The present upper disks are physical witnesses to the geometric margins and the projection sign, with the common metric still unpaid in their interiors.
