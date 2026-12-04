# Extending a through-geodesic calibration across both polar caps

Use the notation and finite-distance tangent inequality (1) in [the registered shortest-curve estimate](R938-finite-metric-error-and-a-positive-tube-constrain-the-end-tangents-of-a-true-shortest-curve-between-registered-points.md). Here $a^2g\preceq h$ compares the induced metric to the fixed rotational reference, and $D_i=P_i-A$ are ambient neighbor chords expressed at the initial endpoint.

## A global calibration through either cap

Let the carrier be a rotational sphere with regular poles and with the two complementary caps of the closed meridian band. Write $p_i$ for the radius at boundary $i$. In each entire cap let $z$ denote meridian distance from that boundary, increasing toward the pole. Put
$$
 b_i=\inf_{\text{cap }i}(p(z)+z).
$$
The radial function $b(z)=\max(0,b_i-z)$ is 1-Lipschitz, vanishes at the pole, and satisfies $b\le p$. Thus $(z,u)\mapsto b(z)(\cos u,\sin u)$ contracts lengths. This follows on the regular part by squaring its two orthogonal columns and extends by continuity across the pole. The intrinsic distance within the cap between two boundary points with least angular separation $d\in[0,\pi]$ is at least $2b_i\sin(d/2)$. The infimum includes every meridian part of that cap even if its radii first increase and then decrease.

Fix endpoints on the two band circles with least angular difference $0<\delta\le\pi$, and set $u_0$ equal to the first endpoint angle. Suppose $0\le c<\inf_{\rm band}p$ and
$$
 c\delta\le 2b_i\sin(\delta/2)\qquad(i=0,1).
$$
On the band define $f=\int^s\sqrt{1-c^2/p(t)^2}\,dt+c\min(d_{S^1}(u,u_0),\delta)$. Its local Lipschitz constant is at most one, including the angular corners by continuity and the one-sided derivative bounds. On each boundary the trace difference is at most $c\min(d,\delta)$. The function $\sin(d/2)/d$ decreases on $(0,\pi]$, hence this trace difference is bounded by the corresponding cap-intrinsic distance. It therefore has a 1-Lipschitz extension to that whole cap, for instance $x\mapsto\inf_y(f(y)+d_{\rm cap}(x,y))$ over its boundary. The three functions agree on their two seams. They are globally 1-Lipschitz for the sphere length distance: subdivide every piecewise smooth transverse path at its crossings and approximate arbitrary paths by such paths with the same limiting length and endpoints. Equivalently, the glued intrinsic length metric is the sphere length metric. The difference $f(E)-f(A)$ gives the full-carrier lower bound, without paying a radial escape cost in the band-only bound. When $c$ is the monotone Clairaut parameter of a ray of angular shift $\delta$, that ray attains the difference and minimizes globally. The same single $f$ gives $d_h(P,E)\ge a(f(E)-f(P))$ for any registered neighbor, using its actual cap-extension value or a certified bound.

For a finite list of registered neighbors $P_i$, inequality (1) gives $T\cdot D_i\le c_i$ with the respective certified distance bounds and a common initial unit tangent. Write $\Pi$ for orthogonal projection onto its known tangent plane. Every choice $\lambda_i\ge0$ gives a direct upper bound on the support used in the two-end loss:
$$
 w\cdot T\le\sum_i\lambda_i c_i+
 \left\|\Pi\left(w-\sum_i\lambda_iD_i\right)\right\|.
$$
This follows by expanding the dot product and using $|T|=1$. It permits signed angular witnesses to be evaluated with outward enclosures even when solving for a heading angle would be unstable. Applied at the second end to the reversed minimizing tangent, the test vector must also be negated before converting its support to the forward terminal angle. A tube obstruction at a specified positive tolerance still requires a strict numerical inequality for that same tolerance and those same registered hard data.
