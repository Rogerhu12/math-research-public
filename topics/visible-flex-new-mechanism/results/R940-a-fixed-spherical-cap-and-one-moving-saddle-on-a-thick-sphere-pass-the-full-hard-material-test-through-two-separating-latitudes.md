# A fixed spherical cap and a moving saddle on a thick sphere pass all hard-material distances

A single complementary annulus remains between a fixed spherical cap and an isometrically bending negative-curvature rectangle. Both pieces lie on an actual complete geometric family. The smoothed spheres have $D_0<4.631$ and reach $>.464$ at every time. Four preserved material points give displacement $>1.4345$ modulo every translation and orthogonal transformation. The unmarked terminal image differs from the initial image. Every hard-material pair satisfies the global initial intrinsic distance test against all future chords.

The construction uses a different initial sphere and different lower motion than the [two moving disks](R940-a-deep-initial-saddle-and-a-positive-disk-on-one-thick-sphere-pass-every-hard-material-pair-distance-at-every-time.md). The complete upper cap, through its latitude $n_z=.285$, is now stationary. Matching the interior metric of the complementary annulus is open.

## Complete Euclidean surfaces

Put $b=1.85$, $R=.465$, $a=b+R=2.315$, $c=(0,0,-1.12)$, $\nu=.285$. At time $t$ use the entire sine-translation graph of the earlier construction with scale $S=.92$, amplitude $e=.06$, parameter $\mu=10-9.9t$, center ordinate $-h=-3.23+2.05t$, and horizontal rotation $\pi/8+2t$. Its material rectangle is $[-.72,.72]\times[-.75,.75]$. In pre-rotation axes put $p=e\sin2x$, $q=-e\sin2y$, $A=\sqrt{1-\mu^2p^2}$, $B=\sqrt{1-q^2/\mu^2}$ and $D=\sqrt{1-p^2q^2}$. The position before vertical translation and its downward outward normal are
$$
 S\left(\int_0^x A(u)\,du,\ \int_0^y B(v)\,dv,\
 \frac e2\{\mu(1-\cos2x)-(1-\cos2y)/\mu\}\right),
 \qquad N=(\mu pB,Aq/\mu,-AB)/D.
$$
Its first fundamental form is $S^2(dx^2+2pq\,dx\,dy+dy^2)$, independent of time. Let $E_t$ be the epigraph of the complete inward parallel $X-RN$, a global graph. The body and its physical surface are
$$K_t=\overline B(c,b)\cap E_t,\qquad \Sigma_t=\partial(K_t+\overline B_R).$$

The other hard disk is the literal part of the sphere $c+a n$ with $n_z\ge\nu$. Every ordinate on the lower inward graph is at most $-h+Se\mu+R$. This affine upper bound ranges from $-2.213$ to $-.70948$, strictly below $c_z+b\nu=-.59275$. Thus the whole specified upper hard disk has a genuine open collar. At $t=0$ the stronger upper bound $-2.213<c_z-.59b=-2.2115$ keeps the entire closed latitude band $-.59\le n_z\le .285$ on the physical sphere.

The full translation graph has reach $r_s>.76390$. This follows by the global graph-normal foliation and the shape-operator estimate in the [original tube proof](R940-a-complete-sphere-with-two-isometric-patches-of-opposite-curvature-has-a-global-normal-tube-and-opposite-signed-bending-integrals.md). For every retained lower point $P=X-RN$, one has $b^2-|P-c|^2>.04$. On the lower graph inside the ball, $(P-c-.90t e_z)\cdot N>.002$. At every intersection with the sphere one has $(P-c)\cdot N>-1.22>-(R+r_s)$. These inequalities are certified over the entire graph and time: horizontal native coordinates beyond $3$ in absolute value lie outside the ball by $3S(.8)-R e\sqrt{100.01}>b$.

For $Q\in K_t$ and a mixed outer unit normal $n=\alpha N+\gamma N_B$, $N_B=(P-c)/b$, $\alpha,\gamma\ge0$, the lower graph's exterior ball and the supporting sphere give
$$
  2n\cdot(Q-P)\le\left(\alpha/(R+r_s)-\gamma/b\right)|Q-P|^2
                  \le |Q-P|^2/(R+r_s).
$$
The last comparison uses the strict mixed edge inequality and $n\cdot N\le1$. The same inequality holds at each pure boundary stratum. The core therefore has unique exterior foot for all distances less than $R+r_s$. Its $R$-offset surface has reach at least $R$. Every boundary normal has positive support about the interior point $c+.90t e_z$. On the spherical face this follows from $b>.90$, and on the lower face from the directed bound. This makes the surface a single embedded radial sphere. The support center changes while the actual upper sphere stays fixed.

Initially the core contains $\overline B(c,.5)$ and the two opposite horizontal equatorial points of the radius-$b$ sphere. Thus $D_0=2a$ and the inradius about the unique minimum-enclosing-ball center $c$ is at least $.965$. At $t=1$ the lower origin has distance $.06$ from $c$. The entire terminal surface is still within $\overline B(c,a)$. If it were congruent to the initial surface, its minimum-enclosing radius would be $a$ with the same unique center $c$, contradicting those radii. This difference survives sufficiently small smoothing. Uniform relative smoothing can preserve both analytic hard disks, the exact initial separating band and the equatorial diametral pair. The tube loses arbitrarily little, and the diameter increases arbitrarily little.

## Four material marks

One antipodal pair has fixed latitude $\nu$ and azimuths $17\pi/32$ and $17\pi/32+\pi$. The other pair consists of the opposite saddle labels $(.72,-.75)$ and $(-.72,.75)$. The antipodality refers to horizontal coordinates within each pair. Assign pair masses $.29$ and $.71$. Subtracting centroids leaves a horizontal covariance block $C$ and a scalar vertical block $c_{zz}$. The optimal trace over the full orthogonal group is
$$\sqrt{\|C\|_F^2+2|\det C|}+|c_{zz}|.$$
Directed quadrature gives the resulting four-point RMS displacement $1.4346\pm.0000234$, exceeding $.3(4.631)=1.3893$.

## The two-latitude lower bound for any initial path

Let $P$ be a lower material boundary point and $Q$ an upper cap boundary point. Any initial path from $P$ to $Q$ has a first visit to the upper latitude $\nu$. Before that visit, take the last crossing of the lower latitude $\beta=-.59$. Both latitude circles separate the sphere; the piece between the chosen crossings lies on the actual spherical band of radius $a$. For unit-sphere latitude points $v_\beta(\alpha)$ and $v_\nu(\omega)$, write $A_\alpha=c+av_\beta(\alpha)$ and $B_\omega=c+av_\nu(\omega)$. Consequently
$$
 d_{\Sigma_0}(P,Q)\ge
 \min_{\alpha,\omega}\Bigl(
 |P-A_\alpha|+a\arccos(v_\beta(\alpha)\cdot v_\nu(\omega))
 +|B_\omega-Q|\Bigr).
$$
Each end chord is an initial lower bound even if the corresponding path segment enters another part of the surface. The middle length is at least its spherical great-circle distance.

The directed implementation uses 512 lower boundary stations, 768 upper stations and 768 stations on each intermediate latitude. For a normalized angular increment $\theta$, the middle leg is
$$a\arccos\bigl(\beta\nu+\sqrt{1-\beta^2}\sqrt{1-\nu^2}\cos\theta\bigr).$$
This leg and the upper end chord are rotationally invariant. Two exact integer minimum operations therefore cover both unknown longitudes, including the possibility that the path enters the upper cap earlier at a different angle.

The lower integration is enclosed by true composite midpoint error estimates. Cartesian rounding is then checked by Arb; all squared-distance square roots are checked by integer squaring. The future calculation uses 313 time stations. On every time interval, the full lower displacement is at most
$$
 \tfrac1{20}(|\Delta\mu|+|\Delta(1/\mu)|)+4.1|\Delta t|<.019 .
$$
Indeed the two partial norms for the independent graph parameters $\mu$ and $1/\mu$ are each $<.05$, while vertical translation and rotation contribute $<4.1$. The spatial guard charges both incident legs for each unknown latitude angle and both initial and future endpoint displacements. The total further allowance is $<.081400652$. All $393{,}216$ mixed-rim rectangles pass throughout time with a remaining margin of at least $.048513$ in the integer calculation.

A pair inside the upper cap is stationary and satisfies the test by its initial Euclidean chord. For lower-to-lower excursions one can reuse the [proved lower-only comparisons](R940-a-deep-initial-saddle-and-a-positive-disk-on-one-thick-sphere-pass-every-hard-material-pair-distance-at-every-time.md): the initial lower graph and its projection are identical, the two graph metrics agree throughout, and a time-dependent global vertical translation and horizontal rotation preserve every lower-to-lower chord. The original initial solid interior disk $|v|\le1$, $z=-1.65$ is still interior because removing the former upper support constraints enlarges the initial core. The new core has interval vertical sections and the convex horizontal footprint required there: the lower cutoff and the sphere are separated from the equatorial plane at time zero, so the full equatorial disk remains in the core and the footprint is the whole projected disk. Near pairs use the same injectivity radius estimate from reach. A rectifiable initial path between any two hard points splits into hard pieces and complementary excursions. Summing the three established types of endpoint bounds proves $d_{\Sigma_0}(p,q)\ge |X_t(p)-X_t(q)|$ for all hard material points and all phases.

## Reproducible whole surfaces

The [fixed-cap source](../scripts/r940_certify_a_fixed_spherical_cap_and_lifted_saddle_using_two_separating_latitudes_and_whole_body_normal_cones.py) has first revision 8ecd3137 / 82a331f7529c43b1520b80ee40b6607c9b9d6043. Run 47884799845 completed all eight path jobs, a 7,233-box angular transversality proof and five physical full surfaces. Every surface has 110,210 world vertices and 220,416 oriented triangles with all six physical charts and their true second-order fields. The initial and terminal full fields are artifacts 16088567877 and 16089775181; the intermediate ones are 16087854009, 16088906981 and 16087788572. The largest sampled curvature was $2.150538$; the bound on the complete surface follows instead from the directed normal-cone proof. The first support-center choice $.70t$ left an unresolved box. Revision fcc05505 / 18ffc3ab36c3b593c339da718ac9f2b4efc0d71b uses the corrected interior point $.90t$. Run 47885375464, job 146860958095, completed the remaining 18,599-box lower fan, 27-box hard rectangle and four-mark calculation, artifact 16088617885, SHA256 c116bcbc3c02e7e22333977bd8624b45fa49833d1934f769499eb39777dba566. The original 14 successful physical and distance cases were retained.

The upper sphere and the lower negative-curvature rectangle now supply prescribed, exact boundary metrics on both sides of one annulus. A common induced metric on that complete annulus, with the physical two-jet traces and global tube, is the remaining construction problem. The literal initial spherical continuation from the fixed cap is elliptic and cannot simply be assumed freely bendable.
