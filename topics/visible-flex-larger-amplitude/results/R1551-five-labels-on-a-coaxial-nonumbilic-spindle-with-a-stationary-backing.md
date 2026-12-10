# R1551. Five material points suffice on a coaxial spindle with an asymmetric stationary backing

**Status.** Four explicit pairs of hard pieces have disjoint signed normal tubes throughout the motion. The upper spindle has zero tilt and zero horizontal displacement. Its material pole is a fixed, nonumbilic point on the axis of the outer circular seat. The same five labels in all four words give displacement greater than .88529745 modulo all Euclidean isometries. The radial-metric shoulder that must join these pieces is still open. A continuation obstruction below rules out one unnecessarily large tube allocation.

## Exact hard pieces

Use the R1549 spherical material disk with $e=\arccos(4/5)$, $d=5/3$, $b=5/16$, and $s_c=\pi/2$ exactly. Its radius at the rim is $r_b=d\sin e=1$ and its outward radial derivative is $4/5$. The embedding uses the spindle's equatorial pole frame and the translation $(0,0,H)$ with $H=2.16$ as an exact binary64 literal. For $0\le l\le e$ and material angle $q$, set

$$
y=-\sin l\cos q,\quad w=(1-y^2)^{1/2},\quad
\phi=\arg(\cos l+i\sin l\sin q),\quad v(y)=(1-b^2y^2)^{1/2}.
$$

The true world point in the pole frame is
$$
\left(d\int_0^{-\arcsin y}\sqrt{1-b^2\sin^2 u}\,du,\quad
 d b w\sin(\phi/b),\quad H+d b[w\cos(\phi/b)-1]\right).
$$

It has first form $d^2(dl^2+\sin^2l\,dq^2)$ and principal radii $dbw/v$ and $dv/(bw)$. Its outward normal in this frame is $(-by,v\sin(\phi/b),v\cos(\phi/b))$. The completed R1525 convex stationary backing and its open flat seat have $b_s=b_l=7/16$, horizontal support displacement $\Delta=1/64$ at angle $.625$, and equator radius $R_c+b_s(1+\pi/40)$. Both hard components use their full original geometry. The upper boundary material change at phase $h$ is $q\mapsto q+h$, followed by world rotation by $-h$ about the vertical axis. The lower hard material is fixed.

At the material pole the principal curvatures are $b/d$ and $1/(bd)$. An axially invariant completed upper disk would have an invariant second fundamental form at that point, and every axial rotation acts on its horizontal tangent plane by the usual planar rotation. This would force the form to be scalar. Consequently any such upper disk has finite closed axial stabilizer. This gives the moving-piece condition of the R1525 image argument without requiring a displaced pole or a mean-curvature gradient. For a full completion the stationary positive-curvature component must still be identifiable under rigid congruence as in that argument.

## Five labels and the directed hard bounds

The upper labels are the four rim points at successive quarter turns. At the initial time they are $(\pm X,0,Z_x)$ and $(0,\pm Y,Z_y)$. At the compensated quarter turn the two horizontal radii and their corresponding heights exchange at these same four material labels. The fifth label is the axis point $P=(0,0,Z_b)$ on the true translated lower planar disk. It belongs to the disk because the disk's radius exceeds the size of its shift. Write $A=X-Y$, $B=Z_x-Z_y$, $Z=(Z_x+Z_y)/2-Z_b$, and give each upper point weight $a/4$, the lower point weight $1-a$, where $a=1-B^2/(4Z^2)\in(0,1)$. After subtracting each weighted center, the initial-to-final covariance is diagonal. The horizontal entries are both $aXY/2$ and the vertical entry is $a(1-a)Z^2-aB^2/4=0$. The variances are equal to $a(X^2+Y^2)/2+aB^2/4+a(1-a)Z^2$. The exact optimum weighted RMS error over all translations and the full orthogonal group is therefore $L=\sqrt{a(A^2+B^2)}$. The maximum over the five labels dominates this value. The directed kernel yields $L>.88529745$, with $a>.97806153$.

Put $\tau_*=D_*/10$. The initial hard widths $W$ include every prescribed interior rolling ball. The last two columns are strict slack above $\tau_*$ in the minimum hard principal radius and above $2\tau_*$ in the vertical separation of the hard surfaces.

| $R_c$ | $D_*$ | $W$ less than | radius slack greater than | separation slack greater than |
|---:|---:|---:|---:|---:|
|1.00|3.78|3.53186468|.04571464|.13063277|
|1.20|3.89|3.69035635|.03471464|.10863277|
|1.35|4.02|3.81457192|.02171464|.08263277|
|1.48|4.14|3.94077755|.00971464|.05863277|

The directed calculation is R1549's 112-bit integer enclosure with the displayed inputs and new analytic five-point certificate. It bounds the whole $|y|\le3/5$ disk. On the material disk $|\phi|\le e<\pi b$, so each physical azimuth occurs just once even though $b<1/2$. At a fixed physical azimuth, the axial height of every signed spindle parallel is strictly monotone in meridional position because $1+t k_1>0$; its horizontal distance from the spindle axis increases with $t$ at fixed spindle-axis height by $1/v$. Its cylindrical radius is positive because $1+t k_2>0$. Endpoint heights on the bounding strip are affine in $t$, as in R1549. This proves injectivity of each hard signed normal tube. The convex support construction gives the lower receiver tube; vertical separation greater than $2\tau_*$ handles every cross pair at every phase. The checker retained 11400 latitude/longitude boxes and excluded 22312 per word, then used both supports in 4706 integer directions, with the same $1-14^{-2}$ covering cosine as R1549. The positive bounds are for the actual hard sets and do not impose a diameter on an unbuilt shoulder.

## Two inward-heading rim geodesics constrain a completion

Suppose the missing upper annulus is attached with the required jets and has true radial metric $ds^2+r(s)^2dq^2$, and the closed embedded completion has reach at least $\tau$. The initial rim points at $q=\pm\pi/2$ are $P_\pm=(0,\pm Y,Z_y)$ and their outward meridional unit tangents are $U_\pm=(0,\pm c,-v_0)$, where $\theta=e/b$, $c=\cos\theta<0$, $v_0=\sin\theta>0$, $Y=dbv_0$. Each outgoing material meridian is a unit-speed surface geodesic and hence has ambient curvature at most $1/\tau$. Put $t=\tau(\theta-\pi/2)$. We only use the segment of the annulus through elapsed length $t$.

For a unit direction $w$, a unit tangent initially having component $x$ in direction $w$ has component at most $J_\alpha(x)=\cos(\max(0,\arccos x-\alpha))$ at elapsed length $\tau\alpha$. On $0\le\alpha\le t/\tau<\pi/2$, $J_\alpha$ is concave on $[-1,1]$: before its constant part it equals $x\cos\alpha+\sqrt{1-x^2}\sin\alpha$. Apply Jensen to the two initial components of $U_+$ and $-U_-$, whose average is $cw_y$. The projected separation of the continued points is bounded above by
$$
2Y w_y+2\int_0^t J_{a/\tau}(c w_y)\,da.
$$
For $|x|\le |c|$ one has $0\le J_\alpha'(x)\le1/v_0$. The last bound is increasing in $w_y$ provided $Y>|c|t/v_0$. Its maximum is attained at $w_y=1$ and evaluates to $2[Y-\tau(1-v_0)]$. Thus $Y<\tau(2-v_0)$ forces a Euclidean separation strictly less than $2\tau$, without any spatial symmetry assumption on the unknown shoulder.

The actual intrinsic distance must also be considered. Throughout a radial annulus whose two boundary radii are at least $\tau$ one has $r\ge\tau$. Indeed an interior smaller minimum gives a closed geodesic parallel there, with curvature at most $1/\tau$ and length $2\pi r$; this contradicts Fenchel's total-curvature inequality. An upper-disk path which stays where $r\ge\tau$ and avoids the outer boundary must accumulate at least $\pi$ radians between the two labels. A path that reaches the small inner cap radius $r<\tau$ costs at least $2(de+t-d\arcsin(\tau/d))$. A path meeting the outer seat costs at least $2(L_0-t)$, where
$$
L_0=\sqrt{(R_c-Y)^2+(Z_y-z_{\rm seat})^2}.
$$
Indeed the full proper length of the annulus is bounded below by the Euclidean inner-to-outer chord of either meridian, allowing any constant outer angular registration. The upper radial coordinate gives the stated cost for reaching and leaving the seat even if the middle of the path uses the entire backing. At $R_c=1.48$, $\tau=.414$ both quantities exceed $\pi\tau$, $t<L_0$, and $Y>|c|t/v_0$. The reach chord-to-intrinsic-distance inequality proved in [R1515](R1515-three-spindle-motions-forced-intrinsic-shortcuts.md) would give strictly less than $\pi\tau$ for the two continued points with chord below $2\tau$. This is a contradiction.

This last argument rules out completion at the **allocated** tube radius $.414$. It does not rule out the same real installation at the competition's required $.1D_0$ if its actual completed diameter is smaller. In particular choose $D_*=4.00$ and $\tau_*=.400$ on that same fourth hard body. Its hard width remains below 3.94077755: each smaller inward ball is contained in the previous tangent ball at the same point. The smaller signed tube remains disjoint, the five-mark bound exceeds $.2D_*$, and now $Y>.4(2-v_0)$. The other positions and the whole connecting annulus still must be certified.

## Original scope

The strict four-word run 48470680692/job 148893805088 actually pulled ef43723a4d5ae65cdf834e48d60eba5bb077073c at 04:16:21.349935939 UTC, with all three rule comparisons unchanged. Its original complete scalar returns and those of the preceding 16384-word low-tilt physical selection are in 24ebbdcc4fc855bf98a33393a229221fcf622c9b. The whole directed source package is 29330df0d08c9596c68956065dcf91b5f6a17783; artifact 16366120671 has SHA256 2c292f8e7a8d9f07372122c2fc457aba7df8d0b2ac5441703ece8de2c58478ff. Previous job 48470419965/148892936410 stopped at first scalar serialization with a shadowed identifier; no complete original row had returned. The independent two-curve check f71bb85093d7c29911788b1a70cb1489600d58c5 ran as 48471717156/148897320824, actual pull 04:24:41.158028576 UTC at c3542c3555c6a743325751b8c7f1fba2487d5ab5, with the three rules unchanged. The ten lower-bound tests were positive: in particular the two intrinsic bypass margins above $\pi\tau$ exceeded .41202506 and 1.04620290, and $\tau(2-v_0)-Y>.00246611$ at .414, while $Y-.4(2-v_0)>.01317072$. The threshold $Y/(2-v_0)$ lies in (.41179201,.41179204). Full original scalar outputs of this check and the geodesic shooting below are in 5ba496d33767f400fc78d818c8e1f2695f55632b. No four-word disk enclosure was rerun for this gate.

Each of eight actual Cartesian shoulder fits fixed both physical germs and optimized all three Gram rows against one free radial metric, including its derivative in the least-squares Jacobian. Their original 24/29 evaluation budgets ran as 48471089588/148895187479 after the scalar residual-assembly correction to 48470926002. On 97 by 92 independent points the strongest fourth fit had $E=.520409,F=.632023,G=.118328$ and sampled $C=5.95844$ while retaining the actual seam jets. The first three installations likewise missed the required metric or curvature. These are concrete failed fits on the stated hard inputs. The gluing problem remains open.

In a separate eight-budget test the actual normal-acceleration equation $X_{ss}=\ell (X_s\times X_q)/|X_s\times X_q|$ was shot from the real flat mouth, with a free common proper length and no free terminal rigid pose. It preserves $E=1,F=0$ in the continuum. Run 48471592532/148896892578, actual read 04:23:44.588976272 UTC at fdabb080c5bdbd973f721453fe32207893fe5b9e, returned every 26/34 budget and eight independent 96-angle, 204-step physical audits. The least circumferential relative deviation there was .42645984 and the least fixed position-seam error was .27890899, on different words. Actual unprojected mixed error varied from $1.54\times10^{-7}$ to $.001483$. None of these developed rims matched the prescribed cap jets. Source 80f24bf1ec2b125f6ada569a2b730eecf467103b, full-control artifact 16366631827.
