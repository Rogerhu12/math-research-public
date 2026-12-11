# Swept material reflections force a radial comparison and the endpoint swap tests every common tensor

**Finite relative error and exact limit.** On the fixed meridian-angle domain let $g_t$ denote the physical pullback. The two poles are included using the regular polar charts. Assume each $g_t$ has at least one material reflection symmetry of the form
\[
 R_\alpha(s,\phi)=(s,2\alpha-\phi),
\]
and that the union of these reflection symmetries over the family contains every such $R_\alpha$ modulo $\pi$. The meridional coordinate $s$ is the same on the material domain at all clocks. These assumptions are on the actual registered maps, independent of the comparison tensor.

They hold for the reflected horizontal-support construction with even support and area fields, odd angle correction, and quarter-period shift $\phi\mapsto\phi+\pi t/2$. Indeed reflection of the physical normal angle about $0$ and $\pi/2$ preserves the support and area fields. It induces the corresponding angle reflections on $\Theta$ by oddness and periodicity. In material coordinates their axes are $-\pi t/2$ and $\pi/2-\pi t/2$, covering the full range modulo $\pi$. The regular polar extension commutes with reflection.

## An arbitrary successful tensor implies a radial one with controlled loss

Suppose
\[
 (1-\epsilon)g\le g_t\le(1+\epsilon)g,\qquad 0\le\epsilon<1,
\]
and define $K=(1+\epsilon)/(1-\epsilon)$. Any two physical tensors are within factors $K^{-1},K$. For a reflection $R$, choose a clock $s$ for which $R^*g_s=g_s$. Pulling the common comparison at that clock back by $R$ gives
\[
 \frac{1-\epsilon}{K} R^*g
 \ \le g_t\le\
 K(1+\epsilon) R^*g
\]
at every clock $t$. Now fix $t$ and a reflection $S$ preserving $g_t$. Pull the displayed inequality back by $S$. Since $R\circ S$ ranges over all material rotations, the same inequality holds for every group element in $O(2)$. Averaging over normalized Haar measure gives the invariant metric
\[
 \bar g=\int_{O(2)}T^*g\,dT,\qquad
 \frac{(1-\epsilon)^2}{1+\epsilon}\bar g\le g_t
 \le\frac{(1+\epsilon)^2}{1-\epsilon}\bar g .
\]
The centered relative error is at most $(3\epsilon+\epsilon^2)/(1-\epsilon)$. For $\epsilon=10^{-6}$ this is below $3.000005\cdot10^{-6}$. The averaging uses the actual smooth domain action, so it also defines a positive tensor at the poles. In a punctured chart rotations remove angular dependence and a reflection removes the mixed term. Where the coordinates have the needed regularity one can reparametrize the meridional variable by arclength and then by area to obtain the common radial form.

At exact equality the original metric $g$ is already invariant under all reflections, hence under their products. The same conclusion holds if a fixed $g$ is approximated with errors tending to zero by families with the same swept action. This last conclusion follows directly by passing to the limit in the inequality for each reflection, even when its realizing clock or family varies along the approximating sequence.

This reduction is specific to the stated material mirrors. It does not apply to general non-reflection-symmetric caps or to arbitrary time-dependent register changes which do not preserve those mirrors. It also does not identify an intrinsic rotation with a rigid motion of the image.

## Stronger endpoint test without an averaging loss

For any rectifiable material arc $c$, the comparison inequality gives lengths in the interval
\[
 \sqrt{1-\epsilon}\,L_g(c)\le L_{g_t}(c)\le
 \sqrt{1+\epsilon}\,L_g(c).
\]
Hence two clocks with lengths $a,b$ on this same arc require
\[
 \boxed{\epsilon\ge |a^2-b^2|/(a^2+b^2).}
\]
The conclusion uses neither interior clocks nor a prescribed radial comparison. It permits completely different speed distributions along the common arc.

In the actual quarter-turn construction, the material arc $\phi=0$ runs along the long physical mirror at time zero and the short physical mirror at time one. The arc $\phi=\pi/2$ runs along the short physical mirror at time zero and the long physical mirror at time one. Thus the two pairs to test are
\[
 (L_p(0),L_q(1)),\qquad (L_q(0),L_p(1)).
\]
This paired test only requires these endpoint images of the fixed material arcs, even when the intermediate clocks break both reflection symmetries. In particular an arbitrary choice of common tensor and longitudinal speed cannot remove a mismatch of the paired lengths.

The [physical length formulas and their four-variable correction](./R940-two-actual-mirror-meridians-force-outward-travel-and-a-negative-tilt-on-the-short-axis.md) give the measured integrals and new coefficients. The older coefficients and the corrected coefficients define distinct physical inputs and must be tested separately.
