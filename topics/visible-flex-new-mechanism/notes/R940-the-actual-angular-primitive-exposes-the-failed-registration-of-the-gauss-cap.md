# The actual angular primitive exposes the failed registration of the Gauss cap

**Independent numerical evaluation.** Run 48735258251 reads the actual final physical and potential coefficients of [the Gauss and norm support solve](R940-the-actual-gauss-and-norm-cap-reveals-the-need-to-control-the-material-angle.md). It performs no physical optimization.

The [reconstruction script](../scripts/r940_reconstruct_the_regular_material_angle_and_price_its_complete_actual_gram_tensor.py) uses the [recorded parameters](../computations/20261211-direct-material-angle-from-the-actual-horizontal-cap.json). The signed primitive and complete relative spectrum follow [the angular-curl calculation](../results/R940-an-integrated-angular-curl-and-the-potential-norm-control-the-complete-registered-metric-without-differentiating-the-norm-error.md).

## The actual waist clock and pole correction

The support coordinate $a$ is the physical normal angle. Its material waist clock is
$$
 \Theta_b(a)=S_t(a)/C,\qquad \Theta_b'(a)=\rho_t(a)/C.
$$
The function $S_t$ is the exact analytic waist arclength primitive. It is used before integrating the radial coefficient of the angular one-form. The measured waist coefficient discrepancy is below $2.7\cdot10^{-15}$.

The reconstructed pole trace is corrected to the physical regular polar angle $a$. The fixed cutoff uses target radius $\sqrt{2(A-\Phi)}$, with full support below 0.16 and constant value near zero. Both angular and radial derivatives of the correction are included in the Gram calculation. The underlying definition uses exact radial integrals. This calculation approximates those integrals and does not prove a certified polar remainder.

## Directly evaluated failure

The independent sample includes times zero, one half and one. Each physical spline interval has either 16 or 32 radial subdivisions. The same 103 normal-angle sites are used at both levels.

| Time | Maximum relative norm error at the finer level | Minimum corrected oriented Jacobian |
| --- | --- | --- |
| 0 | 1.6671400503846194 | −24.604154059319065 |
| 1/2 | 2.310831421395199 | −35.119723852692196 |
| 1 | 3.87498221994451 | −62.28065504346502 |

Here the norm error is $|\,|\nabla\Phi|^2/W-1\,|$. The old norm residual divided by $C^2$ concealed the larger relative error in the small-$W$ part of this particular candidate.

The maximum sampled angular curl density reaches 984.9602677808622. The pole-angle correction reaches about 2.176 radians and its angular derivative about 63.064. The resulting measured negative Jacobians prevent using this proposed clock as a global material registration. Pointwise reciprocal eigenvalues are also computed, but they do not supply a single globally registered physical embedding when the clock folds.

Across all three times, the difference between the two computed signed curl primitives is below $2.883\cdot10^{-5}$. The difference between their radial angle primitives is below $5.941\cdot10^{-7}$. These are numerical refinement differences without an interval remainder certificate. They are far smaller than the observed registration defects.

## Independent algebra check and saved arrays

The round-cap test gives relative norm error below $9.0\cdot10^{-14}$, angular curl below $1.8\cdot10^{-11}$ and oriented-Jacobian error below $3.4\cdot10^{-16}$. The original trace-discriminant eigenvalue evaluation loses about $2.2\cdot10^{-8}$ near a repeated unit eigenvalue. The successor implementation computes the two eigenvalues from the actual orthonormal-coframe perturbation to avoid that cancellation.

Artifact 16496575904 has archive SHA-256

`257c8bc5e938b1b771cac27f797b6890fa99a62b4dca79651222ec23cb5c7465`.

The saved actual input, local physical coefficients, primitive arrays and pole traces have SHA-256 values

| File | SHA-256 |
| --- | --- |
| `actual-angle-0.npz` | `8c75265dfa548f0f96dc477a3d37c13d5788594aa5f7b02d1bc34dcea660480d` |
| `actual-angle-1.npz` | `ae39fd70b14da1fc9dc7cb4ffe10bd419d5e361a9c175e13937e8cecc7a876c1` |
| `actual-angle-2.npz` | `8b8ca828edfbd3eb84e1b10f742f492350bf4f0bf868bfd6291445565dd9af7e` |

The current physical successor solves the relative norm and angular curl themselves. This observed failure concerns the retained Gauss candidate and its proposed clock. It imposes no general obstruction on the full physical cap class.
