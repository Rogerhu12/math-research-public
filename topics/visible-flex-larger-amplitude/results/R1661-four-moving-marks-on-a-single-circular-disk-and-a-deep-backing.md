# R1661. Four moving marks on a single circular disk and a deep backing

**Proved reduction and necessary conditions.** This replaces the aligned pair in [R1656](R1656-opposite-fans-through-a-simultaneous-geodesic-neck-and-first-contact.md) by a single disk with four marks. All four use one compensating angle. They pay the full Euclidean registration cost even though only one disk moves. The depth can be increased substantially within the same diameter by a different lower bend. A static disk with the metric, positions and two families of chord inequalities below suffices for the geometric part of the problem. Its existence remains open. The [physical experiment](../notes/2026-12-10-r1661-four-saddle-sectors.md) supplies numerical data only through an interior latitude.

## Marks and exterior

Let $e(u)=(\cos u,\sin u,0)$, $h=e_z$, and use rotations $R_t$ around the vertical axis. Take a $C^2$ disk map $F$ on radial coordinates with metric
$$
 I=dv^2+r(v)^2du^2,\qquad u\bmod 2\pi ,
$$
starting at the unit circle with the planar two-jet of $(1-v)e(u)$, running to one regular pole. Assume smooth polar coordinates on the material disk in the sense that angular shifts extend as smooth diffeomorphisms fixing the pole. Assume the metric is $C^2$ in regular charts, including the planar extension. The map itself need have no rotational symmetry. Require at one latitude $v=V$
$$
 F(V,u_j)=A e(u_j)-(-1)^j Z h,\qquad
 u_j=\pi/4+j\pi/2,\quad j=0,1,2,3,\quad A\ge \sqrt2 Z,\quad Z\ge .258 .
 \tag{1}
$$

Use the following exterior of revolution. Start with the planar annulus of radii $1,1.001$. In a meridian turn through a right angle with unit tangent $(\cos\beta,-\sin\beta)$ and arclength element
$$
 \left(a+\frac{10^{-5}}{\sqrt{\sin 2\beta}}\right)d\beta,\qquad 0<\beta<\pi/2,\qquad a=.259 .
$$
Continue down the circular cylinder to height $-.665$. Use the same bend reflected vertically and traversed backwards, now with $a=.8$. Finish with a planar disk. Write $\eta=10^{-5}\int_0^{\pi/2}\cos\beta/\sqrt{\sin 2\beta}\,d\beta$. The same integral with $\sin\beta$ equals $\eta$, and $0<\eta<.00004$ by concavity of sine on a half period. The cylinder radius is $1.260+\eta$. The bottom disk has radius $.46$ and depth $1.465+\eta$. The curvature tends to zero at all four bend junctions, so these matches are $C^2$ in arclength.

Relative to $O=-.50h$ the upper bend has radius bounded by
$$
 \sqrt{1.001^2+.241^2}+.259+2\eta<1.29,
$$
using the circular comparison bend. For the lower bend use $\sqrt{.46^2+.165^2}+.8+3\eta<1.29$. The remaining parts obey the same strict bound by convexity.

Any two points of this exterior satisfy the two-sided tangent ball inequality at radius $.259$. Indeed, close the top by the unit disk. Offset the full meridian inward by $.259$ along its normals. On both bends the arclength per unit turning angle decreases by $.259$ and stays positive, the planar disks move parallel to themselves and the cylinder radius decreases by $.259$. All junctions agree by construction. The new meridian still turns monotonically through the full half period at positive radius, with horizontal disks at the poles. Its reflection completes a convex plane curve, so its revolution bounds a convex body. Adding a closed ball of radius $.259$ recovers the original body, as is seen from the supporting meridian in every normal direction. Thus the inside ball exists at every point, and the outside inequality follows by convexity.

## The two static tests

Require the following in the initial placement.

1. $F$ with its attached exterior is an embedded sphere, and $|F-O|<1.29$ throughout the disk.
2. For $\rho=.2582$, any two disk points $P,Q$ satisfy
$$
 |Q-P|^2\ \ge\ 2\rho\,|(Q-P)\cdot N_P|
 \tag{2}
$$
with $N_P$ a unit normal. For the second family of tests take one point $P$ on the disk and a point $Q$ on the exterior, and use (2) with both normals.

The second family takes only one extra scalar parameter per disk point. If $Q=b e(s)+zh$ and $N_Q=c e(s)+dh$ are on a given meridian orbit, compare $P$ with $Q\pm\rho N_Q$ and $P\pm\rho N_P$ with $Q$. For each comparison the squared minimum distance over $s$ is
$$
 (|Y_{\rm hor}|-|B|)^2+(Y_z-H)^2
$$
where $Y$ is the fixed point or centre and $Be(s)+Hh$ the rotating one. Require all four values at least $\rho^2$. These formulas include the axis and positions whose nearest meridian is on the opposite side.

Now use
$$
 F_t(v,u)=R_{-t}F(v,u+t),\qquad 0\le t\le\pi/2
$$
on the disk, leaving the exterior fixed. The planar two-jet gives a $C^2$ match throughout. Smooth angular shifts on the compact disk give strong spatial-$C^2$ continuity and invariance of $I$. At the level of images the entire assembly simply rotates. Thus embedding and (2) hold for every time. Two distinct nearest points to a point at distance $d<\rho$ would give equality in (2) with $d$ in place of $\rho$, impossible.

Introduce five disjoint fixed small bumps in the open upper annulus as specified below. The diameter bound $D_0<2.58$ and embedding persist. The reach remains at least $.2581$ after sufficiently small $C^2$ perturbations. Otherwise take a convergent sequence of times and point pairs violating (2) at $.2581$. Distinct limiting points contradict (2) at $\rho$. Coincident limits use the uniform second order Taylor formula in a common chart and the limiting normal curvature bound $1/\rho$ from (2). Embedding stability follows in the same way using a first derivative lower bound in charts.

## Registration and actual image change

At the last time the four vertical components in (1) change sign and the horizontal components stay fixed. For $Q\in O(3)$ and translation $b$, the mean squared error at these marks is
$$
 |b|^2+A^2(2-Q_{11}-Q_{22})+2Z^2(1+Q_{33}).
$$
The cross terms vanish by the four angles in (1). The horizontal block has singular values $1,|Q_{33}|$, by orthogonality of $Q$. Thus if $Q_{33}\ge0$ the maximum error is at least $2Z$ by (1). If $Q_{33}<0$, use a fixed vertical pair from the exterior. The disks at top and bottom have different radii, so use a point of the upper planar ring at radius $1.0005$ away from all bumps and the point directly below it on the lower bend. The latter has depth greater than $1.24$. Indeed its radial displacement from the circular centre at radius $.46$ is $.5405$, so its downward displacement from $-.665$ is at least $\sqrt{.8^2-.5405^2}>.58$, using the positive radial correction and integrating the vertical correction from the cylinder end. Their chord changes under $Q$ by more than $1.24\sqrt2$, giving maximum error greater than $.87$. We obtain
$$
 \delta_{\rm mat}\ \ge\ \min(2Z,.87)\ \ge\ .516>.2D_0 .
$$

For the bumps choose five distinct centres on the upper ring at radius $1.0005$ and a common sufficiently small support radius $a_0$. In the plane use graphs $t_0^j(1-|x-x_j|^2/a_0^2)_+^6$, $1\le j\le5$, with $t_0>0$ sufficiently small. The five centre heights give affine independence for every four by the first nonzero coefficient of the determinant, since any three planar centres are noncollinear. The Gaussian curvature at each centre is positive and a strict local maximum with a different value. Indeed, for a radial graph of profile $f(s)$ the curvature is $f''(s)f'(s)/(s(1+f'(s)^2)^2)$. Where positive at $s<a_0/\sqrt{11}$ its numerator after division by $s$ strictly decreases and the denominator increases, and elsewhere on that bump the curvature is nonpositive. No other strict positive local maximum occurs on the exterior. On the active disk the metric makes curvature radial, leaving the pole as the only possible strict local maximum. Thus at least four centre values are unique globally and any congruence of images fixes these four spatial points. It must be the identity. If the two endpoint images coincided, the two disk parametrizations would induce a self-isometry of the material disk fixing its outer circle pointwise and preserving the inward direction. This is the identity by geodesic uniqueness and continuation from the circle, contradicting (1). Here the common exterior can be removed since both maps are embeddings. The zero Hausdorff minimum would imply a congruence by compactness of rotations and boundedness of all relevant translations. This proves $\delta_{\rm E}>0$.

## Two restrictions on the moving sector

First consider the four equally spaced copies of the fan of R1656 before interaction. Take $p=r'=-\cos\alpha$, $\nu=\sin\alpha$, $b=d\alpha/dv>0$, $k^2=b\nu/r$, $J=r^2 k$, $dX/dv=k/\nu$. Assume $J$ is nondecreasing before contact at $X=\pi/4$, with $\alpha=0$ initially. For any completion of reach at least $.25$ the rotational sectors still present impose $b\le4$ by their meridional curvature. Up to $\alpha=\pi/2$,
$$
 X=\int_0^\alpha\frac{d\lambda}{\sqrt{br\sin\lambda}}\ \ge\ \sqrt{\alpha},
$$
since $r\le1$. Thus $\alpha\le\pi^2/16$ through contact. Now $\alpha_X=J/r$ is nondecreasing, so $\alpha/\alpha_X\le X$ and
$$
 -(\log r)_X=\frac{\sin\alpha\cos\alpha}{\alpha_X}\le X.
$$
It follows that $r\ge\exp(-\pi^2/32)>.734$ and the rotational mark height $\int_0^v\nu\,dv\le(1-r)\tan(\pi^2/16)<.19$. Therefore (1) needs the interaction if those sectors are used.

Second, consider any alternative backing with a flat bottom of radius $B$ and depth $L$. Suppose a low point $P$ of (1) has inward meridian tangent $E$ with $E_z=-\sin\psi$, $0\le\psi\le\pi/2$, and $L>Z$. If the complete surface has reach $\rho$ and $A+\rho\sin\psi<B$, then
$$
 L\ \ge\ Z+\rho(3-\cos\psi).
 \tag{3}
$$
At the vertical projection to the bottom, (2) first gives $L-Z\ge2\rho$. Continue the unit geodesic from $P$ with tangent $E$ for length $\rho\psi$. Its tangent turns by at most $s/\rho$ up to length $s$, so the vertical drop is at least $\rho(1-\cos\psi)$ and horizontal travel at most $\rho\sin\psi$. The entire geodesic stays above the disk since $\rho\psi<2\rho$. Apply the same vertical chord inequality to its endpoint. For instance $\rho\ge.258$, $Z\ge.259$, $\cos\psi\le.159$ force $L>.991$ when the projection fits at radius $.258$ in this argument. This rules out the first $.98$ trial under those trace bounds. The independent lower turn in the static tests removes that shallow disk.

## A trial inequality for pairs of directions

For an exact isometry one can also use the following test at arbitrary angles. Normalize reach to one, and assume a $C^2$ common metric on the completed surface. In either frame let a unit geodesic leave $P_i$ with tangent $W_i$, for length $0\le s_i<\pi$. For $\lambda_i\ge\tan(s_i/2)$ its endpoint lies in the ball centred at $P_i+\lambda_i W_i$ of radius
$$
 e(s_i,\lambda_i)=\sqrt{(\lambda_i-\sin s_i)^2+(1-\cos s_i)^2}.
$$
In fact for a unit direction $y$ put $q=y\cdot W_i$. The turning bound gives displacement projected on $y$ at most
$$
 f_s(q)=\begin{cases}
 q\sin s+\sqrt{1-q^2}(1-\cos s)&q\le\cos s,\\
 s-\arccos q+\sqrt{1-q^2}&q\ge\cos s .
 \end{cases}
$$
This is obtained by integrating the cosine of $\max(0,\arccos q-t)$. On the first part Cauchy-Schwarz gives $f_s(q)-\lambda q\le e(s,\lambda)$. On the second the derivative of $f_s$ is $\sqrt{(1-q)/(1+q)}\le\tan(s/2)$, proving the same bound. All projections give the asserted ball.

Let $2d$ be the distance between the two centres plus the two radii. If $d<1$, the intrinsic distance between the endpoints is at most $2\arcsin d$ by the short-chord estimate of [R1659](R1659-the-two-facing-geodesics-and-the-depth-of-a-double-backing.md). Equivalently, the tangential gradient of distance $h$ from the first endpoint has length at least $\sqrt{1-h^2/4}$ by (2), and one descends along it. In a second isometric frame take the same material directions and lengths, allowing two new choices of $\lambda_i$. The distance between the two new centres minus the two new radii is at most $2\arcsin d$. Indeed the geodesics correspond and the second chord cannot exceed the intrinsic distance. This is a necessary condition involving measured frames only. A negative search on these tests cannot certify a cap.
