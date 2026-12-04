# The first general material-velocity programs on the supported small disk have large residuals

**Numerical result.** Two complete linear programs on the actual support world minimized the full symmetric Lie derivative with two independent tangential components. They did not obtain a useful angular motion. Their normalized half-Lie suprema were 346.044 and 344.217 on the working grid, and 38497.792 and 38371.834 on the independent grid. Releasing the three intrinsic rotational velocities of the true constant-curvature core did not resolve the defect. These are failures of the registered finite trial spaces on this particular spatial map, not lower bounds for every angular field or every closed carrier.

[Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47338521844) · [job 145059999694](https://github.com/Rogerhu12/math-research-public/actions/runs/47338521844/job/145059999694) · [artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47338521844/artifacts/15847210289) · [parent spatial world](2026-12-04-47334747981-the-bracketed-continuous-small-support-completes-in-actual-height-with-controlled-curvature-and-an-unresolved-material-metric.md).

## One actual first form and two independent components

The entire position remains the bracketed continuous-rim support with radius $.255$, compact width $.004$ and its real-height coordinate. The saved spatial definition is unchanged. Its original material chart has length $L=1.05$. At each new station the same six spatial derivatives give
$$
 I_{ij}=X_i\cdot X_j,\qquad
 \frac12(\mathcal L_v I)_{ij}
 =\frac12v^k\partial_k I_{ij}
  +\frac12(I_{kj}\partial_i v^k+I_{ik}\partial_j v^k).
$$
The operator was normalized with the genuine local first form, without replacing it by the old radial reference metric.

Each component uses six radial polynomials and all sine and cosine modes through frequency eight: 204 independent coefficients. The radial corrections vanish at the two boundaries. The lower velocity is the angular coordinate generator. At the upper boundary the actual analytic core's world vectors are converted into the annulus's two tangent coordinates. The projection discrepancy there was below $1.60\times10^{-13}$.

The second program also frees three constant coefficients of the core's intrinsic spherical rotations. In its inward arclength coordinate they are
$$
 S\sin u\,\partial_s-\cot\alpha\cos u\,\partial_u,\qquad
 -S\cos u\,\partial_s-\cot\alpha\sin u\,\partial_u,\qquad
 \partial_u.
$$
There is no imposed angular parity or divergence restriction. This is a different field space and physical world from the earlier Hamiltonian-potential study on the original generalized cylinder. Boundary velocity values alone do not match the derivative traces or an open hard collar.

## The two paid solves

The working set has 37 radial stations and 112 angles, or 4,144 points. It includes six extra radial fractions near the ends. Eight directions in the normalized tangent plane, with both signs, give 66,304 scalar inequalities. The objective is the corresponding polygon bound. Radial coefficients were bounded by 20 and the three added core coefficients by 4.

| Quantity | Fixed original core rotation | Three free core rotations |
|---|---:|---:|
| Active field coefficients | 204 | 207 |
| Reported polygon objective | 323.3504966 | 323.2986772 |
| Actual working normalized half-Lie maximum | 346.0439407 | 344.2172214 |
| Working median | 206.3895252 | 205.9976360 |
| Independent normalized half-Lie maximum | 38497.7924163 | 38371.8342022 |
| Independent median | 207.3335680 | 206.9337438 |
| Maximum independent physical speed | 39.9989947 | 40.5412884 |
| Coefficients at their imposed bound | 22 | 24 |
| HiGHS iterations | 33594 | 21823 |
| Solve time, ns | 878550052644 | 565180761790 |

HiGHS returned optimal status for each finite program. The measured scalar constraint residuals were $1.04992\times10^{-6}$ and $.000192683$, so the solver status is not a rigorous dual or primal certificate at the requested nominal tolerance. The independent grid has 55 radial stations and 149 angles, or 8,195 points. Both independent maxima occur at $x=.2755102040816326$, $u=5.288544422344386$; both working maxima occur at $x=.532258064516129$, $u=5.005174195725496$.

The free core coefficients were $(1.9230389332,.1682374508,5)$, including the original unit third component. That last value reaches its added bound. Neither a unit angular speed at the core nor a periodic extension was proved. The small-field estimate for the full material sweep is unusable at these measured residuals.

The working and independent geometry construction took 40709227054 ns and 66350809691 ns respectively. Their first forms were positive at the sampled points, with minimum coordinate eigenvalues $.02298563$ and $.02143578$. The height inversion remained within $1.233\times10^{-13}$. These local geometry readings do not repair the inherited original-rim second derivatives, prove continuous branches, or close the hard spatial collars.

## Retained operators and the change of representation

All geometric derivatives and both full linear operators are saved. The independent large peaks therefore need no new height inversions to be examined. The next field representation can use a physical world velocity directly:
$$
 \frac12\mathcal L_{B^\top}I
       =\operatorname{sym}(dX\cdot dB)-(B\cdot N)\,II .
$$
This exact identity evaluates the same intrinsic strain using first derivatives of a world field and the actual second form. It permits physically smooth Cartesian trial fields without requiring low-degree material coefficients to absorb the coordinate acceleration. The present computation has not established that the coordinate acceleration is the sole source of the failure; the spatial first form can also lack the desired symmetry.

The prepared spherical-radius program changes one actual physical position while holding a selected world field fixed. The two high-residual fields above are not accepted as a small angular motion. A new physical field can be read from the saved spatial layouts before deciding which field to use for that shape step. The 204- and 207-column programs, their 66,304 inequalities, and their independent evaluations are paid and will not be rerun.

## Reproduction

Trigger 7b74c8bca66e476e445000e6dd433f13a8045fc7; source blob dba7467eabbf47886f442df7e7669cb8c70b9e59; configuration blob 31da3cdb4df35f5764b0598e0b6b36ef5d0c3390; workflow blob b045933405c932a66f2dd120491646819dea68a4. Configuration SHA-256: d4757ac0db3f945f44331c6c69f72b05299d24f7f6ae8ad9e9b54f65bc940eaa.

| Object | Bytes | SHA-256 |
|---|---:|---|
| Entire ZIP 15847210289 | 81655241 | 45edef601e268df2c3951bc360a37db0c5b7fbc2b5b990403c3094e85755d95a |
| training-complete-geometry-and-lie-operator.npz | 26402133 | 6201ef9c42b4816e9d17a99ba05abb40dc6d0bd57f2ba0089665df45e8417e50 |
| independent-complete-geometry-and-lie-operator.npz | 54412583 | e26980be7289cee26f8e4ab61ff9b5436f30bfbb4a6b62e2e2a38b14fc3a2cbe |
| fixed_original_core_rotation-complete-angular-field.npz | 196509 | 7168edbac8b36fc51ebeb279edc9042c0064efbe4af9ed6e7b8047ecbb68c3a6 |
| free_three_core_rotations-complete-angular-field.npz | 196502 | f5fcdaa5ec054e0c65f3ff2cf1e9143f9dc2e4481623aadf8938555d72ae2b8c |
| fixed_original_core_rotation-independent-angular-field.npz | 380572 | 79e4cae6a52e638656317bd9ce95df64e2e793ee47142f85e6efb842be0d847e |
| free_three_core_rotations-independent-angular-field.npz | 380557 | 40aa0607a1d61dd3e870aff9b6392ad6bcffece1549ce38d1bf5c90c3d64ec70 |
| summary.json | 5579 | 6103808eeb5c56813393acf446fb5024a1677aa1649ef8a38e02f225e2c6dddc |

Contained scientific time was 1550956853589 ns; the enclosing process including import took 1551694069135 ns. No previous shoulder evolution, support layout, Hamiltonian field or harmonic-coordinate fit was repeated.
