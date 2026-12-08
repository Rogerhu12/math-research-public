# The complete isoperiodic quartic torus requires more than 46 ppm for every continuous registration of its fixed images

The [seventy-five-segment torus family](R940-the-actual-entire-isoperiodic-quartic-torus-is-embedded-at-every-time-and-its-initial-target-has-a-strict-curvature-reserve.md) has exactly the same marked conformal class and area throughout, with continuously certified embedding, reach and both motion bounds. Its given physical images preclude a common metric within $46\,10^{-6}$, even when every material point can be registered anew by a continuous family. The obstruction is the change in the absolute value of a true physical area Fourier coefficient at the two endpoints. A changed world image requires its own calculation.

Let $Y$ be an endpoint of the raw quartic spline including its defining predictor matrix. Its physical endpoint is a translation of the material chart, an additional affine map $A$ with $\|A-I\|<a=78\,10^{-6}$, the specified ambient Möbius map with parameter $|b|<1/40$, and a positive similarity. The material translation changes the origin of harmonic coordinates; a positive similarity cancels in normalized area moments. The Möbius map is conformal but changes physical area. For the uncorrected $Y$, put
$$
 d(Y)=1-2b\cdot Y+|b|^2|Y|^2,\qquad w_0=|Y_1\times Y_2|/d(Y)^2.
$$
A trial harmonic lift $U_h$ is a periodic biquintic plus the degree-one linear coordinates. Its coefficients are stored as exact binary inputs. On each of the $81\times89$ spatial cells, outward arithmetic integrates the whole $2\times2$ trial scalar Dirichlet energy matrix $E_h$ and
$$
 V_0=\int w_0,\qquad V_k=\int w_0\exp(2\pi i k\cdot U_h).
$$
The two components of $V_k$ are integrated independently. The integrator uses tensor four-node Gauss rules with eighth partial Taylor enclosures and a de Casteljau split when needed. All original endpoint predictor matrices act inside interval arithmetic before the cell integrations. The arithmetic estimates the trigonometric series and their derivatives on the full integration cells.

| Endpoint | Upper bound for $\det E_h$ | Unscaled area $V_0$ | Energy leaves | Complex moment leaves |
|---|---:|---:|---:|---:|
| Initial | 1.000000000936 | [14.78513887,14.78513939] | 14,627 | 7,515 |
| Terminal | 1.000000001004 | [14.67279639,14.67279663] | 13,224 | 7,270 |

The interval proof transfers these observations to the actual corrected surface. Write $C$ for the raw conductivity, and let $U$ and $U_A$ be the exact lifts on $Y$ and $AY$. The harmonic variational identity, the determinant-one identity for the marked energy matrix, and $E_h/\det E_h\preceq H\preceq E_h$ give
$$
 \|d[k\cdot(U_h-U)]\|_C\le
 \sqrt{k^\mathsf T E_h k}\,\sqrt{1-1/\det E_h}.
$$
For $K_a=(1+a)/(1-a)$ the corrected conductivity $C_A$ lies between $K_a^{-1}C$ and $K_a C$. Test the two harmonic equations with $v=k\cdot(U_A-U)$, use $\|C^{-1/2}(C_A-C)C_A^{-1/2}\|\le\sqrt{K_a}-1/\sqrt{K_a}$, and bound the corrected energy by $K_a k^\mathsf T E_hk$. This gives $\|dv\|_C\le(K_a-1)\sqrt{k^\mathsf T E_hk}$. Each endpoint therefore permits one additive translation for all modes such that the mean absolute normalized Fourier error from the trial lift, with weight $w_0/V_0$, is at most
$$
 \sqrt{\frac{w_{\max}}{V_0 c}}\sqrt{k^\mathsf T E_hk}
 \left(\sqrt{1-1/\det E_h}+K_a-1\right).
$$
Here $C\succeq cI$ with $c=.93/14$ from the uniform raw chart derivative bounds. The estimate uses the unit-square flat Poincaré constant $1/(2\pi)$ on the difference of the lifts after subtracting its flat mean. We may take $w_{\max}=98/(1-2.61/40)^4$.

The physical measure also changes with $A$. Since $|Y|<2.61$, put $v=(a\,2.61/40)/(1-2.61/40)$. The pointwise density ratio lies between $l=(1-a)^2/(1+v)^4$ and $u=(1+a)^2/(1-v)^4$. This follows from $\sqrt{d(Y)}=|b|\,|Y-b/|b|^2|$ for $b\ne0$, and directly for $b=0$. Normalizing both masses adds at most $u/l-1$ to the moment error. These errors enclose the amplitude of every tested true normalized area moment $m(k)$ by outward intervals about $|V_k|/V_0$. An independent choice of origin at the two endpoints preserves both amplitudes.

| Mode $k$ | Lower bound on the true endpoint amplitude difference | Maximum allowed by the one-ppm estimate |
|---|---:|---:|
| $(2,0)$ | 0.00692597399 | 0.00034400001 |
| $(3,1)$ | 0.01206496691 | 0.00054391176 |
| $(1,-1)$ | 0.01116344265 | 0.00024324474 |
| $(1,0)$ | 0 | 0.00017200001 |

For the last row the two enclosures overlap. The first three modes each contradict the one-ppm bound. For the stronger claim, the [linear pointwise translation estimate](R940-two-integer-phase-anchors-remove-the-translation-freedom-from-all-harmonic-area-moments-of-an-isoperiodic-torus-family.md) gives $s s^*\ge1/14$, $|\xi|\le\sqrt{14}|k|$ in the normalized flat lattice. For all $0\le\epsilon\le46\,10^{-6}$, $K=(1+\epsilon)/(1-\epsilon)<1.0001$ and the constant in that estimate is less than $7.2$. Thus the allowable true amplitude difference at $k=(1,-1)$ is at most
$$
 2\epsilon+2\pi\sqrt{28}\,7.2\epsilon/\sqrt{1-\epsilon^2}<0.01111.
$$
This is strictly below 0.01116344265. Relative to the given smooth image family, any continuous choice of embeddings of the fixed material torus has relative endpoint registration homotopic to identity: the maps obtained by composing with the inverse given parametrization form an isotopy, which can be based at the initial time. No prescribed point correspondence or nontrivial-motion witness enters this contradiction.

[Directed physical computation](../scripts/r940_enclose_actual_marked_harmonic_area_observations_on_the_seventy_five_segment_isoperiodic_torus_and_test_every_near_identity_registration.py), source e0d1ca77/blob 941973ae. Run 48126727190, job 147691627593, artifact 16198635952 (534176 bytes), SHA256 `4675d48c4d43d29f07dbefde36631518e94a2e042336bcf837ca139ebc89428e`. The artifact preserves the raw endpoint coefficients, both trial lifts, predictor and Möbius parameters, four tested frequencies, and the unrounded intervals.
