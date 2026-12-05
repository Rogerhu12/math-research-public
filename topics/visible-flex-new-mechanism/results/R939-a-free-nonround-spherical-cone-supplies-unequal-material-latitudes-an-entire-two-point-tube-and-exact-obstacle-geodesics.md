# A nonround cone supplies unequal material latitudes, two-sided normal balls and exact paths in the annulus

**Proved.** Choose $\theta(t)=\theta_0+\sum_{j=1}^d A_j\cos(jt+\beta_j)$ with $0<\theta(t)<\pi/2$. Write $e_r(t)=(\cos t,\sin t,0)$, $e_\phi=e_r'$ and
$$
 \gamma(t)=\sin\theta(t)e_r(t)-\cos\theta(t)e_z,\qquad
 V(t)=\sqrt{(\theta')^2+\sin^2\theta},\qquad
 a=\frac1{2\pi}\int_0^{2\pi} V(t)\,dt .
$$
The angle $u(t)=a^{-1}\int_0^t V$ is a smooth degree-one lift. For $0<l<h$, a proper rotation $R$ and an arbitrary apex $O$, take
$$
 X(\rho,u)=O+R\rho\gamma(t(u)),\qquad l\le\rho\le h .
$$
This embedded annulus has the exact first fundamental form $d\rho^2+a^2\rho^2du^2$. The two boundary length factors are $al$ and $ah$. Both change of variables and frame may be reversed consistently when the inward material coordinate points toward the apex. The formula extends to a larger interval of positive radii, providing a genuine open collar on either end.

## A global bound on both normal-ball orders

Fix $0<m\le\sin\theta\le M$, $|\cos\theta|\le C$, and $E_i=\sum j^i|A_j|$. Set
$$
 K_* = \frac{MC+E_2+2E_1^2/m+2E_1^3/3}{m^2}.
$$
Every $r<l/K_*$ gives strict ordered two-sided tangent-ball inequalities for every pair of distinct points on the complete annulus. Its principal curvatures satisfy $|\kappa_i|\le K_*/l$. These assertions include pairs at different radii. For a round spherical section the estimate recovers $K_*=|\cot\theta_0|$ when the exact $m,M,C$ are used.

To verify the angular estimate let $E_\theta=\cos\theta\,e_r+\sin\theta\,e_z$ and $N=(\sin\theta\,E_\theta-\theta'e_\phi)/V$. Put $\Delta=t-s$, $D=1-\cos\Delta$, $y=\theta(t)-\theta(s)$. The factorization of $z^j-1-j(z-1)$ by $(z-1)^2$, with the sum of absolute values of its remaining coefficients at most $j(j-1)/2$, gives
$$
 |y-\theta'(s)\sin\Delta|\le E_2D,\qquad |y|\le 2E_1|\sin(\Delta/2)|.
$$
In fact $|z-1-i\sin\Delta|=D$ for $z=e^{i\Delta}$. Writing $s_s=\sin\theta(s)$, $c_s=\cos\theta(s)$ and $s_t=\sin\theta(t)$ gives
$$
 V(s)N(s)\cdot\gamma(t)
 =s_s\sin y-\theta'(s)s_t\sin\Delta-s_s c_s s_t D .
$$
Replace $\sin y$ by $y$ with error at most $|y|^3/6$, and replace $s_t$ in the middle term by $s_s$ with error at most $2E_1^2D$. Dividing by $V(s)\ge s_s\ge m$ yields $|N(s)\cdot\gamma(t)|\le m^2 K_* D$. On the other hand
$$
 1-\gamma(s)\cdot\gamma(t)=1-\cos y+s_s s_t D\ge m^2D.
$$
For $X=\rho\gamma(s)$, $Y=\rho'\gamma(t)$ in the local frame,
$$
 |X-Y|^2=(\rho-\rho')^2+2\rho\rho'(1-\gamma(s)\cdot\gamma(t)),\qquad
 |N(s)\cdot(Y-X)|=\rho'|N(s)\cdot\gamma(t)|.
$$
These imply $2r|N(s)\cdot(Y-X)|<|X-Y|^2$ for every distinct pair. Taking a tangential limit gives the curvature bound. The omitted rigid frame and apex preserve the calculation. Interactions with the two joining annuli and polar pieces require their own inequalities.

As a numerical example specified by exact decimal parameters, take $\theta_0=.90$, $A_2=.055$, $A_4=.008$, all other coefficients zero, and arbitrary phases. Then $.837\le\theta\le .963$, $m=.74$, $M=.83$, $C=.68$ work, $E_1=.142$, $E_2=.348$, and $K_*<1.78$. The trigonometric bounds follow from the alternating Taylor bounds through orders seven and six on $[.837,.963]$. Already $l=1$ pays every internal ordered ball of radius $.56$.

## The exact flat-annulus passage and the curved joins

Take any two endpoint radii $L\le H$ in $[l,h]$, and let $\alpha$ be the smaller spherical arclength of the two arcs of $\gamma$ between their directions. When the inner endpoint lies at the minimum admissible radius $L=l$, the shortest length inside the band is
$$
 d_{l,H}(\alpha)=
 \begin{cases}
 \sqrt{l^2+H^2-2lH\cos\alpha},&0\le\alpha\le\arccos(l/H),\\
 \sqrt{H^2-l^2}+l(\alpha-\arccos(l/H)),&\alpha\ge\arccos(l/H).
 \end{cases}
$$
In the universal angular cover, the developed metric is the Euclidean polar metric with total angle $2\pi a$. For small separation the straight segment stays at radius at least $l$ and pays its developed chord. For larger separation take the tangent segment from radius $H$ to the inner circle and an arc along that circle. To obtain its lower bound, use the unit-gradient potential $l\phi+\int_l^\rho\sqrt{1-l^2/t^2}\,dt$ with the orientation of the lifted separation. The displayed length is increasing in the absolute separation, including additional turns. Taking the shortest angular lift gives the stated distance. At two general radii an axial generator followed by a circular arc is always a valid explicit upper path.

For designated material latitudes a hard-to-annulus leg again obeys the [cyclic-order lower and reach-shortcut upper windows](R939-cyclic-order-and-reach-shortcuts-bound-the-curved-legs-of-a-cylindrical-sphere-for-every-boundary-reparametrization.md). The central meridian length is $h-l$, and the exact middle passage just derived replaces the cylindrical product length. For either order of rolling-ball test against an arbitrary protected point or its offset, one angular direction gives a closed line segment in $\rho$. The source normal $RN(t)$ is independent of $\rho$. Thus both the whole radial interval and either of its signed offsets can be tested at once against the protected piece by point-to-segment distance. These conclusions pertain to the cone component of a closed candidate.
