# Spatial boundary fluxes on the fixed polar reference attain a measured lower stretch bound below one

Run [47477068571](https://github.com/Rogerhu12/math-research-public/actions/runs/47477068571), job 145538950378, used the actual 16,384-sample large-shoulder rim and the receiving nonround cap at $H=1.65$. The other cap parameters were $b=1.0726640446073425$, $q=0.5147716563010207$ and $h=0.7896890059432246$. Both boundaries retained their registered material phase. The metric was the original positive polar reference used for the physical stages of 47470700809. The compact conformal change selected after those stages belongs to the subsequent experiment.

For each spatial direction the tested flux had a constant radial transport and a two-dimensional periodic bilinear stream function. Its divergence vanishes in the weak sense throughout the annulus. The three coordinates of both boundary polygons entered the oriented numerator together. The denominator used the material metric, its whole radial interval bounds, and the spatial nuclear norm. The outward calculation applies to the frozen 4,096-vertex dyadic polygons in the archive. The uniform error between the true Cauchy boundaries and those polygons requires a separate enclosure. A check at 393 independent left labels gave a maximum position difference of $4.0891\times10^{-7}$ from the interpolation of the full native data.

| Quantity | $12\times32$ cells | $24\times64$ cells |
|---|---:|---:|
| Independent quadrature value of the final flux ratio | 0.97041304 | 0.97293598 |
| Directed integrated numerator divided by $2\pi$ | 0.93398807 | 0.92491341 |
| Upper enclosure of the integrated denominator divided by $2\pi$ | 0.97118682 | 0.95727810 |
| Directed lower bound for the least possible upper stretch | 0.96169764 | 0.96619092 |
| Loss in that bound per unit uniform boundary position error | at most 0.833675 | at most 0.771360 |
| Maximum stretch upper estimate of the recovered coarse-boundary bilinear harmonic map | 1.13250357 | 1.12250254 |
| Directional derivative discrepancy | $5.52\times10^{-10}$ | $2.71\times10^{-10}$ |

Both lower bounds lie below $\sqrt{1+10^{-6}}$. These trials leave open whether this candidate metric admits an extension at the requested tolerance. The primal three-coordinate harmonic fillings use the 32- or 64-vertex boundary interpolants, so the last upper values cannot bracket the optimum of the 4,096-vertex boundary problem. The norm minimizations at three smoothing scales completed 100 iterations per scale on the first grid and 130 per scale on the second. Each reached its configured iteration budget. Evaluation and independent outward bounds used the unsmoothed norm.

The terminal fields are the inputs for a new joint test of both physical boundary positions and both conormals on the subsequently selected common reference. This adds the actual bending budget with a finite relative metric error. The [boundary flux theorem](../results/R939-two-registered-spatial-rims-determine-the-best-upper-metric-bound-of-any-annular-filling-through-divergence-free-vector-fluxes.md) gives the two quantifiers and the admissible transfer of hard-boundary errors.

The official artifact 15915051777 has 335,106 bytes and SHA-256 `031a118b0a38893b4f1ca9d860c67b96582440e442eec1ea8fd60f6f9445f40a`. It includes both complete spatial streams, the hard polygons, interval metric boxes, true registered end positions and reconstructed coarse harmonic fillings. The coarser NPZ has 140,184 bytes and SHA-256 `2039d34bd383d1a0fbc9c87de27e82dec8d105e978266c1f63b2ddc4fadd172d`. The finer NPZ has 193,963 bytes and SHA-256 `798ff819900d7d91d226fa4b1fa9f2b234263d4554f121c006a58ce35c9713f4`. The trigger was `625cb0e7290c2f7f376382702498c41eb639421c` and the [executed source](../scripts/r939_measure_the_two_spatially_registered_polar_boundaries_against_every_upper_metric_extension_by_true_vector_fluxes.py) had Git blob `8102425e6ee61f89ab983c596c0505e5fc76b1d5`.
