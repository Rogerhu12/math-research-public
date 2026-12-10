# A marked path between two horizontal waist normals constrains both the normal angle and the material frame

Let two $C^2$ isometric immersions of the same smooth material metric $g$ have the same marked waist in their domains. The two spatial waist curves may differ. Suppose the vertical world vector is the image of the same unit material tangent at both ends of a material path $c$, for both immersions. Their spatial normals at those ends are horizontal. Let $L$ be the $g$-length of $c$. Transport its initial vertical tangent along $c$ by the Levi–Civita connection of $g$ and call $\alpha\in[0,\pi]$ the unsigned angle between the terminal transported tangent and its prescribed vertical tangent.

This angle is determined from the first surface alone. A material parallel tangent transported to space stays tangent to the unit sphere at the surface normal, and its derivative is normal to that sphere. It is therefore the spherical parallel transport along the actual first Gauss path. At the second immersion the same material parallel frame has the same angle to the vertical endpoint vector. Write $\theta\in[0,\pi]$ for the angular distance between the second immersion's horizontal endpoint normals. If its two principal curvatures have absolute value at most $1/r$, its Gauss path has length at most $L/r$.

There is an endpoint lower bound on that spherical length which also uses $\alpha$. Put $c_0=\cos(\theta/2)$. For either lift angle $\delta=\alpha/2$ or $\alpha/2+\pi$, define
$$
B(\delta)=2\sup_{|s|\le\pi}\sqrt{\max\{0,\arccos^2(c_0\cos(\delta+s))-s^2\}} .
$$
Then
$$
\frac{L}{r}\ \ge\ \max\{\theta,\ B_*,\ \sqrt{\alpha(4\pi-\alpha)}-\theta\},\qquad
B_*=\min\{B(\alpha/2),B(\alpha/2+\pi)\}.
$$

To prove it, let $q$ be the horizontal unit-quaternion lift of the Gauss path, parametrized at constant speed on $[0,1]$. The material frame has angular velocity perpendicular to the current normal: the derivatives of both parallel tangents have zero tangential components. In the spin lift its speed is half the spherical normal speed, and its derivative is orthogonal to the unit vertical fiber vector $iq$ in the complex representation of the unit three-sphere. The shortest *equatorial* great-circle arc joining the initial and final horizontal normals transports the vertical spatial vector without changing it. Its quaternion has real horizontal-frame overlap $\cos(\theta/2)$ with the starting spinor. The actual terminal spinor differs by a right fiber rotation by half the frame angle and a possible lift sign. Thus the Hermitian overlap of $q(0),q(1)$ is $c_0e^{i\delta}$ with the listed choices, up to complex conjugation. The formula for $B$ is invariant to that conjugation. At antipodal endpoint normals the overlap is zero for either lift.

For each real $s$, twist the entire path to $e^{ist}q(t)$. Horizontal motion and fiber motion are orthogonal, so the twisted path has length $\sqrt{(L_N/2)^2+s^2}$, where $L_N$ is the Gauss path length. Its endpoint distance on the real unit three-sphere equals $\arccos(c_0\cos(\delta+s))$. The length dominates this distance, giving $B_*$. Taking a finite set of twists gives a lower bound as well. The ordinary normal-angle bound follows from spherical distance. For the third bound close the Gauss path by the equatorial returning arc of length $\theta$. The resulting loop has endpoint normal angle zero and the same parallel-frame mismatch. In the twisted estimate choose $s$ to make the terminal overlap $-1$ with $|s|$ minimal for the realized lift. If $\delta_0\in[0,\pi]$ denotes the angle of that lift from identity, then its loop length is at least $2\sqrt{\delta_0(2\pi-\delta_0)}$. The smaller possible value over the two lifts is $\sqrt{\alpha(4\pi-\alpha)}$. This argument also treats self-intersecting Gauss paths.

The path need not be geodesic. For the changing equal-speed waist, both oriented endpoint conormals map to the same vertical vector, so the actual initial tangent field and the new waist suffice for this test. An implementation transports that vector on coarse and refined spherical polygons along each common material chord route and reports their discrepancy, as well as both endpoint bounds. Such polygonal computations are numerical unless their path errors are enclosed. The conclusion above is for an exact common material metric. A finite $C^0$ relative-metric tolerance alone does not replace the Levi–Civita connection along the chosen path.

## Sharpness for the normal path and an endpoint position consequence

The open-path quantity $B_*$ is the exact minimum length for a unit-sphere normal path with those two marked frames. This sharpness concerns the frame problem. It does not impose the remaining surface equations. For a chosen lift set $A(s)=\arccos(\operatorname{Re}(e^{is}w))$, where $w$ is the terminal Hermitian overlap. For $0<\theta\le\pi$ one has $|w|<1$, so $A$ is smooth. The function $A^2-s^2$ is positive at $s=0$ and nonpositive at $s=\pm\pi$. Take an interior maximizer. Along the shortest three-sphere great circle $z(t)$ from $q(0)$ to $e^{is}q(1)$ at constant speed $A$, the quantity $\langle z',iz\rangle_{\mathbb R}$ is constant. Its initial value equals $A\operatorname{Im}(e^{is}w)/\sin A$. Stationarity gives exactly $\langle z',iz\rangle_{\mathbb R}=s$, since $A'=\operatorname{Im}(e^{is}w)/\sin A$. It follows that $q_*(t)=e^{-ist}z(t)$ is horizontal and has constant speed $\sqrt{A^2-s^2}$. It joins the prescribed spinors. When $\theta=0$, choose a twist sending the terminal spinor to the antipodal starting spinor. For the great circle of speed $\pi$ between them, choose its initial velocity to have fiber component $s$. This is possible because $|s|\le\pi$. Undoing the twist gives the sharp closed-normal result, including the constant path at zero mismatch.

A second necessary inequality retains the actual spatial chord. Parametrize the material path by normalized arclength $\tau\in[0,1]$. In its material parallel frame let $v(\tau)$ be its known unit tangent, and put $k=\sqrt{[L/(2r)]^2+s^2}$. For a chosen compatible end lift and twist with $0<A<\pi$, the twisted physical path $z$ has speed at most $k$. Let $z_*(\tau)$ denote the constant-speed great circle between its endpoints. The sine interpolation formula and the distance budget from either end give
$$
\left\langle z,z_*\right\rangle_{\mathbb R}\ge b(\tau)
=\frac{\sin((1-\tau)A)\cos(\min(\pi,k\tau))+\sin(\tau A)\cos(\min(\pi,k(1-\tau)))}{\sin A}.
$$
A value $b>1$ excludes the lift. Otherwise undo the twist on $z_*$ and let $T_*(\tau)$ be the resulting world image of $v(\tau)$, using the measured initial ambient frame. The quaternion rotation formula bounds the difference of the two unit world tangents by $2\sqrt{1-\max(0,b)^2}$. Integrating gives
$$
\left|F(q)-F(p)-L\int_0^1T_*(\tau)\,d\tau\right|
\le 2L\int_0^1\sqrt{1-\max(0,b(\tau))^2}\,d\tau .
$$
One may use several twists on the *same* lift. The two possible spin lifts must be handled separately before excluding the endpoint data. Both the length and position inequalities only need true material parallel transport and the input curvature bound. The actual surface need not take a minimum-length normal path.

## Choosing a new terminal turning profile

The sharp endpoint bound yields a single interval of allowable terminal normal angles for each true material route before a terminal shape is chosen. Set $\ell=L/r$, $\delta=\alpha/2$, and use a signed variable $x=\pm\cos(\theta/2)$ to include both spin lifts. At every twist $s$ for which $k(s)=\sqrt{\ell^2/4+s^2}<\pi$, the frame window is exactly
$$
x\cos(\delta+s)\ \ge\ \cos k(s).
$$
For larger $k$ the corresponding spherical distance inequality is automatic. Intersect these affine half-lines with $[-1,1]$. If the interval $I$ is empty, no terminal angle works on the given curvature budget. Otherwise $|I|=\{|x|:x\in I\}$ is a single closed interval, including zero exactly when $0\in I$. The interval $2\arccos(|I|)$ is exactly the allowed window for the normal angle with a freely chosen spin lift. Finite twist samples give outer windows. Several paths with the same endpoints contribute intersecting windows, since a phase must realize one angle at those endpoints.

On a strictly convex centrally symmetric planar waist parametrized by material arclength $s$, outward normals turn by $\pi$ over a half-period. For the shorter material half-arc from $i$ to $j$, its actual angle is $\int_i^j\kappa(s)\,ds\in[0,\pi]$. Each route therefore bounds a *linear* functional of the unknown positive terminal curvature. The half-period total turn $\pi$ ensures closure of the position obtained by integrating the unit tangent over the full waist. The bound $\kappa\le1/r$ and any common interval constraints can be imposed at the same time. The endpoint position inequalities still involve the true integrated tangent; the marked separation and the rest of the closed surface must still be checked after changing the waist.

In the symmetric first quadrant one may strengthen both existing waist witnesses while selecting new curvature. If $u\mapsto\beta(u)$ is the outward normal angle and $v(u)$ is the fixed material speed, the centered half-axes are $A=\int v\sin\beta\,du$ and $B=\int v\cos\beta\,du$. Any nonnegative angle change on this quadrant, zero at its two endpoints and keeping the new angle increasing, enlarges $A$ and reduces $B$. Reflection and half-turn specify the other quadrants. In particular $\delta\beta=\sin(2u)\sum c_j B_{j,d}(\sin^2u)$ with nonnegative Bernstein coefficients is a regular trigonometric field. The candidate $\beta_t(u)+t\delta\beta(u)$ keeps the initial curve. Its complete angle differences and its curvature numerator are affine in the coefficients. This supplies a finite linear construction using all route windows at once. Its actual position is obtained by integrating the new unit tangent with the unchanged material speed; it remains a separate waist until the whole cap is changed and repriced.

Concavity of cosine strengthens this construction without introducing any nonlinear approximation. On the first quadrant,
$$
B_{\rm new}\le B_{\rm old}-\int v\sin\beta\,\delta\beta\,du.
$$
If $U$ controls the norm of a new signed initial position displacement and the original diameter bound is $D_{\rm up}$, one can pay for the enlarged initial diameter in the same coefficient problem by requiring
$$
 B_0-B_{\rm old}+\int v\sin\beta\,\delta\beta\,du
 \ \ge\ 0.3(D_{\rm up}+2U).
$$
The integral is linear in the nonnegative angle controls. The initial waist must remain fixed. The new required tube radius and every changed physical cap are evaluated anew. A rigorous lower for each coefficient of the integral can also be computed without differentiating the new waist. On any first-quadrant subinterval multiply the old arclength increment by lower bounds for $\sin\beta$, $\sin(2u)$ and the one Bernstein polynomial. The latter has its minimum at an endpoint since $\sin^2u$ is increasing and an individual Bernstein basis polynomial is unimodal. Summing gives independent one-sided coefficients.

A stronger implementation uses the old outward **normal angle** as the argument of the Bernstein field. Set $f(\beta)=\sin(2\beta)\sum_{j=0}^d c_j B_{j,d}(\sin^2\beta)$, and prescribe $\widehat\beta_t=\beta_t+t f(\beta_t)$. Its curvature is exactly $\widehat\kappa_t=\kappa_t(1+t f'(\beta_t))$, and $\|f'\|_\infty\le2\max c_j+d\max_j|c_{j+1}-c_j|$. A bound below one ensures positive orientation. If all old curvature radii are at least $R_*$, all new ones are at least $R_*/(1+\|f'\|_\infty)$. These are waist bounds. They give no automatic tube bound for a cap attached to it.

With a directed terminal radius lower bound $R_1$, the short semi-axis gain is at least $R_1\sum c_j I_j$. Indeed $ds=\rho(\beta)d\beta$ and $\rho\ge R_1$, while the nonnegative basis integral is
$$
 I_j=\int_0^{\pi/2}\sin\beta\sin(2\beta)B_{j,d}(\sin^2\beta)\,d\beta
 =\frac{2^{d-j+1}d!}{j!\prod_{k=j}^d(2k+3)} .
$$
The substitution is $x=\sin^2\beta$; the integrand becomes $\sqrt{x}\,B_{j,d}(x)$. Consequently $\sum I_j=2/3$. The width gain per unit certified old radius is exactly rational for binary-rational fitted controls. This sharper choice simultaneously supplies linear terminal route constraints, a uniform turning-derivative bound and a certified payment for an enlarged initial-diameter budget.

For this waist the old motion linearly interpolates convex support functions at each normal angle. Thus the old radii satisfy $\rho_t(\theta)=(1-t)\rho_0(\theta)+t\rho_1(\theta)$. For a fixed new tube working radius $r$, the sharper condition
$$
\rho_t(\theta)-r(1+t f'(\theta))\ge0
$$
is affine in time. Its entire time range is covered by $\rho_0\ge r$ and $\rho_1\ge r(1+f')$ for all $\theta$. Orientation similarly follows from $1+f'>0$. The terminal inequality is linear in the angular controls and allows turning to be added on arcs where the old curvature radius was large. It does not spend the minimum-radius budget uniformly across the entire circle. A spatial grid in $\theta$ still needs an enclosure to verify the full continuous assertion for the selected numerical coefficients.

There is a convex common radius budget even when $r$ is a construction variable. Put $w_j=r c_j$. Then $r+f_w'\le\rho_1$ and $r+f_w'>0$ are affine in $(r,w)$. For an old signed waist witness $M_0$ and the bound $D_0'\le10r$, the sufficient macro requirement becomes $3r^2-M_0r\le R_1\sum I_jw_j$. This is a convex quadratic inequality. The initial displacement bound is $D_{\rm up}+2U\le10r$. The route angle intervals can be computed at a fixed $r$ in this convex family or imposed using a conservative upper radius. The spatial positions and the cap geometry are then measured on the resulting true shape.
