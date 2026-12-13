# Integrated one-sided stretch and area loss control every chord in both directions

**Proved.** Let $X,Y$ be compact connected $C^2$ embedded surfaces without boundary in three-space, each of reach at least $R>0$, and let $F:X\to Y$ be a $C^1$ diffeomorphism. Use the two induced metrics. Let $s\ge t>0$ be its singular values, $J=st$. Define the single nonnegative cost in area units by
$$
                I=\int_X \big[(s-1)_+ + (1-J)_+\big]\,dA_X .          \tag{1}
$$
There are constants $C,c>0$ depending only on $R$ such that, if $I<c$, for every matched pair with chord lengths $d$ in $X$ and $a$ in $Y$,
$$
 \begin{aligned}
        a &\le d(1+d^2/R^2)+C\sqrt I &&(d<R/2),\\
        d &\le a(1+a^2/R^2)+C\sqrt I &&(a<R/2).
 \end{aligned}                                                        \tag{2}
$$
In fact for $d$ sufficiently small the first bound holds with $d+C_R d^3+C\sqrt I$, and with the analogous statement in reverse. No bound on maximum stretch, its modulus, total area or the number of handles is used. For a family, all statements hold with the supremum of $I$ over times, and compare actual marked points.

## Uniform disks and the two costs

In either surface about any point there is a graph over its tangent plane on a fixed disk of radius $r_0$ depending only on $R$, containing all sufficiently close surface points. The slope at horizontal distance $r$ is $\le C_R r$ there. Indeed projection of a short spatial segment onto the surface in its tube gives an intrinsic path of length at most twice its chord, and curvature is at most $1/R$. This gives the normal estimate, then lifting straight radial paths gives the graph as in the [whole-motion proof](./R940-only-active-geometry-can-support-a-positive-floor-on-the-fixed-middle-sphere.md). Two local sheets above the same projection are excluded by the normal ball test. In particular total area is bounded **below** by a positive constant, and any small spatial ball centered on the surface meets it in area $O_R(r^2)$.

For $F^{-1}$ the upper stretch integral is bounded by the very same cost:
$$
             \int_Y (1/t-1)_+\,dA_Y=\int_X(s-J)_+\,dA_X\le I .         \tag{3}
$$
There is no corresponding a priori two-sided area estimate in (1). We will use different arguments for small disks in the two directions.

Write $D_r(x)$ for the lifted tangent disk of radius $r$ centered at $x$. Put $\rho=\sqrt I$ and assume for the moment $I>0$ small. For either $G=F$ or $F^{-1}$, and every center in its domain,
$$
             \operatorname{diam}G(\overline D_{2\rho}(x))\le C_R\rho . \tag{4}
$$
To prove it, use ordinary polar integration on the graph for radii $2\rho$ to $4\rho$. The integral of the image circle length in radius is at most $C_R(\rho^2+I)$ by integrating $1+(\|DG\|-1)_+$ against area and using (3). Thus some such circle has image length at most $C_R\rho$. It is simple and in a target graph patch of diameter $O_R(\rho)$. Its planar projection bounds a disk contained in a planar ball of that radius by the Jordan curve theorem, hence its target lift has area $O_R(\rho^2)$. The complement of this little closed disk on the connected target is connected (paths crossing a disk can be taken around its rim). Thus one of the two sides of the source circle maps onto that little side and the other onto its complement.

For $G=F$, the source exterior has area at least the fixed lower area bound minus $O_R(\rho^2)$, and its image has area at least this minus $I$ by (1). Hence the exterior cannot map onto the little side. For $G=F^{-1}$, the image in $X$ of the source disk in $Y$ has area at most the area of the latter plus $I$, by the same lower integral bound for $J$ on the preimage. Thus that disk cannot map to the large side. This proves (4) in both directions. In particular the estimate does not presume equicontinuity of either set of maps. The $\rho^2$ bound on area loss precisely prevents a short-image rim from enclosing the wrong side.

## Translating the chord inside a chart

For an input pair at distance $d$ below a fixed small chart threshold, center the graph at the first point, put the second at horizontal coordinate $v$, and use the parallel horizontal segments from $w$ to $v+w$ for $w$ perpendicular to $v$, $|w|\le\rho$. The case $v=0$ is immediate. The length of each lifted segment is at most
$$
              |v|(1+C_R(d+\rho)^2)\le d+C_R d^3+C_R\rho^2 .
$$
The average excess bound on its image length above the lifted length is at most $C_R I/\rho$ by (1) or (3) and elementary integration along the parallel segments. The two end shifts on the surface are smaller than $2\rho$ and belong to the respective graph disks in (4), by choosing the fixed chart threshold small. Thus some segment and the two end comparisons give
$$
                   |G(x)-G(y)|\le d+C_R d^3+C_R\sqrt I .               \tag{5}
$$
To obtain the coefficient in (2) directly, use the sharper graph slope bound $|\nabla f(z)|\le(1+o(1))|z|/R$ at small radii uniformly, by integrating the curvature bound on the radial lift with slope $O_R(|z|)$. The integral length of the unshifted segment is at most $d+d^3/(3R^2)$ on a sufficiently small fixed disk, using $\sqrt{1+u^2}\le1+u^2/2$ and integration from zero. A shift costs $O_R(\rho)$ using the uniform slope and Hessian bounds. The unused room also permits the following argument extending the comparison to $d<R/2$.

Indeed let the intrinsic distance be $L$. Subdivide a minimizing path into a fixed number $m$ of equal lengths, chosen large enough for (5). By the [short chord comparison](./R940-exact-thick-components-from-finite-chord-and-ball-tests-with-no-distances-to-integrate.md),
$$
          L\le2R\arcsin(d/(2R))\le d+d^3/(6R^2)\qquad(d<R/2).
$$
For the latter inequality integrate $(1-z^2)^{-1/2}\le1+2z^2$ for $0\le z\le1/4$. Summing (5) gives image chord $\le L+C_R L^3/m^2+m C_R\sqrt I$. Fix $m$ large relative to $R,C_R$ to get (2), for either $G$. For $I=0$ one can use arbitrary positive upper bounds in place of $I$ and take their limit. This proves the theorem.

The input cost is controlled by an integrated absolute error in singular values, since $(1-st)_+\le(1-s)_++(1-t)_+$ when $s,t$ are nonnegative (truncate each at one first). Spikes of arbitrarily high stretch are allowed. An integral in material was used; no averaging over physical time is justified here.
