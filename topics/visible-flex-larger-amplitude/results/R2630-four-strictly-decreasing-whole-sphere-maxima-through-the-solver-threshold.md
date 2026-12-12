# R2630. Four strictly ordered whole-sphere maxima through the solver threshold

**Four strictly ordered physical maxima.** Keep exactly one initial map, its induced metric $g$, and the material coordinates of R2530 B. At the positive time $t_*$ given by the binary64 number $.015225383132953851$, write $E_j$ for the maximum of $10^9|\,|dX_j(v)|^2-1|$ over the whole sphere and all unit vectors of $g$. The following are strict inequalities on the continuum. Every entry is in ppb.

Level|Actual displacement relative to the three common layers|Lower bound|Upper bound
---:|---|---:|---:
1|R2566 first, $(164,107,62)$|.03234060|
2|R2566 second, $(244,142,69)$|.01649378|$1/48$
3|R2530 higher, $(434,284,83)$|.01043418|$1/80$
4|Level 3 plus R2578, $(459,320,105)$||$1/100$

In particular
$$
 E_1>E_2>E_3>.01>E_4 .
$$
This validates three successive decreases in the actual maximum, including a crossing of the solver threshold. There is no assumption of a shared maximizing point. The fourth row here uses the angular enrichment, distinct from the triple-knot enrichment in R2614.

**Separation by independent witnesses.** At each of the following interior shoulder points reconstruct the two exact tangent vectors by the R2594 radial power expansion centered on the point. Use the generalized eigenvalue expression of R2614. Every displayed coordinate is the exact binary64 label, and the absolute error relative to the binary64 value in the last column is below $10^{-15}$ ppb, checked using 640-bit balls. In order of levels 1 to 3 the selected points come from labels 3, 1 and 2 of the four-label test.

Level|$x$|$q$|Absolute spectral value
---:|---:|---:|---:
1|1.4949239616423082|1.0467884896531614|.032340600612764524
2|1.9947701083165366|.9049109618192747|.016493783449487487
3|1.5865479233494153|.6733879479067013|.010434181220184672

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/145528f50b57150780e1bf663f28e593d2f59056/.github/workflows/larger-6b811939-first-four-separated-material-witnesses-at-the-early-clock.yml) · [Public run 48960643219](https://github.com/Rogerhu12/math-research-public/actions/runs/48960643219), coupled-report.json SHA256 `aae06b18482aea54006a988151655ca2207d5f5e2fb251e3b04ce38156d8ab4f`. The earlier six-label job halted at the disjoint-knot guard on its fifth label. The present four-label job passed every guard and completed. No claim uses the excluded labels.

**Upper bounds on all of both charts.** Use the 1,234 and 802 radial intervals of the union of the knots for $X_0,X_2,X_3$, where $X_0$ denotes the initial surface. Form the two actual Grams separately on each cell and apply the R2594 exact integer convolution and interpolation test to
$$
 g\pm48\cdot10^9(X_2^*e-g),\qquad
 g\pm80\cdot10^9(X_3^*e-g).
$$
The harmonics and multipliers are smaller than the R2594 allowances. The test retains all its coefficient, tail and numerical error checks. The least margins exceed $5.73\cdot10^{-5}$ and $6.87\cdot10^{-5}$ respectively. For $X_4$ apply R2594 itself. This proves the claimed order.

**Time dependence.** For example take the three common physical layers on the whole original time interval. Interpolate each level's fourth increments linearly in its own positive times augmented by the zero field at zero, and the R2578 fifth increments similarly on their own clock set. Thus the fourth motion adds the fifth increment to the complete third motion. These are continuous in spatial $C^2$ and agree with the four positions above. Since the $g$-unit tangent bundle is compact, all four maxima depend continuously on time. The three strict comparisons, the separation at $.01$ and the strict upper bound for level 4 therefore persist in one open time neighborhood of $t_*$. This argument does not quantify its width or control any other interval, and supplies no whole-time curvature bound.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/db1b09b97f3de0da972ef993a45d3f8b1d19beac/.github/workflows/larger-6b811939-paired-spatial-upper-tests-on-the-shared-time-meshes.yml) · [Public run 48959285178](https://github.com/Rogerhu12/math-research-public/actions/runs/48959285178), parts 0 through 5. Rows give part, chart, radial intervals, two minimum margins, unresolved count and index list, and coupled-report.json SHA256.

```
0 0 412 [5.739159838238575e-05, 0.0006334467835093756] 0 [] 80720f5f40e650682cec37696818a9dd450c277fe9735ccd06a7ad285f1a1f7d
1 1 268 [0.5356611784836482, 0.5598165440236608] 0 [] 6aa29da66b160d39dfddc650b4d564533bc7539d8b5d67e930ba683de8c4a69a
2 0 411 [8.363994975577055e-05, 6.879412789994379e-05] 0 [] 0bfbaf3ee7a793037e91323a810edeccf69d2dfa67e4f5c96b90e9d5a44d8ca9
3 1 267 [0.4957532291094315, 0.591135856433657] 0 [] 9d6500533daef93cc6fc9f479b076119c1f4ef6682face1f6fa2adb689231ada
4 0 411 [8.392720767374037e-05, 9.243443584469694e-05] 0 [] 23738416f5427fb224d3ee128568a2cc55684340106f3de9454efe56aa710c58
5 1 267 [0.5334837853941393, 0.5809057205232154] 0 [] 3cb657f307c918462196fe449abd66c05b7e6774870377e61353d5bc070f841a
```
