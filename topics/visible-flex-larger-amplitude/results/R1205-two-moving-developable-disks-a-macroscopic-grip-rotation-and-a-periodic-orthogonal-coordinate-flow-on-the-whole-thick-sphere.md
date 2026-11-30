# R1205. Two complete moving developable disks, a macroscopic grip rotation, and a periodic orthogonal coordinate flow on the whole thick sphere

2026-11-30 UTC. We change both prescribed disk shapes together. The new example has two intrinsically flat disks, bent through a finite angle on their common marked grip, a closed curved wall, and a single frozen initial metric. Its grip, held displacement, full Euclidean quotient and normal tube are measured on the same sphere:
$$
D_0<2.29,\qquad \inf_t\operatorname{reach}F_t(M)\ge .230,\qquad
\operatorname{diam}F_0(H)\ge .476,\qquad d_H(F_0(M),F_1(M))>.474,\qquad \delta_E>0 .
$$
We give two markings of this family with the same physical images. The second is a genuine time-dependent diffeomorphism of each complete closed meridian. Its transformed metric is diagonal on the entire active body, including both disks. We give both remaining coefficients, the ordinary operator norm relative to the initial metric, and a true two-phase lower estimate for this specific field. The construction does not yet give a fixed-metric convergent solution.

## 1. The signed-ball obstruction for the translated lower half in R1203

Take any ordinate in the common positive affine tail of both R1203 disks, for example $.5$, and consider the same positive $x$ side. In the held frame the original lower-side midpoint has first coordinate $Z_{90}(.417)+.58$, exterior normal $e_x$, and signed height $-.58+.55=-.03$ up to the common registration translation. At the corresponding upper lip the first coordinate is $Z_{180}(.417)$, its outward normal is $e_z$, and its height differs from that registered midpoint height by $.03$. The two planar coordinates along the straight tail agree, since both disks use the same positive-tail primitive. The lower half and these upper lip jets are the actual prescriptions in R1203 Section 3.

For any closed embedded oriented surface of reach at least $r$, its inward open tangent ball of radius $r$ and its outward open tangent ball of radius $r$ have disjoint interiors, also when they are based at different points. Each lies in the indicated component of the complement by the signed normal tube for smaller radii, and passage to $r$ gives the open-ball statement. Here their centers must consequently satisfy
$$
 (.58-r+Z_{90}(.417)-Z_{180}(.417))^2+(r+.03)^2\ge4r^2 .
$$
The difference of the two $Z$ values is less than $.001$ by the formulas and taper bounds in R1199. At $r=.222$ the left hand side is at most $.359^2+.252^2<4(.222)^2$. On the original body the two diagonally opposite midpoint corner labels with outward normals $\pm(1,1)/\sqrt2$ have first-coordinate separation at least $.828+2(.58)/\sqrt2-.001>1.647$. Their second-coordinate separation is at least $\cos(.204)(.980+2(.58)/\sqrt2)>1.762$: the lower-tail parallel offset in that coordinate points further out, and the upper-tail offset has zero such component. The two $\Omega$ corner ordinates used here are within their $.003$ squares. Hence $D_0>2.39$. The strict failure of the signed-ball test at $.222<.1D_0$ rules out the specified translated lower half and upper terminal cap pose at the requested thickness, even if the upper wall is freely replaced and the metric constraint on it is dropped. The R1203 proof only claimed some positive tube for this prescription.

## 2. A new pair of caps whose angular curvature signs stay compatible

All lengths below are new. Material time ranges over $0\le t\le1$. Set
$$
 h=.27,\quad W=.245,\quad - .23\le y\le1.44,\quad
 \beta=.205,\quad k=3.9,\quad w=\beta/k,\quad d_*=.051,\quad d=d_*(1-2t),\quad b=.225,\quad e=.00025 .
$$
For the moment define a compact nonnegative piecewise linear angular excursion $P_0$. It rises with slope $k$ from 0 to $2\beta$ on $[-w,w]$, stays there to $b-w$, falls with slope $-k$ on $[b-w,b+w]$, and is zero elsewhere. Convolve it with a nonnegative symmetric $C^\infty$ mollifier of mass one supported on $[-e,e]$, giving $P$. In particular $P(v)=\beta+kv$ on $|v|\le w-e$. Choose a fixed smooth base angle $\theta_b$ equal to $-\beta$ on $[-.12,.345]$, zero to the left of $-.20$ and to the right of $.425$. On each intervening interval use a monotone transition of total angle $\beta$ with maximum speed below $3.9$. One explicit choice compresses the integration of the uniform density into the middle $.0798$ of the length $.08$ interval, convolves its derivative with the same radius $.00005$ mollifier, and rescales its mass to $\beta$. Reflection gives the right transition. Put
$$
 \theta_d(y)=\theta_b(y)+P(y-d),\quad p_d=\sin\theta_d,\quad
 X_d(y)=y+\int_{-\infty}^y(\cos\theta_d(v)-1)\,dv,\quad
 Z_d(y)=\int_{-\infty}^y\sin\theta_d(v)\,dv .
 \tag{1}
$$
Then $\Gamma_d=(X_d,Z_d)$ is unit speed, $|\theta_d|\le\beta,\ |\theta'_d|\le3.9$, $X'_d> .979$. Each outer tail is horizontal. Both vector primitives on the right tail are independent of time: the moving excursion stays strictly inside the interval where the base is constant, so each integrand difference from its base value is a translated compact function. The left side is unchanged as well. The direction changes of the rising packet have their union in $[-.104,.104]$; those of its falling packet are confined to $[.121,.329]$. The two stationary transitions are outside both. Thus at a given real material ordinate the curvature of the cap directrix cannot be positive in one phase and negative in another. There are genuine open intervals where it vanishes; no noncharacteristic continuation through those intervals is used.

The two complete disks will be $(x,\Gamma_d(y))$ and $(x,\Gamma_d(y)-2h e_z)$, in the last planar factor coordinates $Y,Z$. Both have the Euclidean first form at every material label and phase. At their moving portions they are generalized cylinders. In particular the grip lies in an open intrinsically flat surface at every phase. Each isometric disk still has an open collar before reaching the active side turn in its transverse parameter; its first form here does not prescribe the transverse curvature of a new wall. We check the neighboring wall signs below.

## 3. The complete carrier, both returns, and genuine seams

Use the rectangle $[-W,W]\times[-.23,1.44]$, rounding its four corners *inside* their $.003$ squares by the smooth convex turn of R1199 Section 1. The whole interval $[-.20,.425]$ is on the two straight $x$-sides; every other part of the boundary and its exterior normal rays lie in the constant affine tails of (1). The initial carrier has top plane $z=0$, floor plane $z=-2h$, and the two rounded normal quarters over this footprint. Here and below $z$ denotes height on the carrier, distinct from the physical $Z$ coordinate.

We specify a smooth quarter to remove all other geometric singular curves. In the R1199 normalized angle clock $B$ with trapezoidal derivative of integral one and ramp widths $1/40$, first compress that derivative to $[\epsilon,1-\epsilon]$ by an affine change preserving its mass, $\epsilon=10^{-5}$. Convolve with the even smooth normalized kernel of radius $\epsilon/2$. Call the resulting cumulative $\widetilde B$. On a quarter of length $L$, use $\gamma(u)=(\pi/2)\widetilde B(u/L)$ and
$$
 q'=\cos\gamma,\qquad z'=-\sin\gamma,\qquad q(0)=z(0)=0.
$$
Choose $L$ by $q(L)=-z(L)=h$ (the equality follows by reflection of the normalized derivative). Reflect the upper quarter about $z=-h$ to obtain the same outward horizontal offset and the full lower return. Both planar joins, and the reflected equator, are smooth. The angular speed is nonnegative, bounded by $1.023/h<3.790$. To check the numerical constants, the normalized angle has changed by at most $(\pi/2)\,3\epsilon/(1-1/40)<.000049$ from the R1199 angle. Each quarter integral at length $.18$ changes by less than $.000009$. The R1199 bounds $.1139403461<q_{\rm old}(.18)<.11402823674$ and maximum center distance $.115015$ consequently give
$$
 .425<L<.428,\qquad
 \sup_u\sqrt{q(u)^2+(z(u)+h)^2}<1.011h,\qquad
 K_m:=\max|\gamma'|<3.790 .
 \tag{2}
$$
For the upper angular curvature use $\sin\gamma/q\le K_m$, following by integrating $(\sin\gamma)'=\gamma'\cos\gamma$; adding the radius of curvature of the convex footprint in the denominator only decreases this bound. Reflection gives the same upper estimates on the absolute curvatures of the lower quarter. These are convex quarters and flat caps with the edge joins smooth.

Set the actual spatial map over the whole carrier to
$$
 (x,y,z)\longmapsto (x,X_d(y),z+Z_d(y)).                         \tag{3}
$$
The map is an ambient diffeomorphism. Thus every phase gives a smooth closed embedded sphere and the family is smooth in time with its first two space derivatives. In the two straight stationary-tail portions, put three upward marks on the bottom at material coordinates $(0,.60),(.07,.75),(-.09,.93)$ with radii $.004,.006,.008$, respectively. They have heights $10^{-9}(1-|v|^2/r_j^2)^3_+$ in the unchanged horizontal tail, with the center coordinates here measured in the material plane. The chart is $C^2$ and the third normal derivative jumps precisely on its marked circle. The three supports are disjoint. Their first/second derivatives match the bottom, and the Hessian norm is below $.01$. They do not change either disk's assertion away from these explicitly fixed marked floor neighborhoods; the floor there realizes its own initial metric at every phase. The three points and heights are the same actual positions up to the common fixed right-tail translation. The upper disk has no marks.

There is one closed arclength coordinate $u$ on the entire $xz$ section throughout each straight product interval. Write its entire simple convex perimeter as $C(u)=(C_x,C_z)$, traversing both horizontal cap segments and both pairs of quarters. The physical field there is
$$
 F_t(u,y)=\big(C_x(u),X_d(y),C_z(u)+Z_d(y)\big),\qquad |C'|=1 .       \tag{4}
$$
It is the one position function (3), not a separate construction here. The signs of the Gauss curvature on its curved portions follow from the diagonal second form in $(u,y)$: the two normal projections have factors $\kappa_m(u)$ with its orientation sign and $\theta'_d(y)$ with its fixed side sign. More explicitly their product times the metric factor has the sign of $\det(C',C'')$ times the vertical component of the transverse normal and the cap circular curvature; equivalently the sign away from zeros is that of $C'_x(u)\det(C',C'')\theta'_d(y)$. Here the additional factor $C'_x$ is the projection in the angular second entry; it changes sign between the upper and lower halves. All other factors are positive. Thus the material positive and negative shoulder components do not exchange signs merely because the packet is translated in this prescription. This statement uses the two angular windows in Section 2; it makes no assertion of exact continuation from the grip through a characteristic seam.

## 4. Both normal signs and every pair of charts

Use $Y=X_d(y)$ as the physical independent horizontal ordinate. As an image, (3) is the vertical shear by the smooth graph $f_d(Y)=Z_d(X_d^{-1}(Y))$ of the carrier expressed in $(x,Y,z)$. In the active region the cross section is exactly the whole same $C$ regardless of $Y$; the re-scaling of the horizontal ordinate changes no point on that section. Outside this region the shear is constant and the map on the inactive carrier is a translation in each of the two tails. Globally the horizontal image of the footprint is time-independent. We have
$$
 |f'_d|\le\tan(.205)<.209,\qquad
 |f''_d|\le 3.9/\cos^3(.205)<4.17 .
$$
The smooth unmarked carrier is convex, with curvature at most $3.790$. Its interior signed balls of radius $1/3.790$ follow directly by continuing its convex meridian normals: a tangent interior ball in the $xz$ meridian is contained by the curvature bound of that planar convex perimeter, and the outside horizontal normal neighborhoods of the convex footprint are one-to-one. Equivalently, its upper and lower offsets continue as positive-Jacobian normal graphs up to that radius: the upper radial derivative for signed offset $v$ is $\cos\gamma(1+v\gamma')$, the other principal factor is $1+v\sin\gamma/(\rho_\Omega+q)$, both positive, and the reflected lower half fills the complementary height interval. The upper and lower planes and their inside parallel planes cap the exterior-normal charts; the two heights stay separated as $2h>2/3.790$. Convexity makes the exterior offsets embedded. These same facts hold on either passive tail after translating the footprint ordinate by its true constant $X_d(y)-y$ there. The support and straight side gap are wider than the $\epsilon$ rounding in (2), so the four corner charts are unaffected by this adjustment.

In the moving straight body let $n=(n_x,n_z)$ be the outward normal to $C$ and $T=(C'_x,C'_z)$. Its actual normal has $(x,Y,Z)$ components $(n_x,-n_z f'_d,n_z)/D_*$, with $D_*=(1+n_z^2 f_d'^2)^{1/2}$. In the coordinates $(u,Y)$ the Gram entries are $1,C'_z f'_d,1+f_d'^2$ and the diagonal second entries in absolute value are bounded by $K_m/D_*$ and $|n_z|\,|f_d''|/D_*$. The mixed second entry vanishes. For $r=.230$ a sufficient condition for both $g\pm r\,II$ to be positive definite is
$$
 (1-rK_m)(1-r|n_z|M)>(1-n_z^2)\sigma^2,\qquad
 M=4.17,\quad\sigma=.209 .
$$
Indeed one can drop the positive $f_d'^2$ in the second diagonal to obtain this estimate. Subtracting the right side gives a decreasing quadratic in $v=|n_z|\in[0,1]$: its derivative $-rM(1-rK_m)+2v\sigma^2$ is strictly negative even at $v=1$. Its minimum is at $v=1$ and is positive. Hence both local focal inequalities hold strictly at the claimed radius.

There is also a global test that avoids adding curvature expenses from unrelated charts. The $Y$-coordinate of a signed offset is $Y-v n_z f'_d/D_*$. At fixed $u$ it increases strictly in $Y$, since its derivative is $1-v n_z f_d''/D_*^3>0$. It is exactly $Y$ outside the active interval, so for each physical ordinate in that interval and each $u$ there is one such inverse. Fix its offset value. The section of the offset sheet obtained by taking that inverse is a closed regular curve in the $xz$ plane: regularity follows from the offset immersion and the nonzero derivative in $Y$. Its planar normal is exactly $n(u)$, since the derivative along the section has zero $Y$ component and is orthogonal to the actual offset normal. Its tangent is a *positive* multiple of $C'(u)$, by continuation from $v=0$ through the no-focal interval. This closed plane curve is embedded. To see it directly, fix any of its supporting tangent directions and project on the corresponding normal; the derivative of that projection has the sign of $n(u_*)\cdot C'(u)$, which has just one positive and one negative arc, with possible intervals of zeros on straight segments of the convex $C$. Opposite normal directions give positive width by regularity and integration along one side. Every support is therefore attained once, or on a single strictly traversed flat segment. This also gives simplicity in the presence of the two long straight portions. This proof includes different flat/curved meridian pairs.

The moving $Y$ slab is disjoint from the passive parts of the same offset, by the strict $Y$ monotonicity and its identity values at the edges. In the passive tails use the original convex carrier offset directly, restricted to the matching slab. A small bottom mark preserves that proof: the bottom offset is a graph over its horizontal material disk by its Hessian bound, positive projected Jacobian and the identity in an outer collar. A proper local diffeomorphism extending as the identity outside the disk has degree one. The top/bottom gap in that passive horizontal tail is $2h-2r-10^{-9}>0$ and both graphs miss the curved exterior contours, as in the carrier. Together these arguments give whole embedded offsets for each $|v|<.230$. They give normal-product injectivity across distinct $v$ as well. On every closed subinterval of this open interval the normal evolution has unit positive normal velocity. The inverse theorem and compactness give local strict nesting of its embedded spheres with increasing $v$; if arbitrarily close parameters had intersecting spheres one could take a convergent pair of base points and use the local normal inverse, or contradict embeddedness at the common limit. Subdivision gives strict nesting for any two different parameters. Every point of distance below $.230$ has a nearest normal foot, and it is unique. This establishes the asserted full reach, including the moving-to-passive interfaces and remote corners.

## 5. Whole-image motion in the fixed grip and separation modulo all isometries

Take the closed grip $H=\{|x|\le .238,\ |y|\le .0002\}$ on the top. It is inside the constant-curvature arc in Section 2 at every phase. Its motion is a single rigid motion on the entire grip: it is the product of the fixed $x$ direction with a genuine circular arc of radius $1/k$ measured in the fixed material arclength. Register each phase by this unique inverse motion. The grip has nonempty interior and diameter at least $.476$. Its initial intrinsic Gauss curvature is zero throughout the top. It has an open separation from the moving side in the $x$ coordinate; its true spatial diameter does not need two isolated pins.

At the two endpoint phases the cap angles at $y=0$ are respectively $-kd_*$ and $+kd_*$. The final-to-initial rotation in the last plane is $-\alpha$, $\alpha=2kd_*=.3978$. Put $Y_{h,i}=X_{d_i}(0)$ and $Z_{h,i}=Z_{d_i}(0)$ for the two phases $i=0,1$. We have $Y_{h,1}\le0$ and
$$
 Z_{h,1}-Z_{h,0}=2d_*\sin\beta>.0207 .
$$
For the latter equality use the travelling pulse's primitive relative to the stationary value $-\sin\beta$; its odd part on $[-d_*,d_*]$ integrates to zero and the fall is still far away. On the stationary right tail write $Z_+$ for the common height. Globally $Z_+-\min_y Z_{d_0}(y)<.037$. Indeed the only interval with $\sin\theta>0$ has length $b=.225$. On its first and last $w-e$ lengths the sine is bounded by $k$ times distance from that end (it is the sine of the exactly linear angle); between them use $\sin\beta$. Thus its entire positive mass is at most $k(w-e)^2+[b-2(w-e)]\sin\beta<.037$. The total vertical range on the entire active interval is at most $.625\sin\beta<.128$.

The initial minimum world height is at least $\min Z_{d_0}-2h$. Take the actual final floor point at $x=0,\ y=1.43$. Its ordinate is $Y_+>1.43-.625(1-\cos\beta)>1.4168$. Its vertical height relative to the initial minimum after registration is bounded above by the negative of
$$
 (Y_+-Y_{h,1})\sin\alpha-2h(1-\cos\alpha)
 -(Z_+-\min Z_{d_0})+(Z_{h,1}-Z_{h,0})
 +(1-\cos\alpha)(Z_+-Z_{h,1}) .
$$
That displayed lower bound on the separation exceeds $1.4168(.387)-.54(.079)-.037+.0207-.079(.128)>.478$. It compares a physical final point to the *entire* initial image in the fixed grip frame. The initial carrier centers $(x,\Gamma_{d_0}(y)-h e_z)$ have diameter no greater than the footprint diameter, since the map $(x,y)\mapsto(x,\Gamma_{d_0}(y))$ is distance nonincreasing. The flattened endcap translations are the actual continuations of that same curve. Each surface point is within $1.011h$ of a center over the footprint using (2): the product sides have precisely that bound, and in the horizontal tails (3) is a rigid translation. The marked floor changes it by at most $10^{-9}$. Thus
$$
 D_0\le \sqrt{.490^2+1.670^2}+2(1.011)(.270)+2\,10^{-9}<2.29 .
$$
This proves both ratios with strict margins.

The two entire images are distinct modulo $E(3)$. Outside the three floor marks the *geometric* surface is smooth, since the quarter clock, angular convolution and horizontal corner turns were smoothed above. The only points at which the image is not $C^3$ are the three labelled circles: their third normal derivatives on the floor jump there. Their distinct radii fix their order under any congruence; their noncollinear centers fix the horizontal coordinates. The reflection in their common floor plane reverses which half-space contains the upper face and hence cannot be a congruence. The identity is impossible, since the rising zero-slope crossing on the upper graph occurs at different world ordinates. At corresponding arguments on that travelling arc its translation vector is exactly $(d_1-d_0)(\cos\beta,-\sin\beta)$, the shift of the common incoming baseline. Its physical horizontal displacement is $(d_1-d_0)\cos\beta\ne0$, whereas both remote tails retain their physical positions. In particular the upper graphs have different zero-slope crossing ordinates. Compactness of the orthogonal group and boundedness of any translations along a Hausdorff-minimizing sequence now give $\delta_E>0$, including reflections.

## 6. Two exact rows, the full periodic change of labels, and the remaining continuous error

On the moving product (4), in the original material coordinates the entire first form is
$$
 du^2+2\,C'_z(u)\,p_d(y)\,du\,dy+dy^2 .                       \tag{5}
$$
This pays both diagonals at every phase with the very same initial target. Both disks are intrinsically flat and realize that initial target in full; both closed end returns and the marked floor regions outside the moving strip do as well. Equation (5) leaves a full real mixed entry in just the two curved $x$ sides of this prism and the vertical parts of those sides near their equators. In particular, this new field does not prescribe either of the incompatible terminal pair of disk shapes from Section 1. For example, in this unregistered description the two cap rims at a common active ordinate differ by the vertical vector $2h e_z$ of constant length and have the same tangent; both curves change curvature together.

Here is the second marking, which uses the actual noncircular $C$, rather than an individual-ray adjustment. Let $\Phi_s$ be the complete flow of $v(u)=C_z'(u)$ on the material perimeter circle. With the initial transverse origin at any fixed $y_*$ on the left tail, put
$$
 U_d(u,y)=\Phi_{-(Z_d(y)-Z_d(y_*))}(u),\qquad
 \widetilde F_t(u,y)=F_t(U_d(u,y),y).
 \tag{6}
$$
Since $C$ is smooth and closed, this is a degree-one smooth periodic diffeomorphism at every $y$, for the full, finite range of its time. On the right tail its value is one fixed circle diffeomorphism independent of $t$, since the two right primitives are constant across physical phase. To extend on the passive right housing, replace the flow parameter by this same endpoint parameter times a fixed smooth cutoff of $y$ from 1 to 0 in any subsequent open straight collar, for example $[.50,.75]$. On those ordinates (3) and the entire chart change are time-independent, so the pullback metric there is identical to its own initial value including the mixed entry from the cutoff. The left collar needs no cutoff. On both straight portions of $C$ inside the disks $v$ and all its derivatives vanish, and the flow is the identity. Its stationary flat endpoints are reached only at infinite nonzero flow time; all joins therefore match as actual charts. It fixes the grip and preserves each physical image, including all signed normals, marks and meshes if sampled.

In the entire moving region $U_y=-p_d C_z'(U)$ and $U_u>0$. Thus the measured off-diagonal term of the pullback vanishes **exactly at every point** there, and the two remaining entries are
$$
 E_d=U_u^2,\qquad G_d=1-p_d(y)^2 C_z'(U_d)^2 .                    \tag{7}
$$
These are genuine coefficients of one Cartesian position with its actual coordinate flow; no independent prescription of entries is involved. Fix the target to $\widetilde F_0^*e$ once. The re-marking in (6) at $t=0$ is a single fixed identification of this marked sphere with the first one in (5). For all subsequent phases the reference coefficient values in (7) remain those of that initial field. The flow derivative obeys $d_s\log\partial_u\Phi_s=C_z''(\Phi_s)$, $|C_z''|\le K_m$. The primitive difference between any phase and the initial one obeys
$$
 |Z_d(y)-Z_{d_0}(y)|\le 2d_*(2\sin\beta)<.0418 .
$$
For this estimate write the moving contribution to the integrand as $\sin(-\beta+P)-\sin(-\beta)$, which lies between 0 and $2\sin\beta$ and is translated within the fixed plateau. On the other intervals it does not change. Flow addition on the actual circle now gives on the active body
$$
 \left|E_d/E_{d_0}-1\right|\le \exp(2K_m\, .0418)-1<.374,\qquad
 \left|G_d/G_{d_0}-1\right|\le\sec^2\beta-1<.044 .              \tag{8}
$$
The original full relative operator norm there is exactly the larger of these two absolute differences, because the reference and current matrices are diagonal in these very labels. Outside it is zero. The global continuous error is below $.374$; this bound is larger than that of R1193 on its different input. 

There is a real residual on the new marked field. At any ordinate strictly between $.105$ and $.120$, both phases are on the same positive plateau. Their height primitives differ by $2d_*(2\sin\beta)>.0414$ in absolute value. Take the meridian label $u=L/2$ in the upper quarter. Along the segment of its $\Phi$ trajectory for all the parameters in (6) at that ordinate the actual station differs from $L/2$ by less than $.325\sin\beta<.067$ (the height primitive starts no earlier than $-.20$). Thus its normalized quarter station is between $.33$ and $.67$, where the trapezoidal angle and (2) give $|C_z''|=\gamma'\cos\gamma>1.8$ and the sign is constant. Consequently the logarithm of the actual $E$ ratio has magnitude above $2(1.8)(.0414)>.149$. The error in (7) on this field has a positive floor. This estimate does not restrict another spatial immersion of the metric. 

The original grip-to-tip material chords give a further check: any two labels on either complete moving cap have distance at most their straight developed cap distance at every phase, by the integral unit-speed formula (1) and the unchanged $x$ coordinate. The caps have actual spatial one-sided and two-sided seam jets, and no signed-curvature reversal is prescribed across a moving positive component. The remaining problem is to change the spatial returning walls so as to realize both values of (7) while maintaining their true periodic ends, the two disk positions (or suitable further isometric disk bendings), the full normal tube and the held inequalities. The estimates above establish neither this nonlinear correction nor a convergence claim for the current fixed field.
