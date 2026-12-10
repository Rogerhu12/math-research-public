# R1574. A free mirror equator for the full star-shaped sphere

**Status: proved** for the scalar equivalence, the reach bound, the marked-distance readout, the axial linearization and the explicit initial example below. A nonconstant family of solutions with the required material amplitude and image change remains open.

## One scalar boundary condition and a closed embedding

Let $(S^2,g)$ be a smooth material sphere with an isometric reflection whose fixed set is a simple equator. Write $D$ for one of its closed hemispheres and $\nu$ for its $g$-unit boundary conormal. The following test allows the entire equatorial material curve to move. On $D$ take a smooth function $\phi$ with
$$
 \rho=\sqrt{2\phi}>0,\qquad P=\sqrt{2\phi-|\nabla_g\phi|^2}>0,
 \qquad d\phi(\nu)=0\quad\hbox{on }\partial D .
$$
Use the equation and positive metric
$$
 \det_g(g-\nabla_g^2\phi)=K_gP^2,\qquad
 k=(g-d\rho\otimes d\rho)/\rho^2 .                                      \tag{1}
$$
Here $\det_g$ divides the coordinate determinant by $\det(g_{ij})$. The positivity of $k$ follows from $P>0$. The radial identity and the local spherical development in (1) are the previously established R1553 equations. Their application here gives a whole embedded, reflection-symmetric $C^2$ sphere with the specified metric, uniquely up to an orthogonal map after the radial origin has been selected. Conversely a smooth embedded realization invariant under the specified material and spatial reflections, with strictly positive radial support about an origin in the spatial mirror plane, supplies such a $\phi=|F|^2/2$. In this statement the mirror action is equivariance of the material parametrization.

For the construction, (1) gives $K_k=1$ on the disk, so there is a spherical local isometry $n:(D,k)\longrightarrow S^2$ unique up to $O(3)$. Equivalently the spherical frame connection is flat, and parallel transport on the simply connected disk has no monodromy. In signed $g$-normal coordinates $(u,q)$ near the boundary the fixed equator is $u=0$, $g_{uu}=1$, $g_{uq}=0$ and $g_{qq}$ is even in $u$. Since $\rho_u=0$ all along the equator,
$$
 k_{uq}=0,\quad \partial_u k_{qq}=0,\quad
 \partial_u k_{uu}=0,\quad \partial_q k_{uq}=0\quad (u=0).
$$
Thus the equator is a $k$-geodesic. Its development runs on a great circle in a plane $E$ through the origin. The vectors $n,n_q$ belong to $E$ and $n_u$ is orthogonal to $E$. The spherical frame equation
$n_{uu}=\Gamma^u_{uu}(k)n_u+\Gamma^q_{uu}(k)n_q-k_{uu}n$
has $\Gamma^u_{uu}(k)=0$ there. Consequently $F=\rho n$ has $F,F_q,F_{qq},F_{uu}$ in $E$ and $F_u,F_{uq}$ perpendicular to $E$ at the equator. Reflect the lower copy through $E$. This gives all spatial two-jets across the seam, including its mixed derivative. It uses no prescribed circular shape, boundary frame or seam radius.

The spherical map on the double is a local diffeomorphism even on the seam. Compactness makes it a covering of the unit sphere, and simple connectivity makes it one-to-one. In particular the developed equator goes around its great circle exactly once. The spatial double is a positive radial graph over this entire sphere. Its pullback metric is $d\rho^2+\rho^2k=g$. In the converse direction, the symmetry gives the Neumann condition and the radial Gauss equation gives (1). If smooth solutions on the closed hemisphere vary continuously in spatial $C^2$ with the two positive inequalities, fix the developed orthonormal frame at one equatorial material point. Parallel-transport ODEs on finitely many coordinate charts depend continuously on $k,\partial k$, and the frame equations give continuous spatial second derivatives of $n$. The doubled embeddings then vary in strong $C^2$. Existence of the solutions for each time is an explicit hypothesis.

## Shape, material and both sides of the normal tube

All quantities in this paragraph use the same computed scalar and metric. On the double let $d_k$ be the intrinsic distance of the reflected spherical metric. For each material pair its Euclidean chord has length
$$
 d_F(x,y)=\sqrt{\rho(x)^2+\rho(y)^2-2\rho(x)\rho(y)\cos d_k(x,y)}.          \tag{2}
$$
The initial diameter is $\max_{x,y}d_{F_0}(x,y)$. Half the largest change of any marked chord length bounds the full-$E(3)$ material supremum below, by the triangle inequality. The enclosed volume is $\int_{S^2}P\,dA_g/3$ because $P=F\cdot N$ with the outward normal. A change of this quantity certifies noncongruence of the images also under improper rigid motions. There are no arbitrary correspondences on the material sphere in the chord test.

Define realistic bounds on the whole double by
$$
 C\ \ge\ \left\|(g-\nabla_g^2\phi)/P\right\|_{{\rm op},g},\qquad
 L\ \ge\ \sup_{v\ne0}\sqrt{g(v,v)/k(v,v)},\qquad
 m=\inf\rho>0 .                                                         \tag{3}
$$
The first is a bound for both absolute principal curvatures: differentiating $\phi=|F|^2/2$ gives the second fundamental form up to the normal-sign convention. The eigenvalue expression gives $L=\sup \rho^2/P$ as an admissible choice, including points where $d\rho=0$. Then $CL\ge1$ and
$$
 {\rm reach}(F)\ \ge\ \min\{1/C,\ m\sin(\pi/(2CL))\}.                     \tag{4}
$$
For a compact embedded $C^2$ manifold the standard reach dichotomy gives either curvature attaining the reciprocal reach or a doubly normal chord of length twice the reach. See Aamari, Kim, Chazal, Michel, Rinaldo and Wasserman, *Estimating the Reach of a Manifold*, Theorem 3.4 ([author manuscript](https://geometrica.saclay.inria.fr/team/Fred.Chazal/papers/akcmrw-erm-17/reachEstimation.pdf)). A double normal chord joined to any length-minimizing material geodesic between its endpoints gives a closed piecewise smooth curve with two right corner angles. Fenchel's total-curvature inequality gives $C\,d_g(x,y)\ge\pi$. The length comparison gives $d_g\le Ld_k$. In particular $CL\ge1$ by applying this argument to a diameter chord, whose two endpoints are normal by stationarity. Since $d_k\le\pi$, (2) yields $d_F\ge2m\sin(d_k/2)\ge 2m\sin(\pi/(2CL))$ for the potential bottleneck. This proves (4) for both sides of the entire surface.

## The exact operator for the mirror two-mode input

On a unit-speed axial reference hemisphere write $F_0=(r(s)\cos q,r(s)\sin q,z(s))$ with $z=0$ at the mirror, $r'=\cos\theta$, $c=z'=\sin\theta>0$ away from the pole and $p=rc-zr'>0$. Its metric is $g=ds^2+r^2dq^2$, its Gaussian curvature is $-r''/r$ and $\phi_0=(r^2+z^2)/2$. For $\phi=\phi_0+h$, (1) on $r>0$ is exactly the quadratic field equation
$$
 {\cal L}h=Q(h)/(rp^3),\qquad
 {\cal L}h=\partial_s[(c/p^2)h_s]+\frac{\theta'}{rp^2}h_{qq}
                 +\frac{2c\theta'}{p^3}h ,
$$
$$
 Q(h)=h_{ss}(h_{qq}+rr'h_s)
        -(h_{sq}-r'h_q/r)^2-rr''(h_s^2+h_q^2/r^2).                       \tag{5}
$$
The equation at the pole is interpreted in smooth Cartesian polar coordinates. The meridian endpoint condition is $h_s=0$ at the mirror. To check (5), the diagonal entries of $g-\nabla^2\phi_0$ are $p\theta'$ and $rcp$. The determinant cross term gives the linearized second derivatives, and $p'=\theta'\phi_0'$ gives the stated divergence weight. The unnormalized left side of (1), with the right side moved over and multiplied by $r^2$, is exactly $-rp^3{\cal L}h+Q(h)$. Thus the linear operator is formally self-adjoint in $ds\,dq$. For regular functions the pole flux vanishes, since $c=0$ there and their spatial first derivatives are bounded. The other flux vanishes by the mirror condition.

A genuine mirror-compatible Cartesian first field
$V=A_j e_r\cos(jq)-(A_j/j)e_q\sin(jq)+f_j e_z\cos(jq)$ gives the scalar first field $(rA_j+zf_j)\cos(jq)$; the sine phase is obtained by rotating the material angle and its moving frame. At a vertical mirror $r'=0$, the linearized metric gives $f'_j=0$ and $rA'_j=-j^2 f_j$. Thus a vertical-height node $f_j=0$ provides horizontal even and vertical odd gluing. In particular the moving planar equator is free to change its shape. For any genuine superposition of modes 2 and 5, the entire order-two source $Q(h_1)$ has only modes $0,3,4,7,10$. It is automatically orthogonal to the two primary angular kernels and to the horizontal translation modes. The regular radial translation $h=z$ has $h_s=1$ at the mirror and supplies no radial Neumann kernel. Indeed on a smooth polar-regular axial input with positive pole curvature, $c\sim c_1s$; the regular radial homogeneous solution space is one-dimensional by the Wronskian identity, bounded first derivatives and $z(0)\ne0$. Checking or inverting the complementary modes of the actual chosen input, higher-order solvability, finite displacement and all-time reach remain necessary. Previous R1493/R1499 calculations already addressed high-order Cartesian fields on their own specific axial inputs. Formula (5) permits the unrestricted mirror boundary on a changed positive-support input without requiring the body away from the two marked modes to stay rigid.

## A nonradial fixed initial metric with a quantitative margin

Independently of the two-mode axisymmetric calculation, take on the material unit sphere
$$
 H(n)=\Re(n_x+i n_y)^4,\qquad \rho_0=1+\tfrac3{40}H,\qquad F_0=\rho_0 n .
$$
Here $\Re(n_x+i n_y)^4$ denotes the real part of the fourth power. The fixed metric for this example is $g=\rho_0^2g_{\rm round}+d\rho_0^2$; it is invariant under the equatorial reflection. This is one explicit smooth embedded input. It has diameter exactly $43/20$, from its antipodal equatorial peaks, and reach at least $8/27$. Its Gaussian curvature has both signs.

Indeed $37/40\le\rho_0\le43/40$, $|\nabla\rho_0|\le3/10$ and $\|\nabla^2\rho_0\|\le6/5$ on the round sphere. The last two bounds follow by differentiating the homogeneous polynomial, with second spherical derivative the Euclidean tangential Hessian minus $4H$ times the round metric. The derivatives bound the normal curvature by
$$
 C\le\frac{43/40+2(3/10)+6/5}{(37/40)^2}
     =\frac{4600}{1369}<27/8 .
$$
In detail along a round-unit-speed great circle the ambient second derivative of $\rho_0 n$ has the indicated numerator bound, and the squared speed is at least $(37/40)^2$. The normal projection of this second derivative divided by the squared speed computes its normal curvature. Here $k=g_{\rm round}$ and one may use $L=9/8$, since $(43/40)^2+(3/10)^2<(9/8)^2$. Use $C=27/8$ in (4). The angle is at least $32\pi/243>32/81$, and $\sin(32/81)\ge32/81-(32/81)^3/6$. After multiplication by $37/40$ this exceeds $8/27$. For a trough $H=-1$ on the equator the two Hessian eigenvalues of $H$ in the longitudinal and meridional unit directions are $16,4$. The outward second form there has the signs of $\rho_0-(3/40)16$ and $\rho_0-(3/40)4$, which are opposite. At an equatorial peak the signs are both positive. The initial geometry therefore has reach greater than one tenth of its own diameter and a region of strict negative curvature. No first kernel, second time or material displacement is asserted for this nonradial example.
