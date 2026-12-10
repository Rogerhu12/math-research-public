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
