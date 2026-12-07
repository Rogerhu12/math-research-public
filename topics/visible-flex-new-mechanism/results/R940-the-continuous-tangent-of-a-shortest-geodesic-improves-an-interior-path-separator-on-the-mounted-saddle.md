# A continuous crossing tangent strengthens path-separator tests for a closed surface with positive reach

Let $P,Q$ lie on a compact connected $C^2$ embedded surface of reach at least $r>0$. Any shortest geodesic has a unit tangent which turns by at most arclength divided by $r$, since its ambient acceleration is the normal curvature. Suppose the geodesic meets $Y$ at an interior time. Write $d_1=|Y-P|$, $d_2=|Q-Y|$, $e_1=(Y-P)/d_1$, $e_2=(Q-Y)/d_2$, and $\theta=\arccos(e_1\cdot e_2)$. The endpoint normals determine $\alpha_1=\arcsin|N_P\cdot e_1|$ and $\alpha_2=\arcsin|N_Q\cdot e_2|$. Define

$$
J(\alpha,t)=a-r\bigl(\sin\alpha-\sin(\alpha-a/r)\bigr),\qquad a=\min(t,r\alpha).
$$

Then the intrinsic distance satisfies

$$
d_M(P,Q)\ge d_1+d_2+J(\alpha_1,d_1/2)+J(\alpha_2,d_2/2)
        +2J\bigl(\theta/2,\min(d_1,d_2)/2\bigr).
$$

To prove the estimate, project each unit-speed leg onto its own chord direction. At an endpoint where the tangent makes angle $b$ with that direction, the integral of one minus its projected speed over the first $t$ units is at least $J(b,t)$. Each leg has length at least $d_i$, so using lengths $d_i/2$ at the two ends counts disjoint portions. At $Y$ let $\beta_1,\beta_2$ be the angles between the same geodesic tangent and the two chord directions. They sum to at least $\theta$. The integrands increase with their respective angles, so reduce the angles to sum to $\theta$. For any $s\ge0$ set $u=(\beta_1-s/r)_+$ and $v=(\beta_2-s/r)_+$. Then $u+v\le\pi$ and

$$
\cos u+\cos v=2\cos((u+v)/2)\cos((u-v)/2)
             \le2\cos((\theta-2s/r)_+/2).
$$

Integration up to $\min(d_1,d_2)/2$ gives the last term. The argument only uses the actual initial surface and its working reach. A relative metric tolerance between times enters separately when comparing the resulting initial distance to a terminal Euclidean chord.

For a separating plane, every shortest geodesic must meet it. It therefore suffices to fill the intersections for which this lower bound is below the target distance with interior points of the body. This can reduce the area to be filled when a broken pair of straight segments would make a sharp turn at the plane. In a spatial cell of Euclidean radius $\delta<\min d_i$ about a tentative crossing point, each chord length is at least $d_i-\delta$ and its direction changes by at most $\arcsin(\delta/d_i)$. Subtracting the two angular errors from $\theta$ and the corresponding single error from each $\alpha_i$, then truncating below by zero, gives a whole-cell lower bound. Several parallel separating planes give another bound. The first hitting times of strictly ordered levels are ordered along every path from the low endpoint to the high endpoint. Keeping the cells outside the known interior balls and adding lower bounds on Euclidean distances between consecutive cells gives a lower bound on the whole path.

## An unmarked witness on the same bending disk

On the open central portion of the mounted saddle material disk one has $f(x)=A\sin 2x$, $A=.075$, and
$g=S^2(dx^2-2f(x)f(y)\,dx\,dy+dy^2)$, $S=.92$. Direct differentiation of the two translation generators gives

$$
K(x,y)=-\frac{4A^2\cos(2x)\cos(2y)}
 {S^2\bigl(1-A^4\sin^2(2x)\sin^2(2y)\bigr)^2}.
$$

Its Hessian at the origin is $(16A^2/S^2)I$, so the material origin is a strict local minimum of $K$. At the same point the two signed principal curvatures, up to simultaneous sign, are $2A\mu/S$ and $-2A/(S\mu)$. Thus its unsigned mean curvature is $(A/S)|\mu-1/\mu|$.

Every second-countable surface has at most countably many strict local minima of a continuous function. Each such point is the unique minimizing point of some member of a countable base. Consequently a fixed closed $C^2$ reference image has only countably many possible unsigned mean curvatures at strict local minima of $K$. The displayed function of $\mu$ is one-to-one on $(0,1)$ and on $(1,\infty)$. For any completed family preserving the specified open physical saddle, at most countably many parameter values on either interval can be congruent to the reference image. If a displacement gate holds on a time interval, at least one time on that same interval has both the displacement and a noncongruent image. This uses the local hard data even if the full metric is only approximately common. [Mounted saddle](R940-a-plane-quadrant-carries-an-entire-positive-width-material-band-from-a-bending-saddle-across-a-rounding-and-onto-a-spherical-cap.md) · [First separating disk](R940-an-entire-oblique-interior-disk-forces-a-four-unit-initial-intrinsic-distance-between-the-material-marks-of-a-mounted-saddle-and-spherical-cap.md)
