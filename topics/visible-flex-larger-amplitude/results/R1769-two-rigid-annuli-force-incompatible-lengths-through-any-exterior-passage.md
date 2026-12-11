# R1769. Two rigid annuli force incompatible lengths through any exterior passage

**Proved.** The difficulty in [R1765](R1765-three-rolling-passages-between-two-rotating-annuli-on-one-smooth-closed-torus.md) persists when the entire outer connector can change shape. It cannot be resolved by bending the outer wall, adding handles, or changing the metric input on the rest of the surface.

Use just the following data in a prospective connected closed $C^2$ embedding. At both endpoints take the concentric horizontal annuli
$$
 .960\le r\le1,\qquad z=0,H,\qquad 1.1599\le H\le1.1604.
$$
Here $r$ denotes ordinary cylindrical radius. Each annulus retains its labels by a planar rotation and the two rotations differ by $1.20$ radians. Require the reach at both times to be at least $\rho=.1D_0$ with $\rho\le.28$, and material lengths to compare by a factor at most $1.0000011$. Only the endpoint metrics and reach are needed along a continuous motion of embeddings. We show these requirements are inconsistent. R1765 has the stated height since $H=2c+1.48-.28\pi-.0004$, $.28\le c\le.2802$. The bumps are below radius $.960$ and its prescribed turning strips attain curvature $1/.28$.

## What can cross the unit cylinder

Inner tangent-ball centres of radius $\rho$ have initial pairwise separation at most $8\rho$. In particular $8\rho\ge2$ by opposite ends of the lower circle. At either endpoint the surface has an inward normal towards its bounded component. Initially the inward normals at the two circles must point towards the intervening slab. In any other choice the vertical separation of their inner centres is at least $H$, so $8\rho\ge\sqrt{4+H^2}>2.24$. With inward normals as stated, $8\rho\ge\sqrt{4+(H-2\rho)^2}$, giving $\rho>.260$. The same orientations hold at the other time since the annuli are material and the motion is through embeddings. Equivalently one may assume these orientations at both placements.

At either time, on $r=1$ the only possible surface points in the open range $-2\rho<z<H+2\rho$ belong to the two circles. The known tangent balls on both sides give this outside the central gap $2\rho\le z\le H-2\rho$. For a hypothetical surface point in the gap its exterior ball centre has radius within $\rho$ of one and height in $[\rho,H-\rho]$. On the nearer circle of inner centres at heights $\rho,H-\rho$ there is a centre at distance at most
$$
 \sqrt{\rho^2+(H/2-\rho)^2}<2\rho .
$$
The two open balls would intersect. This proves the assertion for all angles and topologies.

## Five initial chords

Fix an azimuth on the lower unit circle. Choose six points $P_j$ with azimuths differing successively by $.12$ radians, using the sign that increases the separation of the two terminal marks. Their heights are
$$
 0,\quad .10,\quad .40,\quad H-.40,\quad H-.10,\quad H .
$$
Take the ends on the respective unit circles. For a height $q=.10,.40$ above the lower plane, the point at radius one is inside an open inner tangent ball. The outward horizontal ray has an intersection with the surface at radius
$$
 1+\sqrt{2\rho q-q^2}\ \le r\le\
 \sqrt{81\rho^2-(H-q-\rho)^2}-1.                  \tag{1}
$$
The lower bound uses that same ball and the upper uses the antipodal upper inner centre. Every point of the initial body is within $9\rho$ of that centre by the diameter bound. Reflect this reasoning for the heights at distance $q$ below the upper plane. Any of the resulting four intersections can be used.

For a reach interval $[b,B]$, enlarge the four radial intervals by using $b$ in the first bound and $B$, $H=1.1599$ in the second. Two successive points of radii $r,s$ and height difference $d$ have chord bounded above by
$$
 D=\sqrt{(r-s)^2+d^2+rs(.12)^2}.
$$
Use $d=.10,.30,.3604,.30,.10$ respectively. Here $D$ is convex in the radii since the quadratic form in $r,s$ is positive definite. For $D<2b$ the short-chord length estimate bounds their intrinsic distance by
$$
 L_b(D)=2b\arcsin(D/(2b)).
$$
It is important to maximize the **sum** over the sixteen choices of the four radial endpoints. This works because each cost is convex in the two adjacent radii. Maximizing each separately can use conflicting choices at the same crossing.

The next table gives upper bounds in physical units. The three single-length columns are the maxima for the first, second and third chords, the last two being covered by reflection. All chords satisfy $D<2b$.

| $b$ | $B$ | First | Second | Third | Sum of five |
|---|---|---|---|---|---|
| .260 | .270 | .375 | .427 | .497 | 2.007 |
| .270 | .275 | .432 | .455 | .511 | 2.146 |
| .275 | .278 | .470 | .475 | .523 | 2.243 |
| .278 | .279 | .482 | .481 | .525 | 2.270 |
| .279 | .280 | .496 | .489 | .530 | 2.308 |

For an elementary check, the extremal sum in each row occurs for the endpoint choices high, high, low, high, or their reverse. For example in the last row the two intervals in order are enclosed by $[1.214009,1.396280]$ and $[1.251395,1.473884]$. All entries follow by (1) and $L_b$ at the indicated sixteen corners. The [complete check](../scripts/r1769-five-chords.cpp) uses an additional $10^{-7}$ on the bounds in (1) and on $D$. Each square root is checked by squaring with absolute residual under $10^{-13}$ on strictly positive radicands. Arcsines in the upper bounds are checked by a sine lower comparison with slack $10^{-12}$, using the Taylor polynomial through degree $23$ at arguments below $1.57$. Its next absolute term is below $10^{-19}$. With at least 64 significand bits the term sum of absolute values below $5$ and fewer than 70 arithmetic operations per term give rounding error below $10^{-15}$. These checks have ample room within the stated padding and table rounding. The [native run 48709757538, job 149729797213](https://github.com/Rogerhu12/math-research-public/actions/runs/48709757538/job/149729797213) used `g++ -std=c++17 -O3 -o four four.cpp` on Ubuntu and `./four | tee four.txt`. Its output SHA-256 was `7c1175ca8d5d690efd0c9bdb9fd0a259ba5373007acdd69f5975cf3a1cf25115`.

## Ensuring that the route is outside

Join each pair by an intrinsic minimizing arc. No smooth dependence of the intersections or paths is required. A meeting of $r=1$ away from the two known circles would require a vertical excursion to $z\le-2\rho$ or $z\ge H+2\rho$, already impossible on any of these arcs by their endpoints and lengths. The middle three arcs cannot meet either circle. For example the second would need length at least $.10+.40=.50$ and the third at least $H$.

The first arc might initially enter $r<1$. At its **last** contact with the lower circle let $q$ be the length already traversed. The remaining path has vertical gain $.10$, so $q<.40$. The horizontal chord between its two lower-circle endpoints is contained in the fixed annulus since the chord length is at most $q$ and
$$
 \sqrt{1-(.40/2)^2}>.960 .
$$
By minimality the subarc must be exactly that chord. Replace it by the shorter circular arc, adding at most $2\arcsin(.20)-.40<.003$ in length. Do likewise for the last minimizing arc at the upper circle. The resulting initial material path has length below $2.314$. Except for the two possible end arcs it lies in $r>1$, by the last-contact choice and the intervening strict inequalities. The middle part has endpoints on the circles and has no other contact with them.

## The same labels at the other placement

This path can have length at most $2.314(1.0000011)$. If it encounters $r=1$ away from the two prescribed circles, its total vertical variation is at least $H+4\rho$ and its horizontal projection has displacement $2\sin(.90)$ since its endpoint angle difference is $1.80$ up to sign. By the triangle inequality for integrals its length would be at least
$$
 \sqrt{(H+4\rho)^2+4\sin^2(.90)}>2.69 .
$$
Otherwise the carried middle part cannot change sides. Near its first endpoint, $r-1$ is a regular defining function on the surface for the circle. The side $r<1$ locally is the prescribed annulus on both embeddings, hence the side $r>1$ is also preserved locally. The open middle part contains no labels from either circle, so it remains outside by continuity. The end arcs are on the circles. Thus the whole terminal path has $r\ge1$.

Its projection to the $(r,z)$ half-plane must avoid the open disks of radius $\rho$ about $(1,\rho)$ and $(1,H-\rho)$, by the full two families of inner balls. From the starting point $(1,0)$ to the first hit of $z=\rho$ the angular variation about the first disk centre is at least $\pi/2$, costing at least $\pi\rho/2$ in the projected length. Likewise at the last hit of $z=H-\rho$ on approach to the other end. The intervening vertical gain gives
$$
 \int\sqrt{\dot r^2+\dot z^2}\ \ge H+(\pi-2)\rho .
$$
The angular variation around the common axis of the annuli costs at least $1.80$ since $r\ge1$. Combining the two components of the length gives the lower bound
$$
 \sqrt{\big(1.1599+(\pi-2).260\big)^2+1.80^2}>2.315 .
$$
This contradicts the material length comparison. Thus even a completely redesigned connector cannot preserve the two specified annular motions and the radius range. One must change more than the unspecified exterior geometry of R1765.
