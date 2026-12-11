# Two additional moving metric collars on the clamped meridians of the fixed balanced sphere

**Status: proved for five fixed positive-width material pieces with the complete metric and for the full longitudinal metric of one closed family of maps.** Use the R1808 polynomial mother, $b=.004$, the balanced $d_*$, the true pole positions and the R1820 moving waist. Two additional material circles, $x=16/5$ and $x=-16/5$, have analytic moving Cauchy data for the same complete initial metric $g$ at every time. They extend to fixed positive-width isometric immersions with spectral curvature below $3.015$. Both rings and the three older hard pieces belong to one strongly spatially $C^2$ family of closed position maps with the two actual end spheres and $|F_x|^2=g_{xx}$ everywhere. The remaining two metric coefficients, immersion and quantitative tube on the intervening free annuli are open.

## The actual moving interior circles

Use the true independently aligned endpoint maps $P$ and $M$ of R1820. Put $v=\sqrt{g_{qq}}$, $T_0=P_q/v$, $T_1=M_q/v$ on the keyed positive latitude. Write $H=(1-t)T_0+tT_1$. The scalar $\beta$ normalizes the material tangent
$$
 T=\frac{H+\beta e_y}{|H+\beta e_y|},\qquad \int_0^{2\pi}vT_y\,dq=0.
$$
Reflection $q\mapsto-q$ in the $xz$ plane makes the other two components of $vT$ odd. Thus $vT$ has a unique periodic primitive $\Gamma$ whose mean equals $(1-t)\overline P+t\overline M$. At both actual ends $\beta=0$ and the entire position is the true $P$ or $M$. The negative latitude is obtained by central inversion and angular shift by $\pi$, as are the prescribed pole and waist data. Under $(x,q)\mapsto(-x,q+\pi)$ both true maps negate, and the closing scalar for the inverted loop is $-\beta$.

The directed enclosure covers the full balancing bracket $1.76\,10^{-6}\le d\le6.68\,10^{-6}$. At $\beta=0$, use the exact vanishing of $\int vH_y$ to evaluate the residual by integrating
$$
 vH_y\,\frac{t(1-t)|T_1-T_0|^2}{|H|(1+|H|)} .
$$
Throughout $|\beta|\le.001$ the derivative of the moment is bounded below by the integral of $v(H_x^2+H_z^2)/(1+.001)^3$. This gives $|\beta|<.000259460$, strict monotonicity and analytic parameter dependence. The scalar subscripts in this paragraph denote fixed ambient components. The corrected vector never vanishes.

## Prescribed full frame and analytic continuation

Let $s$ denote arclength along a material circle. Orthonormalize the initial transverse material vector $(\partial_x-g_{xq}\partial_q/g_{qq})$ using $g$ and denote its image in the true plus endpoint by $D_0$. The signed geodesic curvature is $k_g=\partial_sT_0\cdot D_0$. Write $k^2=|\partial_sT|^2$. The directed bound is
$$
 k^2-k_g^2>.4152931067 .
$$
The actual signs of $(\partial_sT_i)\cdot(T_i\times D_i)$ at the two endpoints agree for every $q$. Choose $k_n$ to be the square root of $k^2-k_g^2$ with their common sign. The entire actual gauge is now
$$
 D=\frac{k_g\partial_sT-k_n T\times\partial_sT}{k^2},\qquad N=T\times D,\qquad
 F_x=\frac{g_{xq}}{v}T+\sqrt{g_{xx}-g_{xq}^2/g_{qq}}\ D .
$$
Indeed $(T,D,N)$ is orthonormal, $\partial_sT=k_g D+k_nN$, and $D$ agrees with the two physical transverse vectors at the two endpoint times. The mixed second fundamental coefficient in the orthonormal $(T,D)$ basis is $m=\partial_sD\cdot N$. Its remaining diagonal coefficient is $\ell=(K+m^2)/k_n$ by the Gauss equation of the true fixed $g$. All entries follow from the one curve, the known intrinsic metric and their actual derivatives. The directed boxes verify the strict bound
$$
 \left|\frac{\ell+k_n}{2}\right|
       +\sqrt{\left(\frac{\ell-k_n}{2}\right)^2+m^2}<3.014999635 .
$$

In material coordinates the prescribed second form $B$ satisfies $B_{qq}=v^2 k_n\ne0$. Use $B_{xx}=(K\det g+B_{xq}^2)/B_{qq}$. The two Codazzi equations then solve for $\partial_x B_{qq}$ and $\partial_xB_{xq}$ as analytic functions of the data and their first angular derivatives. Cauchy–Kowalevski, periodic uniqueness and compactness in $(q,t)$ give a common positive width on either side of the material circle. Developing the flat Gauss–Weingarten and position systems gives exactly $\Gamma$ and its assigned frame on the central circle: their angular equations agree by the formulas for $k_g,k_n,m$ and the metric connection. Thus the rim monodromy is the identity, which gives a single-valued immersion on the annulus. The endpoint germs are the actual endpoint surfaces by uniqueness. The strict curvature bound at the rim and compactness permit one smaller fixed closed annulus on which $|S|<3.015$. This argument applies to each of the two material latitudes.

## Spacing the curves on one sphere

For every time and angle the two strictly positive differences on each half are
$$
 L_{\rm waist,ring}-|\Gamma-\Gamma_{\rm waist}|>.01632468126,\qquad
 L_{\rm ring,pole}-|\Gamma_{\rm pole}-\Gamma|>.03990703852 .
$$
Each $L$ is the length of the indicated meridian segment for the one actual $g$. Sum actual polygonal chord lengths separately in both end immersions, using the greater of the two lower bounds. The polygon contains every $j/16$ between zero and 16, the exact inserted station $16/5$ and the limiting pole. The material step $1/640$ in the directed initial value system gives $16/5$ at step 2048. The resulting polygon has 258 segments altogether. Actual signed boosts are applied to the differences of physical meridian coefficients before interval evaluation.

For the upper chord bounds the calculation integrates only the difference of the nonlinear velocity and the affine endpoint velocity. On the intermediate ring, with $w=H+\beta e_y$ and $b_1=t(1-t)|T_1-T_0|^2-2\beta H_y-\beta^2$, this difference is $v[Hb_1/(|w|(1+|w|))+\beta e_y/|w|]$. On the waist use the actual signed horizontal angle difference $\theta$ and the factor $e^{it\theta}-1-t(e^{i\theta}-1)$, with the common true vertical velocity unchanged. Its real and imaginary parts are evaluated to degree 12 with absolute remainder at most $2|\theta|^{13}/13!$ for each part. Interval primitives of these velocities are recentered by subtracting their true angular means. The eight independent time slabs together use all 256 closed time cells and all 2048 angular cells. They give the two displayed inequalities without an angular phase relaxation.

## Matching the meridian positions and full hard germs

Apply the clamping argument of R1828 on each of the four distinct open intervals between neighboring hard circles or poles. The desired displacement is divided by that interval's true length and both bounds above are uniform. To specify starting unit directions, use the R1828 full-meridian analytic approximation before its collar cutoffs. On each open meridian it is analytic and nonconstant, hence remains nonconstant on every open subinterval. The two endpoint direction fields at times zero and one are exactly prescribed in this approximation. Near the waist or pole use the R1828 end correction. At a new central circle one must also match a new full transverse germ, possibly far from the original seed.

Here are details of that relative correction. Frame the reference direction using the old immersed R1820 germ and the unique short rotation to its uniformly close analytic meridian direction. Frame the required direction using the new analytic annular immersion. At both temporal endpoints these frames are the physical ones, choosing the same oriented completion from the material angular tangent. Thus their relative rotation gives a smooth spatial map $R(x,q,t)$ into $SO(3)$ equal to the identity on both end times. If the time loop at one fixed $q$ is odd in $\pi_1(SO(3))$, multiply by a rotation of $2\pi t$ about the required meridian direction. This preserves the required direction, toggles the loop class, and equals the identity at both times. The loop class is independent of $q$ and of $x$ on the collar. On the middle circle the corrected map is homotopic to the identity relative to the two time boundaries: after collapsing those boundaries to the base point the cylinder is homotopy equivalent to $S^1\vee S^2$, and $\pi_2(SO(3))=0$. The same applies uniformly on a small $x$-neighborhood by retracting that neighborhood to the central circle. Choose such a relative homotopy continuous in time and smooth in space, by relative smooth approximation in group charts with projection to $SO(3)$. A spatial cutoff in its homotopy parameter between two protected stations now joins the exact new germ to the original analytic directions. At both endpoint times the correction is identically the identity. This adjustment is confined to arbitrarily short collars of the new protected endpoints of the meridian subintervals.

Each remaining long plateau retains its analytic nonconstant direction distribution, with no atom. The R1828 moment flow on each segment therefore applies: its common conformal transformations on the plateau cannot escape since the plateau's mass is arbitrarily close to one and the target displacement has strictly smaller norm. A fixed positive definite moment matrix bound follows by compactness. The moment correction fixes collars near their ends and vanishes at the endpoint times. Integrating the resulting unit directors multiplied by the true meridian speed, starting at the actual first end of each subinterval, attains its actual second end by the moment equation. The positions then agree with both assigned hard germs on open collars. Both constructions on the two sides of each protected curve agree with the same germ there. The two compact polar disks use their true $C^2$ charts. This yields the claimed strongly spatially $C^2$ family on the closed material sphere. The true endpoint poses and their image and material changes are retained.
