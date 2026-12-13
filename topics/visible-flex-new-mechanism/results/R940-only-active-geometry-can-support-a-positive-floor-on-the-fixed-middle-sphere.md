# Only active geometry can support a positive error floor on the fixed middle sphere

**Proved.** Use the [fixed polynomial middle](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md), retaining the exchange at reversed time but dropping the three spatial mirrors as in the [curvature criterion](./R940-a-positive-floor-with-slack-requires-spatial-curvature-oscillation-after-forgetting-the-labels.md). Use the same $g$, middle embedding, full time interval, observation time and inequalities. Write $e_*$ for the infimum in this class over arbitrary finite degrees.

**If a sequence approaching the infimum has uniform strict margins on diameter, reach and the two displacement inequalities, then $e_*=0$.** No curvature modulus is needed. No material derivative compactness or common time modulus is needed either. More generally, at any fixed positive error floor and fixed positive geometric margins there is a uniform positive decrease available for all the input movies above that floor, allowing the degrees to increase. The decrease can cost some of the margins.

This is a conditional result for the original construction. The strict margins of the starting movie alone do not give the hypothesis about a minimizing sequence. To avoid such an inference we give the uniform statement and its dependence on margins in detail.

## Heat and the two directions

Translate to zero mean on the fixed material sphere. Fix the margins and an error lower bound $e_0>0$. Let $E\in[e_0,.000148]$ be the current movie error. Work on the first half. We will obtain the following change at spatial scale $h$:
* on each lower test the squared speed increases by a relative amount at least $3ch^2$,
* on each upper test it increases by at most $ch^2$,
* on every direction its relative change is $O(h^2)$.

Here $c>0$ is fixed independently of $h$ and the movie. The tests are as in the curvature criterion with $e_*$ replaced by $E$: after a material heat step, a unit material vector is upper if its squared speed minus one is at least $E-h$, lower if one minus its squared speed is at least $E-h$. A spatial test line is its normalized image. Use artificial time $\gamma h^2$ in the [uniform heat step](./R940-a-uniform-short-time-material-heat-flow-for-all-the-nearly-isometric-thick-spheres.md) at original pose errors $\ge3E/4$, zero up to $E/2$ and linear between. It fixes the images, costs at most $C\gamma h^2$ in error and moves labels by $O(h)$. We take $\gamma>0$ after fixing $c$, to cost at most $ch^2/20$.

On any ball of radius $20h$ at one time with both kinds of tests, the two families are uniformly within $o(1)$ of two orthogonal lines, one per sign. The [proof by planar saturation](./R940-a-positive-floor-with-slack-requires-spatial-curvature-oscillation-after-forgetting-the-labels.md) there through the two-sign claim uses just the common reach, metric bounds and full heat time at tests. In a contrary sequence pass also to a subsequence of $E$ converging in $[e_0,.000148]$. The two limiting singular values are distinct, and the identical proof applies. All uses of heat here concern the original poses before performing any spatial changes.

## A fixed number of local changes at each point

Use spatial centers on a cubic grid of spacing $h/8$ in a common ball with buffer. A center matters at a reference time only if there is a lower test in its closed $h/4$-ball. If not, use the inactive assignment, which persists on a time neighborhood by closedness. For an active center take as origin $o$ a tested point there, and fix its tangent plane and a unit normal. If the closed $10h$-ball about the center contains no upper test, assign the **pure** construction. Otherwise assign the **mixed** construction with the two fixed lines from the preceding paragraph projected to the plane and orthogonalized, changing tolerance by $o(1)$.

On the part used by each assignment write the current image in its fixed frame as
$$
                 o+(h x,h^2 f(x)),\quad |x|<6.                        \tag{1}
$$
Initially $|Df|,\operatorname{Lip}(Df)$ have a common bound. Indeed on surface chords of length $O(h)$ the normal varies by $O(h)$ by nearest projection of the segment in the tube. Projection onto the tangent plane is locally invertible and covers the disk by lifting radial segments of length at most $6h$, since the lift has speed $1+O(h^2)$ while it stays within $8h$ of the origin. Two points with the same projection in this ball are impossible by the normal ball inequality at the first point: their vertical chord has normal component at least half its length. The curvature bound then gives the Hessian bound on this graph. The reference graph has bounded height in (1). Take a sufficiently small time neighborhood so (1) persists with bounded height, the pure absence or mixed directional inequalities on the larger ball persist (with a small fixed tolerance in the latter), and $Df$ in (1) varies as little as needed below. This uses continuity for each individual movie. Use a bound $M$ with room to allow the earlier changes in other colors described below, for instance by using twice the initial slope bound plus a fixed large constant and the curvature bound from half the original reach. All these bounds refer to graph coordinates.

Intersect the neighborhoods for the finite grid. Choose a fine time subdivision so each closed vertex star is in one such neighborhood, using its reference assignments. Use a continuous switch $u$ on each star, zero at its outer ends shared with other full vertices, equal to one at its own vertex and on the nearer half of either adjacent interval, decreasing linearly to zero on the remaining halves. This gives at least one full switch at every time. Use the one-sided prescription at the initial endpoint. Near the middle the assignments can all be inactive by fineness and the zero middle error. Color the centers by their residues modulo 160 in each coordinate and the stars by vertex parity. The fixed finite number $P$ of colors is independent of the chosen time resolution. Within a color the spatial $9h$-balls are disjoint when switches overlap. Thus at every time a tested lower point lies in at least one fully switched active core, since there is a center within $h/8$ and an inactive assignment would have no lower test in the closed $h/4$-ball. The reference origin is within $h/4$ of that center. The core $|x|\le1/2$ still contains the point after all earlier changes, which move it by $O(h^2)$.

## Realizing the planar increments

Treat pure assignments successively by colors, then the mixed ones. In each case use the **current** graph (1). In that frame use the ambient displacement
$$
                      (h^3 V(x),h^2 p(x))                              \tag{2}
$$
with smooth cutoff in the vertical coordinate divided by $h$, one for absolute value below $1/2$, zero above one. Use planar supports in $B_4$. Throughout these supports the surface lies where the cutoff is one, or outside its support: uniqueness of the local graph excludes other sheets. It remains so after earlier color changes by the same graph argument and the small displacements. On a unit vector of horizontal parameter space the change in squared speed after dividing the parametrization by $h$ is exactly
$$
                 h^2(G_f(p)+\mathcal E V)+h^4 DV^t DV .                \tag{3}
$$
Its original squared speed there is $1+O(h^2)$. The horizontal direction of an original spatial unit test changes by $O(h)$ across the finite list, since the ambient first derivatives of the displacements are $O(h)$.

Fix the Hessian allowances per color sufficiently small for the reach margin. Indeed the ambient Hessian of (2) is bounded by
$$
         \|D^2p\|+C(\|Dp\|+\|p\|)+O(h)\|V\|_{C^2}.
$$
By taking small scalar allowances and small wavelengths, and finally $h$ small, each stage is within its allowance. The pulled-back normal ball estimate in the fixed-middle proof gives reach at least $(1-v)^2/((1+v)/R+D)$ from previous reach $R$, derivative cost $v$ and Hessian cost $D$. Use the fixed number of stages here, leaving strict margin also for a final homothety. These small perturbations preserve embeddings. They change the normalized graph gradient of (1) at a fixed horizontal point by at most $C_1 s+o(1)$ per earlier stage of wavelength at most $s$ in graph units, where $C_1$ is fixed. To see this, the change of normal is at most $C h\|Dp\|+O(h^2)$ on the graph, and moving the foot back over the same projection costs $O(h^2)$ in the normal by the height displacement and the uniform curvature bound. Divide by $h$ for (1). The cutoff does not contribute at surface points. For the pure switches the bound on $\|Dp\|/s$ is independent of the terminal loss by the uniform overlap and derivative estimates in the [disk proof](./R940-continuously-switchable-full-expansion-on-every-bounded-Hessian-graph.md). The $o(1)$ can depend on all fixed scales. This justifies the common graph bounds inductively.

## Ordering the constants

Use the disk theorem for pure assignments with the above $M$ and allowance, fixing $a,\lambda,\alpha,J$ first. Use starting spacings
$$
                d_i=D q^{P-i},\quad i=1,\ldots,P ,
$$
with $0<q<1/2$ small enough that
$C_1\lambda\sum_{j<i}d_j<\alpha 2^{-J}d_i/4$ for every $i$. Denote the common lower wavelength bound by $s_0=\lambda 2^{-J}D q^{P-1}$. Each pure assignment takes its scale from the reference time **before** earlier color changes. Require variations of the initial graph gradient on its star to be below $\alpha 2^{-J} d_i/4$. The preceding estimate, with $h$ small, thus keeps the actual graph within the disk theorem's hypothesis. Its switch gives normalized gain at least $a s_0^2$ on a full core before losses and no negative term elsewhere except $\epsilon\lambda^2 D^2$ per color in (3) after division by $h^2$. Upper tests cannot be affected by a pure assignment because of the $10h$ exclusion and the displacement bound.

For mixed assignments use formula B of the [two planar formulas](./R940-two-planar-wave-formulas-for-a-graph-with-merely-bounded-Hessian.md) with wavelength $s_0$, on a fixed square of half-side one. Use envelope $u$ times a bump equal to one on $B_{1/2}$ supported inside the square. Use the directed choice along the lower line, and the primitive for the assigned orthogonal pair. Thus the analogous lower gain on its full core is at least $a' s_0^2$ before losses, and the upper gain at most zero before losses. Other lower directions under the assignment also have nonnegative gain before losses, meaning here the lower tests in the chosen small angular tolerance. More precisely the losses are bounded by $2\tau s_0^2$ on both tested families, by taking the angular tolerance small compared with $\tau/(1+K)$ in (3) of that formula, then $h$ small. Membership of a test in the original $10h$-ball is automatic for anything touched by the assignment.

With $m=\min(a,a')$ choose $\tau,\epsilon$ so
$$
           P(2\tau s_0^2+\epsilon\lambda^2 D^2)<m s_0^2/10 .
$$
The ratio $s_0/D$ is already fixed. Take $D$ small enough for every planar construction, all the graph estimates and the reach allowances. All division by $s_0$ is now by fixed positive numbers. Taking $c=m s_0^2/5$, the three claimed bounds follow from (3), multiplying the relative factors across the finite stages and absorbing $O(h^4)$ errors. This ordering fixes $\gamma$ and the required directional tolerance before using heat compactness. Time subdivision may depend on everything above. There is no dependence of the decrease on its number of intervals.

## Uniform decrease

Use the homothety $1-ch^2$ with the original-error taper used for the heat time. The tested upper and lower squared-speed factors including it are respectively at most $1-.9ch^2$ and at least $1+.9ch^2$ for small $h$. Untested signs have gap at least $h$ after heat and change by $O(h^2)$. Including the heat cost gives error at most $E-ch^2/2$. The maps are continuous in spatial $C^2$, since each local change has this property up to the zero switch. The label motion is $O(h)$ and all the strict geometric margins can be kept positive, uniformly, by the choices above. Restore centering and the time exchange. Approximate by finite polynomials respecting these conditions and the exact middle as in the fixed-middle proof, with loss below $ch^2/4$ and keeping strict geometry. This proves uniform decrease for any fixed sufficiently small $h>0$. Applying it to a minimizing sequence above a hypothetical positive infimum proves the assertion.
