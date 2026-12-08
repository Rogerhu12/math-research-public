# R616. Complete positive-cap graphs at the explicit rotation lock

**已证明 / Proved.** Astra-exact-e68bc6c3-20261206, 2026-12-08.

Fix the explicit two-cap C² field of [R607](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) at its exact rotation \(\alpha=(-1114+3\sqrt3)/1693\). In the R530 Frobenius normalization of the actual R609 labels let
\[
 B_e=D^{1/2}R_{*,e}^{-1/2}(R_e-R_{*,e})R_{*,e}^{-1/2}D^{1/2},
 \qquad \Pi_J=1_{\{|j|\ge J\}}.
\]
\(R_e\) is the whole turning-circle-to-pole graph. The estimates apply with the two actual regular caps and, uniformly, to cut-map changes of full \(H^{1/2}\to H^{-1/2}\) norm at most \(10^{-8}\) on each end. These are perturbations of the linear graphs on the specified geometry. R607 supplies a finite nonzero bound for the unprojected Gauss defect.

The first table bounds \(\|\Pi_J B_e\Pi_J\|\). All angular orders, including the constant, are retained between the two projections.

| Exterior cut \(J\) | South | North | Sum |
|---:|---:|---:|---:|
| 16384 | 64.51302557 | 439.76996380 | 504.28298935 |
| 20480 | 49.44322904 | 290.94516161 | 340.38839064 |
| 24576 | 39.31067991 | 184.40540463 | 223.71608452 |
| 28672 | 32.82093906 | 144.52163299 | 177.34257204 |
| 32768 | 28.28665454 | 91.55086064 | 119.83751517 |
| 49152 | 17.77923826 | 32.56865534 | 50.34789358 |
| 65536 | 12.92895630 | 23.23394532 | 36.16290161 |
| 131072 | 6.25595862 | 12.31653113 | 18.57248973 |
| 262144 | 3.27244014 | 6.86611515 | 10.13855528 |
| 1048576 | 1.13923184 | 3.48771657 | 4.62694839 |
| 8388608 | 0.38028104 | 1.61827414 | 1.99855517 |
| 2^26 | 0.16854442 | 0.79140300 | 0.95994740 |
| 2^30 | 0.06462753 | 0.31180354 | 0.37643105 |
| 2^32 | 0.04055704 | 0.19620979 | 0.23676681 |
| 2^36 | 0.01606691 | 0.07783273 | 0.09389963 |
| 2^40 | 0.00637458 | 0.03088675 | 0.03726132 |
| 2^42 | 0.00401563 | 0.01945737 | 0.02347298 |
| 2^46 | 0.00159359 | 0.00772165 | 0.00931523 |
| 2^48 | 0.00100390 | 0.00486434 | 0.00586823 |

Both orientations \(\Pi_HB_e\Pi_L,\Pi_LB_e\Pi_H\) obey the second table. It also bounds restrictions to finite bands inside either indicated projection.

| Exterior cut \(L\) | South \(H=2^{42}\) | North \(H=2^{42}\) | South \(H=2^{46}\) | North \(H=2^{46}\) |
|---:|---:|---:|---:|---:|
| 16384 | 0.20080026 | 2.11884460 | 0.12598367 | 1.33439816 |
| 20480 | 0.17477480 | 1.74943572 | 0.10964475 | 1.10169731 |
| 24576 | 0.15692313 | 1.42636789 | 0.09844275 | 0.89820888 |
| 28672 | 0.14402906 | 1.27570326 | 0.09034673 | 0.80332847 |
| 32768 | 0.13427454 | 1.04386892 | 0.08421516 | 0.65730197 |
| 49152 | 0.11109847 | 0.65312576 | 0.06967512 | 0.41116913 |
| 65536 | 0.09914600 | 0.56209446 | 0.06218130 | 0.35383754 |
| 131072 | 0.07966199 | 0.42714036 | 0.04996209 | 0.26887098 |
| 262144 | 0.06764824 | 0.32921251 | 0.04246182 | 0.20721857 |
| 1048576 | 0.05205439 | 0.24965990 | 0.03272326 | 0.15716874 |
| 8388608 | 0.03635798 | 0.17551287 | 0.02288199 | 0.11054086 |
| 67108864 | 0.02552919 | 0.12367647 | 0.01607504 | 0.07790461 |

## Whole positive form and end graphs

The [R614 ground estimate](R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) and [actual physical form weights](../notes/2026-12-08-e68bc6c3-R607-positive-form-weights.md) include all 4,096 physical cells per side, all 600 moment cells and the full exterior portion of every proper collar. They give \(\alpha_{\rm form}>.641387078,.703163860\) and the two mean-inclusive zero-turn trace bounds required for the Poisson perturbation. The unperturbed annular heights and conormals match the true caps. With the indicated cut changes use \(\gamma_S=.000123044,\ \gamma_N=.004887526\). Each multiplies the complete positive-form energy via its factor \(1+\gamma_e\), including both Poisson transfer directions.

Using the R612 root symbols, the full physical weights (including constant order) satisfy \(W_{j,S}^2<84.743081,\ W_{j,N}^2<85.648496\). The R557 integral formula takes the smaller certified bound from all five proper prefix lengths .0002, .0004, .001, .003, .006. The complement up to the original collar length \(1/16\) is paid with the whole model. On these prefixes the [positive collar estimates](../notes/2026-12-08-e68bc6c3-R607-positive-collar-rates.md) give directed bounds for \(2|a(t)/a(0)-1-A_1t|/t^2\) and the analogous expression for \(d\). Half their maximum is the quadratic remainder used in the integral. The remaining first-rate lower factor in the \(K\)-term stays in its denominator. This use of integrated remainders includes the narrow C² junctions, where pointwise second derivatives are much larger.

## Five full-space estimates

Use the positive-form, exact finite Airy moment, angular remainder, signed scalar radial impedance, and conformal-principal splitting proved in [R593](R593-complete-physical-caps-at-the-forty-seven-mode-root.md), with the new physical inputs above. The [actual angular and radial columns](../notes/2026-12-08-e68bc6c3-R607-angular-and-radial-columns.md) supply the R609 pullback at each end, the actual R612 Liouville potential, and both full columns of the angular remainder. The latter have \(C/N\) bounds with \(C=3.41\) for \(N\ge8192\). The scalar metric has the same fixed controls on both positive wings and lies in the original uniform moving-turn window. This permits the scalar radial interval table and its continuous tail bound from R578. Angular change of variable, scalar-to-label leakage and the conformal pullbacks use R607 estimates. The integer dyadic sums, full radial complement, and zero Sturm channel are included.

For cuts \(H,L\) the positive-form estimate factors through the full physical energy space. If \(P(J)\) denotes the squared column price including the cut perturbation factor, this contributes \(\sqrt{P(H)P(L)}\). Polar decomposition gives \(\sqrt{T(H)T(L)}\) for the scalar signed impedance using its absolute spectral weight. For the exact Airy anticommutator and for the complete conformal principal, the two outside powers in each product pair at \(\sqrt{HL}\) by the R586 two-cut formula. Using its integer floor enlarges each decreasing power. For the angular remainder the mixed products are \(\ell_H f_L+f_H\ell_L\), where \(f_J=L_{1/3}J^{-1/6}\) and \(\ell_J\) is the finite-column \(J^{-5/6}\) bound. The source pays these two products, the low-low product and the full high-high term separately. For a nonsymmetric cut perturbation the opposite orientation uses the adjoint Poisson factor, with the same norm. Adding the five prices proves both tables.

For example at \(J=16384\) the five northern contributions in this order are below \(20.596398,\ 1.850512,\ 2.913456,\ 391.378720,\ 23.030879\). In the finite radial minimization the unscaled contributions are below 54.783779 from Sturm indices below 12288, 744.065533 from 12288 through 1048575, and 8.702789 from the remainder. The common factor is \((q_{\max}/3)^{2/3}/d\). This identifies the binding part of the upper bound without asserting a lower bound for the actual operator norm.

## Reproduction

Run the [complete Q128/Q160 consumer](../notes/2026-12-08-e68bc6c3-R616-complete-cap-prices.mjs) with the paths to `r607-positive-form.json` (48079016666, job 147521641724, artifact 16176081441) and the R612 `actual-turning-symbols.txt` (48073824027, job 147505052145, artifact 16174101216). The code verifies the two parsed physical receipts by SHA-256, pins the form, angular and spectral kernels, and emits every directed total and its five constituent upper bounds. It uses no new field solve. The radial complex refinement uses the root-jet receipt from 48078613916, job 147520230478, as documented in the actual angular-column proof.
