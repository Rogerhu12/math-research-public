# Physical area and marked periods after five physical updates

This input is the entire five-step physical torus in run 47988865327, artifact 16137275101, with the saved motion on $0\le h\le .7$. Both ambient maps act on the tube before any new re-registration. The all-time focal proof for the earlier repaired torus applies to its own image. A new physical area and two marked periods can be read independently of the registration chosen for the five-step images.

## Physical area

Write $T(\alpha)$ for the moving unit tangent, with the original octant angle $\alpha\in[0,\pi/4]$ and original arclength speed $v=S|w_0(\alpha)|$. Use the smooth frame normal to $T$ on each octant to sweep a complete unit circle $n(\alpha,u)$. Since the original tube is regular, its positive scalar area density is $v-\partial_\alpha T\cdot n$. Integrating the second term over the complete normal circle gives zero. Its initial unclipped area is therefore $2\pi L$.

At fixed time, the first physical layer is $\lambda(I+V_1)$ and the second is $I+V_2$. Here $D_i=DV_i$ is evaluated at its own true input, including the physical first-layer centers for the second map. Define

\[
n+z=\operatorname{cof}(I+D_2)\operatorname{cof}(I+D_1)n,\qquad
b=2n\cdot z+|z|^2.
\]

The physical area is $\lambda^2$ times $2\pi L$ plus the integral, inside the same factor, of

\[
(v-\partial_\alpha T\cdot n)\frac{b}{1+\sqrt{1+b}} .
\]

This difference form avoids loss of precision from reintegrating the entire undisturbed tube. For a rectangular cell with sides $d\alpha,du$, its mean integrand belongs to the midpoint value plus an interval enclosing $(d\alpha)^2 f_{\alpha\alpha}/24+(du)^2 f_{uu}/24$. The two one-dimensional midpoint formulas can be applied successively. Each derivative enclosure covers its entire rectangle. The old $\alpha$ and moving spherical angle $\beta$ satisfy $r_h(\beta)\beta'=\gamma r_0(\alpha)$ with $r=|w\times w'|/|w|^2$ and the fixed-time ratio $\gamma$ of full turns. Two further differentiations provide $\beta'',\beta'''$. They give three tangent derivatives and two derivatives of the scalar area density. Integer sums with directed rounding enclose the integrated remainder.

If every true Gram of a closed surface is within relative error $\epsilon$ of one positive metric, its true area lies between $(1-\epsilon)A_g$ and $(1+\epsilon)A_g$. Thus $(A_{\max}-A_{\min})/(A_{\max}+A_{\min})$ is a lower bound for every material re-registration of these same images. A new family $\widehat Y_h=\sqrt{A(0)/A(h)}Y_h$ has exactly constant area. This defines a smooth, positive scale from the physical surface integral at every time. Reach and all Euclidean chord lengths at time $h$ are multiplied by that scale. Initial diameter, terminal diameter, and both original marked chords must be evaluated on the new physical family.

## Marked harmonic periods

Fix a basis of the first integral cohomology of the torus. The true energy Gram $H$ of its harmonic representatives has determinant one. Indeed, the Hodge star is a complex structure on the harmonic forms compatible with their oriented intersection form, which is unimodular in the chosen basis. For any pair of smooth closed test forms with these same periods, Dirichlet minimization gives $H\preceq E$ for their energy Gram. Inversion and conjugation by the integral quarter turn then give $E/\det E\preceq H\preceq E$. A family of continuous material diffeomorphisms has constant action on integral cohomology. These energy bounds can therefore be compared at different times in a single basis. In dimension two the energy integrand of an $\epsilon$-relative metric lies between the factors $\sqrt{(1-\epsilon)/(1+\epsilon)}$ and its reciprocal times the common energy integrand. Harmonic minimization preserves this bound. For a two-time period ratio $K>1$ certified with the preceding sandwich, every registration incurs error at least $(K-1)/(K+1)$.

The periodic spectral solves retain both unit-period closed trial forms and re-evaluate their derivatives on a larger grid. Their numerical energies are diagnostic until an outward physical integral encloses the full trial energy. The directed area job is separate and uses the physical density with its remainder. A constant physical scaling preserves $H$ exactly in dimension two, so the period test applies to the area-normalized family as well.

* [Directed physical area source](../scripts/r940_certify_the_physical_area_change_of_the_five_step_torus_before_any_material_registration.py)
* [Actual marked period and rescaled whole image source](../scripts/r940_price_the_intrinsic_periods_and_normalize_the_area_of_the_five_step_torus_before_relabeling_it.py)
* [Five accepted changes to the physical image](2026-12-08-five-accepted-local-world-updates-lower-the-registered-torus-metric-error-while-retaining-sampled-rolling-clearances.md)

## A material map on the complete physical images

Both computed harmonic coordinate functions give an initial displacement by matching their lifted two-component values to the initial torus. Periodic cubic spline interpolation and explicitly rounded rational controls turn this proposal into a new material map. The map subtracts a constant and one cosine cardinal function to keep both original macroscopic material witnesses fixed at every time. Between stored fields the coefficients use the increasing quintic smoothstep. The resulting registration is $x\mapsto x+\alpha d_h(x)$ in the unit-period coordinates. The accepted amplitude is dyadic; the implementation certifies $\alpha^2 B^2<.81$ with rational arithmetic, where $B$ bounds $\|Dd_h\|\!_{\rm op}$ over all periods and times. The bound uses the convex hull of neighboring spline control differences, an exact interpolation at both labels, and $\pi<22/7$. The periodic lift then gives a genuine global diffeomorphism by contraction. Every map tested this way preserves the physical images and the two original material witnesses exactly. The relative Gram residual uses the actual transformed first derivatives at shifted material points. Second derivatives include both the world Hessian and the material acceleration. The new geometric family obtained by equalizing the total area is priced separately from the material map on the five unchanged images.

* [Two-period material map with the global differential bound](../scripts/r940_register_the_five_step_torus_by_its_two_harmonic_coordinates_with_two_exactly_fixed_material_points.py)
* [Independent sharp focal test through both complete physical layers](../scripts/r940_check_both_curvature_forms_of_the_new_five_step_torus_through_its_two_composed_ambient_maps.py)

## The common area form with two original marks

For the area-normalized physical images, write $\rho_h(x,y)>0$ for the unit-mass area density in the original full unit-period coordinates. Put $m_h(x)=\int_0^1\rho_h(x,y)\,dy$, $M_h(x)=\int_0^x m_h(s)\,ds$ and $C_h(x,y)=\int_0^y\rho_h(x,s)\,ds/m_h(x)$. The triangular map

\[
 \Phi_h(x,y)=\left(M_h(x), C_h(x,y)+\frac{1-\cos(2\pi(x-1/8))}{4}\right)
\]

has positive Jacobian $\rho_h$ and a global torus inverse. Its second coordinate at the two original material witnesses is always zero and one half respectively. Let their first-coordinate changes be $a_h=M_h(1/8)-M_0(1/8)$ and $b_h=M_h(5/8)-M_0(5/8)$. The unit-Jacobian shear

\[
 S_h(v,w)=\left(v+b_h+(a_h-b_h)\frac{1+\cos(2\pi w)}2,w\right)
\]

takes both initial witness coordinates to their true current coordinates in the uniform area chart. Therefore $\Psi_h=\Phi_h^{-1}S_h\Phi_0$ fixes both original material points exactly. The complete physical map $\widehat Y_h\circ\Psi_h$ has precisely the initial area form at every material point and time. The shear works at arbitrary amplitude; positivity of the true density supplies the two scalar monotone inverses. The formulas only use prescribed material data and are smooth in both variables. A fixed small determinant residual under numerical quadrature is unnecessary for the analytic identity itself. Its two remaining independent relative Gram components need separate evaluation and refinement.

The numerical driver recovers positive periodic cubic spline density controls from true world derivatives at two spatial resolutions. It evaluates both scalar antiderivatives, both monotone inverses and all Hessians from these fitted controls. Each finite density map has exact positive Jacobian relative to its own fitted density. Comparison to the directly differentiated world field at independent points measures the error against the true density. The saved coefficients interpolate with nonnegative quintic time weights and define complete continuous material maps at intermediate times. An exact-density version uses the original surface integral at every time as above.

* [True full-area construction, derivatives, and two spatial refinements](../scripts/r940_transport_the_entire_true_torus_area_with_two_fixed_material_witnesses_and_measure_the_remaining_strain.py)
