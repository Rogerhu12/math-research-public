# A strongly bending entire material disk crosses a unit-slope circle on one fixed analytic metric

The material disk is $x^2+y^2\leq1$, with $r=(x^2+y^2)^{1/2}$ and polar angle $u$. For every sufficiently small **fixed** $\varepsilon>0$ prescribe
\[
 g_\varepsilon=dr^2+p(r)^2du^2,\qquad
 p(r)=r[1+\varepsilon r^2(r^2-1)] .
\]
There is a continuously parameterized analytic isometric embedding of this same whole disk, $X_k$ for $1/4\leq k\leq5/2$. This includes a regular Cartesian neighborhood of the pole and an open extension beyond the outer circle. Every material label is kept. The endpoint diameter change of one marked pair, divided by two, exceeds $.74$ in length units. Each disk has diameter at most $2$. Its surface-normal map on the whole disk times $[-.37,.37]$ is injective, and both surface-normal tangent balls of radius $.37$ at every point, including its rim, satisfy the ordered inequalities against the entire disk. The initial and final disk images have positive Hausdorff distance modulo $E(3)$. These are disk statements. To obtain a closed surface, a second spanning part must satisfy the induced metric and the full moving rim data for **every** $k$, with its own global diameter, tube and cross-piece ordered tests.

## The same physical metric on both sides

Here $p'=1+\varepsilon r^2(5r^2-3)$ and $p''=2\varepsilon r(10r^2-3)$. The full positive-radius latitude $r=\sqrt{3/5}$ has $p'=1$, and $p'>1$ throughout its exterior up to $r=1$. Positive Gaussian curvature near the pole changes to negative at $r=\sqrt{3/10}$, strictly before the unit-slope latitude. At the latter circle the Gaussian curvature is strictly negative. In Cartesian coordinates set $q=r^2$, $\omega=-y\,dx+x\,dy$, $b(q)=1+\varepsilon q(q-1)$. Then
\[
 g_\varepsilon=dx^2+dy^2+\frac{b(q)^2-1}{q}\,\omega^2,\qquad
 \det g_\varepsilon=b(q)^2,\qquad
 K=-\frac{2\varepsilon(10q-3)}{b(q)} .
\]
The apparent quotient by $q$ is polynomial. The metric is positive on a neighborhood of the disk. On every fixed bounded complex Cartesian polydisk its Christoffel symbols are analytic and $O(\varepsilon)$, uniformly for small $\varepsilon$. In particular $g_\varepsilon$ does not change with the position parameter, mesh or demanded accuracy. The strictly negative curvature at $r=\sqrt{3/5}$ precludes the standard rotational embedding there continuing to its exterior. Here the complete specified spatial Cauchy curve is a *diameter*, and the spatial data on circular latitudes are produced by the solution. This differs from the hypotheses on an already registered round parallel in [R927](R927-propagation-of-marked-circular-data-across-all-curvature-layers.md), the flat-cuff obstruction [R1222](../../visible-flex-larger-amplitude/results/R1222-a-flat-round-cuff-on-a-C2-surface-cannot-be-followed-immediately-by-a-complete-collar-of-strictly-negative-Gaussian-curvature.md), and the flat disk bend and separate incoming negative shoulder of [R925](R925-a-noncharacteristic-interface-for-an-ambient-rotation-and-a-closed-seed-with-nonrigid-circle-data-at-both-ends.md).

## An entire fixed-size Cartesian Cauchy box

Let $(L,M,N)$ be the components $II_{xx},II_{xy},II_{yy}$. We specify $L=k,\ M=0$ on $y=0$ and take $L>0$. Set $\delta=\sqrt\varepsilon$, $M=\delta B$,
\[
 P=\frac{K\det g_\varepsilon}{\varepsilon}=-2(10q-3)b(q),
 \qquad N=\delta^2(B^2+P)/L.
\]
Gauss holds by definition. In covariant indices the two independent Codazzi equations are
\[
 L_y=M_x+\Gamma^a_{xy}II_{ax}-\Gamma^a_{xx}II_{ay},\qquad
 M_y=N_x+\Gamma^a_{yy}II_{ax}-\Gamma^a_{xy}II_{ay}.
\]
In the second equation divide by $\delta$. In both equations the right side for $U=(L-k,B)$ is now of the form
\[
 U_y=\delta\left(F(x,y,k,\delta,U)+A(x,y,k,\delta,U)U_x\right),
 \qquad U(x,0)=0 .
\]
In particular the derivative of $P$ and the term $-\delta(B^2+P)L_x/L^2$ are both present. All coefficients are jointly bounded analytic on $|x|,|y|\leq 4$, $|U_1|,|U_2|\leq c_0$ and on a small complex neighborhood of the real $k$ interval, for one $c_0>0$ and all small complex $\delta$. This follows directly from $k\geq1/4$, $b\to1$ and $\Gamma/\delta^2$ analytic at zero. No division by a latitude curvature, $p''$ or $1-p'^2$ occurs.

For clarity, local Cauchy existence at one point is insufficient. The following majorant proves existence in one fixed box for this slow system. Put $\xi=x/3,\ \zeta=y/3$, and rescale the two components of $U$ by a fixed small constant so that their holomorphic coefficient disks contain the closed unit polydisk. Uniform multivariate Cauchy bounds show that the coefficientwise absolute Taylor series of each rescaled entry of $F,A$ is bounded by
\[
 \frac{C}{(1-\zeta)(1-\xi-z_1-z_2)}.
\]
Here $z_1,z_2$ are the two formal unknowns; in particular every multinomial coefficient of the second factor is at least one. Increase $C$ for the rescaling of the two undifferentiated sources and the two derivative columns. The scalar nonnegative majorant for either component solves
\[
 W_\zeta=\frac{|\delta|C(1+2W_\xi)}
                   {(1-\zeta)(1-\xi-2W)},\quad W(\xi,0)=0 .
\]
Recursion in $\zeta$ proves coefficientwise domination of both formal solutions. The explicit small branch is
\[
 W(1-\xi-2W)=|\delta|C[-\log(1-\zeta)].
\]
Indeed $\xi+2W$ is constant along its characteristics, or one can differentiate the implicit identity. Its power series has nonnegative coefficients. For $|\xi|,|\zeta|\leq 1/2$ the discriminant at the positive majorant arguments is bounded below by $1/4-8|\delta|C\log 2$. Restrict $\delta$ further to keep this positive and $W$ uniformly small. This provides analytic solutions with $U=O(\delta)$ on $|x|,|y|\leq3/2$ and the same bound on any fixed number of derivatives on a smaller box still containing the closed unit disk. The convergent series depends analytically on $k,\delta$ locally, by the uniform majorant for complex parameters and the analytic individual recursions. In particular $L\to k,\ M,N\to0$ in every fixed $C^j$ norm there, uniformly in the whole parameter interval. Gauss and both Codazzi hold as exact equations, not only on the diameter.

On the simply connected real box integrate the first and second forms from the origin with common spatial point and oriented orthonormal frame $(e_x,e_y,e_z)$. Flatness of the Gauss–Weingarten system and its zero torsion give one registered analytic immersion. It depends continuously in $C^2$ on $k,\delta$ by ordinary parameter dependence on the integrated paths and the differential equations for its derivatives. This construction uses genuine Cartesian coordinates at the pole, and all angular periods close automatically. At $\delta=0$ the immersion is
\[
 X_k^0(x,y)=(\sin(kx)/k,\ y,\ (1-\cos(kx))/k).
\]

## Registered motion, intrinsic identification and thickness

Even at $\varepsilon>0$ the entire diameter is the **same specified circular arc** as in $X_k^0$ for that $k$. Its coordinate is signed unit meridian arclength, $\Gamma^a_{xx}(x,0)=0$ and $g_{xy}(x,0)=M(x,0)=0$. The exact spatial equations on it are $X_{xx}=k\nu,\ \nu_x=-kX_x$. Thus the separation of the material endpoints $(\pm1,0)$ is $2\sin(k)/k$ at every $k$. At either end of an arbitrary Euclidean registration the two point errors sum to at least the absolute difference of these chord lengths. Consequently
\[
 \delta_{\rm mat}\geq \frac{\sin(1/4)}{1/4}-\frac{\sin(5/2)}{5/2}>.74 .
\]
For instance $\sin(1/4)/(1/4)>1-1/96$ and $\sin(5/2)=\sin(\pi-5/2)<.61$ by the upper Taylor polynomial of degree five at $.643$. Since $0<p(r)/r\le1$ on the disk, the length of any material straight segment is at most its Euclidean length. This proves the stated diameter bound without taking a limiting metric. At the center $K=6\varepsilon$ and the principal curvatures are exactly $k,6\varepsilon/k$. For small $\varepsilon$, $q\mapsto K(q)$ decreases strictly on $0\leq q\leq1$ (differentiate its explicit rational function; the coefficient of $\varepsilon$ in the derivative is uniformly $-20$). Any congruence of the two disk images must carry their unique intrinsic curvature maximum to itself. The distinct unordered absolute principal pairs there exclude it, allowing reflections. The images are compact and the translations in any sequence with bounded Hausdorff distance are bounded, so the infimum over $E(3)$ is attained.

For the reference disks, the signed normal maps are cylindrical coordinates with radius $1/k-d$, angle $kx$ and axial coordinate $y$. On $[-.37,.37]$ the radius is strictly positive uniformly in $k$, and the angle width $2k\le5<2\pi$ makes these maps injective. Their differentials have full rank with a common positive lower singular value; the least tangential factor is $1-.37(5/2)=.075$. Uniform $C^2$ convergence of $X_k$ on a neighborhood implies uniform $C^1$ convergence of the normal maps and preserves injectivity at fixed $\varepsilon>0$ sufficiently small. Explicitly, on pairs at sufficiently small material distance use the old minimum singular value and uniform continuity of the new differentials along the straight product segment in the convex parameter domain. The complementary pairs have uniformly positive old image separation by compactness in the points and $k$.

There is also an ordered two-sided tangent-ball estimate, stronger at the rim than simply checking collisions among normal fibers. On the unperturbed disks,
\[
 |X'-X|^2=2(1-\cos(k(x'-x)))/k^2+(y'-y)^2,\qquad
 |(X'-X)\cdot\nu|=(1-\cos(k(x'-x)))/k .
\]
On separated pairs the radius $.37$ inequality is strict with a common positive margin. On near pairs Taylor's formula in the Cartesian parameter segment gives an upper limit for $2|(X'-X)\cdot\nu|/|X'-X|^2$ at coincident labels bounded by $\max |\kappa_i|$. The expansion is uniform in $k,\varepsilon$ including the boundary by $C^2$ convergence on a neighborhood and a uniform positive singular value for $DX$. This limit is near at most $5/2<1/.37$ as $\varepsilon\downarrow0$. Thus a single small $\varepsilon>0$ works for all labels, ordered pairs and all times. No assertion about the larger normal cone of the disk considered as a set with boundary is needed here.

The exact analytic power series above gives directly refinable material positions on this fixed input by convergent truncation and integration. A closed continuation with diameter at most $2.46$ would inherit the displacement threshold from these two material points. One must still solve its spatial and metric matching for the time-dependent rim: a single completion of the geometry, a fixed rim taken from a different $k$, or reparameterizing a single disk image does not furnish that continuation.