# R3222. Intrinsic flatness at an attached bend

**Proved.** Work at a proposed first bend of R3210 for an exact limiting pair. Assume the initial metric is real analytic in a regular chart around the bend, and the simple active line there is smooth ($C^\infty$ suffices, with no analyticity requirement on the line or on the limiting immersion). The latter immersion may be just $C^2$. Then the first bend cannot occur at negative curvature, at a regular curvature zero, or at a nondegenerate critical zero of curvature.

For negative curvature on the polynomial and trigonometric charts below, even a fixed finite order of differentiability of the line suffices. This is a condition **on limiting directions**, not a bound on the degrees of the corrections to the movie. No claim of this regularity for arbitrary limits of smooth residuals is being made.

## Comparison with the incoming intrinsic geodesic

Write the physical unit speed trajectory in the unit tangent bundle as $z(s)=(x(s),u(s))$, with the first bend at $s=0$. The immersion is isometric here. Let $J$ be positive rotation through a right angle in the metric of the chart. Write $G$ for its geodesic spray, $V$ for vertical rotation by $Ju$, $k$ for Gaussian curvature and $F(x,u)=dk_x(Ju)$. Then
$$
 z'=G(z)+a(s)V(z),\qquad a=\langle\nabla_u u,Ju\rangle .
$$
The incoming segment has $a=0$. At every sufficiently close point of nonzero $a$ with negative curvature, R3210 and R3214 give $4ka=F$. Indeed, nonzero $a$ persists on a small open interval and on that interval both normal curvatures vanish. The trajectory is an integral curve of the oriented line field locally. Thus $a$ is smooth and flat at zero.

Let $z_0$ be the analytic geodesic with the same position and velocity at zero. In local coordinates $z-z_0$ is flat by the differential equation, or by the integral estimate for the difference. Suppose there are $s_j\downarrow0$ with $a(s_j)\ne0$ and $k(x(s_j))<0$. Then
$$
 F(z_0(s_j))=4 k(x(s_j)) a(s_j)+O(|z(s_j)-z_0(s_j)|)
$$
vanishes to every order along this sequence. Analyticity implies $F(z_0(s))=0$ identically near zero.

When $k(x(0))<0$ the sequence exists by definition of first bend. We now have $|a(s)|\le C|z(s)-z_0(s)|$ everywhere near zero, including where $a$ vanishes. The integral inequality for $z-z_0$ forces equality of the trajectories. This contradicts first bending. Regular zeros have already been excluded by R3214.

## A nondegenerate critical zero

Suppose $k=0$, $dk=0$ at the first bend $p$ and the Hessian at $p$ is invertible. Away from $p$ in a sufficiently small chart all zeros are regular. On the open intervals of nonzero $a$ we have $k\le0$. No open subinterval can be contained in $k=0$. In fact the transverse derivative there would be nonzero, while both normal curvatures vanish, in contradiction with the last strip argument of R3214. Thus the sequence exists in this case too.

Differentiate $F(z_0)=0$ once at zero. It says that $u(0)$ is a Hessian eigenvector. Its eigenvalue is strictly negative since it is nonzero and $k(x(s))\le0$ by asymptoticity of the trajectory. In particular $|k(x(s))|\ge c s^2$ for small positive $s$. Now, in base and velocity coordinates, write $X=x-x_0$, $U=u-u_0$. Since $dk=O(s)$ along the reference geodesic, comparison with $F(z_0)=0$ gives
$$
 |a|\le C(|X|/s^2+|U|/s),\qquad
 |U'|\le C'(|X|/s^2+|U|/s),\qquad X'=U .
$$
Take $M=\sup_{0<s\le b}|U|/s^m$ for an integer $m>2C'$ on a fixed sufficiently small interval. Flatness makes $M$ finite. Then $|X|\le Ms^{m+1}/(m+1)$ and integration gives $M\le 2C'M/m$. Thus $M=0$, again impossible.

## A finite jet test at negative curvature

Assume a chart has metric entries rational in $r,\cos\theta,\sin\theta$, regular with nonvanishing determinant. Use variables $r,c,d,u^1,u^2$ with $c^2+d^2=1$, and localize the real polynomial ring modulo this relation by the finitely many chart denominators and the numerator of the metric determinant. Here $\partial_\theta=-d\partial_c+c\partial_d$. The spray $G$ acts as a derivation of this Noetherian ring, and $P=\sqrt{\det g}\,F$ belongs to it, by the coordinate formula for oriented rotation. Use the same construction in ordinary rational coordinates without $c,d$.

Let $N$ be the first index with
$$
 G^{N+1}P\ \in\ (P,GP,\ldots,G^NP).
$$
Such an index exists by the ascending chain condition. It can also be found by polynomial ideal membership with inverse variables for denominators when using effective coefficient fields. The ideal is then invariant under $G$. Consequently if all listed generators vanish at a point, $P$ vanishes identically on the geodesic through it, by the linear system for their values.

An active line of class $C^{N+1}$ has $a(s)=o(s^N)$ since it is zero on the incoming side. Then $z-z_0=o(s^{N+1})$, so the sequence argument gives $P(z_0(s_j))=o(s_j^N)$. Taylor expansion kills every listed generator. This proves the same exclusion at negative curvature, with $N$ depending only on the metric chart. One can even leave finitely many coefficients as indeterminates with zero derivative in the ring before specialization.

For use with R3186 this reduces the smooth-direction obstruction inside analytic charts to degenerate critical zeros. First bends on seams, lack of regularity of limiting directions, the area alternative, and continuation with controlled normalized errors remain separate issues.
