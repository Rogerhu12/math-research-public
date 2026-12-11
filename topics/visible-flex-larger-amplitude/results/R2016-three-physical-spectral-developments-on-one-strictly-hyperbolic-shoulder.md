# R2016. Three physical spectral developments on the same strictly hyperbolic shoulder metric

Fix the numerical balancing parameter of R2004 section 1 throughout. On this **one** physical input, [run 48868297246](https://github.com/Rogerhu12/math-research-public/actions/runs/48868297246) integrated both nonlinear Codazzi rows and the Cartesian position and orthonormal frame. All three grids traverse the same interval $0\le x\le 27/16$ and the same complete time range; R2012 proves strict negative Gaussian curvature on this whole material domain for the balancing bracket. The negative angular chart remained open in every numerical solve. The runs saved the entire tensor increment, position and frame at both $x=1.6$ and $x=27/16$, with shared material labels.

The conservative increment derivative uses Fourier modes up to one third of the angular grid size with a smooth twelfth-power high-frequency dissipation. Four overlapping time sections together cover all the stated cosine phases, including both endpoints. The table reports **attained sampled maxima on the last latitude** in ppm of relative Gram operator, computed from derivatives of the developed positions. A centered fourth-order angular derivative gives an independent comparison to the unrestricted Fourier derivative.

| Angular points | Time phases | Fourier, all phases | Fourth order, all phases | Fourier, middle two phase sections |
|---:|---:|---:|---:|---:|
| 192 | 17 | 328.368 | 412.899 | 29.370 |
| 384 | 33 | 27.745 | 113.298 | 1.075 |
| 768 | 65 | 3.590 | 22.779 | .008551 |

Here the middle two sections cover $t\in[(1-\cos(\pi/4))/2,(1+\cos(\pi/4))/2]$. At 768 angular points their largest fourth-order Gram error on the last latitude was 4.198 ppm. Thus the two derivative checks have substantially different finite-grid errors. None of the all-phase levels proves the one-ppm maximum, uniform convergence or existence of a solution on the entire strip. The decreasing sampled maxima apply to this open shoulder with unchanged inputs.

The physical normal comes from $X_q\times X_x$ for the actual developed positions. The program differentiates $X_q$ and $X_x$ angularly, differentiates the actual radial velocity using the frame equation, takes the dot products with that normal and computes the principal curvatures with the **physical** Gram tensor. The largest sampled absolute principal curvature on the finest grid over nine audited latitudes and all 65 phases was 2.74354 (rounded up), at $x=.8$, $t=.8865052$. At the last latitude it was below 2.10317. The check neither bounds unsampled points nor rules out nonlocal normal-ball obstructions. Matching the two remaining shoulders to their elliptic caps through the change of type remains necessary.

Reproduce with .github/workflows/larger-6b811939-osc-frozen-metric.yml at 10a5f37c2c55c3c77567d26eb5e4859502990e9b. The four out-of-tree ZIP SHA256 values in time-section order are d58f0a57e3b47e5c2252ccf4496aebce5129995cdda01586713d7688c97f7299, 9df0adeea09e6c5651372fb23a5453241c83ae5d282a6e0b6c48a01ee18a7cde, 7d971b3d080cfabc9f1082f7076ef1cdecef46fb938b7a6bb6e5f0f6ecad80c1, and 51cfe6edaa9b81f3fa0ab6aba6b2577abd7f3836489f776d2c38a4df7b6c0b2d.
