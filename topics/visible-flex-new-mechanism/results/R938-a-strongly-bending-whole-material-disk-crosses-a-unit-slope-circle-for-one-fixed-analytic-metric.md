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
The apparent quotient by $q$ is polynomial. The metric is positive on a neighborhood of the disk. On every fixed bounded complex Cartesian polydisk its Christoffel symbols are analytic and $O(\varepsilon)$, uniformly for small $\varepsilon$. In particular $g_\varepsilon$ does not change with the position parameter, mesh or demanded accuracy. The strictly negative curvature at $r=\sqrt{3/5}$ precludes the standard rotational embedding there continuing to its exterior. Here the complete specified spatial Cauchy curve is a *diameter*, and the spatial data on circular latitudes are produced by the solution. This differs from the hypotheses on an already registered round parallel in [R927](R927-propagation-across-all-curvature-layers-of-the-two-rim-frozen-material.md), the flat-cuff obstruction [R1222](../../visible-flex-larger-amplitude/results/R1222-a-flat-round-cuff-on-a-C2-surface-cannot-be-followed-immediately-by-a-complete-collar-of-strictly-negative-Gaussian-curvature.md), and the flat disk bend and separate incoming negative shoulder of [R925](R925-a-noncharacteristic-ambient-interface-and-two-nonrigid-circle-ports.md).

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

## What a common closed cap would have to preserve

For a closed $C^2$ surface of reach at least $r_0$, two points at Euclidean distance $c<2r_0$ have intrinsic distance at most $2r_0\arcsin(c/(2r_0))\leq\pi c/2$. This is the reach–intrinsic distance estimate (see Boissonnat, Lieutier and Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, [Theorem 1](https://doi.org/10.1007/s41468-019-00029-8)). Such a shortcut is in the **closed surface**, so it applies also when the two points are on opposite sides of a retained patch. The same intrinsic distance is at least the initial Euclidean distance of their material labels.

Apply this with the two labelled ends of the circular-arc diameter. Set $c_0=2\sin(1/4)/(1/4)$ and $c_k=2\sin k/k$. Even if the sought diameter is measured only at the initial phase, it is at least $c_0$. Thus the proposed reach ratio would force $r_0=c_0/10>.197$. At $k=3$ one has $c_3<.095<2r_0$, immediately contradicting the preceding distance inequality. There is a stronger test already at $k=5/2$. Extend both outward material unit radial geodesics by a common length $h$ on the closed sphere. Choose the continuations once on the **common material** and use them at both times. For a common $C^1$ positive metric the geodesic equation has continuous coefficients and a local Peano solution for each initial tangent. Its speed is conserved and compactness of the closed material unit tangent bundle gives continuation to the needed finite length. Uniqueness of the continuation is unnecessary. At the terminal ends the two outward tangents have first components $\cos k,-\cos k$ and equal vertical components $\sin k$. Each continued arc stays within $h^2/(2r_0)$ of its initial tangent line at length $h$, because its spatial acceleration is bounded by $1/r_0$. If $\cos k<0$ and $c_k+2h\cos k\geq0$, the new terminal chord is at most
\[
 c_k+2h\cos k+h^2/r_0 .
\]
The initial chord of the same two points is at least $c_0-2h$. At $k=5/2$ put $h=r_0|\cos k|$. Then $c_k-2r_0\cos^2 k>0$ and the terminal upper bound is $c_k-r_0\cos^2k<.36<2r_0$ (for example $.59<\sin(5/2)<.61$ and $.79<-\cos(5/2)<.82$ suffice). Its closed intrinsic distance would be $<.57$, whereas $c_0-2h>1.6$. **Thus this exact round-generator disk family cannot itself extend with one common closed metric and the required reach.** This exclusion uses positive reach and common labels, and is consistent with its two-sided disk inequalities.

Independently, for a geometrically closed extension of the *whole round material disk*, the bounded component contains the open interior tangent ball of every radius $r_0$ strictly below the reach, and hence also the limiting closed balls at that radius. For the two disk points $(0,\pm1)$ the actual coordinates and normals converge uniformly to $(0,\pm1,0)$ and normals having zero $y$ component. The two interior ball centers thus have $y$-coordinate separation $2-o(1)$. The diameter of the closed surface equals that of the enclosed body, so $D\geq2+2r_0-o(1)$. With $r_0=.1D$ this forces $D\geq2.5-o(1)$. The next geometry reduces this transverse material width and changes the actual outgoing tangents.

## A distinct long material disk with a curved return and two separated wings

Fix the elliptical material domain $x^2+(10y)^2\le1$. It contains the entire material circle of radius $.09$ and a positive-width complete neighborhood of that circle. In the preceding metric replace $r^2-1$ by $r^2-a_0$, $a_0=27/2000$. The complete transversely crossed $p'=1$ circle is now exactly $r=\sqrt{3a_0/5}=.09$. On its outer side the true metric continues through the whole ellipse and a connected neighborhood of its rim. The material order and all Cartesian labels are common across the entire motion. The curvature changes from positive to negative at $r=\sqrt{3a_0/10}$. It satisfies $K(0)=6a_0\varepsilon$.

In the Cauchy data on $y=0$, use a time parameter $\lambda\in[0,1]$ and prescribe
\[
 L=(1-\lambda)/2+\lambda k_1(x),\quad M=0,\qquad
 k_1(x)=b_0+(K_0-b_0)
 \left[\frac1{1+e^{m(x-a)}}-\frac1{1+e^{m(x+a)}}\right],
\]
where $b_0=.002,\ K_0=3.9,\ m=2000,\ a=(1.568-b_0)/(K_0-b_0)$. This is an explicit positive analytic even curvature, strictly below $K_0$. To apply the fixed-box construction, subtract this nonconstant analytic datum from $L$ before forming $U$. Its bounded derivative on any smaller complex neighborhood is absorbed in $F$. There is a common complex neighborhood of the *real* $[-1.01,1.01]$ on which the data are holomorphic and uniformly separated from zero, by positivity, compactness and a finite cover. Cover that interval by finitely many smaller $x$ disks in the majorant proof. Only the affine $x$ scale and the uniform constant $C$ need change; the $y$ scale stays fixed because $g,\Gamma$ and the prescribed data extend holomorphically in $y$ as before. Solutions on overlaps agree by their power series in $y$ and analytic continuation. This gives one uniform $\varepsilon_0>0$ for the whole closed parameter interval, with convergence on a fixed larger real rectangle. All time-dependent solutions develop as before.

Write $\theta_\lambda(x)=\int_0^x L(v)\,dv$. In every true $\varepsilon$-solution the diameter in $y=0$ has tangent $(\cos\theta_\lambda,0,\sin\theta_\lambda)$ exactly. For $\lambda=1$ the smooth window in square brackets has integral $a$ on the positive half-line; it is the difference of the two decreasing logistic tails. Its $L^1([0,\infty))$ distance from $\mathbf1_{[0,a]}$ is at most $(2\log2+e^{-ma})/m$. This follows by subtracting the logistic step centered at $a$ and integrating separately on both half-lines; its removed tail centered at $-a$ has integral at most $e^{-ma}/m$. Consequently the angle differs by less than $.0028$ from the piecewise linear integral of the sharp curvature $K_0$ before $a$ and $b_0$ after $a$. At $x=1$ the omitted logistic tail is below $e^{-m(1-a)}/m$, giving $1.567<\theta_1(1)<1.568<\pi/2$. The two actual outward ends point slightly away from one another. The integrated cosine obeys
\[
 .25< A_1=\int_0^1\cos\theta_1\,dx <.263 .
\]
For the upper bound use $K_0a>1.566$, $\cos(K_0a)<.0048$ and the preceding $.0028$ error to get $A_1\leq1/K_0+(1-a)\cos(K_0a)+.0028<.263$. For the lower bound $\theta_1(x)\le K_0 x$ and $\theta_1(x)<\pi/2$ on the entire interval, so $A_1\geq1/K_0>.256$. Both inequalities use the true smooth curve. The initial half chord is $2\sin(.5)> .9583$. **The resulting true pair therefore gives $\delta_{\rm mat}>.695$ on every common closed completion of these motions, independently of all Euclidean alignments.** The sufficient diameter budget from this pair is $D\leq2.31$. At that diameter the terminal chord is greater than $.512>2(.231)$, and its outward tangent points away. The preceding short-chord and inward-tangent contradictions for this pair do not apply. These tests say nothing about shortcuts in a proposed free cap.

At $\varepsilon=0$ every intermediate generator $\gamma_\lambda$ has strictly increasing tangent angle throughout $[-1.005,1.005]$, with its total range strictly below $\pi$: for the final phase $\theta_1(1.005)\le 1.568+.005 b_0$ by the full logistic mass $a$, and the intermediate angles are linear interpolants. Every normal curvature is bounded by $3.9$. All ordered tangent-ball inequalities actually hold at radius $1/3.9$ against the full generated sheet there. To see the nonlocal part, orient the planar curve by increasing $x$, with exterior normal $\nu=(\sin\theta,-\cos\theta)$ in its bend plane. For $x_1<x_2$ the identity
\[
 (\gamma_2-\gamma_1)\cdot\nu_2
 =\int_{x_1}^{x_2}\sin(\theta_2-\theta(x))\,dx
 \ \geq\ (1-\nu_1\cdot\nu_2)/3.9
\]
uses $\theta'\le3.9$ and angle differences in $[0,\pi)$. The reversed ordering follows by measuring from $\nu_1$. Thus each inner-offset point $\gamma_1-\nu_1/3.9$ lies on the inner side of every support line $\gamma_2-\nu_2/3.9$. The parallel body of their convex hull by the disk of radius $1/3.9$ contains every inner tangent ball and has the original $\gamma$ points on its boundary, with their true outer normals. Both ball inequalities follow; adding a free $y$ direction only increases squared chord length. The cylinder's normal fibers at different signed distances $|d|<1/3.9$ are a subset of the mutually disjoint parallel boundaries of that same convex core. At a fixed signed distance, injectivity follows also from $(\gamma+d\nu)'=(1+d\theta')(\cos\theta,\sin\theta)$ and $\cos\theta>0$. Compactness and the earlier two near/far arguments now yield injective normal fibers and both ordered inequalities at radius $.24$ on the *actual* $\varepsilon>0$ disk, simultaneously for every $\lambda$. Position and second form across its complete negative-curvature exit are supplied by this single common-metric solution. The intrinsic maximum $K(0)$ is unique on the ellipse for small $\varepsilon$, and $L(0)$ differs at the two endpoints of the family. The same central-point curvature argument separates the disk images.

A closing experiment for this new input needs a free material disk and its time-dependent rim measured on the ellipse, not a polar re-registration of a static cap. In particular, an intrinsic path through the new part between the two distinguished endpoint labels must have length at least $4\sin(.5)>1.916$ at **every** time. Any shorter cap shortcut conflicts with the exact initial-world chord even if the final rim and both of its normal balls fit. The radial metric in the retained patch with these fixed parameters can be refined by convergent analytic series and ordinary differential equations; no claim about the accuracy, existence or thickness of the unsolved complementary material disk follows from such refinement.