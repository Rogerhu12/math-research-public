# A registered radius correction and a parallel profile for the initial induced metric

Let $g=F_0^*e$ on the odd-support torus. This is the same initial metric for the radius correction and its following signed-parallel deformation. The initial embedding stays fixed, with $D_0<2.586415029$ and certified initial reach at least $D_0/10$.

The four saved nonzero radius and material increments have the same active marked harmonic mismatch on their first screen. Re-evaluating each on 441 times and 10,131 registered sites gives the following ordinary upper Gram error and focal ratio. The signed gains refer to the stored common direction with 2,197 radius coefficients and 286 material coefficients.

| Gain | Upper error | Focal ratio |
|---:|---:|---:|
| 0 | .910006004 | .997832011 |
| 1/2 | .881696053 | 1.007038366 |
| 1/4 | .869927078 | 1.001508498 |
| 1/8 | .889582415 | .998799038 |
| 1/16 | .899473095 | .998285058 |

Both smaller increments pass independent geometric point and two-foot screens. The eighth gives the smaller registered peak. Its signed material bounds exceed $.30163895D_0$ and $.56998345D_0$. Its unmarked image distance exceeds $.11084891$ in world units.

Now move this particular eighth through $Y_t=s_t(F_t+d_tN_t)$. The positive scale and signed offset interpolate one choice of 107 dyadic control pairs, with $(s_0,d_0)=(1,0)$. If $T=dF$ and $W=dN$, its true registered Gram is $s^2(T+dW)(T+dW)^T$. The curvature tests use the measured principal curvatures divided by $s(1-d\kappa)$, with the positivity of $1-d\kappa$ checked. Harmonic energies are invariant under $s$. The scale and offset affect the full metric and the measured area. Centered first variations of the implemented quantities at three genuine times agree to within $7.0\times10^{-9}$.

On the same 439-time, 9,724-registered-site comparison the lower/upper errors change from $.50490651/.89048951$ to $.50426308/.88841234$. The largest marked harmonic log discrepancy decreases from $.13749799$ to $.13602257$. The maximum absolute log area ratio on the quadrature decreases from $.00179552$ to $.00086401$. The positive Gauss mass quadrature variation stays $3.38274533$ to the reported precision, as expected under an orientation-preserving regular parallel displacement. The auxiliary 2,718 world sites use spatial coordinates before the additional material change. Their largest focal, ordinary-foot, opposite-foot and envelope-power ratios are respectively $.99863360$, $.98525024$, $.98673642$, and $.98749738$. Tensor diagnostics evaluated at the auxiliary sites in their unregistered coordinates measure a different comparison.

The terminal signed witnesses for this specific profile exceed $.30087562D_0$ and $.56906821D_0$. The absolute unmarked distance exceeds $.10882496$. These endpoint bounds use the true positive endpoint scale, the signed offset magnitude, and the initial diameter lower bound $2.58503851148$. The continuous-time reach of the moved surface and convergence to one fixed metric remain open.

The input is the stored radius direction and the control net from native run 48587755943, artifact 16434973578, ZIP SHA-256 `f2605d420b990ed7e803c7a9fda270ce263f7458c80cfd5d5b4ce631328907cd`. The control net member is `the_equal_area_parallel_time_profiles_and_their_actual_selected_controls.npz`, profile 5, denominator $2^{42}$. The driver binds the prior physical surface, material map and endpoint witnesses. [Radius and material correction](../scripts/r940_price_the_saved_full_tensor_radius_steps_at_the_missing_material_and_two_normal_witnesses_before_fitting_the_parallel_profile.py) · [Signed profile](../scripts/r940_jointly_choose_the_equal_area_parallel_offsets_and_positive_scales_of_the_returned_full_radius_torus_against_its_induced_metric.py).
