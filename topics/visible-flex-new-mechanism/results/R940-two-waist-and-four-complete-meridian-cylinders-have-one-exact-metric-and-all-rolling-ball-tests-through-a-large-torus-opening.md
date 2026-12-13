# Two waist cylinders and four complete meridian cylinders through a large torus opening

**Proved, with eight disks still to fill.** The [earlier auxiliary filling](R940-four-open-common-metric-cylinders-on-a-smooth-thick-torus-leave-four-disk-fillings-and-a-transverse-length-price.md) crossed its terminal transverse shoulder in less than $3.50$, against a required length above $5.26$ from that initial image. We change both images and the intervening surfaces. The new physical transverse crossing has one fixed length greater than $6.05$. In the same construction the opening direction has another fixed length and the complete outer and inner waists have their actual fixed lengths. All six closed curves have positive-width **open isometric cylinders** which fit together at every time on one metric. The four meridian cylinders have full widths $.024$.

The image at each time is embedded. It supports both signs of the normal balls at $s=1.003$ against every other point, and the opposite ball centers at any pair of feet have distance at least $2s$. The initial diameter is below $9.966$ and the terminal marked opposite half-chord grows by more than $3.014$. Every closed completion retaining the cylinders and the same initial diameter cap inherits the marked and unmarked lower bounds below. Normal balls on a surface with boundary do not themselves supply a closed completion.

## Four flat tips in each plane section

Use precisely $E_t,f,\nu$ of the preceding construction. Thus $E_t$ interpolates the smoothed supports with $R=3.92$, clipped half-width $2.055$, terminal tip $5.07$, terminal disk radius $2.075<b<2.077$, and added disk radius $.001$. Put
$$
 D_t(l)=\{(x,y):(f(|x|-l), f(|y|-l))\in E_t\}.
$$
The coordinate reflections of $E_t$ imply monotonicity in absolute values, so this set is convex. On the positive quadrant away from the axes the boundary at level $l$ is a translate of that at zero by $(l,l)$, with straight pieces of length $l$ added on each end. Smoothness, including through the straight joins, follows by writing one coordinate as a function of the other at the tips, since the derivative of $f$ in the large coordinate equals one. At zero the set lies between $E_t$ and its sum with the square $[-\nu,\nu]^2$. Consequently
$$
 \operatorname{per}(D_t(l))=\operatorname{per}(D_t(0))+8l,\qquad
 0\le\operatorname{per}(D_t(0))-\operatorname{per}(E_t)\le8\nu .
$$
Choose $l=l_t$ so that the increase over $E_t$ is $.12$. Then $.0149\le l_t\le.015$ and the resulting family $D_t$ is smooth with constant perimeter.

Apply the same double transformation with $l=.014$ to the disk of radius $.004$, then add the radius-$2.008$ disk by Minkowski sum to obtain the inner body $D_i$. It has a tangent interior disk of radius $2.008$ at each boundary point. With $\gamma\in(0,\nu)$ the constant in $f(v)=v-\gamma$ for $v\ge\nu$, the intercept in **either** axis is
$$
 c=2.008+.004+.014+\gamma\in(2.026,2.0261).
$$
Its flat intervals have half-width at least $.014$. The inner body lies in the disk of radius $2.012+\sqrt2(.0141)<2.032$, and $D_t$ contains the radius-$2.056$ disk. Denote the outer $x,y$ intercepts by $a_t,b_t$. Each equals the corresponding $E_t$ intercept plus $l_t+\gamma$. The previous support estimates imply
$$
 a_1-a_0>3.014,\quad a_1>5.085,\quad
 3.9358<b_0<3.9362,\quad 2.090<b_1<2.094 .
$$
For the lower bound on $b_0$ one may use $3.92\cos(\nu)+.001+.0149>3.9358$, taking the original positive $y$ tip. The two untransformed intercepts are affine in time.

## Two separate height functions with the same collars

Use
$$
 H_x(t)=.12+\frac{a_1-a_t}{2},\qquad
 H_y(t)=.50+\frac{b_0-b_t}{2}.
$$
Both are greater than $.11$ by the affine intercepts before the addition and the $.0001$ range of $l_t$. The spatial core used for a particular axis has planar outlines $D_t,D_i$ and height $H$ equal to that axis's height. Specifically it is given by
$$
 M(d_t(p),|z|-H)\le0,\qquad M(-d_i(p),|z|-H)\le0,
$$
where $d_t,d_i$ are signed distances, negative in the respective planar bodies, and $M$ is the previous smooth maximum with a fixed sufficiently small rounding width $\eta\le10^{-4}$. There is **no spherical cutoff** on either auxiliary core. The same supporting-disk argument gives reach at least $2.008$ for each solid: the outer constraint is convex, and in the inner transition the supporting disk gives the signed normal inequality with that radius, as proved in the earlier construction. Smoothness follows from the regular signed distances in small common collars and the positive gap of the outlines. In particular both full auxiliary offsets by $s=1.003$ have reach at least $s$.

From the $H_x$ offset take the two full $x$-meridian strips at transverse coordinate $|y|<.012$ on their respective sides. From the $H_y$ offset take the two full $y$-meridian strips with $|x|<.012$. These are exact Cartesian products: at each tip the two straight reaches have common half-width at least $.014$, so the active signed distance functions are affine in the radial coordinate in the rounding regions. The portions of the planar tops between these regions are also products. In taking the offsets of these strips the normals have no component along the transverse interval. This prescription selects the intended strips without requiring a unique cross-section of the entire auxiliary body by a strip coordinate.

Take the two complete waist cylinders with $|z|<.10$ common to **both** auxiliary offsets. They have constant lengths by the outer perimeter constraint and the fixed inner body. The upper meridian arcs between the waist circles have lengths
$$
 2H_x(t)+a_t-c+c_M+\pi s,\qquad
 2H_y(t)+b_t-c+c_M+\pi s,
$$
where $-4\eta\le c_M\le0$ is the same pair of rounded corner length changes. Indeed each right-angle rounding replaces two segments of length $\eta$ by a monotone convex arc. The two displayed lengths are constant by construction. The second exceeds
$1+3.9358-2.0261-.0004+\pi(1.003)>6.05$.
These same returns apply below by reflection.

Use meridian arclength and the straight transverse coordinate on each of the four strips. Use planar arclength and physical height on both waist cylinders. Every overlap is flat, and the origins at the axis crossings have constant transition distances. On the outer waist this follows from the two mirrors and constant perimeter, which fix all four quarter lengths. This gives one material surface with its Euclidean metric on every chart, continuous and smooth in the motion parameter. The union of narrower closed strips and collars has eight complementary disks in the natural topological torus. Each of the two annuli remaining after removing the collars is divided by four connecting strips in the same cyclic order on both boundary components.

## All cross orders

Every pair except one strip from each axis already belongs to a common auxiliary closed surface. For the remaining pairs put $\delta=.012$. The center $P-sN$ of the interior ball of any $x$ strip is on its original rounded core rectangle. Its absolute $x$ coordinate is at least $c$. All bare $x$ strip points thus have absolute $x$ coordinate at least $c-s$. Every bare point and both signed ball centers of any $y$ strip have absolute $x$ coordinate below $\delta$. As $c-\delta>2s$, this proves strict interior-center versus exterior-center separation, and bare $x$-foot versus either $y$ center separation above $s$. The reversed orders use the $y$ coordinate. Bare points of different axes cannot coincide. These arguments also bound every normal segment of length less than $s$ on the $x$ side away from any such segment on the $y$ side, using the $x$ coordinate. This proves embedding of the combined pieces and accounts for the normal tests on their entire widths.

## Diameter and opening

At time zero the absolute radii of the two meridian core rectangles are bounded by $\sqrt{a_0^2+.012^2+H_x(0)^2}$ and $\sqrt{b_0^2+.012^2+.50^2}$, both below $3.98$. Their offsets therefore stay inside the ball of radius $4.983$. The waist core radii are at most $3.921+\sqrt2(.0151)$ with $|z|<.10$, leaving the same bound after offset. This gives the stated diameter. The terminal opposite $x$ chord has half-length $a_1+s>6.088$, and its increase is $a_1-a_0>3.014$. Thus any completion keeping that initial cap has $\delta_{\rm mat}>.3024D_0$ and $\delta_{\rm E}>1.105>.1108D_0$ by both chord and diameter witnesses at this same time.

The two auxiliary offsets supply pair estimates on overlapping subsets. Neither auxiliary alone has the newly prescribed six cylinders. A common closed filling must match the new disk boundaries and their spatial jets, impose the same metric in all eight interiors, keep the initial cap and all rolling tests, and support fixed-input refinement. In particular any short free disk path between hard points would need to be compatible with their positions at all times. The increased transverse meridian length pays one necessary return and does not test every such path.
