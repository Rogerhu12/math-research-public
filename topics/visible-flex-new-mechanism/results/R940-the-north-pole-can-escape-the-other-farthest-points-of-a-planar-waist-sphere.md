# The north pole can escape the other farthest points of a planar-waist sphere

**Proved.** Use the planar single negative waist in the [static variation theorem](./R940-finite-observations-can-be-varied-on-actual-rotational-metric-spheres-near-either-negative-waist.md). Center at the waist symmetry center. Let $C$ be the open north positive cap including the pole $p$, and $R=\max |X|$. Write $F$ for the set of northern points with $|X|=R$. No compact subset $E$ of $F\setminus\{p\}$ separates $p$ from the end of $C$ at the parabolic circle. Also $F$ is compact in $C$. No assumption on the signs of the support function or of the vertical normal over the cap is necessary.

Use outward unit normal $N$, the sign $B=dN\cdot dX$, $h=X\cdot N$, $u=|X|^2/2$, $z=X_3$. Reflection in the waist plane and injectivity give $z>0$ on the whole open northern half after a choice of sign. The half turn about the vertical axis fixes precisely the two poles by injectivity. Hence the only point of the upper half on that axis is $p$. There $N=e_3$ by the direction of the ray to infinity. At a farthest point $N=X/R$, since the outward ray is outside the surface. The identity
$$
                       g-\nabla^2 u = hB
$$
gives $B\ge g/R$ there. Thus all such points are in the open positive caps, and $B$ is positive definite throughout $C$. The northern farthest set is compact by separation from the waist.

## The interior of a hypothetical barrier

Enlarge $E$ by its half-turn copy. If the assertion fails, the component $G$ of $C\setminus E$ containing $p$ is invariant under the half turn and relatively compact, since a whole collar of the end misses $E$. On its boundary $N=X/R$ and $N_3>0$. We show that $p$ is the **only** critical point of $z$ in $G$.

Take oriented Cartesian polar coordinates on the material disk in which the half turn is negation. Use orientation agreeing with $N$ and the usual orientation upstairs in the horizontal plane. Put $P=(X_1,X_2)$. In a neighborhood of $\partial G$ the map $P$ is an orientation-preserving local diffeomorphism since $N_3>0$. It is injective on $\partial G$ since the upper sphere is a graph there. It is therefore injective on some whole neighborhood of that compact set, by compactness and local injectivity. There also $P$ and the horizontal component $N_H$ are nonzero and have positive dot product.

Given any $q\in G$, join it to $p$ by a path in $G$. Choose a smooth symmetric simple Jordan curve $\Gamma$ in the indicated neighborhood, bounding a disk in $C$ containing this path. Here is one construction. Smooth the distance to the complement of $G$ by a radial mollifier of small radius $\eta$. Use a regular level in $(2\eta,3\eta)$, and the connected superlevel component containing the path, which exists for small enough $\eta$. Its boundary is in $G$ within $4\eta$ of $\partial G$. Take its outside boundary. It is invariant by the half turn since the component contains $p$. Filling holes stays in the material disk $C$. This construction does not assume regularity of $E$.

Orient $\Gamma$ positively in material coordinates. The image $P\Gamma$ is a regular centrally symmetric simple curve avoiding zero. Its winding about zero is odd since the half turn acts by a shift of half the period in arclength and each half changes argument by an odd multiple of $\pi$. Thus its winding is $\sigma=1$ or $-1$, the same as the winding of its tangent by the turning theorem for plane Jordan curves. In material coordinates the tangent to $\Gamma$ has winding $1$. Consequently the loop $dP$ of positive determinant matrices has rotation degree $\sigma-1$. Indeed deform the positive symmetric factor of the polar decomposition to the identity and act on the material tangent.

On $\Gamma$ one has
$$
                   (\partial_1 z,\partial_2 z)^T
                         =-(dP)^T N_H/N_3 .
$$
The winding of $N_H$ is $\sigma$ by its dot product with $P$, and transposition negates the rotation degree. Hence the winding of the displayed field is $\sigma-(\sigma-1)=1$. At each critical point inside $\Gamma$ its derivative is the Hessian of $z$, equal to $-N_3 B$ by the surface equation. This is definite, giving index $+1$ in either sign of the normal. The sum of these indices equals the boundary winding, as follows by integrating the angular differential outside small circles around the zeros. The pole already accounts for the whole sum. Thus $q$ cannot be a further critical point.

At any interior minimum of $N_3$ the Gauss map is locally invertible, so $N=\pm e_3$. The downward direction is impossible by the conclusion for $z$. The boundary values are positive, hence $N_3>0$ on $\overline G$. Now $dh=B(\nabla u,\cdot)$. If $h$ has a nonpositive minimum in $\overline G$, this minimum is interior, and $\nabla u=0$ there by definiteness. Then $X=hN$, impossible since $z>0$ and $N_3>0$.

## A scalar equation inside the barrier

Use the rotational Killing field $T=\partial_\theta$ and set $w=Tu$. We have
$$
       \det_g(g-\nabla^2u)=K(2u-|\nabla u|^2).
$$
Both pulling back by angular shifts and replacing $X$ by $X+\tau e_3$ preserve this equation for the new $u$. The two derivatives $w$ and $z$ therefore solve the same linear equation
$$
    A:\nabla^2 v+2K(v-\langle\nabla u,\nabla v\rangle)=0,\qquad
    A=\operatorname{cof}_g(g-\nabla^2u).
$$
Here the cofactor contraction is computed in an orthonormal frame. The matrix $A$ is uniformly positive on $\overline G$ since $h>0$ there. Substituting $v=z(w/z)$ and using the equation for $z$ gives a uniformly elliptic equation with no zeroth order term for $w/z$. Its boundary values are zero since $du=0$ on $E$. Hence $w=0$ in $G$. For instance, for the maximum principle in this disk chart add $\epsilon e^{c x_1}$ to the quotient, with $c$ large enough that the result cannot have an interior maximum, then send $\epsilon$ to zero and repeat for its negative.

This makes the Hessian of $u$ at $p$ rotationally invariant since $G$ contains a small disk about $p$. But that Hessian is $g-z(p)B$ there and the polar principal values are unequal. This contradiction proves the claim.
