# Whole-edge contact enclosures for the initial visible saddle body

Let $p$ be an admissible center, $b$ an active exterior hard-center site, $u=p-O$, and let $t$ minimize $|b-O-tu|$ on $[0,1]$. Set $w=b-O-tu$ and $B=2R$. The exact equality $|w|=B$ holds at contact. If the active material point is interior to an edge curve $b(s)$, varying the hard parameter at the *same* value of $t$ gives
$$ w\cdot b'(s)=0. $$
A differentiable curve entering the hard patch from its boundary gives $w\cdot b_{\rm in}'\ge0$. Genuine material corners require their one-sided conditions. Parameter subdivisions of smooth edges retain the two-sided tangent condition. [Reduction from hard charts to edges](R940-interior-shadow-contacts-of-the-maximal-star-have-their-true-hard-foot-and-all-free-shadow-cones-come-from-material-edges.md)

For a center cube centered at $u_0$ of Euclidean radius $h$ and a material edge site ball centered at $b_0$ of radius $e$, use coordinates based at $O$. If $l=|u_0|-h>0$, the residual $w_0=b_0-\Pi_{[0,u_0]}b_0$ satisfies
$$
 |w-w_0|\le e+h\max(1,|b_0|/l),\qquad
 t\le\min(1,t_0+ e/l+|b_0|h/l^2).
$$
For fixed $u$, the projection residual is one-Lipschitz in $b$. For fixed $b_0$ it has derivative zero on the branch $t=0$, derivative of norm one for $t=1$, and on the interior branch its derivative in a perpendicular displacement $v$ is the negative of
$$
 t v+\hat u(w\cdot v)/|u| .
$$
The derivative vanishes on the radial displacement. Its operator norm is at most $|b_0|/|u|$ by orthogonality. Integrating along the segment of center directions proves the first bound. For the unclamped scalar projection, the derivative in $u$ has norm $|b_0|/|u|^2$. Clamping is nonexpansive, which proves the second bound. The simpler distance-to-segment bound is $e+h$ by the triangle and Hausdorff inequalities. All retained cubes having $l\le0$ may omit these derivative tests.

If $|w-w_0|\le E<B$ and $|w|=B$, then $w\cdot w_0>0$ and the angular separation from $w_0$ has sine at most $E/B$. For a proposed integer direction $d$ with $d\cdot w_0>0$, an outward-rounded lower bound follows from
$$
 d\cdot w\ge
 \frac{(d\cdot w_0)\sqrt{B^2-E^2}-|d\times w_0| E}{|w_0|}.
$$
Another constraint follows from $b-O=tu+w$. An endpoint contact has $w\cdot u\ge0$, and an interior segment contact has $w\cdot u=0$. Thus $w\cdot(b-O)\ge B^2$ for every contact, with equality whenever $t<1$. On a regular material edge the two equalities $n\cdot T=0$, $n\cdot(b-O)=B$ determine at most two grazing normals. Put $h=(I-TT^T)(b-O)$. For $|h|\ge B$ they are
$ n_\pm=\frac{B h}{|h|^2}\pm \sqrt{1-\frac{B^2}{|h|^2}}\,\frac{T\times h}{|h|}, \qquad
p=O+\frac{b-O-Bn_\pm}{t}. $
This gives a ruled parameterization at every genuine edge point with nonzero tangent. A material vertex instead allows the full normal circle cut out by $n\cdot(b-O)=B$. The integer solver also subtracts a multiple of an edge tangent or of $b-O$ from the proposed direction before applying the spherical cap bound; its accompanying term comes from the equality or one-sided inequality just established.

Comparing this bound with $|d|(R+r)t_{\rm upper}$ pays the local contact cone requirement. At an active ambient sphere include $d\cdot(p-M)\ge-|d|(R+r)$. Every final accepting comparison is integer arithmetic. Floating trial directions carry no certification weight. [Global cone criterion](R940-a-scaled-shadow-ball-at-every-active-foot-controls-the-global-reach-of-the-entire-maximal-visible-offset.md)

For a genuine arc of hard centers parameterized by arclength with $|b''|\le\kappa$, one can strengthen the global supporting inequality when several active normals meet. Homothetically scale this arc about $O$ by $1/t$, keeping the original active parameter fixed throughout. The centers are on a curve beginning at $p+R_j n$, of tangent $T$ and curvature bounded by $t\kappa$, where $R_j=B/t$. If its arclength interval contains $[-\ell,\ell]$ and $q=p+v$ is another admissible point, let $D_c$ bound $|v|$. Expansion of the genuine forbidden balls gives, for every $|s|\le\ell$,
$$
 2R_j n\cdot v\le |v|^2-2s T\cdot v + M s^2,
 \qquad M=1+t\kappa(D_c+R_j+\ell)+(t\kappa\ell)^2/4 .
$$
Indeed the arc differs from its tangent line by at most $t\kappa s^2/2$. Admissibility implies $|v-R_j n-sT-e(s)|\ge R_j$ and the claimed bound follows upon expanding the square. The cheapest certified choice is the projection of $(T\cdot v)/M$ to $[-\ell,\ell]$. This inequality prices a specified whole arc, and needs an actual arclength reserve around the chosen contact. It can be used on unresolved edge intersections.
