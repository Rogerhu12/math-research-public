# Infinitesimal rigidity at the first asymptotic circle of the eccentric handle

The sphere is [the eccentric handle with a full unit rolling tube](R940-an-eccentric-stationary-shell-and-a-rotating-closed-handle-have-a-whole-unit-normal-tube-and-a-large-unmarked-diameter-change.md). Its flat plate has a fixed circular outside rim and a circular hole. An infinitesimal isometry which vanishes on the plate also vanishes on its entire monotone funnel, vertical pipe and curved pipe up to the actual handle opening. In particular it cannot initiate a nonzero rigid motion of the entire upper hard cap. We use $C^2$ material velocity fields and the actual finitely piecewise-analytic turned pipe. The first circle between plate and funnel is entirely asymptotic; the calculation includes it.

## A bound on the full flat plate at finite tolerance

Suppose the exterior rim stays fixed pointwise after one rigid alignment. A point $p$ of the plate lies on a straight chord $AB$ of this exterior circle which avoids the open hole. Indeed a line through $p$ parallel to a supporting line separating $p$ from the closed circular hole has this property. At a point of the hole boundary use its tangent line. Write $L=|B-A|$ and $p=(1-t)A+tB$. If the original and current material metrics are both within relative error $\epsilon$ of a common metric, $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$ bounds the increase of lengths. The two actual subarcs therefore give $|Y(p)-A|\le ktL$ and $|Y(p)-B|\le k(1-t)L$. The weighted variance identity gives
\[
 |Y(p)-p|^2\le(k^2-1)t(1-t)L^2.
\]
The whole plate moves by at most $b\sqrt{2\epsilon/(1-\epsilon)}$ relative to its exterior rim. At exact equality the whole material plate is fixed, including its hole boundary. One does not have to prescribe the later shape of this hole. For an exactly isometric path differentiable in time this gives zero material velocity on the plate. A formal infinitesimal isometry with arbitrary normal velocity on an intrinsically flat sheet need not satisfy the same integrability condition; in the theorem above its zero value on the plate is an explicit hypothesis.

## Across the circular flare

For an infinitesimal isometry $V$ of the embedded sphere, write $dV=\Omega\times dX$. This defines a unique rotation vector at each material point by the three infinitesimal metric constraints. Commuting mixed derivatives gives $\Omega_s\times X_u=\Omega_u\times X_s$. In particular both derivatives of $\Omega$ are tangent to the surface, and the sum of the two tangential diagonal coefficients of $d\Omega$ in the orthonormal tangent frame is zero.

Use physical inward-going arclength $s$ on the flare. Its unit meridian is $T=-\cos\theta\,e_r+\sin\theta\,e_z$, exterior normal $N=\sin\theta\,e_r+\cos\theta\,e_z$, and angular unit tangent $f=e_\phi$. The physical radius $r(s)$ is bounded below by $a>0$. Put $\Omega=A T+Bf+C N$. Fourier coefficients of order $m\in\mathbb Z$ satisfy
\[
 C_s=-\theta' A,\qquad im C=(\sin\theta)B,\qquad
 A_s=\frac{\cos\theta}{r}A+
 \left(\theta'-\frac{\sin\theta}{r}+\frac{m^2}{r\sin\theta}\right)C .
\]
All three start at zero. On the positive-angle part,
$|C(s)|\le\theta(s)\sup_{0\le y\le s}|A(y)|$ since the turn starts at zero and is monotone. The quotient $\theta/\sin\theta$ is bounded by $\pi/2$. Thus $|A_s|$ is bounded by a finite mode-dependent constant times the preceding supremum. Gronwall's inequality gives $A=C=B=0$ on each mode. This uses exactly the initial turn profile including its zero curvature at the planar rim. It applies to arbitrarily flat monotone starts with bounded $\theta'$ and with $\theta>0$ immediately after the rim. A preliminary planar annulus must be absorbed into the stationary plate or treated by its own exact constraint.

## Along the curved pipe

Use centerline arclength $s$, curvature $\kappa(s)$, tangent $T$, plane normal $n$ pointing toward the turn and fixed binormal $j$. Let $N=n\cos u+j\sin u$, $f=-n\sin u+j\cos u$, and $H=1-a\kappa\cos u>0$. The true tangent columns are $X_s=HT$ and $X_u=af$. Write again $\Omega=A T+B f+C N$. Now $B=C_u$ with no singular coefficient. With $D=C_u$, the other relations become the first-order linear system
\[
 C_s=-\kappa\cos u\,A,\qquad
 D_s=\kappa\sin u\,A-\kappa\cos u\,A_u,
 \qquad
 A_s=-\kappa\sin u\,D+(\kappa\cos u-H/a)C-(H/a)D_u .
\]
The straight cylinder is included by setting $\kappa=0$. On each analytic interval of the actual curve the coefficient of the three $s$-derivatives is the identity. Holmgren uniqueness for first-order analytic-coefficient systems on a noncharacteristic circle propagates zero data, in the distribution sense as well, across each finite interval. At a join use the analytic continuation of the coefficients *from the new side* into a short collar where the unknown is extended by zero. Continuity of the boundary trace gives a weak solution across this collar. Compactness of the circle extends the resulting local strip around its whole circumference. Thus $\Omega=0$ to the final handle opening. Integration of $dV=0$ with zero initial velocity gives the claim.

This obstruction concerns exact isometric velocities of this actual fixed initial geometry with its stationary lower plate. It neither bounds the order at which arbitrary nondifferentiable paths leave an initial configuration nor converts a numerical small Gram error directly into an infinitesimal isometry.
