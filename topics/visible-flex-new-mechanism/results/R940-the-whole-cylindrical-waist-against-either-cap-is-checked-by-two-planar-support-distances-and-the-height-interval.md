# Distances to all generators of a convex cylindrical waist

Let a closed convex $C^2$ waist have outward normal $n(\theta)$, support $h(\theta)$ and radius $\rho=h+h''\ge r>0$. Take its vertical product with $[-H,H]$. For any $b\in\mathbb R^2$ write
$$
d(b)=\max_{|n|=1}(b\cdot n-h(n)).
$$
This is the signed distance to the boundary. Outside the body the closest point provides a maximizing separating normal. Inside, the largest disk centered at $b$ and contained in the body has radius $\min_n(h(n)-b\cdot n)$. The two offset curves have supports $h\pm r$, since their radius measures are $\rho\pm r\ge0$ and their position vectors are $(h\pm r)n+h'n'$. When the inward offset has empty interior the signed formula gives the ordinary distance to that convex set.

For an upper cap point $p$ with its outward normal $N$, set $Y=p+\tau rN$, $\tau=\pm1$. The squared distance from $Y$ to the **whole** opposite family of column centers is
$$
 [d(Y_{xy})+\tau r]^2+\operatorname{dist}(Y_z,[-H,H])^2.
$$
The two bounds by $4r^2$ from below suffice for every ordinary cross contact as well. In fact the opposite center of each ordinary point lies exactly $r$ from that point. Reflection gives the same statement on the lower cap. Contacts within each cap, between caps, and the local curvature requirements still use the actual complete surface.

There is a shorter reduction for some surfaces. Assume the cap's offsets are regular through radius $r$, its boundary has $z=H,N_z=0$, and every interior critical point of its physical height has height at least $H+r$. The offset maps preserve tangent planes, so the critical material points of each offset height are exactly the critical points of the original height. Compactness then puts both offset caps in $z\ge H$. Their closest column centers always occur on the upper seam. It suffices to exclude a height critical point wherever $z<H+r$ in the interior. This conclusion needs regular offsets and cannot be inferred for a candidate with an observed focal excess.

For finite calculations, actual supporting pairs $(x_i,n_i)$ give a lower bound $\max_i(b-x_i)\cdot n_i$ for $d(b)$. An upper bound is the signed distance to $\operatorname{conv}\{x_i\}$ by inclusion of convex bodies. Thus one obtains lower and upper bounds for the squared contact once the distance from zero to the shifted interval is taken, including intervals that cross zero. The moving lower affine contribution has differential $n_i\cdot(\dot b-\dot x_i)+(b-x_i)\cdot\dot n_i$. The polygon upper bound uses the signed unit residual and the barycentric velocity of a closest edge point. Ties supply active faces.

For truly enclosed input boxes one may instead cover all unit normals by arcs of half-angle $a\le\pi/2$. With center $e$, $A=(b-x_i)\cdot e$ and $B=(b-x_i)\cdot e^\perp$, the value on such an arc is at most $A+(-A)_+(1-\cos a)+|B|\sin a$ for **any** enclosed boundary point $x_i$. Taking an upper bound on each arc and a maximum over the arcs bounds $d$ from above without solving a closest-point equation or requiring a unique maximizer. The numerical cap positions and signed-angle derivatives must be distinguished from directed position and normal boxes when this bound is used in a proof. See the [planar contact and interval routines](../scripts/r940_reduce_every_opposite_signed_cap_and_cylinder_contact_of_the_moving_waist_to_two_continuous_planar_distances.py).
