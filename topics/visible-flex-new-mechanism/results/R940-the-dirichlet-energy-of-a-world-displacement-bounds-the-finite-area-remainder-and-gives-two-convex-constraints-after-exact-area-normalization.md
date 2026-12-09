# A finite displacement estimate for the true area-normalized metric

Let $F$ be a regular $C^1$ immersion of a compact surface with metric $g_F$, and let $V$ be a $C^1$ Cartesian displacement. Write $A=A(F)$ and set
$$
\ell(V)=DA_F[V],\qquad E(V)=\tfrac12\int_M |dV|_{g_F}^2\,dA_F .
$$
For the parametrized area, including multiplicity, the following estimate holds for every finite displacement:
$$
 A+\ell(V)-E(V)\ \le\ A(F+V)\ \le\ A+\ell(V)+E(V).
$$

At a point take an oriented orthonormal frame of the original tangent plane, with image vectors $e_1,e_2$, unit normal $N$, and displacement derivatives $v_1,v_2$. The area derivative is $e_1\cdot v_1+e_2\cdot v_2$ per unit original area. The new cross-product norm is bounded above by $(|e_1+v_1|^2+|e_2+v_2|^2)/2$. For the lower bound project that cross product onto $N$. The constant and linear terms agree with the upper bound; the remaining signed term $N\cdot(v_1\times v_2)$ is at least $-(|v_1|^2+|v_2|^2)/2$. Integration proves both inequalities, without an invertibility assumption on a trial map.

For a finite-dimensional linear trial $V$ and any fixed initial area $A_*>0$, consider the real physical map $Y=\sqrt{A_*/A(F+V)}\,(F+V)$. Denote the two raw tangent rows by $T$, their changes by $D$, and let $H$ be one positive fixed comparison metric. Put $a_\pm=A+\ell(V)\pm E(V)$ and $L=TT^T+DT^T+TD^T$. A sufficient pair of finite conditions for the complete relative metric bound is
$$
 a_->0,\qquad A_*L\succeq(1-\varepsilon)a_+H,\qquad
 A_*(T+D)(T+D)^T\preceq(1+\varepsilon)a_-H .
$$
Indeed the raw Gram exceeds $L$ by $DD^T$. The denominators on the right of the true lower and upper constraints can respectively be replaced by $a_+$ and $a_-$. Both displayed regions are convex in the displacement coefficients at fixed $H$ and $0\le\varepsilon<1$: $E$ is a positive semidefinite quadratic form, the upper raw Gram is matrix-convex, and $L$ is affine. Multiple physical phases can use independent linear trial spaces while sharing $H$. Holding a world fixed gives the ordinary two linear inequalities for the next common metric. Varying $H$ in the displayed shape step introduces products with $a_\pm$ and requires additional bounds.

[The current equal-area torus](R940-complete-endpoint-areas-quantify-the-global-metric-error-of-the-full-step-harmonic-world-and-determine-a-new-equal-area-torus.md) has actual interior curvature and chord violations. This estimate supplies a finite model for moving its world while retaining the exact area definition. Curvature, distant contacts, motion, and uniform positivity of any newly chosen comparison remain separate obligations. A numerical evaluation of the two integrals on a working grid supplies numerical constraints; a whole-surface certificate also requires directed integration and coverage of all material points.

## Actual scale debt away from the two failed supports

Keep the true initial area and diameter of the [equal-area torus](R940-complete-endpoint-areas-quantify-the-global-metric-error-of-the-full-step-harmonic-world-and-determine-a-new-equal-area-torus.md). At interval 15 its initial-diameter-scaled normal curvature exceeds $1.02475293216$. Any raw change preserving that material two-jet, followed by exact area normalization, multiplies this number by $\sqrt{A_{\rm new}/A_{\rm old}}$. Meeting the tube at that point alone therefore forces
$$
 1-A_{\rm new}/A_{\rm old} > 1-(1.02475293216)^{-2}>0.04772658.
$$
For a displacement with zero first area variation and the same two-jet, the inequality above forces $E(V)/A_{\rm old}>0.04772658$. At interval 318, preserving the first foot position and tangent plane and the second foot position preserves the raw signed chord ratio in absolute value. The corresponding area loss must exceed $1-(1.00396052916)^{-2}>0.00787424$. Equivalently, keeping the actual raw area fixed forces at least 2.415502 percent reduction in the tested raw normal curvature at the first site, and 0.394490 percent reduction in the tested signed chord at the second. These conditions motivate using material supports at the actual failure locations in the [physical response calculation](../scripts/r940_repair_directed_time_blend_contact_witnesses_on_the_actual_equal_area_world_torus_with_local_normal_controls_and_one_shared_metric.py).
