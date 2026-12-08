# The full coarea defect bounds the worst radial metric error in a fixed Green chart

Let $u$ be a harmonic coordinate with nonzero gradient on an oriented surface annulus. Write $v$ for a conjugate coordinate in a region where it is single valued, or use its usual period when the annulus has one conjugate period. The following pointwise metric statements apply where these coordinates give the required registration. The level-set inequalities also apply to any collection of regular level arcs, without requiring closed level curves or a global conjugate.

Set $h=|\nabla u|$, and at height $t$ denote its infimum and supremum by $m(t)>0$ and $M(t)$. The induced metric is $h^{-2}(du^2+dv^2)$. Against a positive trial reference $\lambda(t)(du^2+dv^2)$, the minimum possible maximum relative eigenvalue error **on that level** is
$
       \frac{M(t)^2-m(t)^2}{M(t)^2+m(t)^2}
       =\tanh(\log(M(t)/m(t))).
$
It is attained by the arithmetic mean of the extreme values of $h^{-2}$. The minimum maximum absolute logarithmic eigenvalue is $\log(M(t)/m(t))$, attained instead by their geometric mean. This follows by balancing the errors at the two endpoints of the positive interval of conformal factors. Restrictions that lock the radial metric or fix extra material traces can raise the minimum. The conclusion concerns the specified chart.

Let $A=\int h\,dl$, $B=\int dl$, and $C=\int h^{-1}dl$ on each level. Let $I=\int(AC-B^2)\,dt$ and $W=\int AC\,dt>0$ on any specified range. The continuous Cauchy--Schwarz deficit gives
$
  \sup_t\log(M(t)/m(t))\ \ge\ 2\operatorname{artanh}\sqrt{I/W}.
$
Consequently, even allowing an independent reference scale at every level, the maximum relative error is at least $2\sqrt{I/W}/(1+I/W)$.

Indeed take the probability measure $h\,dl/A$ and let $b=1/h$, $b_-=1/M$, $b_+=1/m$. The deficit divided by $AC$ is $1-(\mathbb E b)^2/\mathbb E b^2$. The elementary bound $(b-b_-)(b-b_+)\le0$ implies $\mathbb E b^2\le (b_-+b_+)\mathbb E b-b_-b_+$. Maximizing the last quotient in the mean gives
$
    1-\frac{(\mathbb E b)^2}{\mathbb E b^2}
       \le \left(\frac{b_+-b_-}{b_++b_-}\right)^2 .
$
Integrate with weight $AC$ and invert the increasing right-hand side. The constants are attained by a suitable two-point distribution of the speeds. For complete closed levels on which $A=2\pi$, coarea also gives $W=2\pi\,\mathrm{Area}$ of that part of the annulus.

On a piecewise linear mesh each open triangle has constant $h$. It contributes to precisely the open levels between its least and largest vertex potentials. Range minima and maxima on these intervals give the exact finite speed contrast. The three stored one-sided level functions $B,A,C$ are affine between each pair of consecutive vertex potentials. Products $AC$ and $B^2$ can therefore be integrated exactly in level using the values at the two ends. The actual flux is used even when it differs from $2\pi$. Formulae for the optimal scalar speed ratio and the coarea lower bound hold verbatim for this measured collection of face speeds. Transporting the result to the smooth physical annulus requires a bound for the true harmonic gradient and metric discretization. A piecewise linear weak harmonic solution in general has no continuous piecewise linear conjugate with the same triangulation.

For two specific triangles with positive overlap of their open potential intervals and distinct speeds, the signed contrast is $D=\log|\nabla u|_{f_+}-\log|\nabla u|_{f_-}$. A physical vertex perturbation on one triangle with tangent barycentric gradients $b_i$ and $P=\nabla u$ has direct derivative at fixed nodal potential $-\sum_i (b_i\cdot P)(P\cdot\delta X_i)/|P|^2$. The nodal coefficient for $\delta u_i$ is $(b_i\cdot P)/|P|^2$. Taking the difference of these two local rows and solving the existing global adjoint equation gives the full physical derivative on the whole annulus. The pair remains active as a competing lower bound while the open intervals overlap. A change of the maximizing pair, a new overlap at a previous tied level, or a collapsed level calls for reevaluating the full finite envelope.
