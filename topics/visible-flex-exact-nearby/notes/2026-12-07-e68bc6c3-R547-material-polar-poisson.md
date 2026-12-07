# Whole positive-cap Poisson extensions on the two moderate doubly locked media

Use the two full scalar fields, positive metrics, and signed raw interfaces in R542 and R544. The body estimates below apply to the natural cap and its raw adjoint on these same fields. Inward time $t$ runs from each turning circle toward its pole. Write $\sigma=-1,+1$ at the south and north turns, $J=w^2$, $S=B_{\tau\tau}$, $M=B_{\tau\theta}$, $C=B_{\theta\theta}$ in the physical orthonormal frame, and let $p=v_\tau$. Set $A=-C/W^{3/2}$, $c=-\sigma M/C$. The material angular measure is $d\theta/(2\pi)$.

## The natural extension

Let $z$ be the natural Poisson extension with turning-circle value $g$. Divide it by the positive radial supersolution $f$ of R542 and use the flow $F_t$ of $c$. Denote its angular Jacobian by $J_f$. Completing the two squares in the ground-state identity leaves the longitudinal term with weight $A J_f f^2$, a nonnegative transverse term and a nonnegative zero-order term. Its end term at the genuine polar disk is nonnegative by the complete natural Robin inequality in R542. Apply this identity on the part inward from any chosen latitude, where no boundary condition is needed at the chosen latitude. The resulting signed flux gives
$$
-\int A J_f f^2 (z/f)\,\partial_t\big[(z/f)\circ F_t\big]\,d\theta/(2\pi)\ \ge 0.
$$
In this display all undifferentiated spatial quantities are composed with $F_t$. Material differentiation, including the Jacobian, gives the exact expression
$$
(\partial_t+c\partial_\theta)\log A+c_\theta
=\sigma\left[u(S/C-1)+(p/C)(2K+3F/W)\right]=L .
$$
It follows by differentiating the completed angular energy and integrating the scalar inequality that
$$
\int A(t) z(t)^2\,d\theta/(2\pi)\le
\sup A(0)\,[f(t)/f(0)]^2\,\exp\left(\int_0^t\sup_\theta L_+(s)\,ds\right)\,\|g\|_2^2 .
$$
The identity uses the actual off-shell residual $F$, as in the R547 density identity. Smooth traces suffice by density for each operator bound below.

## Complete time and angle calculation

On $0\le t\le1.25$ the enclosed exponential, root maximum, local lower bound of $A$, and $f(t)/f(0)\le\min(\exp(z_e t),1/\min f)$ give the following outward bounds.

| quantity | south | north |
|---|---:|---:|
| closed radial intervals | 660 | 4005 |
| full angular cells on each interval | 512 | 512 |
| $\sup A(0)$ | 1.550117 | .485470 |
| $\int_0^{1.25}\sup L_+$ | .000300 | .322572 |
| $\sup_t\int A z^2/\|g\|_2^2$ | 9.613757 | 12.393373 |
| $\sup_t\|z(t)\|_2/\|g\|_2$ | 6.160098 | 9.510729 |

The checker takes the union of every exact scalar panel and the directed metric panels, allows the full root bracket, and evaluates all 96 angular coefficients, the two balancing terms, and the physical angular Jacobian over closed cells. It adds the common R542 full physical two-jet envelope of the selected finite material corrections. The new negative shells vanish on the positive side. The source and short receipt are [material_positive_poisson.py](r508_physical_material_integral/material_positive_poisson.py) and [the Poisson receipt](2026-12-07-e68bc6c3-R547-material-polar-poisson-receipt.json).

## Raw adjoint and strong polar residuals

Write $M(t)$ for the cell upper envelope for the left side of the last displayed inequality per $\|g\|_2^2$. Choose a Lipschitz cutoff $\chi$ starting at zero on the turning circle, identically one beyond $t=1.25$, with derivative proportional to $1/M(t)$ on the interior cells used by the checker. The omitted endpoint cells have derivative zero. Testing the homogeneous equation with $\chi^2z$ gives
$$
\|\chi z\|_0^2=\int A(\chi')^2 z^2
\le \left(\int_\text{interior}\frac{dt}{M(t)}\right)^{-1}\|g\|_2^2 .
$$
Here $\|\cdot\|_0$ is the zero-turn natural form norm of R542/R544. The strict bounds for its square root are $1.946376$ and $1.608819$. The raw perturbation acts only on the actual cut, where $\chi=1$. For either orientation of that full perturbation, the raw minus natural extension $d$ has zero turning trace and solves the perturbed zero-turn problem. Thus
$$
\|d\|_0\le\frac{\delta}{1-\delta}\|\chi z\|_0
< (.097701,\ .060420)\,\|g\|_2
$$
at the respective ends, using the complete R544 form bounds $\delta<.047797,.036196$ including all intermediate angular orders.

Consequently a signed body measure $\mu$ supported in this collar, with values in material $L^2$, and a turning conormal mismatch $e\in L^2$ give a full boundary functional with norm at most
$$
\|e\|_2+\int\left[P_e+D_e\,L_e(t)\right]\,d\|\mu\|_{L^2}(t),
$$
where $P_e=6.160098,9.510729$, $D_e=.097701,.060420$ and $L_e(t)$ is the zero-turn evaluation bound in R547. A jump in the material conormal at an interior finite-element seam contributes its full $L^2$ norm as an atom. This last statement applies to a compact trial with the exact prescribed turning trace; a discrepancy in turning height requires a lift. These bounds control the full outgoing conormal, including its mean. The energy and Poisson calculations by themselves give no numerical bound for the strong residual of a particular physical wave.
