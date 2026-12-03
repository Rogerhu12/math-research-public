# Continuous second forms carry a forced circular sector through a strictly negative annulus

**已证明（给定开硬扇的局部与延拓必要条件）。** Let $ds^2+p(s)^2du^2$ be the specified metric and put $q=(p''/p)^{1/2}>0$ on an open interval. Assume $p$ is $C^2$ and $q$ is locally Lipschitz there. The finite log-linear clock has this regularity on every compact subinterval with $q>0$, including its finitely many knots. Fix $k=1/\varrho$, and assume $|p'|<k$. Suppose the complete $C^2$ immersion agrees with the registered rotation of an open circular waist arc on an open rectangle reaching a fixed $s_0$ in this negative interval. Its extent there contains the open angular interval $|u-u_*|<a$.

For $s\ge s_0$ in the same negative interval define
$$
 J(s)=\int_{s_0}^{s}\frac{q(\sigma)}{\sqrt{k^2-p'(\sigma)^2}}\,d\sigma .
$$
As long as $J(s)<a$ and the prescribed denominators stay positive, the same immersion agrees with the same circular solution on $|u-u_*|<a-J(s)$. In this fan the absolute meridional normal curvature is
$$
 |n|=\frac{p''}{\sqrt{k^2-p'^2}} .
$$
In particular, if $D_w$ is a lower bound from two retained waist points and $D_w p''>10\sqrt{k^2-p'^2}$ at any such station, no complete closed $C^2$ isometric carrier with the stipulated patch can have reach at least its diameter divided by ten.

## A weak equation in a local mass coordinate

Use the oriented normal for which the circular sector has $L=p\ell=\sqrt{k^2-p'^2}>0$. Write $M=p^2 m$ and $Q=pn$. The distributional Gauss–Codazzi equations for a $C^2$ immersion are
$$
 M_s=Q_u,\qquad L_s=(M/p^2)_u+p'n,\qquad LQ=M^2/p^2-pp'' .
$$
Work on a rectangle with $L>0$, assured locally by continuity around a known circular point. First integrate the continuous closed form $M\,du+Q\,ds$ to a $C^1$ function $F$. Put $y(s,u)=\int_{u_b}^u L(s,w)dw$. The second identity gives
$$
 y_s=M/p^2+a,\quad
 a=-M(s,u_b)/p^2+p'\int_{u_b}^u n(s,w)dw .
$$
These equalities follow by weak integration with the fixed base label (or first mollifying in $u$ and then taking uniform limits of the continuous coefficients). In particular $y$ is $C^1$ with a $C^1$ local inverse $(s,y)\mapsto(s,u)$. Regarding $a$ as a function of $(s,y)$, it is continuous and continuously differentiable in $y$. Let $\omega=1/L$ and $z=M/L$. The two $C^1$ potentials in the new coordinates satisfy
$$
 u_y=\omega,\quad u_s=-z/p^2-a\omega,\quad
 (F\circ u)_y=z,\quad (F\circ u)_s=-pp''\omega-az .
$$
Here $F\circ u$ means $F(s,u(s,y))$. Commuting the weak derivatives gives
$$
 \omega_s+(a\omega+z/p^2)_y=0,\qquad z_s+(az+pp''\omega)_y=0,
 \qquad a_y=p'\bigl(z^2/p^3-p''\omega^2\bigr).
$$
No differentiability of the second form was used.

With $c=p^2q$, the variables $D_\pm=z\pm c\omega$ obey
$$
 (D_\pm)_s+(a\pm q)(D_\pm)_y=-a_y D_\pm\pm c'\omega.
$$
For a compact rectangle the characteristic flow of $a\pm q$ is continuously differentiable in $y$ with positive Jacobian $\exp\int a_y ds$. The weak conservation identity pulled back by this flow gives the ordinary integral equation along its characteristics: test in a moving interval between two flow lines, then differentiate with respect to the starting label using continuity. This works with $c'$ essentially bounded and time-measurable. The values themselves remain continuous.

## The causal domain in the original material

The circular comparison state is $\omega_c=(k^2-p'^2)^{-1/2}$, $z_c=0$. It is independent of $y$, so there is no difference of transport speeds multiplying a comparison derivative. The right sides differ by at most a uniform constant times $\max |D_\pm-D_{\pm,c}|$ on a compact neighborhood with $L,q>0$: use the displayed algebraic formula for $a_y$ and the bounded $c',1/c$. Grönwall on any backwards characteristic subdomain with circular bottom data therefore gives exact equality.

For clarity about the boundary, from a compact interval of bottom data launch the two inward characteristics of the actual continuous solution in the mass coordinate, stopping while the sides are distinct and $L$ remains positive. Both speeds have the common Lipschitz term $a$, and their ordering is strict. The region between these curves has its backward characteristics on the bottom or inside, by uniqueness of each of the two flows and the ordering of their speeds. The comparison just proved holds up to the sides by continuity. Back in material labels their speeds are $(\pm q-M/p^2)/L$, hence exactly $\pm q/\sqrt{k^2-p'^2}$ on these sides. If needed, continue from an intermediate horizontal slice using fresh mass charts. On any compact interval where $J<a$ and $k^2-p'^2,q>0$, the known comparison gives positive uniform $L$ through the closure of every slightly narrower fan; continuity of the competing shape gives local positivity in a neighborhood at its next slice. Extension and compactness therefore give the stated full open fan. Integrating the same continuous frame and position equations from the identical bottom curves fixes the spatial pose. If $q$ reaches zero, $L$ tends to zero, or the two sides meet, this argument stops.

For the released clock, write $v=-p_s$, $d=s_x/p$, so that $q^2=-v_x/(p^2d)$. The angular payment and the curvature can be checked directly on original material labels:
$$
 J=\int\sqrt{\frac{-v_x d}{k^2-v^2}}\,dx,\qquad
 |n|=\frac{-v_x}{pd\sqrt{k^2-v^2}} .
$$
If the exact hard interval reaches all sufficiently small $s>0$, using the integral from zero is a conservative upper bound for the payment from any of those positive starting slices. This avoids a singular Cauchy assumption at the waist. A test which finds no contradiction gives no cap construction, and a strict exact-isometry obstruction by itself gives no numerical lower bound on a prescribed finite Gram tolerance or compactness theorem for a merely $C^{1,1}$ limit.

[Actual fixed waist and its hard spatial sector](../notes/R938-the-first-single-static-spindle-bridge-with-an-exactly-transported-waist-patch.md) · [Single static spindle criterion](R938-a-single-thick-spindle-bridge-with-a-quarter-turn-hairpin-waist-suffices-at-every-phase.md)

The C² characteristic-wedge uniqueness argument by three independent height functions and partial Legendre transforms is also available in the linked propagation proof. The mass-coordinate argument above yields the same sharp characteristic speeds directly from the two continuous Codazzi fields of this frozen meridian.

[Propagation to a specified real point, R918](../../visible-flex-larger-amplitude/results/R918-a-rigid-shoulder-characteristic-wedge-forces-an-overlong-terminal-cap-chord.md)
