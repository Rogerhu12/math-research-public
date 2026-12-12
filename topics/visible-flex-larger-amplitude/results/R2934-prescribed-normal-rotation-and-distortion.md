# R2934. Sharp pointwise rotation and distortion ranges for the prescribed Gauss map

**Local elimination.** In the setting of R2930 take spatially $C^1$ unit normals $\nu$ with a continuous oriented isometric frame $W$ into $\nu^\perp$. Work in any oriented $g$-orthonormal coordinates. Form
$$
 B=W^Td\nu,\quad A=BJ,\quad p=\operatorname{tr} A,\quad k=A:J,\quad
 D=(A_{11}-A_{22},A_{12}+A_{21}).
$$
Let $0<\ell\le b$ and $\rho=(b-\ell)/(b+\ell)$. For positive orientation and singular values of the position differential in $[\ell,b]$, its polar rotation relative to $W$ must satisfy
$$
                |p\cos\theta+k\sin\theta|\le \rho |D|.                 \tag{1}
$$
This is exact for the pointwise tangency and differentiated normal equations. It does not alone imply gradient compatibility.

Indeed write $dz=WQ$. Weakly differentiating $\nu\cdot dz=0$ gives symmetry of $B^T Q$, equivalently $A:Q=0$. This holds even for Lipschitz positions, almost everywhere. Decompose
$$
 Q=s(\cos\theta\,I+\sin\theta\,J)+
 \begin{pmatrix}x&y\\y&-x\end{pmatrix}.
$$
Positive orientation means $s>r=\sqrt{x^2+y^2}$ and the singular values are $s\pm r$. Thus $r/s\le\rho$ and (1) follows by the scalar equation for $(x,y)$. Conversely use $s=(b+\ell)/2$ and
$(x,y)=-s(p\cos\theta+k\sin\theta)D/|D|^2$ for $D\ne0$, zero otherwise. These give the required singular range and the polar factor indicated, since multiplication on the left by the inverse rotation leaves the second summand symmetric traceless.

**Two consequences for changing the input frame.** Wherever $p^2+k^2>\rho^2|D|^2$, the phase is confined to disjoint arcs about the two directions perpendicular to $(p,k)$. On any closed curve there the winding of $p+ik$ must be zero for a globally immersed oriented $C^1$ solution on the material sphere. Indeed $p,k$ are invariant under simultaneous oriented frame changes and so is the circle-valued polar rotation. Its winding vanishes by extension over the simply connected surface. The determinant of $(p,k)$ and the rotation vector never vanishes along the curve, so their windings agree. On an open set with $p^2+k^2>0$ one obtains explicit locally symmetric compatible isometries by taking the perpendicular directions and $x=y=0$. Periods and curl still need control.

In the convex test of R2930 a necessary condition is
$$
 \ell |p|\le\sqrt{b^2-\ell^2}\,|k|+\tfrac12(b-\ell)|D|.             \tag{2}
$$
Indeed the scalar part of $Q$ is at least $\ell+r$ and the skew coefficient is at most $\sqrt{b^2-\ell^2}$ in modulus. This closed inequality holds everywhere by continuity. In particular $k=0$ forces $|p|\le\rho|D|$ by taking the sharper bound $r/(\ell+r)\le\rho$. On R2151 with polar $W$ the full matrix for these tests is
$$
 B=-\big((dF)^T dF\big)^{-1/2}\mathrm{II}_F
$$
in the initial orthonormal frame, directly by differentiating the normal. All quantities scale together under a common reversal of the normal sign in the differential.

**A smaller exact integral test.** Assume here $C^1$ frame and normals. For the convex problem use the support $H$ in R2930. First require $H(A),H(-A)\ge0$ everywhere. It then suffices, and is necessary, to use only $C^1$ tangent test fields $Y\perp\nu$, replacing $H$ under the integral by
$$
 \inf_{\lambda\in\mathbb R} H(W^TdYJ+\lambda A).
$$
Indeed write any test potential as $Y+f\nu$. The derivative of $f$ drops out identically. Pure normal tests and localization give the first two conditions. They imply that the compact convex matrix body intersects $A:Q=0$ pointwise. Hence the infimum is bounded below by the pairing with any such $Q$, uniformly for a fixed $Y$. To interchange integral and infimum first minimize over finite nested rational sets containing zero with dense union. A measurable first minimizer on each set can be approximated in $L^1$ by smooth scalars, with integral error tending to zero by the bounded Lipschitz constant of the support and boundedness of $A$. Pass to the limit by bounded convergence. Smooth and $C^1$ tests give identical conditions by approximation. Thus the normal component of the entire dual test has been removed without relaxing any constraint.
