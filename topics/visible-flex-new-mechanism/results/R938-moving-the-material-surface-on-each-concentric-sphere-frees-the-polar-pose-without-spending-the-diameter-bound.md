# Moving the wide carrier on concentric spheres

Let an embedded wide upper half and its two protected donors lie in the closed Euclidean ball of radius $B$ about the origin. The shoulder is below a fixed positive height and the entire polar donor is above a larger height. Reflect all the transformations below across the equatorial plane on the lower half. The two operations give independent physical degrees of freedom for the free annulus and its polar donor while preserving the distance of every material point to the origin. Consequently the global upper diameter bound $2B$ survives both operations. Actual diameters and distances between different material points generally change.

## A change of physical latitude

Write $d=|X|$, $u=z/d$, $w=\operatorname{arctanh}u$ away from the vertical axis and the origin. Retain the world azimuth and $d$. Choose real radial spline functions $b_k(z)$ with compact support strictly between the two hard pieces. Use nonnegative integer frequencies $k$, and put
$$
H_k(X)=\Re\left[\left((X_1+iX_2)/d\right)^k\right],\qquad
\eta=\sum_k b_k(z)H_k(X),\qquad w_1=w+\eta .
$$
Here $H_0=1$ and the real part applies to the full complex power. With $D=\cosh\eta+u\sinh\eta$ the new point has
$$
Y_h=X_h/D,\qquad Y_z=d\,\frac{\sinh\eta+u\cosh\eta}{D}.
$$
These Cartesian expressions extend smoothly over the whole axis since each $H_k$ is a polynomial in $X_1/d,X_2/d$. They equal the identity on a neighborhood of the origin. The regularity elsewhere is the regularity of the chosen coefficients. Each original radius sphere is preserved exactly.

At fixed $d$ and azimuth,
$$
\partial_w\eta=\sum_k [d(1-u^2)b'_k(z)-ku b_k(z)]H_k .
$$
A positive lower bound for $1+\partial_w\eta$ makes $w\mapsto w_1$ a global diffeomorphism of the real line since $\eta$ is bounded. The poles of each sphere stay fixed and their Cartesian horizontal derivative is a positive scalar multiple of the identity. Thus the transformation is a diffeomorphism of the ball. For a common nonnegative B-spline partition, let $c_{jk}$ be its control coefficients, and $c'_{jk}$ the coefficients of the derivative in its derivative partition. A sufficient lower bound is
$$
1-B\max_j\sum_k |c'_{jk}| -\max_j\sum_k k|c_{jk}|.
$$
A normalized positive angular basis alone does not eliminate the second term. An interior coefficient perturbation $\delta\eta$ moves the point through the actual tangent vector $(-u_1Y_h,\ d(1-u_1^2))\delta\eta$, where $u_1=Y_z/d$. The motion gives genuine normal speed wherever this vector has a nonzero projection on the normal of the physical surface.

## A rigid placement of the whole polar cap

Let $\chi(z)$ be zero on an open neighborhood of the lower donor and one on an open neighborhood of the whole upper donor and its join. On their complement one may use the septic smooth step on $[a,b]$, with $0<a<b$. In particular $\|\chi'\|_\infty=35/(16(b-a))$. For $Wv=\omega\times v$ put $\Phi(X)=\exp(\chi(z)W)X$. It is a single fixed rotation on the entire upper donor including its two-jet. Its differential is
$$
D\Phi=\exp(\chi W)[I+(WX)\otimes \chi'(z)e_z],\qquad
\det D\Phi=1+\chi'(z)(WX)_z.
$$
Inside the ball this determinant is at least $1-B\|\chi'\|_\infty\sqrt{\omega_1^2+\omega_2^2}$. Rotations about the vertical axis make no contribution to this lower bound. With positive lower bound, local inversion applies. On each sphere the radial-coordinate derivative in the identity $|\Phi(X)|=|X|$ is one, so the restriction to its angular tangent spaces is also invertible. Each sphere maps by an orientation-preserving covering of degree one, using the homotopy $\omega\mapsto t\omega$ there. This gives a global diffeomorphism, including the origin where the map is the identity. Composing it after the physical latitude change keeps both claims. Equatorial reflection agrees on a whole neighborhood of the equator. If the new north pole is at $R_\omega(0,0,H)$, the strict southern-pole avoidance test for a projected annulus must use its actual reflected position. The pole-to-pole distance lower bound becomes $2|(R_\omega(0,0,H))_z|$.

For a given material chart, set $q=\chi(X_z)$ and let subscripts denote its material partial derivatives. The actual first two derivatives are
$$
Y_i=e^{qW}(X_i+q_iWX),\quad
Y_{ij}=e^{qW}(X_{ij}+q_iWX_j+q_jWX_i+q_{ij}WX+q_iq_jW^2X).
$$
Thus both operations act on a single position map and give matching incoming jets on the original shoulder and the rigidly placed cap. Their support and derivative inequalities concern the ambient deformation of this closed physical carrier. To infer any specified reach one must still control the transformed principal curvatures and all ordered normal-ball pairs. The two material metric coefficients and the normal-geodesic separation on the whole annulus also require evaluation on the transformed image.
