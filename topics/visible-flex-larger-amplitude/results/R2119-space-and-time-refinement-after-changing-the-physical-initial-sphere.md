# R2119. Space and time refinement after changing the physical initial sphere

**Numerical evidence.** These experiments compare corrections against the induced metric of *one* changed initial embedding. This metric is fixed across both discretizations. It differs from the initial metric of [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md).

## Fixed input and temporal derivatives

Let $P_t$ be the R2118 physical movie, $U$ the downloaded nonzero time-independent displacement, and $V(t)$ the recorded piecewise-linear combination of the incoming displacement basis. Start from $B_t=P_t+U+V(t)$, target the initial form of $P_0+U$, and use the original time interval $[0,1]$. The coefficient array for $U$ has SHA-256 `fc01b13634dc158ee9a8df8113b3934feebb483af55517bf013f09826c9ef516`. The two runs read the same arrays from the coarse job of run 48844799263, including its physical time knots and basis. Every evaluation whitens by derivatives of the actual changed initial embedding at the corresponding material label.

At each time knot the code differentiates the rational R2118 position and the piecewise-linear dictionary field from each neighboring time interval. It solves the regularized linearized metric equation successively for the displacement coefficient and its first two one-sided Taylor coefficients. The second candidate includes the quadratic Gram term of the first solution. The two returned coefficient sequences produce five continuous paths: use the first sequence with linear, cubic or quintic time interpolation, or the second sequence with cubic or quintic interpolation. The fixed initial displacement controls have zero time-zero *additional* correction. The original physical time knots are used for the coarse solve; the fine solve adds the midpoint of each interval. The spaces and regularizers are $(48,31,23),3\cdot10^{-6}$ and $(88,57,41),6\cdot10^{-7}$, respectively.

Compare the complete nonlinear relative spectral defect at the union of the time knots and $j/128$ on the spatial audit with three offset samples per panel. Select the best of the five new paths by its maximum over those tests. The unchanged incoming path is reported for comparison. For the selected path alone, another spatial audit uses two differently offset samples per panel and a cosine bound on each whole time interval. A displacement polynomial of degree at most five multiplied by the common degree-25 denominator gives a derivative numerator of degree at most 30. The Gram numerator has degree at most 60 and its denominator degree at most 50. The code uses 61 time nodes and 384 cosine subdivisions. This is a floating-point time envelope at its tested spatial nodes.

## Results on the changed initial metric

All entries are ppm. The first column of errors measures the incoming motion before the additional correction. The five scheme columns use the same independent space-time samples within each row.

| Spline panels; time knots | Incoming | Linear first | Cubic first | Quintic first | Cubic with quadratic Gram term | Quintic with quadratic Gram term | Separate time envelope for selected scheme |
|---|---:|---:|---:|---:|---:|---:|---:|
| $48,31,23$; 21 | .744236 | 1.643500 | 8.156172 | 6.080906 | 8.153865 | 6.066546 | 1.640390 |
| $88,57,41$; 41 | .750319 | 2.197659 | 2.863828 | .394609 | 2.860503 | .388458 | .382002 |

On the coarse level every additional path worsened the incoming sampled peak. On the fine level both quintic paths improved it. The selected fine path had a separate time-envelope maximum of $.38200248$ ppm in the last time cell $[31/32,1]$, at a sampled shoulder label near $x=.01040345,q=1.30780288$. The underlying cosine grid there reached $.38198138$ ppm. On the coarse level the separate time-envelope maximum was $1.64039030$ ppm, also in the last time cell. The two space grids and the selected schemes differ across levels, so these rows do not establish a contraction on the continuous spatial domain.

The fine-level result supplies one complete time interpolation on the changed input with sub-ppm readings at two independent sets of space samples. A whole-space enclosure, whole-time geometric bounds for this same changed movie and sustained fixed-input refinement to solver tolerance remain open. The original R2118 geometry and its $.99999$ ppm certificate refer to its original physical movie.

## Reproduction

Use fixed.py and its two restored helpers in the [workflow at the generating commit](https://github.com/Rogerhu12/math-research-public/blob/8751acfa9f4edca03268b803ac384232fe5e0f2d/.github/workflows/larger-6b811939-analytic-time-refinement-on-one-refitted-initial-sphere.yml). The workflow selects the original R2118 state from run 48822680241 and the coarse frozen-common input from run 48844799263. It verifies each array against its supplied report. NumPy 2.2.6 and SciPy 1.15.3, levels 0 and 1. [Run 48857554520](https://github.com/Rogerhu12/math-research-public/actions/runs/48857554520).

| Level | Job | Artifact | ZIP SHA-256 | fixed-refinement.npz SHA-256 | fixed.json SHA-256 |
|---:|---:|---:|---|---|---|
| 0 | 150239318600 | 16560942372 | 10195b94a7277ba94847d1a2833d4cefb56954352da4f583ce3cf08a48a4bd3a | 46174f58ab65a4b3d61c0a471339f505e00f47df391718d7b8881daf487a5215 | d420e7ca31d6de4e9d03d0b12cf9e2e1881c2c2a1730a0e50a55bcae1eae2823 |
| 1 | 150239319145 | 16561467785 | ab01111d41ad2e5f44ddca288b2f9240aaafcf7def36f1508ee901fe5d7d60ac | 4bdb63e52c1aee3a4621251c99724586041bb66ae4c1f87c805fc15b798f670c | 5fd31d38844c413f418a24ef6f68d2edfb8d4dbabcfc2f0e7758aaf8b3d91f9b |
