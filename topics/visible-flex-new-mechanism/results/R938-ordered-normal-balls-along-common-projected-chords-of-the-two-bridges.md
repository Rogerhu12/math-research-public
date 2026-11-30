# R938. Ordered normal-ball comparisons along straight projected chords on both moving shoulders

Use the common projection $\Pi(P,z)=\exp(f(-z))P$ of *One common projection from the hard Enneper disk across the two buffered shoulders and the cone*. For the exact ruling field the outer boundary at the **right** conic cut has constant height. Its transformed image is a positive constant multiple of the centered directrix. The original tangent turns monotonically once, since its angular turn rate is $.75/\sqrt{1-v^2}>0$. Hence the enclosed projected domain is convex. For a particular finite Hermite field the corresponding assertion needs $\det(U_\phi,U_{\phi\phi})>0$ on the **actual** right circle, together with the simple star-shaped boundary and the preceding full interior determinant test. Strict positive curvature and turning number one then give the same convexity. This additional finite right-boundary condition does not follow from a merely positive first derivative of azimuth.

On that domain use the planar point $U=\Pi(P,z)$ itself as coordinate and write the full spatial position and true height as
$$
 X(U)=(a(z)U,z),\qquad a(z)=\exp[-f(-z)],\qquad z=Z(U).
$$
For any unit planar vector $b$, $a'=af'(-z)$, $a''=a(f'(-z)^2-f''(-z))$, and
$$
 X_b=(a b+a' Z_b U,\,Z_b),\qquad
 X_{bb}=(2a'Z_b b+(a''Z_b^2+a'Z_{bb})U,\,Z_{bb}).
$$
For a local original material parameter $q$, let $J=d_q U$, $w=J^{-1}b$ and solve $J^\top g=(d_q Z)^\top$. Then $Z_b=g\cdot b$ and $Z_{bb}=(D_q^2Z-g\cdot D_q^2U)(w,w)$. These formulas take only the six true jets of the same material field. At the disk center one uses its regular Cartesian coordinates. On the shared rims the six true spatial jets agree.

Fix distinct projected points $U_0,U_1$, write $d=|U_1-U_0|$, $b=(U_1-U_0)/d$, $X_i=X(U_i)$, and $n_i$ for the two spatial unit normals. Convexity makes $W(t)=X(U_0+t d b)$ a single curve of the actual surface for $0\le t\le1$. This applies when the labels belong to two different shoulders or hard pieces. If a segment crosses patch boundaries, the physical two-jet of $W$ is continuous by the inverse function theorem and the common traces. Twice integrating the scalar ball residual gives
$$
 |X_1-X_0|^2-2\epsilon\tau n_0\cdot(X_1-X_0)
 =2\int_0^1(1-t)\big[|W'|^2+(W-W(0)-\epsilon\tau n_0)\cdot W''\big]\,dt
$$
for either $\epsilon=1,-1$. The constant and first terms vanish at $t=0$. Reversing the segment gives the independent two comparisons from $n_1$. This is the familiar directional ball integrand, now with a specified whole-surface path even for points residing on different original pieces. It contains no division by a small physical chord.

There is a simpler rigorous sufficient test that retains the source normal. Set $\rho=\max(|(X_0)_h|,|(X_1)_h|)$ and let $J_z$ be the closed interval between $-Z(U_0)$ and $-Z(U_1)$. On the straight **physical** segment between $X_0$ and $X_1$ the horizontal radius is at most $\rho$ and its negative height lies in $J_z$. The exact differential norm of $\Pi$ at $(P,z)$ equals $e^{f(-z)}\sqrt{1+f'(-z)^2|P|^2}$, by evaluating $d\Pi(dP,dz)=e^f(dP-f'P\,dz)$. Therefore
$$
 L_{01}=\max_{t\in J_z} e^{f(t)}\sqrt{1+f'(t)^2\rho^2},\qquad |X_1-X_0|\ge d/L_{01}.
$$
This comparison integrates through ambient space and needs no regularity of the spatial surface on that straight chord. Along the projected segment $n_0\cdot W'(0)=0$, so it is sufficient for the two balls from $X_0$ that
$$
 2\tau L_{01}^2
 \int_0^1(1-t)|n_0\cdot X_{bb}(U_0+t d b)|\,dt\le1.
$$
The reverse comparison uses $t|n_1\cdot X_{bb}|$ at the same physical locations. The two-sided statement follows if both inequalities hold for every projected pair. A coarse single sufficient bound is $\tau L_{\max}^2\sup_{U,b}|X_{bb}|\le1$. Its failure gives no forbidden ball. For example a piece with $f'=0$ has a much smaller pair-specific $L_{01}$ than the whole cone band.

For a real change $\xi=\delta Z$ at fixed $U$ one has $\delta X=(a'U\xi,\xi)$. Its two material derivatives or its two planar directional derivatives follow by differentiating that one position. In particular
$$
 \delta X_{bb}=\big(2(a''\xi Z_b+a'\xi_b)b+
 [a'''\xi Z_b^2+2a''Z_b\xi_b+a''\xi Z_{bb}+a'\xi_{bb}]U,\ \xi_{bb}\big).
$$
The clipped quintic derivative defining $f$ supplies all these derivatives across its two joins. In contrast to a true vertical shape increment on a fixed ordinary horizontal graph, the physical update contains the nonlinear factor $a(Z+\xi)$. One must evaluate that factor on each actual proposed field before deciding the finite ball comparison. These criteria include cross-shoulder pairs on the common projected disk. The third exterior shoulder, the stationary cap and their partners still need independent geometric observations. No new all-pair or fixed-metric qualification is asserted.
