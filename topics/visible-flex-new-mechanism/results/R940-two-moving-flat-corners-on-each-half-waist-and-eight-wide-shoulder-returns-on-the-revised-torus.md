# Moving flat corners and broad shoulder returns on a revised opening torus

**Proved.** The [endpoint normal obstruction](R940-an-endpoint-normal-improvement-of-the-short-chord-bound-rules-out-the-first-fixed-shoulder-filling.md) requires changing the exterior shapes. We change both ends of the motion, give the terminal tips an additional rounding radius $.20$, and retain long true straight intervals during the motion. In the resulting upper and lower corners either of two perpendicular bends can occupy a given material patch at different times. The complete corner still has the same Euclidean metric.

The [inner wall with the two square shoulders](R940-a-rigid-inner-wall-two-fixed-shoulders-and-four-full-bending-arms-with-common-distances-through-a-large-torus-opening.md) is retained at a revised height. At all eight shoulder exits the exact arms now have an initial width $1.16$ for a length $.65$ measured from the edge of the square. Over a full outer collar of height $.040$ and four through strips of width $.024$, the new triangular corners and broad exits add more than **$9.47$** units of surface area with the same exact metric. Their combined signed normal tests hold at $1.001$ for every time. Initial diameter is less than $9.994$ and one terminal opposite half-chord exceeds $6.052$ with growth greater than $3.009$. The formerly obstructing terminal chord itself has passed beyond $2(1.001)$.

These are still prescribed pieces of a torus. Eight disk interiors remain. The new portions include genuine two-dimensional excursions at both moving tips and through the upper and lower turns. The estimates below are simultaneous on the entire prescribed union.

## An arclength smoothing retaining the straight parts

Interpolate supports in the plane from the radius-$3.94$ disk clipped to $|x|\le2.024$ to the sum of the radius-$.20$ disk with the convex hull of the radius-$b$ disk and $(\pm4.834,0)$. All disks are centered at the origin. Choose $b$ to make the two perimeters equal, by
$$
 \sqrt{3.94^2-2.024^2}+3.94\arcsin(2.024/3.94)
 =
 \sqrt{4.834^2-b^2}+b\arcsin(b/4.834)+.20\pi/2 .
$$
The right side increases with derivative $\arcsin(b/4.834)$ and substitution gives $1.8482805<b<1.8482807$. Add the square $[-.015,.015]^2$ and the disk of radius $1.004$ throughout. This is the unsmoothed **outer waist** curve. Its four quarter lengths are equal and constant, by support addition or by adding the measures of length in normal angle, with the straight intervals counted at their normals.

Smooth the lifted tangent angle in arclength by even convolution of width $\nu$ with a smooth nonnegative unit integral kernel. The lift increases by $2\pi$ per period. Its convolution has the same increment and both reflection symmetries. The half-period change by $\pi$ makes the integrated unit tangent close. Center the resulting curve by the two mirrors. It is convex, with unchanged arclength and curvature between zero and $1/(1.004+.20t)$, by the same bound before convolution. The total turn is $2\pi$, and the curve is simple by monotone turning with the two mirrors. The angles depend continuously in uniform norm on time before convolution, as can also be seen from the piecewise straight and circular arcs. After convolution this is a continuous motion in every fixed spatial derivative. On any straight interval only a length $\nu$ at each end can be lost.

Remove a disk of radius $s=1.003$ by inward parallel displacement to obtain the outer core $D_t$. This is regular and convex. Indeed the new tangent factor is $1-s\kappa>0$, and its support restores the original curve by adding the disk back. The smallest original circular radius exceeds $s$ even at $t=0$. Use the earlier inner $D_i$, with the small smoothing width also tending to zero, so that its two intercepts tend to $2.026$ from above. In the limit $D_t$ contains the disk of radius $2.025$ plus $[-.015,.015]^2$. Since $D_i$ lies in the disk of radius $2.012$ plus $[-.0141,.0141]^2$, the gap is uniform. We can and do retain the radius-$2.023$ disk inside every $D_t$ after smoothing. All four flat tips retain half-width above $.014$ on the outside, and the two $x$ tips have straight half-width at least
$$
 .014+3.37(1-t)
$$
because $\sqrt{3.94^2-2.024^2}>3.38$. On an axial straight part, the waist and the core have identical transverse coordinates.

## The moving arms and two complete comparison surfaces

Use $H=2.04$, $C=2.02$, $e=.0001$, $A=c+2e$, $B=c+e$ where $c$ is the inner intercept as before. Use the moving profile, its noncompact extensions and arclength smoothing from the earlier two-shoulder construction, with the following data. The indicated $a$ is the outer core intercept in the smoothing limit. Use the actual corresponding intercept in the smoothed construction.
$$
\begin{array}{c|ccc}
 &a&h&L\\ \hline
 x&2.040+3.010t&.025+.65t&4.052\\
 y&3.956+(b+.216-3.956)t&.36&2.94
\end{array}
$$
In particular the bend begins after the rise $h$, ends at
$$
 X=a+C(1-\cos\beta),\qquad Z=h+C\sin\beta
$$
and goes back on a line to $(A,H)$, where the horizontal connection to the shoulder begins. The length equation is
$$
 h+C\beta+\sqrt{(X-A)^2+(H-Z)^2}=L. \tag{1}
$$
The whole offset return from the waist to the inner waist has length $H+2e+L+\pi s$ independently of time.

Here are checks of the changed parameters in the smoothing limit. The left side of (1) at zero is strictly below $L$ by the affine endpoint tests and convexity. For $x$ take the following upper trials for $\beta$ on the successive tenths of $[0,1]$.
$$
 1.277,\ 1.184,\ 1.089,\ .991,\ .890,\ .784,\ .671,\ .549,\ .412,\ .253 .
$$
In each tenth the trial gives $Z<2.027$ using the right endpoint, and the left side of (1) above $4.055$ using the left endpoint. These bound the whole interval by monotonicity in both $a$ and $h$. For $y$ the trial $.89$ gives $Z<1.930$, with left side above $2.952$ even at $t=1$. At $t=0$ the trial $.031$ suffices there. For both axes the derivative in $\beta$ is $C(1-\cos(\beta+\phi))>0$ up to the trial, with $\phi=\operatorname{atan2}(X-A,H-Z)$. Thus there are strictly interior roots and all strict bounds persist for small positive smoothing widths. On $x$ we will also use $\beta>.75$ up to $t=.5$, by substitution at $.5$, and $\beta>1$ up to $t=.25$, by substitution at $.25$. All decimal trigonometric tests in this note can use alternating Taylor bounds through degrees 18 and 19 on the stated angles.

Exactly as in the earlier construction, either axis alone gives a smooth isometric family on an entire complete noncompact surface. For $x$, extrude the two opposite moving profiles out to infinite transverse $y$, with the central fixed wall and perforated planar slab between them. The $y$ extension interchanges the roles of the coordinates. The common fixed portions include the inner wall, the rounded shoulders and both square annuli with outside half-side $B$. Convolve the offset meridians in unit arclength with smooth even width $\eta\ll e$, restoring (1)'s original return length by the small root adjustment proved there. The flat joining lines at $\pm B$ and all waist origins remain fixed in their arclength charts. The tube argument for these extensions uses $C>2s$, $Z<H$, the convex supporting return, the inner rolling disk and the separated joins, all verified here.

## The exact corners on the outer side

Include a complete outer waist cylinder $|u|\le.020$ using height $u$. At each $x$ tip use signed waist arclength $m$ from the tip. Enlarge the material region to
$$
 |m|\le 3,\qquad |u|\le .32-.10|m|.
$$
Denote the actual planar waist, with zero height, by $W_t(m)$, and the offset arm on this tip by $P_t(u)$ measured in signed arclength from $P_t(0)=W_t(0)$ through the outer crossing. Set
$$
 F_t(m,u)=W_t(m)+P_t(u)-P_t(0). \tag{2}
$$
If $|m|$ is in the straight interval of the waist this is the actual extruded arm. Outside that interval one has
$$
 .32-.10|m|\le .32-.10(.014+3.37(1-t))<.025+.65t=h_x(t).
$$
There $P_t$ is on the straight rise, so (2) is the actual vertical waist. The same holds on the complete base collar since $.020<\min h_x$. All these comparisons have strict room for the meridian smoothing. At least one of the two partials in (2) is a straight transverse or a vertical unit vector orthogonal to the other partial. Thus (2) gives the Euclidean metric throughout, even where the active curved direction changes with time. For example $(m,u)=(.7,.17)$ has curved arm and straight waist at $t=0$, and curved waist and straight arm at $t=1$, with both statements holding in a neighborhood.

Include the old full arms $|w|\le.012$ on both axes, where $w$ is the transverse extrusion coordinate. Formula (2) agrees with them on its overlap. From each of the eight flat shoulder joining lines also take the first $.65$ of the arm with $|w|\le.58$, in the product coordinates of the corresponding complete extension. All attachment charts agree on neighborhoods. In particular an arm crosses the vertical waist at a fixed arclength station, and reaches a fixed flat join at the other end. Together the excess area over the base collar, the old arm widths and the common fixed portion is at least
$$
 8\left(\frac{3(.30)}2-.012(.30)\right)+8(.65)(1.16-.024)>9.47 .
$$
For the first term subtract the part already counted in the through arm. The shoulder extensions are mutually disjoint and lie away from the added outer corners. The eight remaining disks are obtained by the same cyclic order of attachments between the outer belt and the square boundaries of the fixed part. Boundaries of the prescribed patches can be moved inward by arbitrarily small amounts for smooth boundary charts.

## Joint signed ball tests

We give the details of the added cross tests. First use the limiting profiles at radius $s$, referring to an interior center $P$ and an exterior center $P+2sn$ for the outward unit normal $n$ at an offset foot. All pairs in a single complete comparison surface are already covered. For the enlarged outer corners regard them either as waist or as arm points according to (2). Every waist point used in this way has $|z|\le.32$ and $|z|\le h_x(t),h_y(t)$. Every additional arm point from (2) has transverse coordinate in the **actual** straight half-width. If nonvertical, it lies on the first outward bend. Indeed $h_x<.32$ implies $t<.5$, and $(C-s)\beta>.75$ then.

For an ordinary through arm or the added outer arm points, the earlier waist-versus-arm proof applies on this transverse range. Specifically if a core point has radial coordinate at most $a$ it projects within the waist core, and otherwise compare with the core point $(a,w)$ on the actual straight interval. On the outward bend, $v=r_{\rm arm}-a$ satisfies $(2s-v)^2+(z_{\rm core}-h)^2\ge 4s^2$ by $C>2s$, and the return only decreases $v$ and increases $|z_{\rm core}|$. In the reverse order the outer center on the bend has axial coordinate at least $a+2s$ in the positive direction. The remaining corners and return use the supporting planes, since all waist interior centers now considered have height bounded by the corresponding $h$. The same tangent disk test at the inner wall and the same top plane test for the fixed exterior center against the waist interior centers hold.

For the other order at the stationary planar shoulders the larger allowed waist height requires a different estimate. Every waist exterior center has planar radius at least $2.023+2s$. Every stationary top interior center has planar radius at most $\sqrt2 B$ and height $H$ in absolute value. Thus their distance is at least
$$
 \sqrt{(2.023+2s-\sqrt2 B)^2+(H-.32)^2}>2.07.
$$

For the new broad upper exits, let $v$ be length from the flat join at $B$ and $\alpha=\pi/2-\phi$. On the circular turn the interior center remains at $(A,H)$ after the short horizontal start. Along the supporting line the length already spent on the turn is $s\alpha$. Consequently at $0\le v\le.65$ the interior center satisfies
$$
 B\le r_{\rm arm}\le A+.65,\qquad
 H-z_{\rm core}\le \max(0,v-s\alpha)\sin\alpha\le \frac{.65^2}{4s}.
$$
This uses that the supporting line has not ended. On $x$ the sloped segment itself exceeds $.65$, by the early $\beta>1$ bound through $.25$ and $a-A>.76$ after that. On $y$ write $d$ for that segment length. Then $d\sin\alpha=H-Z>.110$, giving $d+s\alpha\ge2\sqrt{.110s}>.65$. Hence a waist exterior center is at distance at least
$$
 \sqrt{(2.023+2s-\sqrt{(A+.65)^2+.58^2})^2+
 (H-.32-.65^2/(4s))^2}>2.06
$$
from each such interior center. Conversely the broad exit exterior center has height at least $H-.65^2/(4s)+2s\cos(.65/s)$ on the upper side, which vertically separates it by more than $2s$ from every waist interior center. Use reflection below.

For perpendicular arms retain the previous $c-.012>2s$ separation for two ordinary strips. If only one of them is a broad upper exit, its two centers have absolute axial coordinate at least $B$, giving separation from the narrow strip. For two broad exits the horizontal separation alone is at least $\sqrt2(B-.58)>2s$. Extra arm points from the outer corners occur only on $x$, and their exterior centers have absolute $x$ coordinate at least $a_x+2s$. Against an ordinary $y$ strip the $x$ separation alone works in both orders since the additional arm interior center also has absolute $x$ coordinate at least $a_x$. Against a broad $y$ exit the exterior center bound covers one order. For the other, the outer arm's interior center has absolute height at most $.62$, while the upper or lower broad exit's exterior center has absolute height above $3.5$. The $.62$ bound follows from $h+(C\sin((.32-h)/(C-s)))\le .62$ for $.025\le h\le.32$. All sign choices are thus covered.

These estimates give opposite-center separation at $2s$ and the ordinary signed tests by subtracting one radius. The only coincident feet are the intended overlaps. Perpendicular exits are separated in horizontal projection, and added outer arm points have absolute $x$ coordinate at least $a_x+s$. The vertical part of the waist meets an outer arm on the matching straight neighborhood or its transition, never on a different sheet. Indeed the arm has $|z|\le.32$ on its exterior side only along a vertical rise or its initial outward bend, where the radial coordinate is at least $a+s$. The upper corner after that bend has height at least $h+(C-s)\sin\beta$. For $x$ this exceeds $.32$ either by $h$ alone or by $\beta>.75$, and for $y$ one has $h=.36$. The fixed inner walls are strictly inside the waist and the stationary top parts are above it in absolute height.

At smaller radius $1.001$ all separated comparisons become strict by shrinking from $s$. The earlier uniform tangent graph proof handles nearby feet after smoothing. Its hypotheses hold because the two arm extensions have the earlier curvature bounds, the waist curvature is even smaller, and (2) and the flat joins locally use the common sheet with strict room at switches. Compactness on the bounded hard pieces then gives both signs and embedding at the stated radius for all sufficiently small fixed smoothings.

## Diameter, displacement and the former pair

Before smoothing the narrow arm core points have initial norm below $3.990$, using the two early upper trials $1.277,.031$ in $\sqrt{X^2+Z^2+.012^2}$ and convexity on the straight returns. For the broad exits use $\sqrt{(A+.65)^2+.58^2+H^2}<3.42$. The additional outer bend core points have norm at most $\sqrt{2.13^2+3^2+.62^2}<3.74$, since their angular turn is at most $.295/(C-s)$. Waist core points have norm at most $\sqrt{(3.941+\sqrt2(.015))^2+.32^2}<3.976$. The fixed shoulders also fit. Adding $s$ and choosing sufficiently small smoothings gives the diameter cap. The two terminal $x$ marks have limiting half-chord $6.053$, up from $3.043$. Thus any closed filling retaining the initial cap inherits marked displacement above $3.009>.301D_0$ and Hausdorff displacement above $1.055$ at the same time.

Finally take the earlier labels $m=1.49,z=.059,u=1.96,w=.011$, with the first now in (2) at height parameter $.059$. At $t=1$ it is still on the vertical extension. In the limiting profile
$$
 .0472197<\beta<.0472201,\quad 1.17352<\phi<1.17355,\quad
 1.1784<\theta=\arccos(b/4.834)<1.1786 .
$$
Use the earlier endpoint comparison's terminal position formulas with $R=1.204$ and the data above. The terminal chord vector lies in
$$
 (.1709,.1716)\ \times\ (-1.1383,-1.1376)\ \times\ (1.6408,1.6414),
$$
giving length above $2.003$. The same strict escape holds for sufficiently small smoothing. The previous contradiction for that individual pair therefore no longer applies. A test of all new pairs including the extended shoulders, or an actual joint filling, has not been obtained by this argument.
