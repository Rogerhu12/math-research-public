# Transport of the tangent planes rules out the initial outer product of the two-turn sphere at one ppm

**Proved.** In the [two-turn construction with one hyperbolic neighborhood](R940-one-hyperbolic-metric-through-both-complete-crossing-geodesics-and-all-four-moving-walls.md), the current four-disk filling at the initial time has to change. This applies to sufficiently close smooth preparations. Keep the initial intrinsic lengths arbitrarily close to those of the limiting carrier in the sense specified below. In the last pose prescribe the outer band only to height $.10$ and use the existing middle strip. Even a single upper side already prevents an embedding with the required reach and one ppm Gram error to a common metric. The unassigned region in the last pose is free, including its material registration. This is the version that [passes the endpoint projection inequalities](R940-a-unit-height-on-the-moving-inner-walls-of-the-two-turn-sphere.md) on all initial paths between the marks.

For a flat smooth isometry, an area test on the tangent planes can transport a cylindrical boundary through an unknown region. The issue here is to keep the test at a prescribed positive metric error without differentiating that error. We use a form on the space of **oriented affine planes**, so the integral depends on positions as well as normals. A conformal scale estimate controls the error. A separate test at the unknown upper edge allows all tangent planes consistent with the reach and the marked lengths. There is no requirement that the last pose be developable or be a tube over a planar curve.

## 1. Data used

Write horizontal coordinates as $(x,z)$ and vertical coordinate as $y$. Use the right side, with the horizontal origin on the axis at the middle cut of axial label $.10$. Put
$$
 \begin{gathered}
 D=3.25,\quad A=1.605,\quad J=.345,\quad B=D/A,\quad C=D/J,\\
 b=1.004,\quad R=B+b,\quad W=C+b,\quad a=.87,\quad H=1.91 .
 \end{gathered}
$$
The coordinate $m$ here is arclength on the outer parallel **from the beginning of the first turn**, omitting the straight lead. Take $v$ as height above the band edge, so $y=.10+v$ initially. The rectangle and a slightly larger one are
$$
 Q=[3.65,8.40]\times[-.10,.60],\qquad
 Q'=[3.60,8.45]\times[-.10,.65].
$$
Both are in the initial vertical product with flat metric $dm^2+dv^2$. Allow a vanishing perturbation of lengths, including in a fixed larger vertical product chart around it. The chart can be taken with margin $.70$ on both sides in $m$ and extending to absolute heights $1.88$. These comparisons use separate parallel arclength and actual height on the ideal product. They are unchanged by any common pullback of the two material charts.

In the target the prescribed limiting positions and outward normals through $-.10\le v\le0$ are
$$
 \begin{split}
 n_\psi&=(\sin\psi,-\cos\psi),\qquad T_\psi=(\cos\psi,\sin\psi),\\
 \alpha(m)&=J+(m-D-bJ)/R,\\
 O&=(a+(W-R)\sin J,\ W+(R-W)\cos J-b),\\
 X_h&=O+R n_{\alpha(m)},\qquad y=.10+v,\qquad N=(n_{\alpha(m)},0).
 \end{split}                                                     \tag{1}
$$
Here $X_h$ denotes the horizontal part. This whole interval of $m$ is on the second turn in the target, since $D+bJ<3.60$ and $2D+b(A+J)>8.45$. Require convergence of positions and first derivatives and of normals with first derivatives on this fixed low strip. The metric has a smooth even germ across $v=-.10$, as it does in the prescribed hyperbolic chart.

The only additional target marks needed are two points on the middle cut. Put $D_*=H-.70=1.21$ and take $d=3.32,3.57$. With $\theta=(d-D_*)/b$ their limiting positions and normals are
$$
 M_d=(0,-b\cos\theta,H+b\sin\theta),\qquad
 N_d=(0,-\cos\theta,\sin\theta).
$$
From these marks to the upper edge $v=.60$ of $Q$ use the **upper bounds** on initial lengths in Section 4, up to vanishing additions. Thus there is no intrinsic hypothesis elsewhere in the unknown disks.

We argue by contradiction along arbitrarily close preparations. As in the diameter computation of the raised-wall proof the initial diameter exceeds $9.981$ in the limit, so the target principal curvature bound may be taken to be $1/.998$. We use $k=1.003$ where indicated to round up. A common squared-length error at most $10^{-6}$ gives between the two poses length factors bounded by $\sqrt{(1+10^{-6})/(1-10^{-6})}$. We may therefore use
$$
       \Lambda=1.000001015
$$
as the upper bound for both length factors, including the changes on the vertical product. We can use smooth targets in the argument. Smooth a $C^2$ target arbitrarily closely in $C^2$, keeping a smaller open germ about the equator unchanged. Both the length and curvature estimates have room for this, and the remaining prescribed data need only converge. This smoothing does not have to preserve the reach since only its curvature consequence will be used.

## 2. The transported integral

Represent the outward unit normal as $N=(\cos\gamma\,n_\psi,\sin\gamma)$. The representations can be continued over the rectangle with $|\gamma|\le.609$, as follows also from Section 3. Put
$$
 \begin{gathered}
 t=\tan\gamma,\quad z=y-.10,\quad
 \psi_0=\alpha(5.95),\quad c=.675,\quad p=5.3,\quad l=.10,\\
 H_* = .155-p(1-\cos(\psi-\psi_0))
       +(X_h-O)\cdot n_\psi-R+(z-c)t-lt^2,\\
 U=(X_h-O)\cdot T_\psi-p\sin(\psi-\psi_0),\qquad V=z-c-2lt .
 \end{gathered}                                                    \tag{2}
$$
On the surface, $n_\psi\cdot dX_h+t\,dz=0$. Consequently
$$
 \begin{split}
 dH_*&=U\,d\psi+V\,dt,\\
 \Psi&=(H_*)_+^2\,d\psi,\qquad
 d\Psi=\pm G K\,dA,\qquad
 G=2(H_*)_+ V\sec^3\gamma . 
 \end{split}                                                      \tag{3}
$$
The last identity uses the oriented area element $\pm\cos\gamma\,d\gamma\wedge d\psi$ on the normal sphere. The sign is fixed. Here $K,dA$ are those of the target. The coefficient $G$ is locally Lipschitz. Where $H_*>0$ its differential is
$$
 2\sec^3\gamma\big[
   H_*\,dz + VU\,d\psi+
   (V^2\sec^2\gamma+H_*(-2l\sec^2\gamma+3tV))\,d\gamma
 \big].
$$
To bound the norm of the last two terms inside the brackets use $k$ times their Euclidean norm in the coframe $(\cos\gamma\,d\psi,d\gamma)$. This is the operator norm bound on the differential of the normal.

On the bottom edge the absolute integral of $\Psi$ converges to
$$
 \int\big[.155-p(1-\cos r)\big]_+^2\,dr
 \ \ge\ \frac{16}{15}(.155)^{5/2}\sqrt{2/p}>.00619 .              \tag{4}
$$
The angular interval $r=(m-5.95)/R$ contains the support about zero. We used $1-\cos r\le r^2/2$. Sections 3 and 4 prove
$$
 \begin{gathered}
  H_*<0\quad\text{on the two vertical sides and on the upper side},\\
  \|\nabla G\|_{L^2(Q,dA)}<2.12 .
 \end{gathered}                                                    \tag{5}
$$
Thus the integral is forced through the interior. We give the numerical details because the support comparison at the upper side depends on the actual lengths on the opposite part of the initial disk.

## 3. All interior positions and normals

Consider a target point with label $(m,v)$ where $0<v\le.60$. Take a shortest geodesic to it from the curve $v=0$ in $3.60\le m\le8.45$, with initial label $m'$. The competitor at $m$ has length at most $\Lambda v$. The minimizing arc stays in the larger vertical chart, by the lengths needed to leave that chart measured from $(m,v)$. Hence
$$
 v/\Lambda\le L\le\Lambda v,\qquad
 |m'-m|\le v\sqrt{\Lambda^4-1}<.00125 .                            \tag{6}
$$
The initial point is interior to the stated curve. The tangent there is vertical up, up to a uniformly vanishing error, by orthogonality to this almost circular arc and tangency to the prescribed surface. The choice of upward orientation follows because an arc starting down would cross $v=0$ again. Such a crossing cannot be outside the stated curve: one may first minimize from the larger $v=0$ interval in the chart, using (6) to see that the same minimum is attained in the interior of the shorter one.

All bounds below may first be used on limiting data. For example, a sequence of points on the targets has a subsequence with convergent labels, closest labels, endpoint positions and normals. The estimates for these limits have no errors from the convergence of the prescribed arcs. Strict allowances in the estimates then give the indicated bounds on sufficiently close preparations. At $v=0$ simply take the zero length.

Write $\delta=\psi-\alpha(m')$, and denote the horizontal displacement of the arc in the basis $n_{\alpha(m')},T_{\alpha(m')}$ by $(w_n,w_T)$. For $v$ in a cell of midpoint $v_0$ and half-width $b_v$ set
$$
 \begin{gathered}
 L_+=v_0+b_v+.000002,\quad Y=k^2L_+^3/6,\quad Z=kL_+^2/2,\\
 z_-=v_0-b_v-.000002-Y,\quad d_0=1-k^2L_+^2/2 .
 \end{gathered}
$$
The program rounds $Y,Z$ further upwards. Then
$$
 \begin{gathered}
 \cos\gamma\cos\delta\ge\cos(kL_+),\qquad
 |\gamma|,|\delta|<.609,\qquad
 z_-\le z\le L_+,\quad |w_T|\le Y,\quad |w_n|\le Z,\\
 w_n\le Z-\frac{(kL_+-w)_+^2}{4k},\qquad
 w=\frac{Z|\sin\delta|+\max(-t,-t d_0)}{\cos\delta}.
 \end{gathered}                                                    \tag{7}
$$
In fact the normal turns at speed at most $k$. The unit tangent turns at speed at most $k$, with derivative in the current normal direction. Its vertical component at arclength $u$ is at least $1-k^2u^2/2$. Its component in $T_{\alpha(m')}$ has absolute value at most $k^2u^2/2$ by integrating $k$ times the bound $ku$ on the corresponding normal component. Orthogonality to the final normal now bounds the final tangent component along $n_{\alpha(m')}$ by $w$. On the arc this component is at most $\min(ku,w+k(L-u))$. Integration gives the second line with $L$ in place of $L_+$. Replacing $L$ by $L_+$ is valid: $w\ge-kL$ in every possible case and the expression is increasing on this range.

For the angular bounds in the calculation put $r=\alpha(m')-\psi_0+\delta$. Equations (1)–(2) give
$$
 \begin{split}
 H_*&\le .155-p(1-\cos r)-R(1-\cos\delta)
      +w_n\cos\delta+Y|\sin\delta|+(z-c)t-lt^2,\\
 |U|&\le |R\sin\delta+p\sin r|+ Z|\sin\delta|+Y .
 \end{split}                                                      \tag{8}
$$
The first line uses $z\in[z_-,L_+]$ and the refined upper bound on $w_n$. For $|V|$ use the absolute maximum on the $z,t$ cell, and similarly for $-2l\sec^2\gamma+3tV$.

The routine **energy** of the [verification program](../scripts/r940_transport_the_tangent_planes_across_the_initial_outer_wall_of_the_two_turn_sphere.js) uses 60 cells of $v$, 190 of $m$, 98 of $\delta$ and 62 of $\gamma$. The intervals for $m'$ expand the $m$ cells by $.00125$ on each side. It discards cells violating the first bound in (7), then uses (8) and the differential following (3). For each $m,v$ cell take the maximum norm over all surviving angular cells where the support can be positive, or zero if none. The upper sum of squared norms times flat area is below $4.341$. On the first and last $m$ cells the support is strictly absent, including at the sides. In fact even the test before the final support comparison only requires the extra angular check on those cells when the part of the bound omitting $-p(1-\cos r)$ is nonnegative. In a discarded cell with that part strictly negative the side conclusion is already strict.

On $-.10\le v\le0$ the limiting $G$ is $2[.155-p(1-\cos r)]_+(v-c)$ with $r=(m-5.95)/R$. The sides are again outside the support. On this strip the limiting derivative bounds are $.31$ in $v$ and $.67$ in $m$, supported on a width less than $1.50$. The integral of their squares is below $.083$. The bounds hold in the limit since the data converge in first jets of the position and normal and the limiting support boundary has area zero. Including the area factor at most $\Lambda^2$ above $v=0$, the sum gives the norm bound in (5).

## 4. No tangent plane in the support on the top side

Use the same notation at $v=.60$. Divide $3.65\le m\le8.40$ into 1900 equal cells of length $.0025$, with center $\xi$. The initial upper-bound paths run from $M_d$ through the straight lead, first turn and possibly part of the second turn to $(\xi,.60)$. They end on the outer wall at absolute height $.70$.

Here is their length calculation. Use the transverse arclength $u$ from the outer height $.70$ going up and over the shoulder to the inner side, so the middle end has $u=d$ and the outer end has $u=0$. Start with a straight lead $a$. The turn angles to include are
$$
       \min(A,\xi/R),\qquad \max(0,\xi-RA)/W.
$$
Along a turn with axis radius $P=B$ or $C$ and angle coordinate $\omega$ the initial metric is
$$
 du^2+\left(P+b\cos\left(\max(0,(u-D_*)/b)\right)\right)^2d\omega^2
$$
over the range used. The lead has the ordinary product metric. Each nonempty turn has 24 equal angle steps. The routine **end0** only proposes values of $u$ at the station knots. The upper bound in **pathLength** uses the rounded proposals as exact decimal multiples of $10^{-6}$, checks their endpoints and range and takes linear interpolation. On a step of angle $\sigma$ and transverse change $\Delta u$, parameterized on $[0,1]$, the speed has Lipschitz constant at most $\sigma|\Delta u|$. Thus 32 midpoint values with the added allowance $\sigma|\Delta u|/(4\cdot32)$ give an upper bound. A very short interval immediately after the join uses the path for $\xi=4.8614$ followed by a horizontal segment on the wall. The same arclength calculation applies through the small remaining part of the first turn. Denote the resulting upper bound by $L_d(\xi)$. The last horizontal adjustment from $\xi$ to $m$ costs at most $.00125$.

For a unit vector $e$ write $P(u)=\arcsin |u|-|u|$. Any target path of length $L$ from $M_d$ to the top mark $X$ must satisfy
$$
      L\ge e\cdot(X-M_d)+.998[P(e\cdot N)+P(e\cdot N_d)] .          \tag{9}
$$
Indeed the angle to a tangent plane can decrease at speed at most $1/.998$ along the path. Integrating the two endpoint projection deficits gives (9). They do not overlap: the horizontal first-coordinate difference already exceeds $4$ on this edge by (1), (6) and (7). For example the arc in (1) here has $.36<\alpha<1.95$ and its center has first coordinate above $3.36$. The small smooth allowances do not affect the separation.

The routine **top** checks incompatibility with $H_*\ge0$ for all such marks. The details of the covering inequalities follow. Use the 75 directions with
$$
         e_z=.06i,\quad e_y=-.08j,\quad
         -5\le i\le9,\quad 2\le j\le6,\quad
         e_x=\sqrt{1-e_z^2-e_y^2}.
$$
In each direction define
$$
 \begin{split}
 u_1&=e_h\cdot n_{\alpha(\xi)},\qquad
 u_2=e_h\cdot T_{\alpha(\xi)},\\
 R_e&=\max_{d}\left[e\cdot((O+R n_{\alpha(\xi)},.70)-M_d)
             +.998P(e\cdot N_d)-L_d(\xi)\right].
 \end{split}
$$
We have $|m'-\xi|\le \Delta=.00250$. With $Y,Z$ from (7), a necessary inequality is
$$
 \begin{split}
 0\ge\ &u_1 w_n+R_e+
 .998P((u_1\cos\delta+u_2\sin\delta)\cos\gamma+e_y\sin\gamma)
 -|u_2|Y\\
 &-\Delta\left(|u_2|+\Delta/R+(Y+Z)/R\right)-.00125-.00006-\Delta/R .
 \end{split}                                                      \tag{10}
$$
The bound on changing the circular base point follows by integrating its projected tangent over the interval of length $\Delta$. The next correction rotates the displacement basis by at most $\Delta/R$. The final $\Delta/R$ allows for the rotation in the normal itself, since $N\mapsto P(e\cdot N)$ is 1-Lipschitz in spherical distance. Indeed it is $\phi-\sin\phi$ for the angle $\phi$ to the plane with that normal. The $.00006$ covers the upper length factor on paths of length below 10, the vertical allowance $.000002$ in (7), and vanishing perturbations. For example any offer of length at least 10 can be dropped. Its term in (10) is automatically negative: the three components of the position difference including the horizontal displacements have magnitudes below $6.65,4.5,2.25$, respectively, by (1) and (7). The sum of the two angular charges is less than $1.15$.


A box for $\delta,\gamma$ is discarded first by (7), or by strict negativity in (8). Otherwise the requirement $H_*\ge0$ gives a lower bound on $w_n$ by using (8) with $w_n\cos\delta$ omitted and dividing its negative by $\cos\delta$. The upper bound is (7). At the box center compute the normal penalty in (10), decreasing it by the Euclidean norm of the two angular half-widths. This suffices by the spherical metric $d\gamma^2+\cos^2\gamma\,d\delta^2$. If the resulting lower bound on the right of (10) is positive at both ends of the allowed interval of $w_n$ in some direction, (10) fails. The program bisects the larger angular dimension until one of the exclusions applies. The cover closes with no undecided box.

## 5. The curvature budget

Use the [conformal calculation](R940-a-conformal-frame-excludes-the-terminal-product-in-the-delayed-turn-at-one-ppm.md), Section 2, on $Q'$. For precision, outside the $.035$ enlargement of $Q$ in the three directions other than the bottom, interpolate the metric smoothly to the Euclidean one near the corresponding sides of $Q'$. Choose the cutoff constant in the vertical direction near the bottom so the even germ is retained. This preserves the length bounds throughout. Integrate the harmonic horizontal coordinate and its conjugate on the reflected torus as in that proof. The scale $s$ of this conformal map satisfies, for $\ell=\log s$,
$$
             \Delta_g\ell=K,\qquad \partial_\nu\ell=0
                   \quad\text{on the bottom}
$$
on the unchanged region, where $g$ denotes the actual target metric.

Here are the constants needed in that argument. Put $\epsilon=\Lambda-1$. The $L^2$ bound (6) there gives
$$
 \|s\|_{2,\rm flat}\le\frac{\sqrt{4.85\cdot .75}}{1-\sqrt2\epsilon}<1.908,
 \qquad \|s-1\|_{2,g}<.00000275 .
$$
The same polar-disk estimate there, using $k=1.003$ and an even reflection at the bottom, gives $s>.98$ through the $.020$ enlargement. Indeed the required metric and curvature bounds hold for a further distance $.015$ beyond this enlargement. The first estimate uses disks of radius $.008$ and gives $s<1.003$ through the $.026$ enlargement. The second uses disks of radius at most $.006$ about points of the $.020$ enlargement, including the comparison with the disk of radius $.005$ about a point at distance below $.001$. In both estimates the reflected $L^2$ error is below $.00001354$ as required there. These distances can be taken with a slight inward shift of the second enlargement if needed for the factor $\Lambda$.

Thus $\|\ell\|_{2,g}<.00000284$ over the $.0199$ enlargement. Take a Lipschitz cutoff $\chi$ equal to one on $Q$, decreasing linearly in flat distance to zero at $.0199$ outside it within $Q'$, so $|\nabla_g\chi|<51$. Testing with $\chi^2\ell$ yields
$$
    J_*^2\le .00000284(1.94+102J_*),\qquad
    J_*=\|\chi\nabla\ell\|_{2,g}<.00251 .
$$
Integrate (3) by parts on $Q$ using (5) and the bottom Neumann condition. The result is
$$
        \left|\int_{\partial Q}\Psi\right|
          =\left|\int_Q G K\,dA\right|
          \le 2.12\,J_*<.00533 .
$$
This contradicts (4) since all three other boundary contributions vanish.

## 6. Reproduction and applicability

Run the linked JavaScript file without arguments. The V8 run on December 13, 2026 using commit `be4171b311ddf4cdb3b171c99bba8d423ccc934e` gave 5,026,224 active cells in the energy check and the upper integer 434009 in units of $10^{-5}$ for the squared integral. The other two energy entries are a side maximum after the first support test in units of $10^{-6}$ and an auxiliary lower sum in units of $10^{-8}$ for the bottom. The top check visited 657024 boxes, excluding 67011 by the support test and 256983 by the path price, with other leaves removed by the normal angle bound. SHA-256 of the one-line output including LF was `6e086c3d2b85f815e5c16476101b0b7e495d8628ea3ce23a9decb5849a0b9258`. This was a direct run, with no Actions job.

For clarity about numerical allowances:

* The interval endpoints in **deltaRange** and **latitude** use monotonicity of sine, cosine and tangent on the indicated sides of zero. In the energy check all angles for these routines have absolute value below $1.46$. The trigonometric values in the checks use degree 35 or 36 Taylor sums at arguments of absolute value below 4. The truncation is at most $4^{36}/36!$ and the sum of absolute terms is below 55. Even allowing $150$ binary64 operations per term at this absolute sum gives error below $2\cdot10^{-12}$, including the argument rounding here. The padding on the angular ranges is $10^{-9}$, with cosine denominators above $.81$ where reciprocals are used. The range estimates (7) are taken with slack in $L_+,z_-$ and the speed bound. Strict upper and lower support estimates in the top test use an extra $10^{-8}$ in $F$, and clearance $10^{-7}$ in the support rejection. In the energy test the angular ranges are expanded in the favorable direction and there is a further $10^{-9}$ in $F$. All support and normal-component bounds after angular evaluation use fewer than 100 elementary operations on values below 30 in absolute value with denominators above $.8$, and rounding below $10^{-10}$.
* Checked square roots are nonnegative with residual below $2\cdot10^{-14}$ times one plus the square. The square roots of small sums of squares for the path, gradient and angular toll have $10^{-12}$ added to the input. This more than covers the residual and input error for the path and toll, where the unpadded inputs are below 20. For the gradient one may increase the resulting norm bound by $10^{-6}$ for each cell before forming the upper sum: the change in each of the two components inside the norm from arithmetic after forming the ranges is below $10^{-9}$ and even the absolute square root error at small input is below $2\cdot10^{-7}$ by the residual test. The sum over only 11400 material cells, including this change, is still below $4.341$. In **pen**, cap the argument at $.997$ by monotonicity, halve the angle twice, and use the lower alternating sum for the arctangent through power 27. The cap keeps the square root above $.077$ and the derivative of the penalty below 13. The extra $10^{-8}$ subtracted there covers the dot product, square roots, divisions and sum. The path allowance $10^{-7}$ exceeds the accumulated arithmetic error for at most 1537 lengths, and the final test in (10) has clearance $10^{-6}$. The optimizer before rounding the path data is immaterial to the proof.

In applying the result, take the initial chart before the relative area adjustment. The profile smoothing converges on the vertical products in first jets and the common low strip of the hyperbolic preparation has its true even metric near the equator. The target on the compact part of the second turn in (1) has the asserted convergence also for the normal derivatives: the planar curvatures converge to the circular value, stay bounded away from zero here, and the mixed and vertical entries tend to zero. This follows by the characteristic estimates in Section 3 of the hyperbolic construction with a fixed smoothing first, then a sufficiently small curvature scale. The additional central controls are supported away from this part of the outer wall. The target marks on the middle cut converge in position and normal. Each of the finitely many comparison paths uses the continuous transverse coordinate and the station labels on the initial side. Its length converges by boundedness of the first derivatives and convergence away from the joins, or the short horizontal adjustments can be taken directly in the product. Thus the numerical obstruction applies to sufficiently close versions of the actual smooth family.

The comparison leaves the hard strips themselves available. A new initial filling could change the transverse costs to the middle, or introduce enough curvature or strain relative to the initial product to change the transport budget (3). The proof makes no exclusion for those altered data.
