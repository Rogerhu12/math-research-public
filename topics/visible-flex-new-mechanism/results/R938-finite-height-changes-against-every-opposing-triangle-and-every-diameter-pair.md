# Finite changes of height against every opposing triangle and every diameter pair

Fix either registered phase-zero triangulation in the constant-amplitude, fully inserted R938 family. Write its actual vertices as $x_j=(P_j,z_j)$, including the stationary cap and all three bridges. Choose a vertex $i$ incident to a moving triangle and a physical yaw rotation $R$ about the vertical axis. The fixed marked complement stays in the reference mesh. The point $R x_i$ belongs to the moved finite surface at that yaw. The forward distance from that surface to the entire reference mesh is at least the distance of this one point to the union of all its closed triangles. This suffices as a lower witness for held Hausdorff displacement. It also applies when the maximizing point or yaw changes.

## All opposing faces at a fixed source

For every reference face $f$, choose a vector $m_f\ne0$. In a finite spatial family $x_j(c)=x_j+B_jc$ with fixed incidences, set
$
 s_f(c)=\min_{j\in f}\frac{m_f\cdot (R x_i(c)-x_j(c))}{|m_f|}.
$
For a barycentric point $y$ on $f$, $m_f\cdot(R x_i(c)-y)\ge |m_f|s_f(c)$. Consequently
$
 \operatorname{dist}(R x_i(c),\cup_f f(c))
 \ \ge\ \max\big(0,\min_f s_f(c)\big).
$
This accounts for changes of the nearest triangle, edge, vertex, or barycentric coordinates. It includes every stationary face.

At the baseline project $p=R x_i$ onto each individual closed triangle. If the projection is $y_f$ and $p\ne y_f$, take $m_f=p-y_f$. Convexity gives $m_f\cdot (x_j-y_f)\le0$ for each vertex, including collapsed faces. Since $y_f$ is itself a convex combination of those vertices, the largest of these scalar products is zero. Hence $s_f(0)=|p-y_f|$ for each face and the complete bound is tight at the unrounded baseline. When $p$ belongs to a face this choice has zero length. A different nonzero normal is permitted, while a baseline claim of positive separation at that witness is impossible. In numerical direction generation any nonzero normal may be used. Normalization, exact tightness, and strictly positive separation must be checked at the represented physical data if they enter a certificate.

For fixed unit normals let $r\ge0$ be a separation variable. The constraints
$
  m_f\cdot (Rx_i(c)-x_j(c))\ \ge\ r |m_f|,\qquad j\in f,\quad\text{all }f ,
$
are affine in $(c,r)$. Each grid may use its own source, yaw, and normals. The same coefficient vector acts on both registered grids. Several possible witnesses on one grid represent alternatives; intersection across them imposes a stronger condition. Searching source choices independently on each grid uses the union of their admissible sets.

## The other ordered distance

For the reverse comparison choose a source vertex on the original reference mesh. At a fixed yaw rotate each *moving target triangle* and keep each stationary target triangle in place. Apply the same argument with these actual target positions. A shared seam vertex is transformed according to the triangle being considered. The squared numerator formula below rotates the target by the exact yaw on moving faces and acts by the identity on the source and the stationary faces. Each face has its own freshly chosen covector in this reverse test. A lower bound in either order bounds the maximum of the two directed distances below. No lower bound for the other order follows from that maximum. Both comparisons require the source to belong to the corresponding physical PL phase.

## Complete diameter in the same finite world

The diameter of a finite union of closed triangles equals its largest distance between incident vertices. Indeed, if $p=\sum u_ix_i$ and $q=\sum v_jx_j$ are any two face points, the norm of $\sum u_iv_j(x_i-x_j)$ is bounded by that largest distance. With a diameter variable $H>0$ the complete constraints $\lVert x_j(c)-x_k(c)\rVert\le H$ are second-order cone constraints. For every fixed ratio $b\ge0$, append $r\ge bH$. Any feasible shape then has directed displacement at least $b$ times its own actual reference diameter. For fixed $b$ the system is convex. It remains sufficient for the physical held comparison only in a family where $R$ is an allowed phase with the stated fixed complement.

For a vertical field $x_j(c)=(P_j,z_j+w_jc)$ with fixed $H$ the complete diameter constraints are linear. If any horizontal span exceeds $H$, infeasibility already follows. Otherwise impose, for both signs,
$
 \pm \big[z_j-z_k+(w_j-w_k)c\big]\le
 \sqrt{H^2-|P_j-P_k|^2}.
$
Both off-diagonal source and target motion are included in the face rows through $w_i-w_j$. This form applies to the two postregistered vertical fields on the first projected shell. If changing height also changes a vertex's physical horizontal projection, the vertical formula requires replacement by its actual shape law.

Constraint exchange preserves the force of both conclusions. Solve on a subset, test all opposing faces and all diameter pairs at the proposed vector, then include violated constraints. A finite residual after a work limit is reported at its measured value. A saved approximate proposal gets the usual independent four complete shell observations and both complete registered orbit tests. The exact claim uses an exhaustive final bound. The original metric, curvature, ordered balls, and the continuous surface error stay separate.

## A check on represented coordinates

For each real binary vertex choose the nearest integer triple at a dyadic scale $S$, with enclosure $|x_j-v_j/S|\le\sqrt3/(2S)$. Use its exact yaw $(a,b,d)$ with $a^2+b^2=d^2$, $d>0$. Take any integer face covector $n_f\ne0$ and
$
 L_f=\min_{j\in f}n_f\cdot\big[(a v_{ix}-b v_{iy},b v_{ix}+a v_{iy},d v_{iz})-d v_j\big].
$
For a positive $L_f$ its division by $Sd\lceil |n_f|\rceil$ is a directed lower bound on the quantized separation from that face. A nonpositive numerator contributes the trivial lower bound zero. Minimize these lower bounds over every face and subtract $2/S$ for the combined source/target errors, truncating below at zero. The same interpolation error works at every barycentric point. If $T$ is the largest integer squared distance over all incident vertex pairs, $(\lceil\sqrt T\rceil+2)/S$ bounds the unrounded reference diameter above. Their quotient is a lower bound for the actual binary PL ratio. Its comparison with $3/10$ is rational. Source and target use the very same current mesh. The smooth transfer requires geometric interpolation errors for each physical piece as in the previously published R938 orbit theorem.
