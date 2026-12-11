# R1703. A true annular transition from alternating saddles to one elliptic side

**Proved.** We construct an analytic annulus across a change of sign of Gauss curvature. Two sectors with the opposite sign of circumferential curvature shrink and disappear. The parabolic latitude is a prescribed, closed, generally nonplanar curve with its entire frame. The metric is rotational. No division by a vanishing principal coefficient is needed, even at the two points of tangency to the asymptotic direction. In particular, an attempted transmission need not end at the first loss of sign on the emerging elliptic side. The [physical examples](../notes/2026-12-11-r1703-physical-parabolic-rings.md) also show the difficulty of fitting this new piece to the earlier planar starts.

## Data on one latitude

Use $u$ modulo $2\pi$, $z=\sin^2 u$, a radius $R>0$, a function $\beta=b(z)$ and $q=z c(z)$ with $b,c$ real analytic on a neighbourhood of $[0,1]$, $c>0$. Impose
$$
 y=q\cos\beta-\sin\beta,\qquad \int_0^{\pi/2}y\,du=0,\qquad
 \tau=p\int_0^u y(v)dv,\quad |\tau|<\pi/2 ,
$$
where $p>0$ is constant. Put
$$
 \omega=p\frac{\cos\beta+q\sin\beta}{\cos\tau},\qquad
 \psi=\int_0^u\omega\,du,\qquad \psi(\pi/2)=\pi/2 .
$$
One way to impose the scalar equations is to scale $c$ by $\int\sin\beta/\int z c\cos\beta$ with both integrals positive over the quadrant. If $\cos\beta+q\sin\beta>0$, the last integral condition then has exactly one solution for $p$ before reaching $|\tau|=\pi/2$. Its left side increases strictly from zero and tends to infinity, by integration at an interior maximum of $|\int y|$ or by linear growth if $y=0$.

Write $e=(\cos\psi,\sin\psi,0)$, $t=(-\sin\psi,\cos\psi,0)$, $h=(0,0,1)$, and
$$
 T=t\cos\tau+h\sin\tau,\qquad G=-t\sin\tau+h\cos\tau,\qquad
 E=e\cos\beta+G\sin\beta,\qquad N=-e\sin\beta+G\cos\beta .
$$
Thus $N=E\times T$. Integrate $C_u=RT$ for the position of the latitude. The curve closes since $\psi(u+\pi)=\psi(u)+\pi$ and $\tau$ is odd and $\pi$-periodic. Translate horizontally so $C(0)$ has horizontal coordinates $(A,0)$ and $C(\pi/2)$ has horizontal coordinates $(0,B)$. Reflection in the two vertical coordinate planes gives the whole closed curve.

Its exact derivative relations are
$$
 T_u=-pE+Q N,\qquad E_u=pT+M N,\qquad Q=pq,\qquad
 M=\beta_u-\omega\sin\tau .
 \tag{1}
$$
These follow from the definitions of $y,\omega$. In particular $M=\sin u\cos u\,D(z)$ with $D$ analytic. The reflection parity at both ends of the quadrant ensures analyticity in $z$ at 0 and 1. Put
$$
 m_0=M_u(0)=2b'(0)+p^2\cos b(0)\sin b(0),\qquad
 L=M^2/Q,\qquad L(0)=\frac{m_0^2}{p c(0)}.
$$
Assume $m_0>0$.

These conditions are nonempty even without the numerical examples. Take $b(z)=a(z-1/4)$, $c$ constant scaled as above and $a>0$ sufficiently small. The scaled $c$ is $a/2+O(a^3)$, $p\to1$, and $m_0/a\to7/4$. Also $y=a(1/4-z/2)+O(a^3)$ gives a nonzero height difference between the marks. The curve and its tangent tend uniformly to those of a circle and hence it is embedded for all sufficiently small $a$.

## The true metric across the latitude

Use conformal coordinates with metric $r(x)^2(dx^2+du^2)$ and $x=0$ on the given curve. Extend the symbols $p,Q,M,L$ off this curve. We shall have
$$
 r_x=pr,\quad r(0)=R,\qquad p_x=P,\quad
 P=M^2-LQ,\qquad
 Q_x=M_u+pL,\quad M_x=L_u-pM .
 \tag{2}
$$
Thus $p=r_s$ and $P=rr_{ss}$ for meridian arclength $s$. The normalized second form in the orthonormal frame is $r^{-1}\begin{pmatrix}L&M\\M&Q\end{pmatrix}$.

There is a genuine solution of (2) on $|x|<\epsilon$ with $P$ independent of $u$. The key is to track a **zero of the analytic continuation**. Regard $Q,D$ as functions of $z$. Initially $Q$ has one simple zero $\zeta=0$ in a small complex neighbourhood of $[0,1]$. For nearby analytic functions the zero persists and may lie outside the physical interval. At every step set
$$
 J(z)=z(1-z)D(z)^2,\qquad
 P=J(\zeta),\qquad L(z)=\frac{J(z)-J(\zeta)}{Q(z)} .
 \tag{3}
$$
The quotient is removable. The differential equations are now
$$
 Q_x=(1-2z)D+2z(1-z)D_z+pL,\qquad
 D_x=2L_z-pD,\qquad p_x=P .
 \tag{4}
$$
Indeed $z_u=2\sin u\cos u$. This verifies (2), including its two coupled angular equations.

### Convergence of the analytic construction

We give details because a formal recursion at the parabolic circle would leave the central issue open. Take a complex tube $\Omega$ of small constant radius $2a_*$ about $[0,1]$, with the initial functions analytic on a larger tube and $Q$ initially nonzero on the closure except at zero. Write
$$
 \Omega_t=\{z\in\Omega:\operatorname{dist}(z,\partial\Omega)>t\},
 \qquad 0\le t\le a_* .
$$
Use the supremum norm on each such domain. The operations in (3) are analytic on a uniform small ball about the initial triple $(Q,D,p)$ in every one of these spaces. Indeed, use a fixed circle inside $|z|<a_*$ enclosing just the zero. A small perturbation has exactly one zero inside by the argument principle. The zero depends analytically on $Q$ by integrating $zQ'/Q$ on this circle. Evaluation of $J$ there is analytic by Cauchy's formula. Outside this circle the denominator is bounded away from zero uniformly. Inside it the quotient is given by Cauchy's formula or by analytic removal. These descriptions and the maximum principle give a uniform bound and analytic dependence in supremum norm. In particular the $k$-linear Taylor coefficients of the operations have operator norms at most $C^{k+1}$ with $C$ independent of the tube. This follows from the one-variable Cauchy bound on lines and polarization, using $k^k/k!\le e^k$.

For a coefficient at order $j$ in $x$ use the norm
$$
 \|f\|_j=\sup_{0<t\le a_*}t^j\sup_{\Omega_t}|f| .
$$
Applying a $k$-linear coefficient to orders $j_1,\ldots,j_k$ costs at most $C^{k+1}$ times the product of their norms in order $\sum j_i$, by working on each $\Omega_t$. One complex derivative costs
$\|\partial_z f\|_{j+1}\le 3(j+1)\|f\|_j$ by using radius $t/(j+1)$ inside the next larger tube, or $t/2$ at $j=0$. Hence increasing $C$ if necessary, the norms $a_j$ of the order-$j$ coefficients of the unknown triple, $j\ge1$, obey
$$
 a_{j+1}\le [w^j]\frac{C}{1-C\sum_{i\ge1}a_i w^i}.
$$
Here the division by $j+1$ in (4) pays for the one derivative. Multiplication by fixed bounded polynomials and terms without a derivative fit the same estimate. The scalar power series $A=wC/(1-CA)$ with zero constant term is a convergent majorant. Thus the solution converges on a fixed smaller tube for sufficiently small $|x|$ and satisfies the equations by analytic differentiation. It is real for real arguments by conjugation.

### Change of curvature and position closure

At $x=0$ and the physical angle $u=0$ equations (2) give
$$
 P=0,\qquad P_x=-L(0)(m_0+pL(0))<0 .
$$
Moreover $\zeta_x(0)=-(m_0+pL(0))/(p c(0))<0$. On the side $x<0$ close to zero there are two opposite sectors with $Q<0$ and two with $Q>0$, bounded by the four solutions of $\sin^2 u=\zeta(x)$. The Gaussian curvature $-P/r^2$ is negative. On the other side $\zeta<0$, $Q>0$ everywhere and the Gaussian curvature is positive. In particular the metric itself is determined by the data, with a simple change of sign.

Integrate $E_x=L N,\ T_x=M N,\ N_x=-L E-M T$ from the initial frame, then $F_x=rE$ from $C$. All are periodic in $u$. The angular equations (1) persist by compatibility (2), as is seen by differentiating the angular equation errors in $x$, obtaining a homogeneous linear system. Thus $(rT)_x=(rE)_u$ and $F_u=rT$. This gives the entire isometric immersion, including its common spatial position on the two sides. When $C$ is embedded, the immersion is embedded on a sufficiently small closed annulus by local injectivity and compactness.

## A physical tube test

At $x=0$ put $Y=C+\sigma N$ and use subscript $h$ for horizontal projection. Suppose $(Q+L)/R<1$ everywhere, $|Y_h|>0$ for $|\sigma|\le1$, and
$$
 \det(Y_h,(Y_u)_h)>0,\qquad
 Y_h\cdot((R-\sigma Q)E+\sigma M T)_h>0 .
 \tag{5}
$$
Require the projected position to wind once about zero. Then a sufficiently small closed annulus has an injective regular signed normal map for all $|\sigma|\le1$. Indeed $Y_u=(R-\sigma Q)T-\sigma M E$ and $Y_u\times N=(R-\sigma Q)E+\sigma M T$. The first condition makes polar angle an increasing parameter at each offset. The second is positivity of the Jacobian to polar angle and height, up to a positive factor. At fixed polar angle height is strictly increasing in $\sigma$. This proves injectivity on the full initial ribbon. The curvature inequality gives regularity of the three-dimensional normal map at that ribbon. The inverse function theorem and compactness now give the assertion. The test concerns the signed normal map and does not address nearest points beyond the edges of the annulus.

One can move the angular marks by $u\mapsto u+t$ while counterrotating the body as in R1689. This operation preserves the whole metric and normal test on the annulus. A marked displacement on it has to be evaluated with the registration constraints of the completed surface. The missing parts include the incoming and outgoing attachments and the all-time global tube.
