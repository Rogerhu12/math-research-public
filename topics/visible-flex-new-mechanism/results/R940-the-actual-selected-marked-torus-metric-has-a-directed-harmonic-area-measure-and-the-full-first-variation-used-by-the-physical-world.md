# The normalized harmonic area measure of the actual comparison metric

The same globally defined tensor used for the two-sided physical spectrum has computable normalized harmonic moments and a computable derivative with respect to every density coefficient. The initial physical phase gives the strongest discrepancy among the 93 sampled phases. Its active mode is $(1,-1)$.

## Marked harmonic coordinates of the target

On a unit marked torus let $H$ be constant symmetric positive definite with determinant one, let $A>0$, and let $\Phi$ be a degree-one orientation-preserving diffeomorphism in the identity isotopy class. For the actual trigonometric log density $u$ used in the [complete common tensor](R940-one-analytic-marked-torus-target-improves-both-physical-spectrum-bounds-and-passes-the-entire-curvature-and-gauss-image-tests.md), set
$$
 Z=\int_{\mathbb T^2}e^{u(z)}\,dz,\qquad
 g=\Phi^*\!\left(\frac{Ae^u}{Z}H^{-1}\right).
$$
In the $z$ coordinates the energy matrix $\sqrt{\det g}\,g^{-1}$ equals $H$. Thus $dz_1,dz_2$ are the marked harmonic forms. The normalized area measure in these same harmonic coordinates is $e^u dz/Z$. A change in the global origin of the two harmonic lifts multiplies each Fourier coefficient by a unit phase. For the origin already selected by $\Phi$, the coefficients are
$$
 C_l= Z^{-1}\int_{\mathbb T^2} e^{u(z)}\exp(2\pi i l\cdot z)\,dz.
$$
Moving $A$ or $H$ at fixed $u$ preserves every $C_l$. The same holds for a change in the comparison chart $\Phi$ with the marked identification above. Physical changes in area or periods on the moving surface can still affect its own normalized area distribution.

If $u$ contains $c_k\cos(2\pi k\cdot z)+s_k\sin(2\pi k\cdot z)$, differentiation of the normalized integral gives
$$
 \partial_{c_k}C_l=\tfrac12(C_{l+k}+C_{l-k})-C_l\Re C_k,\qquad
 \partial_{s_k}C_l=(C_{l+k}-C_{l-k})/(2i)-C_l\Im C_k.
$$

## Directed integration

Take the degree-28 Taylor polynomial of $e^u$. A square trapezoidal grid with $N>28\max_k |k|_\infty+\max_l|l|_\infty$ integrates its product with each requested character exactly. No nonconstant product mode has either coordinate as a nonzero multiple of $N$. If $M$ bounds the sum of the absolute coefficients of $u$, the remaining exponential tail is at most
$$
 \frac{M^{29}}{29!}\frac1{1-M/30}.
$$
The sum of the grid and integral errors from this tail is at most twice that bound. Evaluate the actual exponential on the grid with directed arithmetic, including sine, cosine, the normalization, and each covariance product.

For this target, $N=150$, $M<2.344640$, and the combined tail error is below $1.33\cdot10^{-20}$. The 280 needed frequencies give
$$
  1.125703308546365 < Z < 1.125703308546407 .
$$
All forty target moments have real and imaginary interval widths below $3.20\cdot10^{-14}$. All $40\times120$ complex density derivatives have component widths below $3.33\cdot10^{-14}$. A separate midpoint finite difference on a $161^2$ grid agreed to $1.43\cdot10^{-10}$ in the tested direction.

## Comparison with the 93 measured physical harmonic images

For a physical Fourier vector $M$ on a marked torus and the actual target $C$, define the finite comparison
$$
 \inf_{b\in\mathbb T^2}\max_l
  \frac{|e^{2\pi i l\cdot b}M_l-C_l|}{s_l}
$$
using the positive weights $s_l$ saved with the physical data. Every modulus difference divided by $s_l$ is a lower bound, independent of $b$. For $i+j=h$, the product $M_iM_j\overline{M_h}$ is also translation-invariant. Telescoping the three factors gives another lower bound after dividing the product discrepancy by a weighted sum of two-factor moduli. Save the strongest of the six possible telescoping orders. Upper values in the calculation come from evaluated real translations on the torus.

For the recorded physical moment samples, the largest phasewise lower value was $0.0016960954100$ and the largest constructed upper was $0.0016960957569$. Both occurred at initial time. The lower witness used the difference of moduli at $(1,-1)$. The physical coefficients in this comparison came from the finite harmonic solve on the complete physical torus. Only the analytic target and its derivative carry the interval integration certificate above. The numerical comparison does not assert a continuum lower bound on the moving physical surface or on its metric error.

This comparison uses the actual chosen metric. The previously reported explicit positive mixture, with 93-time upper $0.00105826637$, was another measure selected to compare the physical phases among themselves.

[Directed target Fourier integral, covariance and physical comparison](../scripts/r940_certify_the_actual_marked_fourier_moments_and_density_jacobian_of_the_same_analytic_comparison_metric_used_in_the_complete_torus_cones.py), blob `a8d6092d80b23f1abfaaca265984a15181715778`, trigger `0397d172dc3bcdb3a9ff522e55873014ffa50a77`, run `48196794653`, job `147938581376`, artifact `16234747693`, 225,313 bytes, SHA-256 `680366066370ff2e24b702dd7c22baf78eff2caf590fca31e125b1186ae924c6`.

## The complete physical response and its positive material atlas

Across 93 measured phases, 40 Fourier modes and 14 neighboring time-local spatial fields per interval, the physical response contains 52,080 measured complex derivatives. On all 5922 previously evaluated complex entries the discrepancy was below $1.60\cdot10^{-15}$. This supplies the actual world derivatives for all forty components of the chosen target's area measure. [Physical Hodge response](../scripts/r940_measure_the_complete_harmonic_area_response_of_all_119_actual_shape_fields_to_the_intrinsic_comparison_measure_on_the_returned_torus.py), run `48196803516`, job `147938611443`, artifact `16233878107`, 982740 bytes, SHA-256 `11296ff7e0e40192e563b7a75693e528607c608f4c1dbda09ccf9e6d4265cff0`.

An independent periodic bicubic chart interpolates the actual two computed harmonic lifts on $77\times89$ sites at these 93 phases. The full displacement passed the directed determinant test. Each spatial partial is bounded by the convex hull of adjacent integer coefficient differences. Taking hulls across neighbors in time also covers every intermediate smoothstep coefficient. The resulting global Jacobian lower bound is $4492091925308928/4503599627370496>0.99744$. The maps have the identity periods, hence they are global diffeomorphisms. The largest measured interpolation discrepancy at the harmonic nodes was $1.09\cdot10^{-7}$. This last number is a comparison to the discrete harmonic solves.

With each phase translated to reduce the spectral error, the maximum finite error against the same analytic metric reached $0.39517449$ on $93\times2793$ sites. At that terminal translation one signed motion witness is only $0.07030833D$. A separate terminal translation $(0.8125,0.9375)$ realizes measured signed witnesses $0.38702274D$ and $0.38957647D$. The spectral estimate at the freely fitted translation and the large motion at the latter translation require separate evaluation before they can be attributed to one registration. [Positive chart and both motion tests](../scripts/r940_register_the_actual_returned_torus_directly_by_its_sampled_harmonic_coordinates_and_certify_the_full_time_bicubic_material_inverse.py), run `48197066192`, job `147939514473`, artifact `16234644084`, 11278098 bytes, SHA-256 `75d5fcebf6527a27569ae346e2329070a90c255939d5db94596df36a8f4a06ab`.

## Registering the complete physical torus at the same time as the signed displacement

For the B93 body, optimizing the harmonic material origins with both signs of the terminal orthogonal Procrustes witness retained gave a finite maximum relative Gram error of $0.51680319$. The value $0.39517449$ above belonged to the earlier translation choice. A separate recomposition of both complete two-jets at 2,468 identical comparison labels in each of 93 phases agreed to $1.14\,10^{-13}$ on this grid. At these fixed origins the pointwise principal-value intervals, together with the discrete area constraint, give a sharp lower bound $0.46011231772$ over all scalar area densities multiplying the fixed normalized conformal tensor. A feasible density realizes $0.46011231773$ on the same table. This bound does not constrain a new physical field or a new material chart. The largest observed single-phase residual anisotropy in its harmonic coordinates was $0.000137638$. [Positive material registration](../scripts/r940_register_the_actual_returned_torus_directly_by_its_sampled_harmonic_coordinates_and_certify_the_full_time_bicubic_material_inverse.py), run `48198060460`, job `147942938555`, artifact `16234423242`. The independent all-phase evaluation is run `48198820712`, job `147945517247`, artifact `16235092515`.

A separate endpoint computation tried all 9,200 cyclic shifts on a $92\times100$ torus grid. The smallest observed two-time lower bound among these shifts was $0.14755173$. At zero relative terminal translation the measured two-time lower bound was $0.40962907$. Adaptive positive weights on actual material marks at that same translation gave signed endpoint bounds $0.30128975D$ and $0.46132942D$. These measured figures use the endpoint lattice. A claim about arbitrary continuous translations would require extending the lower bound between lattice points. The $3/8$ body's inverse and physical coefficients are different. [Endpoint witness and translation exchange](../scripts/r940_exchange_every_endpoint_translation_between_the_two_actual_torus_metrics_against_all_registered_motion_labels_with_free_positive_weights.py), run `48200506103`, job `147951322392`, artifact `16237030175`.
