# A shared material covector for the full variation of the moving metric

Let $X_t:M\to\mathbb R^3$ be oriented immersions of a closed marked surface. Write $G_t$ for the induced metric, $\nabla^t$ for its Levi-Civita connection, $N_t$ for its unit normal, and $B_{ij}^t=N_t\cdot\partial_{ij}X_t$. Prescribe one material covector field $\alpha$ and one scalar normal speed $f_t$ for each physical phase. The world velocity
$$
W_t=dX_t(G_t^{-1}\alpha)+f_t N_t
$$
is defined intrinsically on the entire surface. Its exact metric derivative is
$$
\dot G_{t,ij}=(\nabla_i^t\alpha)_j+(\nabla_j^t\alpha)_i-2 B^t_{ij} f_t.
$$
For a fixed background connection $\nabla^r$, put $C_t=\nabla^t-\nabla^r$. It is a tensor, and the part of $\dot G_t$ that depends on the phase is $-2C_t\alpha-2B_t f_t$. In particular all spatial derivatives of the shared material covector cancel when one subtracts any two metric derivatives.

## A full-time descent using physical world velocities

Fix a smooth positive reference measure and a fixed positive inner product on symmetric tensors and covectors. Use any positive probability measure in time, with the notation $\langle\cdot\rangle$ for its mean. Put $E_t=G_t-\langle G\rangle$. The derivative of $\mathcal J=\int_M\langle |E_t|^2\rangle$ in the above directions satisfies
$$
\dot{\mathcal J}
=-4\int_M\left[
 \left\langle\langle C_t^*E_t\rangle,\alpha\right\rangle_r+
 \left\langle(B_t:E_t) f_t\right\rangle
 \right].
$$
Here $B:E$ uses the fixed tensor inner product, and $C^*$ uses both fixed inner products. Choosing $\alpha=\langle C_t^*E_t\rangle$ and $f_t=B_t:E_t$ gives the negative sum of their squared norms multiplied by four. The covector does not depend on the chosen background connection because $\langle E_t\rangle=0$. The same identity works with orthogonal projections of the two loads into smooth chosen control spaces, using the respective material and time measures. The use of one common covector still allows the genuine material tangent displacements to differ between phases.

A strictly negative derivative for a probability measure with full support gives a strict decrease of that whole-family quadratic variance. Positive variance can remain after a decrease. This argument requires no invertibility of a principal differential symbol. On a compact family with strict margins in the tube and both motion conditions, any prescribed continuous-in-time, spatially $C^2$ velocity gives admissible sufficiently small world displacements under the existing geometric openness estimate. Signed area, Hodge period and pointwise metric constraints on any finite displaced surface must be evaluated on that surface.

## A two-phase linear right inverse under explicit rank hypotheses

With two phases allow their covectors first to agree. At each point define the algebraic map
$$
L(\alpha,f_0,f_1)=-2(C_1-C_0)\alpha+2B_0 f_0-2B_1 f_1.
$$
This map has four input components and three symmetric-tensor output components. On an open set of surjectivity its smooth pointwise right inverse realizes every prescribed relative metric strain $S=\dot G_1-\dot G_0$. The individual common metric derivative contains $\nabla\alpha$ and costs one derivative of the load.

There is also a global construction on a closed smooth surface if the rank-defect set is finite and $B_0,B_1$ are linearly independent at each of its points. Around each defect pick a smooth nonzero contravariant symmetric tensor $A$ annihilating both forms. Choose a local covector $e$ so $A^{ij}e_j\,\partial_i$ is nonzero, and take a smaller flow box. In that box set $\alpha_0=0$ and $\alpha_1=q e$. For the scalar $q$ solve
$$
2A^{ij}e_j\,\partial_i q + 2 A^{ij}(\nabla_i^1e)_j q=A:S
$$
by ordinary integration from a transverse slice. The residual $S-[\nabla^1(qe)+\nabla^1(qe)^T]$ is annihilated by $A$, so it is a smooth linear combination of the two independent forms. This fixes both normal speeds and solves the local tensor equation. Multiply all these local velocities by smooth cutoffs equal to one on smaller neighborhoods of the defects. Their errors, including the cutoff derivative times $qe$, vanish near each defect. On the complement solve the remaining residual by the algebraic right inverse of $L$, using a common covector for this correction. It extends by zero across the smaller neighborhoods. Summing gives a global smooth two-phase response to any smooth relative strain. For fixed smooth coefficients the velocities and individual metric derivative require at most one extra derivative of the forcing in spatial $C^k$ bounds: the transport solution has the regularity of its forcing and its gradient supplies the two local normal speeds. Constants depend on the actual flow boxes and on the smallest singular values away from them.

In a common flat conformal chart $G_i=e^{2u_i}H$, put $v=d(u_1-u_0)$. Then $(C_1-C_0)\alpha=v\otimes\alpha+\alpha\otimes v-H^{-1}(v,\alpha)H$. At $v\ne0$ its two columns span the entire $H$-traceless plane. Consequently $L$ is surjective there whenever at least one $H$-trace of the two second forms is nonzero. At an exact common metric the connection-difference columns vanish identically. Uniform inverse constants along a nonlinear iteration approaching such a metric require a separate argument. The two-phase right inverse also does not supply independent right inverses for all times using the same target variation.

[Physical world-jet construction](../scripts/r940_construct_the_shared_material_covector_and_phase_normal_world_velocity_on_the_complete_thick_quartic_torus.py) and [full closed-torus descent program](../scripts/r940_take_a_complete_world_step_on_the_strictly_thick_torus_using_the_exact_cancellation_of_shared_tangential_covector_derivatives.py).
