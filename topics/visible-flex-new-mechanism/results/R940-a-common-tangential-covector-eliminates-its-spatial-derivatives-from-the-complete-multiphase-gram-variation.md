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

## Holding the two marked periods and total area throughout a small deformation

In the original strictly thick 75-segment family the two periods and area are already constant. Their first variations under tangential world velocities vanish by invariance under material diffeomorphisms isotopic to the identity. For a normal velocity $fN$, the area derivative is $-\int f\,\operatorname{tr}_G B\,dA$. If $u_i$ are the harmonic potentials with the two fixed periods, the first variation of their energy pairing is
$$
2\int f\left[B(\nabla u_i,\nabla u_j)
 -\tfrac12(\operatorname{tr}_G B)\langle du_i,du_j\rangle_G\right]dA .
$$
This follows by varying the two inverse metrics and the area element in the Dirichlet integral; variations of the minimizing potentials have zero pairing with harmonic forms. At each phase these three normal loads are independent. Indeed the preceding continuous period certificate supplies two independent physical affine responses before the prescribed regular spatial Möbius map. Conjugating the affine actions through that map preserves the two period responses. A third action by a spatial similarity varies area and preserves the periods. All three actions have the same invariant responses as their normal components.

Write $P_t$ for the orthogonal projection, using the fixed reference measure, off the span of the three loads (with the measure conversion $dA/dm$). Taking $f_t=P_t(B_t:E_t)$ leaves every first-order period and area unchanged and gives the negative squared norm of the projected load in the variance identity. The positive Gram of the three independent loads varies continuously on the compact time interval. For smooth enough data the projection controls have the required material regularity; for the $C^4$ spline carrier one can instead project smooth controls by the three smooth ambient generator corrections, evaluating the resulting variance derivative directly. At each phase use the continuous right inverse of the three ambient responses to define a three-dimensional parameter slice. The ordinary finite-dimensional implicit function theorem, uniformly by compactness, returns a sufficiently small physical displacement to the three original invariants. For a first-order tangent displacement its correction is $O(s^2)$ in these parameters when the invariant maps are twice differentiable in the step. The true geometric and endpoint motion reserve persists for sufficiently small $s$. This argument preserves the sign of every strict first variation along the constrained direction. An explicit certified nonzero size would additionally require quantitative bounds on this return and the perturbed tube.

## The whole Cartesian variation on the actual physical carrier

Run 48111139559 used 25 physical times and 2,187 real Fourier control coefficients in the original material registration. It solved for the shared covector and the independent normal speed from the actual first and second forms. On the training mesh the complete variance derivative was $-0.03910095989447110$ from the connection cancellation and $-0.039100959894471085$ from direct differentiation of both Cartesian tangents. The adjoint contraction differed by $3.85\times10^{-15}$ relative to one plus the tested contraction. The world velocity and its first two physical material derivatives were obtained by differentiating the dual tangent and unit normal frames through third derivatives of the original moving surface.

In a separate evaluation at 68 times with 4,331 material sites, the measured variance decreased from $0.0103068666$ to $0.0102721271$ at step $0.002$. The generalized spectrum against the arithmetic time-mean tensor changed from $[0.3711724,2.6575543]$ to $[0.3713208,2.6547347]$. The separate $111\times121$ physical check gave focal ratio $0.998071$, ball ratio $0.997139$, and signed marked motions $0.335313$ and $0.405183$ in units of the diameter cap. At step $0.006$ the measured focal and ball ratios rose to $1.003373$ and $1.001451$. The fixed reference norm in this experiment uses the original material coordinates; the harmonic registered three-Gram successor used a different fixed correspondence. All ten step sizes, including the large steps with poor geometry, are retained in the artifact. The finite step calculations above used the unprojected direction. A separate physical conjugate-affine return tests both periods and area on the changed surfaces. [Direct physical calculation](../scripts/r940_take_a_complete_world_step_on_the_strictly_thick_torus_using_the_exact_cancellation_of_shared_tangential_covector_derivatives.py), job 147636165826, artifact 16189633345, 40,955 bytes, SHA-256 `9ab676cc85a648d351c7f7e4cd4ccfe09c9818468267bec282abe4a065dde7f1`.

## A nonlinear Hodge and area return on the entire torus

The actual two signed Hodge coordinates and total area were differentiated under the three spatial components of the world velocity. For the five period-changing affine columns, the return map first undoes the fixed ambient conformal map and finally reapplies it. A sixth positive similarity controls area. This conjugation supplies precisely the five columns whose two Hodge rows previously had a uniform right inverse. Similarity has zero Hodge derivative and nonzero area derivative. Thus the three invariants give an implicit return for sufficiently small parameter changes on the compact time interval. A velocity in their joint kernel receives a correction of order two. This statement does not assign an explicit permitted interval to the numerical Newton returns.

On 60 actual times the smallest observed singular value of the three-by-six response was $.0510817$. On independent stations the derivative of the complete Gram variance before and after projection was $-.01915677$ and $-.01127464$. At step $.001$ the nonlinear return residual was below $1.56\,10^{-11}$ on the work grid and $1.69\,10^{-9}$ on an independent $85\times97$ grid. The two signed motion witnesses were $.335732$ and $.405846$ times the reference diameter cap. The sampled initial diameter was $2.659789$. The sampled focal ratio at the reference radius was $1.00007943$. The worst generalized eigenvalue against the arithmetic mean rose from $2.643258$ to $2.649308$ and the lower end fell from $.370596$ to $.369616$. Decreasing this variance therefore failed to improve the worst relative metric on this physical branch. These measurements use the original raw material labels. Run 48111937650, job 147639024768, artifact 16190048558, 34,388 bytes, SHA-256 `bfa529cbe0044c29a2ef3b27b092954c236ee3d915cad1fb3811becb6f4f876f`.

[World variations and nonlinear return](../scripts/r940_restore_the_exact_two_harmonic_periods_and_area_after_a_shared_covector_world_displacement_by_conjugated_physical_affine_generators.py) and [independent comparison on the retracted physical surfaces](../scripts/r940_project_the_measured_shared_covector_direction_to_both_periods_and_area_then_restore_the_same_constraints_nonlinearly_on_each_actual_torus.py).

## Price of a single retained direction at each material point

A different experiment used 833 Fourier coefficients for the common covector and the phase normals. At 29 work times the linear program retained each selected material site's worst time pair and one generalized eigenvector. It included 5,263 physical focal, ball, initial diameter and marked-motion rows. The linear prediction decreased the maximum logarithmic time-pair ratio by $.11192950$. The work-grid tangent residual in the three integral invariants was below $8.69\,10^{-12}$.

On the independent 76-time evaluation every tested positive step increased the maximum. At the smallest tested step $.0625$ the value went from $1.06339016$ to $1.06828390$. The sampled focal and ball ratios were $.9975860$ and $.9951654$ and the two motion witnesses exceeded $.33530$ and $.40535$ times the original diameter cap. The actual return residual stayed below $8.66\,10^{-9}$ on the independent quadrature. At step $.375$ the true sampled focal ratio rose to $1.0171943$. These trials identify the limitation of keeping only one ordered pair and one direction per site. They do not limit simultaneous matrix inequalities for multiple directions and times. Run 48113690062, job 147645245688, artifact 16192646172, 40,401 bytes, SHA-256 `23cedca4d136ea08fdcaed2bb1cb6b99ea4196fd7d52f5fc4f3cb63453bdc80d`.

[Full physical program](../scripts/r940_take_constrained_worst_spectrum_steps_from_the_strict_thick_torus_with_covector_and_normal_controls_and_nonlinear_period_area_returns.py).

## All ordered matrix inequalities on the original carrier

For a proposed ratio $R$, compare $G_i+\dot G_i\preceq R(G_j+\dot G_j)$ for every ordered pair. A largest generalized eigenvector of the difference relative to the original $G_j$ supplies the separating row. At 57 times the new update separated these matrix inequalities at 5,128 material sites. Its predicted physical tensor derivative agreed with an independent Cartesian jet to $6.7\,10^{-16}$. The previous one-direction proposal improved the worst pencil by $.000247$ at one thousandth of its length, then worsened it. The new proposal brought the maximum separated pencil below $-.0309088$, at a residual below $3.08\,10^{-12}$ in the three integral tangent constraints.

At 90 independently assessed times the $.70$ step decreased the maximum two-time logarithmic Gram ratio from $1.06053412$ to $1.04878079$. Relative to the actual arithmetic mean, the upper eigenvalue went from $2.67840663$ to $2.65910820$ and the lower went from $.36856742$ to $.36794814$. The focal and ball ratios were $.99938156$ and $.99877104$. The sampled initial diameter was $2.66464914$. The two signed witnesses exceeded $.33540145$ and $.40553033$ times the original cap. The nonlinear Hodge and area return residual was below $2.17\,10^{-15}$ on the work grid and $3.68\,10^{-8}$ on the held grid. The full step had focal and ball ratios $1.00552043$ and $1.00131217$. The continuous tube proof applies to the original input. Run 48115937726, job 147653229821, artifact 16193251815, 40,413 bytes, SHA-256 `e9d6f5fe3c2508e1400c8e30abc43b3827ee6180ceb171d6f72983f7c6181b0a`.
