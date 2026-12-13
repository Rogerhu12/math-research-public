# A short material loop cannot reverse across its central tangent plane

**Proved.** The [seven-disk sphere](R940-seven-lateral-disks-balance-area-and-total-mean-curvature-throughout-a-large-exact-endpoint-reversal.md) has exactly isometric endpoints and a motion with fixed area and total mean curvature. Yet **every** continuous closed embedded motion joining the same material endpoints with reach at least $.1D_0$ has common relative metric error above $.027$. This does not depend on its intermediate physical surfaces, their time regularity beyond the stated continuity, or any choice of comparison metric. A single small loop on one main disk suffices. The two earlier [reversing polar profiles](R940-two-reversing-polar-profiles-on-a-closed-thick-sphere-with-exactly-isometric-endpoints.md) likewise force errors above $.014$ and $.038$ respectively, including their noncircular central planar disks.

The test uses only a lower radius and upper circumference from the first pose, a winding condition and a side change at the last pose. It applies to an arbitrary material loop, with no symmetry or curvature hypothesis on the enclosed disk.

## Loop inequality

Let $X_t$ be a continuous motion in spatial $C^2$ of a connected closed embedded surface of reach at least $R$ throughout. Let $o$ be a material point off a regular closed material loop $C$. Write
$$
 s=\min_{p\in C} d_0(o,p),\qquad S=\max_{p\in C} d_0(o,p),\qquad
 P=\operatorname{length}_0(C),
$$
using intrinsic distances of the entire initial surface. Orient the normal $n_t$ at $o$ continuously, for instance by choosing the exterior throughout. Assume the following.

* The initial orthogonal projection of $X_0(C)$ to the tangent plane at $X_0(o)$ winds a nonzero number of times around $X_0(o)$.
* The signed heights $n_t\cdot(X_t(p)-X_t(o))$ for $p\in C$ are strictly positive at one endpoint time and strictly negative at the other.

Suppose the induced metrics have common relative error at most $e<1$, and put $\lambda=\sqrt{(1-e)/(1+e)}$. If $S/\lambda<2R$, then necessarily
$$
 \boxed{\displaystyle P\ \ge\ 4\pi R\,\lambda\sin\!\left(\frac{\lambda s}{2R}\right).} \tag{1}
$$

Indeed at every time the intrinsic radii lie in $[\lambda s,S/\lambda]$, and the loop length is at most $P/\lambda$. The tangent projection cannot hit its center. Such a hit would give a nonzero normal chord shorter than $2R$, contrary to the open radius-$R$ tangent ball. Thus the winding stays nonzero, using continuous orthonormal tangent coordinates along the time interval.

Translate each spatial loop by minus the current center, and let $K_t$ be its convex hull. Its orthogonal projection contains the origin by winding. If no $K_t$ contains the origin, the nearest point $b_t$ of $K_t$ to zero is continuous and nonzero. Continuity follows from compactness and Hausdorff continuity of the hulls. Every point $x$ of the loop satisfies $b_t\cdot x\ge |b_t|^2>0$. Hence $b_t$ cannot be tangent at the center, since a tangent separating vector would separate the projected loop from zero. But $b_t\cdot n_t$ has opposite signs at the two ends by the strict height assumptions. This contradiction proves that at some time the center is in the full three-dimensional convex hull of the loop.

At that time all chord radii are at least
$$
 Q=2R\sin(\lambda s/(2R)).
$$
One can see this by taking a unit-speed minimizing geodesic of length $l\in[\lambda s,S/\lambda]$ to a loop point. Its ambient curvature is at most $1/R$ and $l<2R$. Its chord projected on the middle tangent has length at least $\int_{-l/2}^{l/2}\cos(u/R)\,du$. This proves the claim.

The radial projection of the loop to the unit sphere has length at most $P/(\lambda Q)$ and its convex hull still contains zero. Any such spherical curve has length at least $2\pi$. For a direct proof, select a finite set of points on it having zero in their convex hull, and keep their cyclic order. For almost every uniformly random unit vector, the scalar products with the chosen points include both signs. Thus the signs change at least twice in cyclic order. The probability of a sign change between two points is their spherical distance divided by $\pi$, by projecting the random direction onto their span. This holds for antipodes too. Summing these probabilities proves the length bound, since the successive spherical distances sum to at most the length of the curve. This proves (1).

## The actual three pairs of endpoints

In all three applications take $R=.995$. The diameter condition implies this lower bound. For the seven-disk construction the initial core circles at $|x|=X$ contain opposite radial support points of length $\sqrt{X^2+b^2}$ in the inactive region of the cuts. The two corresponding radius-$1.002$ offsets are on the unaltered rounded edges, giving diameter above $9.97$ before arbitrarily small smoothing. For the two-profile spheres the initial opposite supports of the quarter-circle return give at least
$$
 2\big(r_0+\sqrt{(A-r_0)^2+B^2}\big)>9.97
$$
before smoothing, by the constants in that construction and the central symmetry of the transverse base. The strict margins survive.

Use the center of a positive axial disk and take its entire angular loop at one fixed meridian station $s_*$ from its inner end. The main disk in the seven-disk construction starts at the center itself. In the other two constructions it starts at the boundary of a convex planar end disk of radius below $.005$ about this center. In either case the intrinsic distance from the center to every point of the loop is between $s_*$ and $s_*+.005$. For the lower bound every path must reach the loop a first time through the intervening cap. Its meridian coordinate varies with speed at most one by the metric there. For the upper bound use the straight path across the base when present, then the chosen meridian.

The projected loops are boundaries of convex disks containing the center in their interior. The exterior normal at the center is axial. The signed heights on the whole loop reverse strictly between the two endpoints because the angles in the original positive pulse reverse and have nonzero integral of the sine up to $s_*$. These properties concern the physical endpoints. Any common changes of the material coordinates can be pulled back, and one may make independent rigid placements at the two endpoints since the exterior side is intrinsic to the embedding as a boundary.

Before smoothing the initial pulse has limiting slope $k=.998$ and truncation angle $a$ as in the following table. All chosen stations lie strictly inside its plateau. Thus its transverse radius at the station is
$$
 r(s_*)=\sin(a)/k+(s_*-a/k)\cos a .
$$
The normalized loop length $P/(2\pi)$ is at most $r(s_*)+\eta$, with $\eta=0$ for the seven-disk sphere and $.005$ for the others. Indeed a parallel of the convex planar base adds its perimeter divided by $2\pi$, which is at most its circumradius. The latter estimate follows for example by averaging projected widths, or by integrating the support function in normal angle. The two earlier spheres use the noncircular base centered as prescribed in their construction.

| Endpoint family | $a$ | $s_*$ | Tested $e$ | Upper bound $r(s_*)+\eta$ | Lower bound $2R\lambda\sin(\lambda s_* /(2R))$ |
|---|---:|---:|---:|---:|---:|
| Seven lateral disks | $.528$ | $.865$ | $.027$ | $.79501$ | $.79528$ |
| First polar profiles | $.436$ | $.707$ | $.014$ | $.67302$ | $.67350$ |
| Second polar profiles | $.640$ | $1.067$ | $.038$ | $.94486$ | $.94554$ |

These strict scalar inequalities follow by the alternating sine and cosine series through degrees 15 and 14 and squaring the positive square-root bounds. In all rows $(s_*+.005)/\lambda<1.12$. The limiting loop lengths persist up to arbitrarily small errors under the fixed smoothings because the angles converge uniformly. Thus (1) fails with strict room for all sufficiently small such smoothings. This proves the three claims.

A different physical path that keeps these endpoint data cannot fix the obstruction. Future large-motion candidates must change the loop geometry, the endpoint matching or the reversal mechanism itself. The criterion does not assert rigidity of other closed thick surfaces.
