# An intrinsic five-mode oval with changing curvature extrema and large material motion

**Proved.** This changes both physical boundaries of the [polar transport problem](./R940-polar-orthogonal-frame-transport-with-exact-waist-jet-repair-and-a-global-metric-bound.md). The logarithm of the prescribed tangential curvature is no longer the logarithm of an inverse-parameter function. In particular the two *actual* meridian displacements and their entrance jets can be used together.

Set $C=10477/10000$, $0\le t\le1$, and
$$
 10^4(a_1,a_2,a_3,a_4,a_5)=(12862+40t,6673,2500,567,38).
$$
With $\phi$ the arclength divided by $C$, put
$$
 \theta=\phi+\sum_{j=1}^5a_j\sin(2j\phi)/(2j),\quad
 O'(\phi)=C(-\sin\theta,\cos\theta),\quad O(0)=(p,0),
 \qquad (p,q)=C\int_0^{\pi/2}(\sin\theta,\cos\theta)\,d\phi.
$$
Then $O$ is a real analytic strictly convex oval of perimeter $2\pi C$ with the two coordinate mirrors, $O(\pi/2)=(0,q)$, and planar reach $>.32059$ at every clock. The material point $\psi$ uses $\phi=\psi+\pi t/2$. Every extension of the two endpoint maps respecting this marking has
$$
 \inf_{Q\in O(3),d\in\mathbb R^3}\sup_x|F_1(x)-QF_0(x)-d|\ > .90403715.
$$
For two closed embedded completions symmetric under central inversion and horizontal reflection, having just these sections in height zero and strictly negative Gaussian curvature there, the unmarked images at *any distinct clocks* are incongruent. In particular for a full such family with initial diameter at most $2.982$ the material requirement has strict slack and the image requirement holds at that same final clock. Neither these hypotheses on the completions nor a spatial tube of their union of patches follows from the planar calculation.

## Verification

In $x=\cos^2\phi$, expand $10^4\theta'$ in the degree-five Bernstein basis $\binom5i x^i(1-x)^{5-i}$. The coefficients are
$$
 (1840,2059.2,3168.8,2909.6,3809.6,32640)_i
 +40t(2i/5-1).
$$
This follows by substituting $\cos(2j\phi)=T_j(2x-1)$ with $T_0=1,T_1=z,T_{j+1}=2zT_j-T_{j-1}$. Thus $.18\le\theta'\le3.268$ and the exact maximum is $3.264+.004t$. The two mirror rules follow by reflecting $\phi$ across $0,\pi/2$. The tangents at half turns are opposite and the integral closes. The normal angle increases once around the circle. For each outward direction the derivative of its projection vanishes precisely at the two opposite normal directions and has the strict maximizing sign change at the prescribed one. This proves embeddedness and strict convexity. At every signed inward offset $r<C/3.268$ the speed in normal angle is $C/\theta'-r>0$, so the same support argument applies. Two distinct closest points at distance less than $C/3.268$ would map to a single point of one such offset, with the same offset sign by the inside/outside alternative. The maximal curvature $(3.264+.004t)/C$ separates all the ovals, so the [intrinsic-free mirror criterion](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) proves the assertion about images. A zero Hausdorff infimum would be attained by compactness of the orthogonal group and boundedness of translations in any minimizing sequence.

Here is a rational evaluation of the two widths. Take $\sigma=+1$ for $p$ and $-1$ for $q$, with $y=\cos\phi$ or $\sin\phi$, respectively. Define $z=y^2,\ \xi=\sigma(2z-1)$ and
$$
 P(z)=\sum_{j=1}^5 a_j U_{j-1}(\xi)/(2j),\qquad D=4z(1-z)P(z)^2,
$$
where $U_0=1,U_1=2\xi,U_{k+1}=2\xi U_k-U_{k-1}$. Then $\theta-\phi=2y\sqrt{1-y^2}P$, and the integrand on $0\le y\le1$, after division by $C$, is $\cos\sqrt D+2\sigma zP\,\mathrm{sinc}\sqrt D$. We have $|\theta-\phi|\le\sum a_j/(2j)<.87$ and $|P|\le\sum a_j/2\le1.134$ using $|U_{j-1}|\le j$ on this interval.

For exact reproduction use the linear map $I(z^j)=1/(2j+1)$ and form
$$
 B=C\,I\!\left(\sum_{k=0}^{10}
 \frac{(-D)^k(2k+1+2\sigma zP)}{(2k+1)!}\right).
$$
The following entries are $\lfloor 10^{12} B\rfloor$. One can multiply polynomials starting with $1$ and successively multiplying by $-D$. In increasing powers, $1200000 P$ is $(489600+2400t,304480,136736,310848,116736)$ for $p$ and $(1358400+2400t,-1977440,1769696,-777792,116736)$ for $q$.

| $t$ | $p$ sum | $q$ sum |
|---|---:|---:|
| 0 | 1423105984370 | 521017025131 |
| 1 | 1423652748367 | 519068826864 |

The alternating series tails after multiplication by $C$ are bounded together by $C(.87)^{22}(1/22!+2.268/23!)<10^{-19}$. Also $p$ increases and $q$ decreases because $\partial_t\theta=.002\sin(2\phi)>0$ inside the quarter. Finally the two opposite labels $0,\pi$ have distance $2p(0)$ initially and $2q(1)$ finally. Half the absolute change exceeds $.90403715$, independently of translation and either sign of $Q$, as claimed.
