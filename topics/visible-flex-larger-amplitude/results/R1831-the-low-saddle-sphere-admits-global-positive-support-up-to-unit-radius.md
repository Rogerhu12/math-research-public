# The low saddle sphere admits global positive support up to unit radius

**Status.** Proved. For each $0<r<1$ the low aligned four-turn belt and both wide saddle disks admit a closed strongly spatial-$C^2$ embedded motion with $P\cdot n>r$ everywhere, uniformly in time. On this same motion every original hard inside and outside unit ball has interior disjoint from the whole surface, $D_0\le9.962$, and some times have both required material displacement and positive image displacement. It suffices to enforce the two pointwise principal-curvature bounds $|\kappa_i|\le1/r$ on the free shoulder to obtain whole-surface reach at least $r$. This reduction uses the actual low hard pieces. Their metric extends as an area form in [R1827](R1827-a-common-material-area-form-on-the-low-saddle-motion-with-free-cylindrical-collars.md) on a separate completion.

## Strong support on the saddle disk

Use [R1805](R1805-the-low-aligned-saddle-disks-clear-every-opposite-side-unit-ball-of-the-moving-belt.md) for the moving parameters $k,h,c,s,S$ of the belt. The disk parameter is $\kappa=1/36$. Its radius is $R=6/5$, shape parameters $1/8\le a\le2/9$, $b=-\kappa/a$, and height $H=1.22+h(S/\sqrt2+1.044)+m_0$. Here $0\le m_0\le.0001$. On the upper disk
$$
 P=(I_a(x),I_b(y),H+(ax^2+by^2)/2),\qquad
 I_d'(x)=\sqrt{1-(\kappa+d^2)x^2},\qquad I_d(0)=0.
$$
Both derivatives lie in $[\sqrt{8/9},1]$. Write the horizontal coordinates as $\xi=(I_a(x),I_b(y))$ and the vertical height as $H+f(\xi)$. The absolute gradient of $f$ is at most $\sqrt2/5$. For a nonzero coordinate $z$, the ratio $I_d(z)/(z I_d'(z))$ is in $[1,3/\sqrt8]$ by monotonicity in $|z|$. Consequently the $b$-coordinate contributes nonnegatively to $f-\xi\cdot\nabla f$ and
$$
 H+f-\xi\cdot\nabla f
 \ \ge\ 1.22-\tfrac{8}{25}(3/\sqrt8-1/2)>26/25 .
$$
The last strict inequality uses $3/\sqrt8<17/16$. Hence for the actual outward unit normal $n$ the support satisfies $P\cdot n>26/(15\sqrt3)>1$, since $676>675$. Reflection gives the same bound below. The belt has $P\cdot n\ge1$ by its convex supporting construction containing the origin's unit ball.

## A segment of centers for every inner ball

Write $U=P-n$ at an inside center and $V=Q+n_Q$ at an outside center. We strengthen the hard-piece inequality of R1805 to
$$
 |V-\lambda U|\ge2\qquad(0\le\lambda\le1).
 \tag{1}
$$
This says that the entire capsule $[0,U]+\overline B_1$ avoids the open outside unit ball. When equality holds, the contact of the two closed unit balls is an actual hard point.

**Belt to belt.** The convex center body $K$ of R1777 contains every belt inside center and zero. Indeed it is invariant under the quarter-turn with vertical reflection, whose four iterates average any vector to zero. Thus $\lambda U\in K$. The supporting normal at $Q$ gives $n_Q\cdot(\lambda U-U_Q)\le0$, where $U_Q=Q-n_Q$. Consequently
$$
 |Q+n_Q-\lambda U|^2\ge4+|\lambda U-U_Q|^2 .
$$
Any contact is $Q$.

**Belt inside to disk outside.** The upper outside center is above $2.022$ in height, by the disk bounds and $H\ge1.22$. It is above every belt inside center by more than $2.022$ by R1805 equation (14). The same separation therefore holds above the segment from zero to that inside center. Reflect for the lower disk.

**Upper disk inside to belt outside.** Put $C=U$ for the upper disk, $O=V$ for the belt, and $\eta=|y|\le1.2$. R1805 gives $|C_h|<1.473$, $|C_2|\le.883\eta$, and $0<C_z\le H-.802-.1735\eta^2$. These upper bounds continue to hold for $\lambda C$. If $|k|\le.7$, every $O$ has horizontal radius $>3.51$, giving the strict separation.

For $k>.7$ we have $0\le h<.715$. For the high panels the ruling-coordinate lower bound $k(3.27-.883\cdot1.2)>1.043$ is valid for $\lambda C$ since its height is nonnegative. Its horizontal second component has no larger absolute value and its vertical component has no larger upper bound. Hence the two lower bounds in R1805 (7) hold unchanged for $\lambda C$, and its square distance exceeds $4.19$. For turns with $h\ge.4$, R1805 (11) uses only the upper bound for $|C_h|$. In its other turn case $|C\cdot D|<.4181+3.244h$ also survives multiplication by $\lambda$, as does $P_0-\lambda C\cdot p>1.58$. The full-turn comparison (13), including the profile error, therefore still gives distance greater than two.

For the low panels there is a genuine loss in the height bound. Let $s_*=1-\lambda$. The horizontal separation is at least $A+1.473s_*$, $A=.754+1.2h$, using the radial bound in R1805 (10). At full $C$ the proof of (9) actually bounds $H-1.16-O_z$ below by $2k$. Since $C_z\ge H-1.16$ and $H-1.16\le.0601+2.156h=:B_h$, the vertical separation in absolute value is at least $[2k-B_hs_*]_+$. Thus the square distance is bounded below by the convex function
$$
 (A+1.473s_*)^2+[2k-B_hs_*]_+^2 .
$$
At zero its value exceeds $4.55$ by R1805 (10). Half its right derivative at zero is $1.473 A-2k B_h>-.09$. To verify this use $k\le1-h^2/2$ to obtain the lower bound
$$
 1.473(.754)-.1202-2.5444h+.0601h^2+2.156h^3 .
$$
The cubic tangent estimate $h^3\ge3(.62)^2 h-2(.62)^3$, followed by $0\le h\le.715$, gives the claimed strict inequality. Convexity now gives square distance $>4.37$ on the whole unit interval. The reflected disk obeys the corresponding inequalities.

**Disk to disk.** For opposite disks use $C_z>0$ and the lower outside-center height $<-2.022$, or their reflection. For two points of the same upper disk let $D$ be the convex domain of its original horizontal graph. By R1799, $\|D^2 f\|\le9/32$ there. The inner parallel graph has horizontal map
$$
 m(\xi)=\xi+\frac{\nabla f(\xi)}{\sqrt{1+|\nabla f(\xi)|^2}} .
$$
The added term has Lipschitz constant at most $9/32$ on $D$. Hence $m$ is injective with nonsingular derivative. Its domain image is star-shaped about zero. To verify this, write the original horizontal rim as $\xi(\theta)$ with $x=R\cos\theta$, $y=R\sin\theta$. It satisfies $|\xi|,|\xi'|\le R$ and $\det(\xi,\xi')\ge(8/9)R^2$. For $\delta=m(\xi)-\xi$ we have $|\delta|<.273$ and $|\delta'|\le(9/32)R$. Therefore
$$
 \det(m,m')\ge (8/9)R^2-.273R-(9/32)R^2-.273(9/32)R>0 .
$$
The rim is simple, encloses $m(0)=0$, and so is a single positive radial graph in the horizontal plane.

Write the height of the inner parallel surface over $m(D)$ as $u$. Its normal is the same upward $n$ as at the original graph, by differentiation of $P-n$ and the strict principal-curvature bound below one. The strong support proved above gives $(P-n)\cdot n>0$, equivalently $u-\xi'\cdot Du>0$ at every horizontal point $\xi'\in m(D)$. Integration along the horizontal ray yields $u(\lambda\xi')>\lambda u(\xi')$ for $0\le\lambda<1$, with $u(0)=H-1>0$. Thus $\lambda C$ lies below the actual inner-offset point with the same horizontal coordinate, strictly so for $\lambda<1$. Every outer center is strictly higher than the *entire* upper inner graph, since $V_z\ge H+.802$ whereas $u\le H-.802$. Projecting vertically down from that inner graph increases its distance from $V$. At $\lambda=1$ the original disk inequality is quantitative:
$$
 |P-n_P-(Q+n_Q)|^2-4\ \ge(1-2L-L^2)|P-Q|^2,\qquad L=9/32 .
$$
This follows by Taylor's formula on the convex horizontal domain and the $L$-Lipschitz normal bound, as in R1819. The only contact is therefore at $P=Q$ and $\lambda=1$. Reflection proves the lower case.

The strict cross-piece comparisons are uniform by compactness in time, labels and $\lambda$. They persist on a sufficiently small enlargement of the genuine hard pieces. Take the belt slightly beyond $1.04$ and within $1.043$. The disk formula extends slightly beyond $6/5$ with its Jacobian, strict support, convex horizontal domain and the strict inequalities in the inner graph argument preserved. Horizontal convexity on the enlargement follows also directly from the positive second derivatives of the squared inverse coordinates of $I_a,I_b$. The own-belt supporting inequality applies on the enlarged belt. Shrink these extensions so that at time zero all enlarged inside centers have norm less than $3.9805$. This is possible by the original bound $3.98$ for the belt and the strict upper disk-center bound of R1819. All choices are uniform in time.

## A smooth completion supporting a ball from every hard and free tangent plane

At each time let $A$ be the union of the capsules $[0,U]+\overline B_1$ over the enlarged hard pieces. Each capsule is convex and contains the closed unit ball at the origin. Every point of that ball is consequently a star center for the union. The radial boundary radius $\rho(\omega)\ge1$ is finite. If $P=\rho(\omega)\omega$, $Q=\rho(\omega')\omega'$, then $P$ is outside the interior of $\operatorname{conv}(\overline B_1,Q)$, since that convex hull lies in $A$. In the plane of the directions this is exactly
$$
 |\arcsin(1/|P|)-\arcsin(1/|Q|)|\le d_{\mathbb S^2}(\omega,\omega').
$$
For example at radii $1\le |P|\le |Q|$, the tangent line from $Q$ to the central circle cuts the circle of radius $|P|$ on its near-to-$Q$ branch at angular difference $\arccos(1/|Q|)-\arccos(1/|P|)$. Smaller differences put the point in the interior of the convex hull. The limiting radius one follows by continuity. For strictly smaller angular difference it follows directly that an open neighborhood is in the hull, also when $|P|=1$.

For the specified $r<1$ put $v=\arcsin(r/\rho)$. Composing the preceding one-Lipschitz function with $x\mapsto\arcsin(r\sin x)$ gives spherical Lipschitz constant at most $r$. These functions are jointly continuous in time and direction. The moving union is Hausdorff continuous by the compact centers. For any such union, $A+\overline B_\epsilon\subset(1+\epsilon)A$, using line segments from points of $\overline B_1$ to $A$. Thus Hausdorff convergence gives uniform convergence of the radial radii.

The enlarged hard points lie on the radial boundary. Their inside balls are in $A$. At $P$ the positive support $P\cdot n>0$ means that the ray immediately beyond $P$ enters the corresponding enlarged outside ball. Equation (1) for the enlarged pieces excludes that ray segment from $A$. In particular $v$ equals the actual smooth hard radius transform on open collars of the originally prescribed pieces. If a point of the capsule union touches any *original* outside unit ball, (1) and its equality cases place the contact at the original hard point of that outside center. This includes contacts made by centers on the enlarged patches, using their own-piece bounds and uniform strict cross-piece bounds.

Keep the radial graph unchanged near the original hard pieces and alter it elsewhere by an outward smoothing. In detail, average $v$ over a smooth approximate identity of small rotations on the sphere, then subtract a uniform error bound to obtain a smooth function $v_\epsilon\le v$. Rotations are isometries, so its spatial Lipschitz constant is at most $r$. The uniform difference tends to zero. Use a smooth cutoff to blend $v$ with $v_\epsilon$, equal to $v$ on a neighborhood of the original hard patches and transitioning entirely inside the enlarged genuine angular patches where $v$ is smooth. A fixed choice of widths on these compact moving collars bounds the cutoff's spatial derivative uniformly in time. The blended function $v_*$ is positive and has Lipschitz constant at most $r+o(1)<1$. Averaging the construction under the finite symmetry group is allowed, or one may use invariant cutoffs and rotationally symmetric smoothing from the start. Continuity in spatial $C^2$ follows from joint continuity of the angular convolution and the genuine smooth data in the cutoff region.

The resulting radius $\rho_*=r/\sin v_*$ is at least the original capsule radius, so every original hard inner ball is inside. On the compact angular and time set where any modification can occur the original outside balls are at a uniform strictly positive distance from the radial graph. This uses the equality analysis above and the neighborhood of the original hard set protected by the cutoff. Sufficiently small uniform smoothing preserves that separation. The original capsule bound at time zero is $1+\max|U|<4.9805$, so the smoothed initial radius is at most $4.981$ as well.

For a smooth radial graph its support is $\rho/\sqrt{1+|d\log\rho|^2}$. Equivalently, with $z=r/\rho$ its support is $r/\sqrt{z^2+|dz|^2}$. Since $z=\sin v_*$ and $|dv_*|<1$, the support is strictly larger than $r$. Use the registered material directions of R1811 on both shoulders, preserving the original hard jets. This gives the claimed strong spatial-$C^2$ family. The same opposite hard labels have material displacement $>2.04$ at the terminal time. The isolated disk-center argument of R1811 applies to this new initial sphere and excludes whole-image congruence except at finitely many times. Hence near the terminal time both displacement tests hold at some time.

## Pointwise free-curvature test and spherical coordinates

For an embedded sphere with the strict support inequality just obtained, suppose additionally that $|\kappa_i|\le1/r$ everywhere. In the open range $-r<s<r$, each parallel map $P_s=P+s n$ is a regular immersion with unchanged oriented normal and $P_s\cdot n>0$. Its radial projection is a positive local diffeomorphism of spheres. It has degree one, by homotopy in $s$ from the original positive radial graph. A proper local diffeomorphism of degree one is a diffeomorphism. On a fixed direction $\omega$ the parallel radius differentiates to $1/(\omega\cdot n)>0$, since the material-coordinate change contributes only a tangent vector. All these parallel spheres are disjoint. Two distinct nearest points at distance less than $r$ would contradict the injectivity of this normal product. This proves $\operatorname{reach}\ge r$. On the genuine belt the principal curvatures have magnitude at most one and on the disks both are bounded by $9/32$. It suffices to test the free material.

For computations denote the unit spherical metric by $\sigma$ and put $W=(z^2+|dz|^2)^{1/2}$, $z=r/\rho_*>0$. With $dn$ as the sign convention, the first and second forms of the angular graph are exactly
$$
 I=\frac{r^2}{z^2}\left(\sigma+\frac{dz\otimes dz}{z^2}\right),\qquad
 II=\frac r{zW}(\nabla_\sigma^2 z+z\sigma).
$$
Indeed $n=(z\omega+\nabla_\sigma z)/W$ and $d(z\omega+\nabla_\sigma z)$ is the spherical tangent operator $\nabla_\sigma^2 z+z\sigma$. Thus $W<1$ is the support test and the full curvature test consists of the two local quadratic-form inequalities
$$
 -\frac Wz\left(\sigma+\frac{dz\otimes dz}{z^2}\right)
 \ \le\ \nabla_\sigma^2 z+z\sigma\
 \le\ \frac Wz\left(\sigma+\frac{dz\otimes dz}{z^2}\right).
$$
These curvature inequalities have not been verified on the free portion of the constructed graph. Taking $r=.997$ would exceed $.1D_0$ under the proved initial diameter bound. Realizing the same first form at every phase also remains necessary.
