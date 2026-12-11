# A horizontal support representation with a pointwise sufficient criterion for the full closed normal tube

For the [moving analytic oval](./R940-an-analytic-moving-oval-with-fixed-perimeter-has-a-uniform-hyperbolic-belt-and-actual-reach-including-the-edges.md) we can solve directly for one physical height foliation and two inverse material coordinates. All long-distance contact tests on the resulting closed body follow from two **local** shape bounds in this representation. In particular the criterion includes contacts between different levels and between the two caps. It is sufficient, with no necessary convexity assumption on other possible solutions.

## A single support and its offsets

Let $z\in(-H,H)$ be actual height, $n=(\cos a,\sin a,0)$ the horizontal outer normal, $d=n_a$ and $Z$ the vertical unit vector. Use
$$
 X=h n+h_a d+zZ,\qquad \rho=h+h_{aa}>0,\qquad p=h_z,\quad w=\sqrt{1+p^2}.
$$
The support $h(z,a)$ is periodic and suitably smooth on the open strip. Require every section to collapse at the appropriate end to a single pole, and a regular $C^2$ extension there, with normals $\pm Z$. Assume $h$ is even in height, $\pi$-periodic in angle, and use the actual convex oval at $z=0$. The upper disk determines the rest. Any strictly convex closed section with this normal coordinate is recovered by the formula. Conversely $\rho>0$ gives a regular convex closed curve with turning number one, making the different-height parametrization embedded.

The frame $d,(p n+Z)/w$ is orthonormal and the outward normal is $N=(n-pZ)/w$. In this frame $S=dN$ and its determinant are
$$
 c=\frac1{\rho w},\qquad b_1=\frac{p_a}{w},\qquad
 \tau=-\frac{p_z}{w^3}=\partial_z N_z,\qquad
 S=\begin{pmatrix}c&-c b_1\\ -c b_1&\tau+c b_1^2\end{pmatrix},\qquad K=c\tau.
$$
Here $\partial_z$ holds the **horizontal normal angle** fixed. These identities follow by using $X_a=\rho d$, $X_z=pn+p_a d+Z$ in the differential of $N$.

Assume on every open level
$$
 \|S\|_{\rm op}\le 1/R,\qquad |\tau|\le 1/R .
$$
The first inequality at the poles follows by continuity. We claim the entire surface has reach at least $R$. For $|\xi|<R$ take $X+\xi N$. At a fixed $a$ its height is
$$
 \zeta=z+\xi N_z,\qquad \partial_z\zeta=1+\xi\tau>0.
$$
As $z$ runs from the bottom to the top, $\zeta$ runs from $-H-\xi$ to $H+\xi$. These endpoints are strictly ordered for the permitted offsets since the height derivative is positive. At a fixed $\zeta$ in this interval, the angular curve is still parametrized by the horizontal normal $n$. It has no component of velocity in direction $n$ because its velocity is horizontal and orthogonal to $N$. It is regular by the positive height derivative and invertibility of $I+\xi S$. Alternatively its radius of curvature is exactly
$$
 \rho_\xi=\rho\,\frac{\det(I+\xi S)}{1+\xi\tau}>0,
$$
obtained by taking the surface area ratio in coordinates $(a,\zeta)$ and $(a,z)$, with the normal unchanged. Thus the offset at each level is strictly convex.

The support of the offset at that level is $h(z,a)+\xi/w(z,a)$ with $z$ determined by $\zeta$. Its derivative in $\xi$ at fixed $a,\zeta$ is **$w$**. Indeed the velocity at fixed height has unit component along $N$ and zero vertical component. For a fixed height the available $\xi$ form an interval. All the sections are therefore strictly nested in order of $\xi$. This also treats the collapsed section at an endpoint: for any larger available offset its support in every direction has increased by at least the offset difference, since $w\ge1$ and the initial section converges to the pole. There is no collision between different normal parameters, including at the poles. On a closed embedded surface every nearest foot has the displacement along the normal. Two distinct nearest points at distance less than $R$ would violate the injectivity just proved.

On an elliptic part the second inequality follows from the first because $\tau$ is the determinant divided by the positive entry $c$. It is useful to impose the second bound independently on saddles. The same scalar also gives $R|N_z|\le |z|$ by integration from the horizontal mirror. This last condition controls only the cross-mirror balls by itself.

## A bounded polar coordinate for the physical cap

On the upper cap set $z=H\sin(\pi u/2)$ for $0\le u\le1$ and use $h=h(u,a)$. Then in the preceding formulas substitute
$$
 W=\sqrt{z_u^2+h_u^2},\quad
 c=\frac{z_u}{\rho W},\qquad b_1=\frac{h_{ua}}{W},\qquad
 \tau=\frac{h_u z_{uu}-h_{uu}z_u}{W^3}.
$$
The physical metric has coframe $W\,du,\ \rho\,da+h_{ua}\,du$. Fix a common polar metric on the material disk
$$
 L^2\,dv^2+B(v)^2\,d\theta^2,\quad 0\le v\le1,
$$
with positive $L$, $B>0$ up to the pole and regular closure there. Use unknown inverse labels $v(u,a),\theta(u,a)$, with degree one in longitude, prescribed boundary circles and positive oriented Jacobian $v_u\theta_a-v_a\theta_u$. A constant time shift in $\theta$ is free. With the angular direction first in each frame the matrix for the inverse map is
$$
 E=\begin{pmatrix}
 B\theta_a/\rho & B(\theta_u-h_{ua}\theta_a/\rho)/W\\
 Lv_a/\rho & L(v_u-h_{ua}v_a/\rho)/W
 \end{pmatrix}.
$$
If this is a diffeomorphism on the punctured disks, the eigenvalues of the actual physical Gram relative to the prescribed material metric are the **reciprocals** of the eigenvalues of $E^TE$. Here positive Jacobian, the stated boundary behavior and positive degree one suffice for the open annulus: the map is a proper local diffeomorphism of degree one. At the outer oval prescribe $v=0$ and
$$
 \theta(0,a)=\frac1C\int_0^a \rho(0,b)\,db-\pi t/2 .
$$
Then the quarter shift and fixed axis displacement are automatic. For the initial oval jet use
$$
 h_u=0,\qquad h_{uu}=-K_0 z_u^2\rho,\qquad K_0=-1/4.
$$
This gives the actual shape $k=1/\rho,m=0,l=K_0\rho$ and both the required mirror matching and the [unmarked displacement test](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md). A tangential acceleration at fixed normal angle is allowed. Taking $v_u=z_u/L$, $\theta_u=0$, $v_{uu}=0$ at $u=0$ lets the signed extension have $v$ odd and $\theta$ even in $u$ through order two.

One convenient regular pole prescription, writing $\lambda=\pi/2$ and $y=1-u$, is
$$
 h=\lambda P y+O(y^3),\quad
 v=1-\lambda P y/L+O(y^3),\quad
 \theta=a-\pi t/2+O(y^2),\qquad P>0.
$$
Use expansions with bounded differentiated remainders through the required angular and radial orders, for example smooth coefficient functions of $y,a$ multiplying these powers. The horizontal position equals $\lambda P y\, n(a)+O(y^3)$ and $z=H-H\lambda^2 y^2/2+O(y^4)$. Thus in Cartesian material coordinates $L(1-v)(\cos\theta,\sin\theta)$ the horizontal leading part is a rotation, with a remainder of order three and derivatives of order two and one for its first and second derivatives. The vertical quadratic is isotropic with coefficient $-H/(2P^2)$. This gives the regular $C^2$ pole. For the target one can take $B=L(1-v)+O((1-v)^3)$ with regular one-sided derivatives.

With central inversion, at time zero the remaining diameter constraint is $h^2+h_a^2+z^2\le 1.48^2$. Thus the orientation, two focal bounds, support radius and reciprocal stretch tests can all be made on the physical strip, with $R=.296$. For a family one still needs these on the entire strip and time interval and the required refinement with fixed data. The reduction does not imply that a solution in the horizontal convex class exists.
