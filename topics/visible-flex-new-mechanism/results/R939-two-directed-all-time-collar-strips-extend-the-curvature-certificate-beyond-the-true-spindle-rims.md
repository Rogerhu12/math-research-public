# Two directed all-time collar strips extend the curvature certificate beyond the true spindle rims

For the continuous C² world defined by 474956, put θ equal to the angular meridian distance from either spindle pole. The common original hard disks end at the stored inner angle (the dyadic input printed .62). For every material angle and every time, both principal curvatures in absolute value are below 1.3875 on the following genuine portions of the transition.

| Side | Additional angular width | Directed curvature upper bound | Intersecting compact physical supports |
| --- | ---: | ---: | ---: |
| Negative pole | 69/10000 | 1.387460685 | 4 |
| Positive pole | 257/40000 | 1.386364215 | 6 |

## Proof

At either inner rim the source is a blend of a true same-spherical-metric spindle and the stored polynomial/Fourier field. Subtract the moving pole from both positions before computing their discrepancy. Restrict the dyadic radial Bernstein coefficients to that rim. On each signed sector evaluate the time Bernstein hull and the exact quaternion rotation. The incomplete elliptic first coordinate is written as an integral on [0,1] in the scaled variable. Thirty-two subinterval lower and upper integrands enclose it. The true circular derivative bounds continue the position estimate throughout every closed angular sector. The implementation uses eight dyadic subdivisions per original time interval, 128 in total, and 192 angular sectors as specified by the configuration and de Casteljau splitting.

The resulting upper bounds for the position, radial derivative and circular derivative discrepancies at the rims are (.0092967,.0872328,.0529639) and (.0101639,.0903685,.0539103). Independent bounds on the three second discrepancies over the adjacent .05-radian slabs give one-variable Taylor bounds for the first discrepancies at distance Sδ. The three constant second bounds are (3.0454625,3.3847399,2.3780929) and (3.0961171,3.4049703,2.3866924). At relative width z=δ/(.239999999), the quintic blend has value at most 10z³, first meridian derivative at most 30z²/(.239999999 S), and second meridian derivative at most 60z/(.239999999 S)².

Add the six true derivative bounds of every intersecting compact normal correction. They follow by differentiating the fourth power of the positive part of its elliptical cutoff, multiplied by the squared scalar directional factor and its actual constant vector. If the support center lies a meridian distance d from the tested slab, its accessible cutoff is at most max(0,1−d²/w_s²). This keeps the bounds valid where the physical correction first enters the slab.

Use the cap metric ds²+P²du², with P=S sin θ. Let q bound the operator norm of the first derivative of the full discrepancy in this orthonormal frame. Subtract the cap Levi-Civita connection from the three second discrepancies and write their norm bounds as h_ss,h_su,h_uu, with the factors P and P² included. The substrate has covariant acceleration bounded by the true cap curvature B₀. Every unit material direction then has true curvature bounded by

$$
  (B₀+\max(h_{ss},h_{uu})+h_{su})/(1-q)^2 .
$$

The sign of the new unit normal is immaterial to this estimate. The exact input and all displayed closed-strip upper bounds are certified by Arb in 47504922703. The remaining parts of the transition up to outer angle .86 and a global rolling-ball separation still need estimates. The Fourier-core result now also covers both pure portions of the source intervals crossing the outer interface, after 47506224309 and 47506590716.

## Run records

The first attempt 47504740961, job 145626361026, spent .677733477 seconds and stopped at its explicit assumption that the trial slab had no overlapping compact physical corrections. Its only archive is 15926217651 (SHA-256 92a682873f024623522abd291ffcc6a634b53f1fe9cec5530aa7dbb4118dc39d). The corrected run incorporates all interacting fields. Run 47504922703, job 145626928980, source 9086b8605961fd06c81d94b4895ae9e62851210d, trigger 6970c2dfd56925fa8d9b1e91f9f7782473cd60a1, config SHA-256 e8386cb47b8f7ce442168b28edc35e323b993823df8a9f76af98a83eba0a593f, took 6.008819826 seconds. Its 1,128-byte summary has SHA-256 de8426dce734f46511cd5fbc1a2ff33715540f7dacd23e53e78925d5da0851d8. Archive 15925384222 has SHA-256 ef3a931c1d7d55cd1ca077f4a381ce6c8af286ad31e27715261136758699301c.
