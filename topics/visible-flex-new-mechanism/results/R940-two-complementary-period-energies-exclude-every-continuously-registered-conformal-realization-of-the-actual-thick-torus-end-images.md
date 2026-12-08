# Two complementary harmonic periods on the actual B1 end images

On the original [continuously thick large-motion B1 movie](R940-a-complete-repaired-initial-torus-has-a-strict-rolling-tube-and-its-least-continuous-time-similarity-preserves-both-terminal-displacements.md), **every continuous material registration and every positive conformal multiplier of each phase leave a common-metric error greater than 541.5360 ppm**. The bound applies to both endpoints alone. All pointwise conformal changes of their induced metrics have the same marked period matrices. In particular time-dependent Euclidean similarities and ambient Möbius maps with no pole on the surface preserve this obstruction. This also covers all sufficiently small $C^1$ perturbations of the two end embeddings with a slightly smaller margin, by uniform ellipticity and the variational period bounds. It applies to sufficiently small surgeries in the [two-flat-disk construction](R940-two-moving-displacement-witnesses-of-a-strictly-thick-torus-can-carry-open-flat-material-disks-of-one-metric-throughout-the-movie.md), whose two positive-width material patches remain exactly isometric through time.

Use the two period-one raw material coordinates. The torus maps in the B1 movie lift to the identity plus a periodic function (and a translation). Any continuous family of other registrations induces one constant integer identification of cohomology for both time endpoints. After one joint choice of periods it suffices to work in the original basis. For any common relative spectral tolerance $\epsilon$, the harmonic energy $E_t(\eta)$ of a fixed marked one-form class satisfies
$$
 \frac{E_1(\eta)}{E_0(\eta)}\le\frac{1+\epsilon}{1-\epsilon}.
$$
This follows by comparing each phase's conductivity $\sqrt{\det G}\,G^{-1}$ with that of the common metric before minimizing. Its relative eigenvalues lie between $\sqrt{(1-\epsilon)/(1+\epsilon)}$ and its reciprocal. In two dimensions any positive scalar multiplier cancels. Let $U_0$ be the energy of a closed trial form of periods $(1,0)$ at the initial endpoint and $U_1$ that of a form of periods $(0,1)$ at the terminal endpoint. The integral of the wedge of any two representatives of these complementary classes is one. Cauchy–Schwarz applied on the terminal surface gives $E_1(1,0)\ge1/U_1$, while $E_0(1,0)\le U_0$. It follows that
$$
 \epsilon\ge\frac{1-U_0U_1}{1+U_0U_1}.
$$
Two concrete strictly outward energy sums are
$$
 U_0<175722004325/10^{12},\qquad U_1<5684646711703/10^{12}.
$$
The resulting rational lower bound is $1082485940028405884525/1998917514059971594115475$.

## Whole integrals

Each of the two trial primitives is its exact affine period coordinate plus a cyclic biquintic spline with controls rounded to the nearest $2^{-38}$. The controls come from the 60-by-32 returned trial. The material map and all three genuine ambient Gaussian layers act on the rational B1 body. This uses the actual end images, with all normalization factors inside the maps. The final uniform similarity cancels in the conductivity.

The common refinement has 144 by 32 rectangles at each endpoint. Exact cardinal-spline-to-Bernstein conversion and rational restriction put the original XYZ and trial on each same rectangle. A single outward quantization includes all true coefficients. In local coordinates the energy density is
$$
 \frac{|\alpha_v X_u-\alpha_u X_v|^2}{|X_u\times X_v|}.
$$
A local power expansion, transported through all the Gaussian maps on a complex bidisc of radii three times the two real half-widths, bounds the holomorphic integrand by $M$. The disc enclosing the bilinear square of the complex normal stays in the right half-plane, so the positive real area square root extends. For one coordinate the degree-15 Taylor remainder is at most $M3^{-16}/(1-1/3)$. Positivity and degree-15 exactness of the eight-point Gauss rule give the total error bound $6M/3^{16}$ for the tensor rule on the normalized patch. The eight Legendre roots are bracketed separately with exact endpoint sign tests. The weights are enclosed by the Legendre derivative identity. Separate real interval evaluation covers every quadrature node.

The cover has 69691 accepted leaves and 4460224 actual Gauss nodes across both endpoints, with maximum depth five and zero unresolved patches. The trial itself was computed in run 48122268991, job 147675755614, artifact 16194593362, 89920 B, SHA-256 `a3d3b03c363291fcf96faab02ad076f236a32c271b1942fe5044b5268a288c6d`. A training/held conductivity length mismatch stopped the first trial run before its first energy result; the corrected driver checks both lengths. The independent enclosure is run 48123737017, trigger `28388d9382ed346de3b9957515db45b0cf47327b`. Native sources are [trial](../scripts/r940_resolve_both_marked_harmonic_periods_on_the_two_actual_end_images_of_the_continuously_thick_corrected_torus.py), [exact common knot conversion](../scripts/r940_bound_the_two_complementary_period_energies_of_the_corrected_thick_torus_by_holomorphic_patch_quadrature.py) and [complex and real interval integration](../scripts/r940_bound_the_two_complementary_period_energies_of_the_corrected_thick_torus_by_holomorphic_patch_quadrature.cpp).

| endpoint | part | job | artifact | bytes | SHA-256 | energy upper times $10^{12}$ |
|---|---:|---:|---:|---:|---|---:|
| 0 | 0 | 147681015102 | 16195844651 | 292 | `9b7268e5749439ef654f68ef3070c8e24f1c7a651b28edaec8661e635d544551` | 46064067155 |
| 0 | 1 | 147681014887 | 16196841338 | 292 | `27d8b7f2b078ea1c67d09ac7cf3c7177fa9984d9755f9211ce869f8c4adb9ae4` | 41861256514 |
| 0 | 2 | 147681014722 | 16197490848 | 293 | `022f1335acadb28ac9aa448276eafa65edec2b594c0e96e779cdf8537f73791e` | 46043009844 |
| 0 | 3 | 147681014132 | 16194953584 | 293 | `1015564023047b91593a42da7f3e04cc56bd20bf7d04e779dcefa76435609a7f` | 41753670812 |
| 1 | 0 | 147681014750 | 16195612726 | 295 | `9d137ace5bd72ac96496898bf81a8c1c0a111ead54156d026f9507bac7b345e4` | 1480541387864 |
| 1 | 1 | 147681014688 | 16196588113 | 293 | `ec5aaa355b6061032e6ef19f5b750b984fb9cfd6d913703628209457de8a2776` | 1364047080161 |
| 1 | 2 | 147681014800 | 16194664672 | 294 | `98e6e570c6f3d21bb371bf3e4f85a3da204666003aae7e237d7b90dc2f0c5877` | 1480103391623 |
| 1 | 3 | 147681014641 | 16196042107 | 294 | `fd4cf54652f2405a36ecd9ca6cb4936468c15468285ecd0c9994151e397824d6` | 1359954852055 |

## Geometric continuation beyond the separated conformal classes

To alter the actual conformal class, one available physical change is a continuous spatial affinity $A_t$ with $A_0=I$. Multiplying it by
$$
 \gamma_t=\max\{1,\sigma_{\max}(A_t)/\sigma_{\min}(A_t)^2,1/\sigma_{\min}(A_t)\}
$$
keeps the reach lower bound of every B1 phase. In the two-point reach formula, the chord grows by at least $\sigma_{\min}$ and distance to the transported tangent plane grows by at most $\sigma_{\max}$. The terminal marked chord and image diameter do not shrink, preserving the previously proved terminal lower bounds; the initial diameter is unchanged. Further constraints on the new physical shape are needed to match the two periods, the area and the full conformal density. This theorem concerns the original B1 endpoint conformal classes. It leaves such physically changed movies open.

## First actual spatially nonconformal continuation

The two period responses of a symmetric infinitesimal ambient affinity $B$ are evaluated with the two harmonic trial gradients $w_i$ in the world tangent plane. For the exact minimizing forms, the envelope derivative is
$$
 \dot H_{ij}=\int [(\operatorname{tr}B - n^T B n)w_i\cdot w_j-2 w_i\cdot B w_j]dA.
$$
Five trace-free symmetric world directions control two marked conformal parameters. The full two-coordinate response passed a centered physical derivative comparison with absolute error $2.29\times10^{-10}$. Across the 17 solved physical phases the smaller measured response singular value was at least .0161619. At the terminal phase the independently measured normalized period deviation fell from .00109547 to .000050222. On 16 intervening phases its maximum was still .001015564. The new actual physical family uses linearly interpolated symmetric log-affinities and the preceding continuous geometric multiplier. The largest multiplier at the solved phases was 1.07826635, so its area must be recomputed before any common metric claim. The positive geometry and displacement inequalities follow for the entire interpolated family by the singular-value argument, irrespective of the finite period accuracy. Native 48124909562, job 147685212276, artifact 16197153806, 5900 B, SHA-256 `5acb2e028249d7392d49c6603a79748fc6c065ca98559138f7e6127cfd715eaf`. [Physical source](../scripts/r940_move_the_actual_continuously_thick_torus_outside_its_endpoint_conformal_classes_by_the_two_marked_period_stresses_of_a_world_affinity.py).

## Local changes of the actual world surface at exactly prescribed area

We used five trace-free affine and eighteen Gaussian displacements along the true normals at six by three registered points. Both centers and normals follow the input. At each time the common-area scale is the square root of the ratio of the first actual area to the current actual area. The initial field is zero. Nine coefficient knots and their eight midpoints were evaluated, using the entire periodic chart and held spatial stations. The two-period and five-complex-character world response agreed with a directional finite difference to $3.17\times10^{-10}$. After 32 accepted steps the largest measured two-period discrepancy was $2.39714\times10^{-4}$ and the five-character discrepancy was $0.043942$. The estimated two-mark displacement was $2.91572$ and the diameter witness gave $1.27784$ for the unmarked displacement. The smallest sampled focal and remote radii were only $0.920587$ and $0.925587$. These are geometry failures relative to the original $D_0/10$. The positive global derivative margin of the local ambient map concerns injectivity alone. The exact-area normalization does not preserve the previous reach bound. All new coefficients and the nine true steps of the time chart are in the saved native output. Independent area and witness enclosures use the actual common knots of the raw surface and the true Gaussian composition.

Source and unique invocation `7ba9deb34fee9eab596b0c970e8e573c4e139c02`, native `48127868089`, job `147695709191`, artifact `16199025455`, 4314 bytes, SHA-256 `a7c7f9af4cbfff2f9c40339d60d734815f1a15f0110f3a3c482c17273149bf37`.
