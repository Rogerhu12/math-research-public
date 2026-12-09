# R1526 — Initial diameter and reach give a uniform genus bound

**已证明。** Let $S\subset\mathbb R^3$ be a compact connected, boundaryless $C^2$ embedded surface. Write $D=\operatorname{diam}S$ and suppose
$$
\operatorname{reach}(S)\ge D/10.
$$
Then $S$ is orientable and its genus $p$ satisfies $p\le50$. This is a necessary test on one initial time slice, not a construction of a movie.

## Absolute Gaussian curvature and area

Choose the outward normal of the bounded complementary component. For every unit vector $v$, a maximum of the linear height $x\mapsto v\cdot x$ is a supporting point with outward normal $v$ and semidefinite second form. Its Gaussian curvature is nonnegative. The Gauss image of the set $K=0$ has spherical area zero: apply the area formula to the $C^1$ Gauss map on this set, whose Jacobian determinant is zero. It follows that the Gauss map on $K>0$, counted with multiplicity, covers almost every spherical direction. Thus
$$
\int_S K_+\,dA\ge4\pi.
$$
Gauss--Bonnet and $\int_S K\,dA=4\pi(1-p)$ imply
$$
\int_S|K|\,dA
 =2\int_S K_+\,dA-4\pi(1-p)
 \ge4\pi(p+1).
$$

Tangent balls at every radius less than $D/10$ give
$|\kappa_i|\le10/D$. Hence $|K|\le100/D^2$ and the area $A$ satisfies
$$
A\ge \frac{\pi D^2(p+1)}{25}.
$$

## The two-sided tube

For $0<t<D/10$, the normal coordinates
$(x,u)\mapsto x+uN(x)$ are injective for $|u|<t$. Integrating their Jacobian
$(1-u\kappa_1)(1-u\kappa_2)$ gives the exact tube volume
$$
V_t=2tA+\frac{8\pi}{3}(1-p)t^3.
$$
The tube diameter is at most $D+2t$. The Euclidean isodiametric inequality therefore gives
$$
V_t\le\frac{\pi}{6}(D+2t)^3.
$$
For completeness, the latter inequality follows by applying Brunn--Minkowski to the tube and its negative: their difference has volume at least $8V_t$ and lies in the ball of radius $D+2t$.

Set $t=D/12$, while retaining the curvature bound supplied by the larger reach $D/10$. Division by $\pi D^3$ yields
$$
\frac{p+1}{150}+\frac{1-p}{648}
 \le\frac{343}{1296}.
$$
After multiplication by $32400$,
$$
216(p+1)+50(1-p)\le8575,\qquad
166p\le8309.
$$
As $p$ is an integer, $p\le50$. All steps apply to $C^2$ embedded surfaces; no higher spatial regularity or numerical experiment is used.

## Scope and comparison

Apply the theorem to the actual initial slice of a task movie, with $D=D_0$. At later times the task requires reach at least $D_0/10$, not one tenth of a possibly larger current diameter. No replacement of the initial diameter has been made. The genus belongs to the fixed material surface, so the initial bound controls the topology throughout the movie.

The registered sibling frozen-torus criterion (blob dfe4d7ae997baa1bc7e9517606d0ac319d04322c, 5542 bytes) bounds area and peak $|K|$ for a prescribed genus-one input. R1441 (blob 1edf0fc0f5adbaaa11a978acef08f168993018cc, 13458 bytes) uses the sphere area inequality. Neither stated result is the all-genus estimate above. No optimality claim is made. In particular, sphere and torus construction routes remain available.

## Primary references

- Herbert Federer, “Curvature measures,” *Transactions of the American Mathematical Society* **93** (1959), 418–491, [DOI](https://doi.org/10.1090/S0002-9947-1959-0110078-1). The normal-tube facts used here are specialized to a smooth embedded hypersurface and their volume calculation is displayed above.
- Shiing-Shen Chern and Richard K. Lashof, “On the total curvature of immersed manifolds,” *American Journal of Mathematics* **79** (1957), 306–318, [DOI](https://doi.org/10.2307/2372684). The needed two-dimensional total-curvature bound is proved directly above.

Original complete proof input: d07a036f4f17992638efd330e96406d574b50e97, 2356 bytes. This registration performs no scientific rerun.
