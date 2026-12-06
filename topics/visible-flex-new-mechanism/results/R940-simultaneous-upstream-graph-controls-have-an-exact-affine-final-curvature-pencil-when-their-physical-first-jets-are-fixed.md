# Finite curvature changes through several overlapping physical graphs

Consider the composition of a fixed initial immersion with a finite sequence of spatial maps. Among these maps choose any number of stages of the form
$$
\Phi_i(X)=X+e_iP_i(z_i,y_i)q_i(s_i),
$$
where $(z_i,y_i,s_i)$ are affine coordinates in an orthonormal frame with last axis $e_i$. Other stages are fixed $C^2$ maps on the actual spatial input. At any chosen material point $p$ use the original physical position immediately before stage $i$ to evaluate the transverse pair $(z_i,y_i)$. Impose the three linear conditions
$$
\delta P_i=\partial_z\delta P_i=\partial_y\delta P_i=0
$$
at each such pair. For a point strictly outside the common support every perturbation jet vanishes there. The coefficients of the original spline net are the unknowns. Different stages may have overlapping supports.

At each selected point the position and full ambient first derivative of every changed stage stay fixed. Induction along the composition gives the same final material position, two tangents, oriented unit normal $N$, and first fundamental form $G$. Let $T_{ia}$ be the incoming material tangents and write $\pi_i(X)=(z_i,y_i)$. Denote the original suffix after $\Phi_i$ by $\Psi_i$ and the original output of this step by $Y_i$. With $\mathrm{II}_{ab}=-N\cdot X_{ab}$ one has the finite formula
$$
\Delta\mathrm{II}_{ab}
=-\sum_i \bigl(N\cdot D\Psi_i(Y_i)e_i\bigr)\,q_i(s_i)\,
D^2\delta P_i[d\pi_i(T_{ia}),\,d\pi_i(T_{ib})].
$$

Indeed a position and ambient first-jet preserving change contributes $e_i q_iD^2\delta P_i[d\pi_i(T_{ia}),d\pi_i(T_{ib})]$ to the current second derivative. The original full spatial differential transports all earlier second-derivative changes. The additive recurrence gives the displayed sum. Fixing the two tangent derivatives alone leaves the normal derivative free and can multiply an earlier change of the normal acceleration.

Consequently both matrices $B G+\mathrm{II}+\Delta\mathrm{II}$ and $B G-\mathrm{II}-\Delta\mathrm{II}$ are affine in the original graph controls at every selected material point. Their positive semidefiniteness gives the exact finite bound $|\kappa_i|\le B$ there. If both ends of a prescribed ordered ball are among the selected points, the complete ordered ball expression is unchanged for either sign. The unchanged hard-clearance guards and positive line-speed conditions can be checked on the full new coefficient net. Bending, marked metric, area and contact at other material points require independent tests.

The suffix vector $D\Psi_i(Y_i)e_i$ can be measured by propagating a single physical tangent. When full spatial derivatives are needed, apply the same physical map to the three affine parameter planes with tangent pairs $(e_1,e_2)$, $(e_1,e_3)$ and $(e_2,e_3)$. Their three first- and six symmetric second-derivative entries determine the complete spatial two-jet, with common entries available for checking the calculation. Two planes cannot determine an arbitrary Hessian. If their normals are $n_1,n_2$, the nonzero quadratic $(n_1\cdot X)(n_2\cdot X)$ vanishes on both translated-to-origin planes. The argument applies to a function of the physical point and fails for a material relabel unless the relabel is explicitly preserved.

The [joint original-control kernel](../scripts/r940_form_exact_curvature_pencils_for_simultaneous_changes_of_inherited_spindle_controls_at_preserved_physical_material_one_jets.py), blob d486ac0c34ea5290669d3721a124068f4e10162b, checks the propagated suffix vector against the three-plane reconstruction. It also checks a finite numerical proposal by directly replaying both principal curvatures and the changed control nets. Numerical nullspace arithmetic and sampled points require separate residual and coverage checks.
