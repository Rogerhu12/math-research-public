# R938. A polynomial arc and one positive transverse stretch force rigidity

**Proved.** Let $M$ be a connected two-dimensional $C^1$ material manifold, possibly with boundary, with positive definite metric $g$. Fix a line direction $e$ in space. On an interval suppose the raw spatial field $Y_s$ is polynomial in one common scalar time parameter $s$, with $C^1$ spatial coefficients and a finite degree. For an arbitrary positive scalar $\lambda(s)$ multiply the component perpendicular to $e$ by $\lambda(s)$ and keep the axial component. Permit an arbitrary common translation before or after this operation. If the complete induced first form is $g$ throughout the interval, all the resulting positions differ only by rigid motions. No differentiability in time of the scalar, no degree bound on its defining implicit equation, and no convexity of the surface are required.

## Axial differential

Use complex coordinates in the perpendicular plane. Absorb common translations when taking material differentials. Write the raw field $(W_s,Z_s)$, with $W_s$ complex and $Z_s$ real, and $h(s)=\lambda(s)^2$. For each material point $p$ and each $v\in T_pM$, exact isometry reads
$$
 g_p(v,v)=dZ_s(v)^2+h(s)|dW_s(v)|^2.
$$
Fix an interior parameter $s_*$ and choose $p_*,v_*$ with $dW_{s_*}(v_*)\ne0$. Such a direction exists at every point by rank two. The displayed identity at this one direction determines $h$ as a real rational function on the interval away from finitely many zeros of its denominator. Use that rational function below. Clearing denominators makes every other directional identity a polynomial identity on the entire real line.

At any real $s$ where the rational function has no pole, take at $p_*$ a nonzero vector in $\ker dZ_s$. Its positive squared $g$-length equals $h(s)|dW_s(v)|^2$, so $h(s)>0$. Hence every polynomial $dZ_s(v)$ is bounded by $\sqrt{g_p(v,v)}$ for all real $s$ off a finite set. It is constant. This continuation only concerns polynomial identities. It does not extend the prescribed physical motion outside its original time interval.

## Transverse differential

On the original interval the axial result gives
$$
 \lambda(s)^2(dW_s)^*dW_s
   =\lambda(s_*)^2(dW_{s_*})^*dW_{s_*}
$$
as real quadratic forms, also at any exceptional parameter of the initial rational representation. The rank of $dW_s$ at each point is constant in time and at least one. At rank two the map taking $dW_{s_*}(v)$ to $dW_s(v)$ is a real planar similarity. Its determinant sign is continuous in $s$, nonzero and positive at $s_*$. It is multiplication by a complex scalar. At rank one the kernel is fixed, and the same complex scalar is uniquely determined by its action on any nonzero image vector. Thus at each $p$ there is a complex polynomial
$$
 b_p(s)=\frac{dW_s(v)}{dW_{s_*}(v)},\qquad b_p(s_*)=1,
$$
independent of the chosen nonzero denominator, with $dW_s=b_p(s)dW_{s_*}$ and $|b_p(s)|^2=h(s_*)/h(s)$. Fix one point and put $P=b_{p_*}\overline{b_{p_*}}$, where the bar on a polynomial conjugates its coefficients. Polynomial continuation gives $b_p\overline{b_p}=P$ for every $p$.

The polynomials $b$ with $b\bar b=P$ and $b(s_*)=1$ form a finite set. Each root of $b$ must be a root of $P$, with bounded multiplicity; the normalization fixes the remaining multiplier. Locally choose a continuous tangent field whose transverse derivative at $s_*$ is nonzero. The displayed quotient then makes every coefficient of $b_p$ continuous in $p$, even across rank changes. Connectedness forces one polynomial $b$. Integrating the two common differential identities on $M$ gives $Z_s=Z_{s_*}+a_s$ and $W_s=b(s)W_{s_*}+c_s$. In the physical field the transverse multiplier is $\lambda(s)b(s)/\lambda(s_*)$, whose modulus is one. This proves the assertion, including endpoints at which the original rational expression had an exceptional denominator.

The result applies on every nonconstant reparametrized piece of a continuous piecewise polynomial trajectory, provided each raw arc has one fixed axis and one positive perpendicular scale on that arc. The axes and scales may differ between arcs. Composing the rigid motions at their common endpoint gives a rigid motion of the original surface. A piece on which the common parameter is constant gives the same conclusion directly from its transverse metric identity.

## Consequence for the actual cubic area field

In the R938 helical cubic field, `world` builds each arc from four cubic Bernstein spatial fields and a linear interpolation of the two base positions in the same geometric parameter. All retained spatial basis functions are fixed during a trial. `AllTimeArea` takes one actual terminal material chord, holds its direction and anchor constant over that trajectory and applies the common perpendicular multiplier $1+\mathrm{gain}(\mathrm{root}(s)-1)>0$. The theorem therefore includes the exact finite-arc model regardless of the value of the finite quadrature root. The physically timed quintic clock merely traverses these same arcs. A positive material displacement after optimal rigid alignment excludes exact all-material isometry within a single such representation. The result gives no numerical $10^{-6}$ lower bound and permits approximation with increasing temporal degree or increasing knot count.

A useful limit statement has explicit extra hypotheses. Fix finitely many arcs, their degrees and the material metric on compact $M$. Suppose the raw coefficient fields along a sequence converge in $C^1(M)$, the scales converge uniformly to strictly positive functions, the axes converge on each piece, and the physical pieces join continuously. Quotienting a common translation is harmless. Uniform metric defect tending to zero passes to the limit above. Therefore the limiting material amplitude is zero, since uniform convergence of the positions modulo common translations makes each optimally registered displacement continuous (with error bounded by the two uniform position errors). A singular scale, loss of coefficient compactness, or genuine temporal refinement lies outside this limit statement.

Implementations of the two spatial operations are in [the cubic Bernstein field](../scripts/r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction.py) and [the moving-chord area field](../scripts/r938_an_entire_time_chord_axis_area_field_and_its_native_cubic_helical_motion.py). The five-update returned position is recorded in [its endpoint and full-parameter note](../notes/2026-12-01-r938-five-physical-updates-with-a-zero-unlabelled-partner-graph-bound.md).

An explicit material-arclength construction outside this finite representation is given by [the thick isometric annulus](R938-an-exact-isometric-rounded-ellipse-annulus-with-both-amplitudes-and-uniform-reach.md).
