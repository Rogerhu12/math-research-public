# R939. Short separating latitudes, reach, and two large caps

Let $S$ be a compact embedded topological sphere in $\mathbb R^3$, with reach at least $\tau>0$. Let $\gamma$ be a simple rectifiable closed curve on $S$ of length $L$. Suppose the two components of $S\setminus\gamma$ each contain a set of Euclidean diameter at least $h$. Then
$$
 \frac{L}{3\sqrt 3}\ge\tau
 \quad\hbox{or}\quad
 \left(\frac12+\frac{2}{3\sqrt3}\right)L\ge h .
$$
Neither rotational symmetry nor a curvature sign enters this statement. It controls a separating material circle even when both adjoining regions can be freely re-embedded.

## A filling close to the curve

Split an arclength parametrization of $\gamma$ into three equal arcs, with endpoints $p_1,p_2,p_3$. Span the three points by their planar triangle. An arbitrary point $x=\sum a_i p_i$ in this triangle has nonnegative barycentric coefficients with sum one. Hence
$$
 \sum a_i|x-p_i|^2
 =\sum_{i<j}a_i a_j|p_i-p_j|^2
 \le (L/3)^2\frac{1-\sum a_i^2}{2}
 \le \frac{L^2}{27}.
$$
This estimate also covers a degenerate triangle. To fill between each chord and its arc, join the first endpoint of the arc to every point of the arc by a straight segment. Every such segment has length at most $L/3$, so every point on it is within $L/6$ of one of its two ends on $\gamma$. These three continuous ruled faces glue to the central triangle along the three chords and give a continuous map of a disk with boundary $\gamma$. The map need not be injective. Its image $B$ lies in the convex hull of $\gamma$, and
$$
 \sup_{x\in B}\operatorname{dist}(x,\gamma)\le L/(3\sqrt 3),
 \qquad \operatorname{diam}B\le \operatorname{diam}\gamma\le L/2.
$$
The last inequality follows by taking the shorter arclength route between two points of the curve. Taking the convex hull preserves the diameter.

If $L/(3\sqrt3)<\tau$, every point of this disk lies in the open reach tube of $S$. The nearest-point projection is continuous there. Indeed compactness gives nearest points, and uniqueness forces the limit of every convergent sequence of nearest points to be the nearest point to the limiting argument. Compose the filling with the projection. It still has boundary $\gamma$ and its image has diameter at most $L/2+2L/(3\sqrt3)$. If this is smaller than $h$, choose a missed point of each of the two indicated subsets. The projected disk would contract $\gamma$ in a sphere punctured once on each side of the Jordan curve. This is impossible. For example, the Jordan–Schoenflies theorem identifies the curve with the equator, and removing the two points on opposite sides makes its homology class a generator of the annulus. This proves the stated alternative.

## Test on one labelled latitude of a fixed material

Suppose the candidate satisfies $g_X\preceq(1+\eta)M$ along a separating material circle $y=y_*$, where $M_{\phi\phi}(y_*,\phi)=G_*$ is independent of the angle, measured in radians. Its spatial length satisfies $L\le2\pi\sqrt{(1+\eta)G_*}$, regardless of mixed or radial coefficients. The two fixed R926 grip disks on the R937 shell each have radius $61/200$. In each unmarked rim the opposite points on the $y$ axis at the common height have distance $61/100$. One disk lies above the selected latitude and one below it. Corresponding rim points at heights $\pm47/40$ give $\operatorname{diam}X_0\ge47/20$. Thus the required relative reach is at least $141/2000$ at every phase. The argument uses only these fixed world values, the separation in the material sphere, and the prescribed reach.

For $\eta\le10^{-6}$ and $G_*\le3/1000$, one has $2\pi\sqrt{(1+\eta)G_*}<.345$. For instance use $\pi<22/7$ and square. Then $L/(3\sqrt3)<.067$ and $(1/2+2/(3\sqrt3))L<.31$, using $\sqrt3>17/10$ in the second bound and $\sqrt3>173/100$ in the first. Both conclusions contradict the required alternative. This bound applies to every admissible shape for any single fixed target with this one material value. It also applies when the close-to-isometric fields themselves vary with time, provided the stated gates hold.

## What was measured and what the directed calculation tests

Public run 46323929284 reported at $y_*=0.0004777128962807295$ a frozen angular matrix entry of $0.002697850836529111$. Its completed read-only diagnostic, run 46325000670, job 141541632019, recovered this value and the actual matrix directly from the archived original. To apply the theorem to the fixed tensor represented by the stored reconstruction, its value at this labelled latitude must be enclosed from that representation. The archived floating reading is not by itself an exact prescription of that tensor. The public directed calculation uses the same stored material-selection knots and ratios, the two-sided Hermite endpoint convention of the actual area representation, and the original positive coordinate maps at all 27 prescribed angles. It encloses all possible positive mass calibrations together, which includes the calibration from the physical reference area. A floating observation alone does not establish the inequality for that reconstruction. The implementation distinguishes a completed outward upper bound on $G_*$ from a partial domain or a numerically suggested value.

For future choices of a fixed material, this gives a direct exclusion check *before* spending shape iterations. Taking a genuine physical latitude length for the angular coefficient gives the correct circumference of that reference loop. A feasible latitude circumference by itself does not imply the existence of a common metric over the remaining surface.

For the outward calculation write $\nu=\delta+H(1+\lambda w)^2$, where $H$ is the nonnegative squared square-root field, $w$ is the original calibration window, and $\lambda>-1$. Put $z=(2+\lambda)^{-1}$. Scaling every density by $z^2$ cancels from the coordinate equations. The scaled field is the positive combination, with weights $z^2,2z(1-z),(1-z)^2$, of $\delta+H(1-w)^2,\ H(1-w)w,\ H w^2$. For each basis field $U_i$ let $m_i$ be its angular mean, $P_i$ its angular column integral with the constant mode removed, and $W_i(y)=\int_0^y m_iS$, where $S$ is the original boundary window. Combine with the same weights to get $U,m,P,W$. Then $n/m=1+S(y)P(\theta)/W(1)$. At fixed $y$, the derivative of its inverse from the material angle $\alpha$ is $d\theta/d\alpha=m/n$. At fixed $y$ the raw radial label $x$ satisfies
$$
 \int_0^x U(u,\theta)\,du=\int_0^y m(u)\,du+W(y)P(\theta)/W(1).
$$
Implicit differentiation with respect to $\theta$ gives
$$
 x_\theta=\frac{W(y)P'(\theta)/W(1)-\int_0^x U_\theta(u,\theta)\,du}{U(x,\theta)} .
$$
Thus the angular Gram value before disk selection is $\|X_\theta+x_\theta X_x\|^2(m/n)^2$. The finite target divides the 27-angle mean by the stored positive disk factor at the same $y$. The program covers the whole raw circle and keeps every angular cell whose forward interval contains each prescribed label, with its true period. For ratios of positive sums it intersects interval division with the hull of the individual ratios when all individual denominators have a strictly positive lower bound. A result is strict only if all 27 material angles and the whole calibration parameter range are covered. An unfinished or nonseparating enclosure leaves a recorded unresolved case.
