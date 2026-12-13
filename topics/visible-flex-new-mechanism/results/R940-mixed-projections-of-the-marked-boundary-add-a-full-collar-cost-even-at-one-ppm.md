# Mixed projections of the marked boundary add a full collar cost even at one ppm

**Proved.** One horizontal coordinate of the cap in one pose and a second horizontal coordinate in a different pose give a lower bound on the *same* cap area. For a horizontal boundary with vertical inward conormal there is an additional strictly positive area cost on the whole normal collar. Both terms survive a uniform relative metric error of $10^{-6}$, with no bound on derivatives of the metric error.

For the [balanced folding sphere](R940-a-balanced-folding-sphere-with-fixed-section-areas-fixed-volume-and-a-common-material-area-form.md), retain the straight cylinder of height $.60$ with its indicated material coordinates. Any complete replacement of the two caps with reach at least $.1D_0$ and the stated metric accuracy must have **initial area greater than $155.5$**. The actual balanced sphere has area less than $100$. This requires a major change in the initial cap shapes even though the balanced motion already preserves all horizontal section areas and perimeters, the full material area element and the total mean curvature.

We give the two-coordinate result, a version using arbitrarily many poses, and the application. These are necessary conditions and leave other shapes open.

## The two-coordinate test

Let $D$ be a compact region with one smooth simple closed edge in a closed material surface. Assume $C^2$ embeddings $F_i$ of the surface in three-space, each with reach at least $r>0$. Write $g_i$ for the induced metrics and $A_i$ for the respective areas of $D$. Assume
$$
                 k^{-2} g_0\le g_i\le k^2 g_0 .
$$
At relative metric error $\epsilon$ against a common metric we may take $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. Suppose that at each pose the boundary lies in a plane and the unit conormal pointing into $D$ is a constant unit vector $e_i$ perpendicular to that plane. This edge is a geodesic. Write $P$ for the initial edge length.

Choose $X_1$ to be any unit horizontal coordinate of $F_1$, and $Y_0$ any unit horizontal coordinate of $F_0$. Here horizontal means perpendicular to the respective $e_i$ and allows unrelated axes in the two poses. Then
$$
 A_0\ \ge\ \frac1k\left|\int_{\partial D} X_1\,dY_0\right|+c\,Pr,         \tag{1}
$$
where we may use
$$
 c=
 \begin{cases}
 \displaystyle 1/\sqrt2-\frac23(1-1/(2\sqrt2))>.27614,& k=1,\\
 .274,&1\le k\le1.00000101 .
 \end{cases}
$$
In particular the second line allows one ppm. For arbitrary boundary data with no conormal restriction the inequality with $c=0$ follows directly by Stokes: the two differential norms in $g_0$ are bounded by $k,1$.

## The intrinsic collar used in the test

Rescale to $r=1$ until restoring units at the end. First use smooth surfaces. Their absolute principal curvatures are bounded by one by the two tangent balls, hence $|K_g|\le1$. Take the inward unit geodesics from the edge, with $s$ arclength along the edge and $u$ distance along the geodesic. Their scalar Jacobi factor solves
$$
         J_{uu}=-K_g J,\quad J(s,0)=1,\quad J_u(s,0)=0 .
$$
This equation follows by differentiating the geodesic equation in $s$ and commuting covariant derivatives, since the variation is perpendicular to the geodesic tangent. For $0\le u\le1$,
$$
                \cos u\le J\le\cosh u,\qquad |J_u|\le\sinh u .            \tag{2}
$$
For the lower bound integrate $J_{uu}+J=(1-K_g)J$ with the sine kernel up to a first zero, which is thereby excluded. The upper bound follows by integrating $J_{uu}-J=-(1+K_g)J$ with the hyperbolic sine kernel. The derivative bound then follows by integration.

The normal geodesics have no overlaps for $u\le .80$. To see this, take height in direction $e_i$ starting at the boundary plane. The height derivative is at least $\cos u$, since the initial tangent is $e_i$ and the space curvature is at most one. Thus each geodesic reaches each height from zero to $.80$ uniquely by time one, since $\sin 1>.80$. At any such fixed height their horizontal trace is a regular closed curve by $J>0$ and transversality in height. Its turning number stays equal to that at zero, of absolute value one. Moreover it lies on the embedded surface at regular points of that height level. Hence it is a covering of one simple closed plane curve: the image is open in the regular component by the local inverse and closed by compactness. Since the covered curve has turning number of absolute value one, the covering has just one sheet. Here one may use the elementary turning theorem for simple plane curves, or inscribe sufficiently fine simple polygons and use their total signed exterior angle, with edge directions uniformly close to the tangents. This proves injectivity, as all points with $u\le .80$ have heights at most $.80$.

A shorter path to the edge would give another minimizing inward normal geodesic of shorter length by first variation, contradicting injectivity. Consequently these are distance coordinates, with metric $du^2+J^2ds^2$. This argument applies separately to each pose. We only need the collar on the initial surface with $u\le h=\pi/4$ and the corresponding points in the others, whose distances are at most $kh<.80$.

For clarity the estimates below also hold at the stated $C^2$ regularity. One can approximate the embeddings in $C^2$ by smooth embeddings on the fixed smooth material surface, by smoothing in charts with a partition of unity. The principal curvature bounds become $1+o(1)$, the edge geodesic curvature is $o(1)$, the edge heights are $o(1)$ relative to the old plane and the inward unit vectors are uniformly $o(1)$ from the old $e_i$. Thus (2) changes by $o(1)$ by the same integral comparisons. The collar argument is stable: use the geodesics also for $-.04\le u\le0$ on the full closed surface, so the common height interval contains $[-.01,.81]$ for sufficiently close approximations. Its level traces still have turning number of absolute value one, since at height zero they are $C^1$ close to the original edge. Indeed their times are $o(1)$ and the transverse Jacobi fields at those times are close to the initial edge tangents by (2) with the perturbed data and the bounded shape operators. All the estimates that follow therefore hold with $o(1)$ perturbations, using $k+o(1)$ as metric comparison and angular errors $o(1)$ at the starts. The final area and boundary integrals pass to the limit. In particular this reasoning needs no derivative comparison between the metrics in different poses.

## Controlling the change of closest direction

Use the smooth case and write $d_i$ for distance in $D$ to the edge in metric $g_i$, and $E_i=\nabla_i d_i$. Thus $u=d_0$ and $E_0=\partial_u$ in the collar $\mathcal C=\{d_0\le h\}$. Norms without a subscript in this argument use $g_0$. We have $|d_i-u|\le(k-1)u$, $|\nabla_0 d_i|\le k$. Integration by parts in the *initial* coordinates yields
$$
 \begin{aligned}
  \int_{\mathcal C}|\nabla_0 d_i-E_0|^2\,dA_0
       &\le (k^2-1)A_0(\mathcal C)
            +2\int_{\mathcal C}\partial_u(u-d_i)\,dA_0\\
       &\le P\left[(k^2-1)\sinh h+
                     2(k-1)h(2\cosh h-1)\right]=P\,D_k .                 \tag{3}
 \end{aligned}
$$
In the last line the upper boundary term uses $J(h)\le\cosh h$, the lower one vanishes, and the integral of $|J_u|$ per unit starting length is at most $\cosh h-1$. Raising the covector $dd_i$ with $g_i$ instead of $g_0$ costs at most $k(k^2-1)$ in pointwise vector norm by the comparison of inverse metrics. Thus for each $i$
$$
  \frac1P\int_{\mathcal C}\big[ |E_i-E_0|+(k-1)u\big]\,dA_0
 \le \sqrt{D_k\sinh h}+\big[k(k^2-1)+(k-1)h\big]\sinh h=:B_k.             \tag{4}
$$
Cauchy–Schwarz was used with $A_0(\mathcal C)\le P\sinh h$. For $k\le1.00000101$ this gives $D_k<.00000438$ and $B_k<.00196$ by substitution. For example $\sinh h<.869,\ \cosh h<1.325$ suffice.

## Integrating the projected area loss

In the orthonormal initial frame consisting of the direction transverse to $E_0$ and $E_0$ itself, put $\alpha=dX_1/k$, $\beta=dY_0$. Each row has norm at most one. Since a normal geodesic starts vertically, its horizontal speed after distance $u$ is at most $\sin u$ in the initial pose, and the corresponding bound in the other pose is $\sin d_1$. Thus
$$
             |\beta(E_0)|\le\sin u,\qquad
             |\alpha(E_0)|\le\sin u+ |E_1-E_0|+(k-1)u .
$$
Two unit-ball rows with these second entries bounded by $\sin u$ have determinant at most $\sin(2u)$ in magnitude for $u\le h$. Allowing the first bound on that entry of $\alpha$ to increase by $e\ge0$ increases the maximum by at most $e$. In fact for its absolute second entry $a$ in $[\sin u,\cos u]$ the maximum is $a\cos u+\sqrt{1-a^2}\sin u$, with derivative at most one. For larger $a$ use the universal bound one already reached at $\cos u$.

Stokes on the whole disk, (2) on the nonnegative loss $1-\sin(2u)$, and (4) on the error now give
$$
             A_0-\frac1k\left|\int_{\partial D}X_1\,dY_0\right|
              \ \ge\ P\left(\int_0^h(1-\sin(2u))\cos u\,du-B_k\right).
$$
The integral is the exact first-line constant in (1). Restoring the radius multiplies the collar length scale by $r$. This proves (1).

## Combining many poses

There are two useful forms. Let $Z=(F_0,\ldots,F_{m-1})$ and $\Omega$ be a constant alternating form on $\mathbb R^{3m}$. The boundary functional
$$
             B(\Omega)=\frac12\int_{\partial D}\Omega(Z,dZ)
$$
is the integral of $\Omega(\partial_1 Z,\partial_2 Z)$ in oriented local coordinates. For exact equality of metrics put
$$
        C=\max |\Omega((T_i)_i,(U_i)_i)| ,
$$
where each $(T_i,U_i)$ independently ranges over orthonormal two-frames in its own three-space. Suppose $C>0$. In the vertical-conormal case let $C(u)$ be the same maximum with the further restrictions
$$
                |U_i-(U_i\cdot e_i)e_i|\le\sin u\qquad (0\le u\le h).
$$
Then
$$
      A_0\ \ge\ \frac{|B(\Omega)|}{C}
                     + Pr\int_0^h\left(1-\frac{C(u)}C\right)\cos u\,du .
                                                                            \tag{5}
$$
Indeed the inward direction $E_0$ is then shared by all metrics, so the restrictions follow directly by the space curvature bound. Apply the two maxima to the actual differential in an orthonormal frame everywhere, using $E_0$ for the second column in the collar. For smooth approximation at exact $C^2$ data one may use (3)–(4) with $k=1+o(1)$. The orthonormality errors of the columns are uniformly $o(1)$, and the restriction on their horizontal components has $L^1$ error $o(1)$ there. Removing a set of area $o(1)$ makes both errors uniformly $o(1)$. The corresponding maxima converge uniformly: orthonormalize by the polar factor, then rotate each second column by $o(1)$ into the indicated closed pair of caps, rotating its first column together with it. This proves (5) also in that case. Without the collar assumption keep only the first term.

A directly computable family valid also at one ppm uses the horizontal projections $H_i$ of the maps and
$$
             Z_w=(\sqrt{w_i}H_i)_i,\qquad w_i\ge0,\qquad \sum_i w_i=1.
$$
Take a constant alternating form $\Omega$ of comass at most one on the resulting space, meaning its magnitude on every orthonormal pair is at most one. Then
$$
 A_0\ \ge\ \frac{1}{2k^2}\left|\int_{\partial D}\Omega(Z_w,dZ_w)\right|
                           +.455\,Pr\qquad(k\le1.00000101).              \tag{6}
$$
Indeed the differential has norm at most $k$. Its value on $E_0$, divided by $k$, has norm at most
$$
              \sin u+(k-1)u+
                       \left(\sum_i w_i|E_i-E_0|^2\right)^{1/2}.
$$
The integrated error divided by $P$ at unit scale is again at most $B_k$. For the last term use (3) summed with the weights before Cauchy–Schwarz and add the pointwise raising error as in (4). The loss now integrates to $\sin h-(\sin h)^2/2>.45710$ before the error. This proves (6). Maximizing the boundary term over such forms amounts to putting the skew matrix of boundary areas into orthogonal two-by-two blocks and adding the absolute values of their off-diagonal entries. Indeed each block pairs with an entry of magnitude at most one and all the optimizing signs are realized by one block-diagonal form.

## Application to the balanced sphere

Use the notation $A=10.10$, $b$, $X_0$, $X_1$, $Y_0$ of the balanced sphere, where the subscripts zero and one now refer to time. Keep its entire height-$.60$ cylinder unchanged, in particular both horizontal boundary curves with their given material arclengths. The initial rise and half-separation satisfy
$$
   3.900<Y_0<3.901,\qquad 1.00699<b<1.00701,\qquad
                X_1>10.035,\qquad P=2(A+\pi R)>26.527
$$
with $R=1.007$ the planar turn parameter. The initial opposite high points have separation $2(b+Y_0)>9.8$, so the required reach in a completion is at least $r=.98$.

On either of the two cap boundaries consider the mixed integral in (1) with final $x$ and initial $y$. Take the orientation giving $\int y_0\,dx_1$ positive. On the upper long side write the initial height as $b+f_0(s)$. Its excess $f_0$ integrates to $A Y_0/2$, since the first half of the side is centrally symmetric about its chord midpoint and the second half is its reflected reverse. On that upper long side $dx_1=\cos\theta_1(s)\,ds$. The two portions where this speed differs from one are within $1.20$ of the two ends. Indeed the last lead is $(A-4T-w)/2<.27$ and $2T<.93$ by (2) of the balanced sphere at $\beta=.46$. For instance the bounds on the turn integrals there give $7.73<w<7.76$. Over those end portions $f_0\le .72$, by the initial curvature bound one, horizontal endpoint tangents and integration of $s$ up to $1.20$.

Each return has identical shape at the two times up to translation. Its contribution to $\int y_0\,dx_1$ is its planar area relative to the endpoint chord. Together the two returns contribute at least $\pi(1.00699)^2$. In fact, putting the two returns together without the long sides gives a convex oval of four identical successive quarter turns. It contains the disk of radius $1.00699$ about its center. On the first quarter its support in the running normal direction is at least $b\cos\alpha+R(1-\varepsilon)(1-\cos\alpha)$ by inserting $R(1-\varepsilon)$ times the angular rate in the integral of $\sin(\alpha-\alpha(s))$. Here $\varepsilon=10^{-8}$ is the ramp fraction. Rotation gives the other three quarters.

Consequently the two long sides and the returns yield
$$
 \left|\int x_1\,dy_0\right|
     \ge 2bX_1 + A Y_0 - 2(.72)(A-X_1)+\pi(1.00699)^2
     >62.69 .
$$
By (1), **each cap needs initial area greater than $69.8$** at one ppm or better. With the fixed cylinder the total lower bound is greater than $155.5$.

For comparison the true area of the balanced sphere is below $100$. The two returns together enclose at most $\pi(1.0071)^2$, by comparing positions on a quarter to the circle of radius $R(1-\varepsilon)$ with matched angles, with error bounded by $|b-R(1-\varepsilon)|+\varepsilon T_0$. The common enclosed planar area $A_*$ therefore satisfies
$$
         A_*\le 2bX_0+4bY_0+\pi(1.0071)^2<27.02.
$$
The vertical rim has length $U=1.575$ and terminal shift $1\le a<1.005$. Its inward shift function $r(v)$ satisfies $\int_0^U r(v)\,dv>.566$ since $\psi(v)\ge v-.005$, $r(v)\ge1-\cos\psi(v)$ and one may start integrating the lower bound at $.005$. Adding cylinder, rims and faces gives the claimed bound
$$
      2(.30+U-a)P -4\pi\int_0^U r(v)\,dv + 2A_*+2\pi a^2<100 .
$$
This gap is a restriction on any complete initial geometry keeping the same marked straight band and the stated first-form tolerance. It does not rule out arbitrary replacement geometries of larger area.
