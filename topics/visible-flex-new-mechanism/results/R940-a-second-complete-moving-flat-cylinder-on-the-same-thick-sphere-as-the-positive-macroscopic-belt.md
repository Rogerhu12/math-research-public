# A second complete moving flat cylinder on the same thick sphere as the positive macroscopic belt

There is a closed sphere movie with a common positive-width copy of the [original positive-curvature material belt](R940-an-exact-positive-angular-band-at-thirty-three-percent-with-both-axial-rate-pairs-of-the-common-Jacobi-profile.md) and a disjoint complete **flat cylinder** of height $.13$. The whole cylinder changes cross-section while retaining its exact flat product metric, with circumference $2\pi R+.033>6.6865$. There are also two fixed horizontal flat polar disks. The initial diameter is below $3.01$ and the full-time reach exceeds $.303$. The two opposite marks on the flat cylinder alone give more than $.315D_0$ after rigid registration. Near the same endpoint the marked displacement of the positive belt exceeds $.326D_0$, with positive unmarked distance for the complete sphere at a common time. The connecting material between the two exact annuli and the exterior cap material does not yet have a common metric.

## One perimeter for all the moving sections

Use the [ordered support certificate for the same belt](R940-a-thick-closed-sphere-with-the-exact-positive-moving-belt-and-two-fixed-flat-polar-disks.md). Choose its radius $.303<r<.3031$, and write
$$
 Y=P-rN,\quad N=wH-ce_z,\quad c=p/Q,\quad w=\sqrt{1-c^2},\quad
 C=\operatorname{conv}\{Y_h(\theta):0\le\theta\le2\pi\}
$$
on the true central oval. The subscript $h$ denotes horizontal projection. All these sets are centrally symmetric in the horizontal coordinates. The planar support of $C$ satisfies
$$
 h_P-r\le h_C\le h_P-r w_{\min},\qquad
                 w_{\min}=\sqrt{1-(.06627/.149)^2}>.89564.                     \tag{1}
$$
The lower bound evaluates the support at the point with the given original planar normal. For the upper bound, each $P-\rho H$ lies in the planar erosion of the oval by $\rho=.324$, and $0<\rho-rw\le\rho-rw_{\min}$. In particular $C$ contains the disk of radius $.42-r>.116$.

Let $\ell(C)$ be its perimeter. The radius of curvature of $P$ exceeds $\rho$, hence the planar erosion by $r$ has perimeter $2\pi(R-r)$. By (1), $\ell(C)$ is at least this large. The perimeter of the convex hull of a closed planar curve is at most its length, as follows by integrating the total variations of its projections. Here the projected center curve has derivative
$$
                   (R-rwQ)E-rw'H .
$$
The true belt shape operator has $0<S<3.25I$, so that $|N_\theta|^2\le3.25 RQw$. Separating the azimuth derivative gives
$$
 (w')^2=c^2[(w')^2+(c')^2]\le c^2wQ(3.25R-wQ).
$$
Since $R-rwQ>0$ and $3.25r<1$, expansion by $\sqrt{u^2+v^2}\le u+v^2/(2u)$ yields
$$
 \begin{split}
 0\le\ell(C)-2\pi(R-r)
 &\le\left(\frac r{1+w_{\min}}+\frac{3.25}2r^2\right)
                                p^2\int_0^{2\pi}\frac{d\theta}{Q(\theta)}
 <.03047.                                                                    \tag{2}
 \end{split}
$$
The inverse of $1+\tau(Q_*-1)$ is convex in $\tau$, so its integral is bounded by the larger of $2\pi$ and the integral of $1/Q_*$. The [direct angular calculation](../scripts/r940_bound_the_initial_projected_centers_and_the_mean_inverse_speed_of_the_positive_belt.js) bounds the latter by $22.42548$ on the full piecewise parameter box. Uniform approximation gives $22.44$ on the chosen analytic belt. Both halves use the same bound.

Set $\ell_*=2\pi(R-r)+.033$ and $a=(\ell_*-\ell(C))/(2\pi)$. Then
$$
                         .000402<a<.005253.
$$
The preliminary cross-section $D=C+a\overline B_{\mathbb R^2}$ has perimeter exactly $\ell_*$. Put the solid $D\times[.41,.56]$ above the source belt. Every original support plane continues to expose its own center before and after this addition. Indeed, when a test source normal is $N_i$, all points of the form $(Y_{j,h},z)$, $z\ge.41$, are farther inside its half-space than $Y_j$ by at least
$$
 c_{\min}(.41-r c_{\max})>.005589,\quad
                 c_{\min}=.06621/3.26,\quad c_{\max}=.06627/.149 .
$$
A convex combination and then an expansion by $a$ preserve a strict gap. Conversely the original projected centers are strictly in the interior of $D$. Both comparisons extend to the retained positive-width belt by compactness. With the lower polar disk of radius $.06$ at $z=-.01$, take the convex hull of the new prism and the inward centers of the positive belt. The lower disk satisfies the previous support estimate. It and the belt lie strictly inside the vertical side support planes of the prism. The hull consequently agrees with the entire prism side in its open height interval. Its top face includes a fixed central disk of radius $.1$, and its bottom face includes the lower polar disk.

## Smoothing the whole core without changing the cylinder length or circumference

Fix a smooth angular averaging kernel near zero with both reflection symmetries, and a radial probability density of mean zero on a small horizontal disk for a vector $v$. For a homogeneous body gauge $F$, average the convex homogeneous functions
$$
                           F(U_\alpha x,z+v\cdot x),\qquad x\in\mathbb R^2,
$$
where $U_\alpha$ is a horizontal rotation. This average smooths the gauge off the axis: in the coordinates $(\arg x,z/|x|)$ it is convolution with smooth kernels in both variables, using radiality for the one-dimensional marginal of $v$. Near either vertical ray the original gauge is linear in $z$ on a whole cone because of the horizontal faces. The mean shear is zero, so the polar planar subdisks of radius $.05$ survive. On compact regular source patches there is convergence in $C^2$.

On the interior side of the cylinder the gauge before averaging is exactly the planar gauge $f_D(x)$, independent of $z$. In particular the averaged side on a compact inner band is the level one of the angular average of $f_D$. This last body has perimeter as close to $\ell_*$ as desired uniformly in the movie. This follows from uniform convergence of gauges, the common interior disk and continuity of perimeter on convex planar bodies with the Hausdorff metric. To obtain precisely the intended perimeter, first compute that averaged planar body from $D$, then premultiply $D$ by the ratio of $\ell_*$ to the computed perimeter. The averaged gauge on the side is divided by that same ratio. Its final level curve thus has perimeter exactly $\ell_*$. The ratio tends uniformly to one as the smoothing scale decreases. All strict old-to-new and new-to-old supports survive this change. In particular the adjusted prism still wraps every old center projection with positive gap. No regularity in time of the original hull beyond continuity is needed for this step.

Choose the smoothing small enough that $[.42,.55]$ lies in the surviving cylindrical region. As in the previous construction, restore the exact source gauge around a slightly narrower positive belt by a homogeneous cutoff, with all its derivatives in the strictly convex region of the source. This preserves convexity and leaves the entire protected cylinder and the horizontal faces intact. Take the outer parallel at distance $r$. It has reach at least $r$, keeps the given positive material band, and along the cylinder it is the ordinary planar outer parallel times $[.42,.55]$. Its horizontal sections have perimeter $\ell_*+2\pi r=2\pi R+.033$. The polar disks at the two ends are fixed at $z=-.01-r$ and $z=.56+r$. Horizontal arclength measured from the positive $x$-axis and the world height give the exact flat product metric on the moving cylinder. The symmetries and convexity make the axis point unique as a radial boundary point. Arclength here means arclength on the actual outer parallel. These cylinder labels and the old belt labels extend jointly over the complete sphere by radial projection on the core, followed by isotopy extension of the two disjoint labeled annuli. For space-$C^2$, time-continuous data this parameter extension can also be done by local graph isotopies on successive short time intervals. The two fixed polar disks can be kept in their own horizontal coordinates.

## Diameter and the displacement on each belt

The same script integrates the initial oval on the first quarter. With $T=\pi/2$,
$$
 P_x(\theta)=R\int_\theta^T\sin\psi,\quad
 P_y(\theta)=R\int_0^\theta\cos\psi,\quad \psi' =Q_* .
$$
It bounds each horizontal component of $P-rwH$ on 65536 closed angular intervals, allowing all $.303\le r\le .3031$. It gives $\max |Y_h|<1.16009$ on the piecewise input. The analytic choice keeps this below $1.1602$. The quadrature first integrates upper and lower $Q$ values from the original support verifier. The integrals for $P_x,P_y$ then use monotonicity at the two phase endpoints, with $2\,10^{-9}$ outward allowance on the accumulated positive sums. The resulting Euclidean norm uses both component intervals on the same angular cell. The reflections give the remaining quarters.

After expansion by $a$, the small preparatory homothety, the choice of belt width and smoothing, the initial core has horizontal radius below $1.166$ and vertical span below $.574$. Therefore
$$
                  D_0\le\sqrt{(2\cdot1.166)^2+.574^2}+2r<3.01.
$$
On the positive belt the original opposite marks retain their half-chord difference $>.983$. For the new cylinder take the two arclength marks at the opposite $x$-axis intersections. The last cross-section is the first rotated through one quarter turn; every hull, perimeter correction and smoothing operation on the horizontal sections respects that symmetry. Before smoothing the difference of the two axial support values of $C$ is bounded below by $A-B-r(1-w_{\min})>.9513$ by (1). The circular expansions add the same scalar to both axes. The homothety and horizontal smoothing are arbitrarily close to the identity, giving a difference $>.95$ on the true outer cylinder. The points on each mirror axis realize the appropriate support value, by symmetry and smooth convexity (including the midpoint of a possible flat face). This yields the asserted common-time strict marked bounds by continuity. A one-sign change of the core on a spare positive-curvature open patch next to the protected old belt enforces a volume difference from the initial image at a chosen time in that same end interval, just as in the previous sphere. It need not change the cylindrical region, the polar plates or either marked computation.
