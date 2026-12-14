# A flat open grid on a thick motion with all six axis feet fixed

**Geometric result.** Start from the [registration with global control](./R940-one-realized-metric-on-the-three-crossing-mirrors-with-a-global-extension-budget.md). The hypothesis is a compact time family $X_t$ continuous in spatial $C^2$, with the coordinate reflection symmetries, the same full metric on the three mirror circles $E$, and the bounds there. Use the common smooth network charts below. The numerical application to the three-length family uses the corrected angular integration in run 49393235707, which retains the calibration estimates in that result.

There is a new continuous family $Y_t$ of spatial $C^2$ embeddings with the following properties.

* All six axial positions at every time are unchanged. The physical change can be arbitrarily small in spatial $C^1$.
* For any preselected clock $c$ use the single comparison $H=Y_c^*I$. On a **fixed open neighborhood of the entire network** one has $Y_t^*I=H$ at all times. The neighborhood consists of straight transverse strips meeting on planar squares about the six axis points. In the strip coordinates the common metric is $ds^2+dr^2$. The complementary regions are eight disks related by reflections.
* The whole-sphere comparison is below $.00372$ when the previous global bound is $.00371$. The radius of the complete two-sided tube is at least $.29869$ when the original lower bound is $.298719$. In particular with the calibrated diameter and landmark data, the new $D<2.986561$, the tube radius exceeds $.10001D$, and some common time has $\delta_{\rm mat}>.30015D$ and $\delta_{\rm E}>0$.

In these statements “fixed” for the positions means unchanged from the moving input at that same clock. The physical modifications change the intrinsic metric. They replace the Gaussian curvatures at the mirror arcs and at their crossings by zero. This avoids the hypothesis of nonzero curvature in the [mirror sign test](./R940-the-order-of-two-overlapping-mirror-chords-with-a-common-curvature-profile.md) on this network. The interior disks still require a whole-metric solve. No one-ppm comparison on them is asserted.

## Common coordinates

Use a smooth metric with the prescribed network jets of order zero, supplied in the [mirror registration](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md). Indeed after applying its correction at $c$ as a *common* coordinate change the restriction to $E$ is this smooth metric for every clock. The following construction requires no higher derivative of the induced metric.

Use charts in which the intersecting arcs are coordinate lines, each parameter is intrinsic arclength on its axis, and along either axis the coordinate basis is orthonormal. To obtain such a chart start with exponential coordinates of the smooth metric at the crossing. Mirror lines are geodesics. If the length of $\partial_x$ on the $y$ axis is $A(y)$ and that of $\partial_y$ on the $x$ axis is $B(x)$, use new coordinates $(xA(y),yB(x))$. Both factors are even, with value one at zero. Along the rest of each arc use normal coordinates to that arc. The two chart descriptions on an overlap agree in value and first derivative on the arc. Interpolate their coordinate maps by a fixed smooth cutoff in arclength, and shrink the strip if necessary. Use reflections to make all copies. Adjacent chart strips at a vertex now literally use exchanged coordinates there, with fixed sign choices.

Write $(s,r)$ for the coordinates at a mirror. At $r=0$,
$$
      X_t(s,0)=\gamma_t(s),\qquad |\gamma'_t|=1,\qquad
      (X_t)_r(s,0)=e,\qquad (X_t)_{sr}(s,0)=0.
$$
Here $e$ is the transverse world coordinate unit vector with the appropriate sign, fixed by continuity. The curve is a plane section and a surface geodesic. Put $K=1/.298719$, so $|\gamma_t''|\le K$.

## Straight ends with exactly unchanged endpoint positions

Below $\tau=10^{-6}$, and all choices of scales are uniform in time. On each quarter arc choose a continuous lift $\theta(s)$ of the unit tangent angle. At distance at most $b\le .0005$ from the first endpoint replace $\theta(s)$ by $\theta(\rho(s))$. Use $\rho(0)=0$ and specify $\rho'$ as a function of $u=s/b$. It is zero on $[0,\tau]$, rises linearly to one at $2\tau$, and is one thereafter except for an added triangular tent on $[1/4,3/4]$ with central height $6\tau$. The lost and added areas agree. This gives $\rho(b)=b$ and $0\le s-\rho(s)\le1.5\tau b$. Make the reflected change at the last endpoint. The angular rate is bounded by $(1+6\tau)K$ and the integrated displacement error is at most $a=3K\tau b^2$.

Restore the endpoint exactly with two angle changes $\lambda_i p_i(s)$ supported at distances from $.01$ to $.02$ from the respective ends. Each $p_i$ is the rescaled squared sine over one half-period, of integral one, extended by zero. Thus $\|p_i\|_\infty=200$ and $\|p'_i\|_\infty<63000$. The quarter lengths here exceed one. The two endpoint tangents are perpendicular. In the basis of their left normals the derivative of the integrated displacement with respect to $\lambda$ differs from identity in max row norm by at most
$$
                    2(.02 K + 400a)<.135
                    \qquad (\|\lambda\|_\infty\le 2a).
$$
Indeed each column averages the corresponding rotated unit normal. Subtract the displacement residual in this basis from $\lambda$ to get a contraction of the indicated closed ball into itself. It gives a unique continuous small choice. Integrate the resulting tangent from the true first endpoint to obtain $\tilde\gamma$ and put $\Delta=\tilde\gamma-\gamma$. The estimates are
$$
 |\tilde\gamma''|\le(1+6\tau)K+126000a<K+.000021,\quad
 |\Delta|\le5a,\quad |\Delta'|\le 1.5K\tau b+400a.
$$
In particular the new curve starts and ends on straight segments of length $\tau b$, with exactly the old endpoint tangents, positions and total length. Extend by reflections. The reflected curves are $C^2$ including the joins.

## Lifting the change to both sides of every crossing

Here are sufficient width tests. They give a positive width from derivative bounds and uniform moduli of continuity, without specifying a numerical lower bound for the archived meshes. Use the Euclidean component norms of the first and second derivatives in the finite charts. Pick $M\ge 10$ larger than all these norms plus ten, and $\xi=10^{-13}/M$. Choose a strip half-width $d<.005$ so small that overlaps occur only in the shared coordinate squares, and the first and second derivatives of the old maps vary by less than $\xi$ between chart points at distance at most $3d$. This uses compactness in spatial $C^2$. Then choose $b$ above with
$$
            5a/d^2 < \xi,\qquad (1.5 K\tau b +400a)/d <\xi .
$$

In each mirror strip add $\chi(r/d)\Delta(s)$, summing the two contributions at a crossing. Here $0\le\chi\le1$ is even, equals one about zero, vanishes outside $(-1,1)$ and has first and second derivatives bounded by 50. For instance use the quintic smooth step between $1/4$ and $1$ in the absolute coordinate. Call the result $Z$. The opposite contribution at a mirror has zero value and first derivative because $\Delta(0)=\Delta'(0)=0$ at a vertex. Thus $Z$ has the required new boundary curve and the **same** unit transverse derivative. The mixed derivative on the mirror is again zero.

For detail on the curvature estimate, each added first derivative has norm at most $50\xi d$. Each added mixed or transverse second derivative has norm at most $50\xi$. The longitudinal term is exactly $\chi\Delta''$. For one strip compare to the nearest point on its centerline in chart coordinates. The old frame there is orthonormal. The modified frame differs from it by at most $300\xi$ in operator norm, so its oriented unit normal differs by at most $2000\xi$. The longitudinal second derivative differs by at most $51\xi$ from the convex combination of $\gamma''$ and $\tilde\gamma''$ at this station. The transverse second derivative has old normal component at most $K$ in absolute value up to $51\xi$, and the mixed one has norm at most $101\xi$. In an overlap use the same longitudinal argument in each direction, projecting to its own centerline. These comparisons use the same orthonormal vertex frame up to $2\xi$. The mixed derivative is again within $101\xi$ of zero. These bounds, including the normal change times the second derivative norm and the metric inverse, give
$$
                   |\kappa_i(Z)|\le K+.000022 .
$$
For example the diagonal errors beyond $K+.000021$ are bounded by $3000M\xi$, the mixed entry by $101\xi$, and the smallest first-form eigenvalue is at least $(1-310\xi)^2$. This check does not require small changes of second derivatives at the vertices.

## The common flat strip

A second transverse cutoff has two moment conditions. For $u\ge0$ let $\Lambda_0$ be zero up to $\tau$, rise linearly to one at $2\tau$ and stay one. Add two triangular tents of unit peak on $[1/4,1/2]$ and $[1/2,3/4]$, with coefficients $A,B$ chosen so that
$$
              \int_0^1(\Lambda-1)\,du
             =\int_0^1u(\Lambda-1)\,du=0.
$$
Their areas are $1/8$ and their centroids are $3/8,5/8$. The original area deficit is $3\tau/2$ with first moment between zero and $3\tau^2$. Hence $0<A\le30\tau$, $-18\tau\le B<0$ and $0\le\Lambda\le1+30\tau$. Define
$$
       W(u)=2\int_0^u (u-v)\Lambda(v)\,dv,\qquad
       f(u)=W(u)/u^2 \quad(u>0),\qquad f(0)=0.
$$
This $C^2$ function is zero up to $\tau$ and one past $3/4$. Direct differentiation gives $|f|\le1.001$, $|uf'|\le4.1$, $|u^2f''|\le22$.

Choose a second scale $w<\min(d,\tau b/4,\xi)$ so small that the first and second derivatives of $Z$ vary by less than $\xi$ over chart distances $3w$. On a strip $|r|<w$ use
$$
 C(s,r)=\tilde\gamma(s)+r e,\qquad
 Y=C+f(|r|/w)(Z-C).
$$
At a crossing of two such strips the two models $C$ equal the same affine isometry $P$ of the parameter plane, because the edges are straight there. Use
$$
      Y=P+f(|s|/w)f(|r|/w)(Z-P).
$$
Outside the strips retain $Z$. The definitions glue in $C^2$. In particular the common flat half-width is $\tau w>0$. In each strip the true metric within this width is the same Euclidean product for the entire motion, including on the crossing squares. The construction is equivariant and continuous in spatial $C^2$.

To verify the transverse cost away from a crossing put $B_0=Z_{rr}(s,0)$ and $Q=Z-C$. At fixed $s$,
$$
 |Q-r^2 B_0/2|\le\xi r^2/2,\quad
 |Q_r-rB_0|\le\xi |r|,\quad |Q_{rr}-B_0|\le\xi .
$$
Also $|Q_{sr}|,|Q_{ss}|\le\xi$ and $|Q_s|\le\xi |r|$. Thus $Y_{rr}$ differs from $\Lambda(|r|/w)B_0$ by at most $22\xi$, $Y_{sr}$ from zero by $6\xi$, and $Y_{ss}$ from $\tilde\gamma''$ by $2\xi$. The values and first derivatives are within $10M w$ of those of $C$. At an overlap all second derivatives of $Z-P$ have norm below $\xi$ by comparison to the vertex, where they vanish. Its gradient vanishes on both axes and its value is bounded by $\xi\min(s^2,r^2)/2$. Hence the product rule, including the mixed term with $|f_s f_r|\le4.1^2/|sr|$, bounds every resulting second derivative there by $40\xi$. These inequalities hold on the axes by continuity.

If necessary take $w<\xi/(100M)$ as well. With the same frame estimate as before, even allowing $10^4 M\xi$ for the projection, the mixed entries and the inverse first form, one obtains
$$
       |\kappa_i(Y)|\le(1+30\tau)(K+.000022)+10^4 M\xi
                      <K+.00013<1/.29869 .
$$
The estimates on the two modifications give displacement and differential changes below $10^{-8}$, the latter measured on original unit tangent vectors. The differential estimate follows in the strip charts since the original frames there have singular values above $.99$. Both changes can be made arbitrarily small by decreasing the scales. These bounds multiply each squared length by a factor between $(1-10^{-8})^2$ and $(1+10^{-8})^2$. Applying this at $t$ and $c$ proves the claimed global comparison.

## Full tube and landmarks

Set $R_0=.298719$ and $R=.29869$. For pairs of old chord length $l\ge.04$, the old normal chord estimate and the $10^{-8}$ bounds give
$$
 2R|N_Y(p)\cdot (Y(q)-Y(p))|
 \le (R/R_0)l^2+2R(3\cdot10^{-8} l+2\cdot10^{-8})
 < (l-2\cdot10^{-8})^2.
$$
Indeed the normal changes by at most $3\cdot10^{-8}$, and after division by $l^2$ the worst error bound is at $.04$. For a shorter old chord the old intrinsic distance is at most $2R_0\arcsin(.04/(2R_0))$. This standard short-chord inequality also follows as in the plane argument above by projecting the chord, using continuity of intrinsic distance along the resulting path and estimating a minimizing geodesic by its midpoint tangent. Consequently the new intrinsic distance $l'$ is less than $.041$. A minimizing geodesic for the new metric exists on the compact immersed sphere. In this $C^2$ setting one can use the first variation of energy for a constant-speed minimizer. Its momentum is Lipschitz by the weak Euler equation for the $C^1$ metric, hence the minimizer is $C^1$, then $C^2$. Its extrinsic acceleration at unit speed is normal and has norm at most $1/R$. The new chord has length at least $2R\sin(l'/(2R))$, while its absolute projection onto the initial normal is at most $R(1-\cos(l'/R))$ by integrating the tangent angle bound up to $l'<\pi R/2$. This proves injectivity and the normal chord test at every pair. Expanding the squared distance to a point on either open normal segment gives a unique nearest point, so the entire tube is valid.

The diameter increases by less than $2\cdot10^{-8}$. All six axis positions are unchanged at every time, not merely at the two endpoints. Use the same interval of final half-chord values from the [axial proof](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md), with gain above $.896425$. Choose a value outside the critical values of the **modified** initial radial distance away from zero, by Sard's theorem. The corresponding new axis point is critical at the time attaining that value by the two crossing reflections. Central symmetry forces any congruence to preserve the center and critical radial values. This gives positive image displacement at a time with material displacement above $.896425>.30015D$.

The construction selects the scales once. It does not take a sequence of shrinking widths as an approximation to an exact solution of the disk problems.
## Keeping the area form on the entire sphere

**Proved for the four-scalar input.** The [corrected mirror integrals and area calculation](https://github.com/Rogerhu12/math-research-public/blob/20a26af37fa214545ddcbbb52922da6faea20241/topics/visible-flex-new-mechanism/scripts/r940_joint_signed_arc_remainders_and_all_unrounded_time_controls_of_the_true_area.py) use the signed remainder allowance also for each odd angular power. In [run 49395921220, job 152032357134](https://github.com/Rogerhu12/math-research-public/actions/runs/49395921220/job/152032357134) the difference from the initial area lies between $-.000272862$ and $.000557637$. The shared cofactor error exceeds $.00004969565$ and is below $.00004969567$ in that calculation. Subtracting two copies of the lower error bound from the width, as in the [common cofactor argument](./R940-all-physical-areas-after-exact-mirror-calibration-from-one-integrated-form-per-cell.md), gives a width below $.000732$ for the actual areas. This retains the $.000366$ deviation from the midpoint used in the [four-scalar construction](./R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md). Thus its input for this section is available. In particular the following open grid and global equality of area forms coexist on a thick sphere with the stated displacement bounds.

For the general argument suppose the starting registration matches one area form everywhere as well as the full metric on $E$. The flat grid can be achieved **while retaining pointwise equality of the area forms on the whole sphere**, with the same total area. The common density may change. Take the actual metric at any preselected time for the new comparison. A strict global comparison threshold already satisfied with this choice at the start can be preserved. This does not import a numerical threshold from a registration having different images or different material maps.

Here are details of the regularity and estimates. We are given a family continuous in spatial $C^2$ with a common smooth network chart as above. Write $g_t$ for its metrics and assume that $dA_{g_t}$ is independent of $t$. For a reach lower bound $R_0=.298686$ use $K=1/R_0$, choose $\tau=10^{-8}$ in both profiles, and keep the other smallness tests. The same proof gives a curvature increase less than $.000004$.
Indeed the longitudinal increment is at most $6\tau K+126000(3K\tau b^2)<.00000021$, the transverse multiplier at most $1+30\tau$, and each frame error below $10^4 M\xi=10^{-9}$. The bounds in the proof may be tightened by decreasing the scales. In particular all position and first derivative errors can be below $10^{-10}$. The short and long chord proof now applies with $R=.29867$. For the data of the four-scalar construction this preserves $D<2.986624$, $\operatorname{reach}>.100002D$ and, by using the same final axial gain, $\delta_{\rm mat}>.30014D$ with $\delta_{\rm E}>0$.

### Smooth models retaining exact straight ends

First make the scale choices in the flat construction so the changes are arbitrarily small in $C^1$, using a common bound for the second derivatives. The preceding estimates control the full second derivatives, including the tangential components, and this bound is independent of the small widths. For each such choice one can then make an arbitrarily small $C^2$ change, obtaining spatially smooth images with the product models exactly intact in a narrower neighborhood, including the straight corners. The following construction gives the needed relative approximation.

On each arc of the model use smooth convolution on its tangent angle, extended by constants through both ends. Retain shorter constant end intervals. Integrating the new tangent gives arbitrarily small endpoint error. Correct the two coordinates exactly by the same two-angle contraction, using smooth bumps of integral one inside the indicated intervals. The endpoint matrices remain uniformly invertible by the same angle estimates. The corrected angles converge in $C^1$, hence the arcs converge in $C^2$ to the straight-ended arcs and have precisely the desired unit speeds and endpoints. Choose by reflection on the other arcs. On a smaller fixed flat neighborhood take these new cylindrical and planar models. Smooth the complete physical position independently and equivariantly in material charts. Blend the two using fixed smooth cutoffs whose transitions lie entirely inside the old product neighborhood, with smaller planar squares where two strip charts overlap. Since the widths have already been fixed before this smoothing, $C^2$ error can be made as small as prescribed. The smoothed maps are continuous in time in all smooth spatial norms.

### A physical area correction away from the strips

Fix a smooth material cutoff $\chi$ supported away from $E$, invariant by reflection, equal to one outside a small neighborhood of $E$. For an immersion $Z$ use the change $Z\mapsto(1+\lambda\chi)Z$. At zero the area derivative is
$$
  \int_M \big(2\chi+\langle Z,dZ(\nabla_{g_Z}\chi)\rangle\big)\,dA_{g_Z}.
$$
For the starting family the derivative tends uniformly to twice its area as the excluded neighborhood shrinks. Indeed use a product of one-dimensional cutoffs of the signed round distances to the three mirrors in strips of width $l$, with derivative $O(1/l)$. The factor multiplying each such derivative vanishes on its mirror by reflection and is $O(l)$ nearby, uniformly by the original spatial $C^2$ bound. The error is supported on a set of area $O(l)$, including overlaps.

Fix the cutoff once with strictly positive uniform derivative. For the modified families the derivative remains bounded below on a common interval about zero by $C^1$ closeness. Their total area errors tend uniformly to zero. There is a unique nearby continuous choice of $\lambda_t$ restoring the original total area at each clock. This correction tends to zero even in spatial $C^2$ by the uniform derivative bounds. Choose the flat strips sufficiently thin so the cutoff vanishes there. The axes and their entire crossing squares are preserved. There is slack to keep the curvature and reach estimates above.

### Compactly supported density transport on each disk

Identify the positive spherical octant with a fixed planar triangle by dividing the three coordinates by their sum. Denote the smooth resulting densities of the last family by $f_t$ in planar coordinates. They agree on an open collar of the triangle boundary, by the common product metric. By reflection and the total area equation their masses agree. They have a common positive lower bound and a common bound on first derivatives since positions remain $C^1$-close with uniformly bounded second derivatives. For any fixed $c$ one has $\epsilon=\sup_t\|f_t-f_c\|_\infty\to0$ as the modifications tend to zero, by the starting area hypothesis.

For $r=f_c-f_t$ extended by zero outside the triangle take a nonnegative smooth bump $\rho$ of integral one supported in a fixed interior ball. Put
$$
 V(x)=\int r(y)(x-y)\int_1^\infty
                         \rho(y+a(x-y))\,a\,da\,dy.
$$
Its support lies in the convex hull of the two supports, a compact subset of the open triangle. Testing against a smooth scalar function $\zeta$ and substituting $z=y+a(x-y)$ gives
$$
 \int V\cdot\nabla\zeta=
 \iint r(y)\rho(z)\int_1^\infty
       (z-y)\cdot\nabla\zeta\big(y+(z-y)/a\big)\,\frac{da}{a^2}\,dz\,dy
   =-\int r\zeta .
$$
The constant term vanishes by zero mass. Thus $\operatorname{div}V=r$.

For $a\in[1,T]$ the formula and its first derivative are bounded by $C T^3\epsilon$, with no dependence on collar width. For $a\ge T\ge2$ change the inner spatial variable to $z$, obtaining the integrand
$$
 \rho(z)(z-x)r\big(x+(x-z)/(a-1)\big)\,\frac{a}{(a-1)^3}.
$$
This tail has $C^1$ norm at most $C/T$ by the uniform first derivative bound. The same representation shows smoothness and time continuity in the smooth norms at any fixed choice of widths. Hence $V$ tends to zero in $C^1$, for example using $T=\max(2,\epsilon^{-1/4})$ when $\epsilon>0$. No control of second derivatives of the flow uniformly in the shrinking widths is needed.

Integrate the vector field $V/((1-u)f_c+u f_t)$ from $u=0$ to $u=1$. Differentiating the pullback of this interpolated density shows that the end diffeomorphism pulls $f_t$ back to $f_c$. Its $C^1$ distance from the identity tends uniformly to zero by the bounds just proved. It equals the identity in a common open boundary collar for the chosen family, is identity at $c$, and extends by reflection. After precomposition the metric still equals the one at $c$ on a fixed open grid and the area forms coincide globally. This last material change preserves all images and axis tracks.

The limiting argument selects one finite construction with strict geometric margins. The offered reduction leaves the two-dimensional shear on the eight interior disks to be solved at fixed input.
## The calibrated eleven-region physical input

**Proved.** Apply the same construction to the [real quartic motion with all three lengths fixed](./R940-calibrating-the-three-complete-mirror-arcs-on-the-macroscopic-eleven-patch-motion.md). This uses the corrected all-clock calculation at 70dee902, run 49394491250, together with the calibrated initial radius bound. There is a single metric induced at a preselected physical clock of the new family with exact full two-dimensional agreement on an open neighborhood of all twelve edges, including every crossing. On the complete sphere the relative error against it is below $.00346$ for all times. One has
$$
 D<2.986464749,\qquad
 \operatorname{reach}\ge .298648>.1000005D,\qquad
 \delta_{\mathrm{mat}}>.300146D,\qquad \delta_{\mathrm E}>0
$$
with both displacement tests at one time. These numbers are for the three-length input followed by the new grid construction. Equality of the area forms off the grid would require a further correction.

Here is the budget, including the smaller tube slack. Before registration the calibrated positions have a common comparison within $137$ ppm. In the [global extension](./R940-one-realized-metric-on-the-three-crossing-mirrors-with-a-global-extension-budget.md) use
$$
 R_0=.298649301,\quad q=\sqrt{1.000137/.999863},\quad
 L\le2.286702,\quad d=.000157 .
$$
Indeed $(q-1)L/2<.00015665$. The edge derivative bound is below $.000663$. The three Lipschitz bounds for the prescribed displacement are below $.001052$, including $2d/R_0$. Use $.001053$ for the extension, since $d/.15<.001047$. Take $a_0=.000158,\ j=.00106$ in the projection step. The two squared ratios after composing with the physical motion are between $.9965518$ and $1.0034573$. There is strict room for the final smooth relative approximation and the following grid change.

Use $\tau=10^{-8}$, $K=1/R_0$ and the small width tests above to keep both the position and differential changes below $10^{-10}$. As for the area version, the curvature increase is below $.000004$, while $1/.298648-1/R_0>.0000145$. At old chord length $.04$ the tube slack $(1-.298648/R_0)(.04)^2$ exceeds $6.97\cdot10^{-9}$ and the required error budget is below $1.43\cdot10^{-10}$. The ratio only improves at greater distances. Use the same short-geodesic check at all remaining distances. The initial diameter increases by less than $2\cdot10^{-10}$. Finally the original axis tracks are unchanged and
$$
 .89648629622149-2(1.493223)(e^{.000036}-1)-5\cdot10^{-7}
 >.300146(2.986464749).
$$
The critical-value argument therefore applies to the modified sphere. All widths are chosen once. In particular this family has a different metric and a different physical comparison pose from the one in the [horizontal loss calculation](./R940-the-order-of-two-overlapping-mirror-chords-with-a-common-curvature-profile.md#certified-horizontal-loss-from-the-axis-of-the-realized-middle).