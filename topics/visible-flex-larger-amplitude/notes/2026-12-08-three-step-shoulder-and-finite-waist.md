# Frozen three-step shoulder and two actual waist words

Both programs are committed in `computations/reverse_6b811939/` and use Node.js with no package dependencies. Run the commands in that directory. The physical metric source is `three_moment_polar_metric.js` (Git blob `2e441ce09f55fc0d6a023bda29e328c6a8bc7d35`). The full reflected Cartesian and Gauss–Codazzi development is `three_moment_cauchy_circle.js` (Git blob `0743f8364266770d491d0048c685f8910411eceb`). Place both in the same directory. Every command below returned exit 0 in an independent sequential native replay on 2026-12-08 UTC. Hashes are SHA-256 of the complete single-line JSON stdout including its terminal LF.

```sh
node three_moment_polar_metric.js signed 8192
node three_moment_polar_metric.js soft 8192
for Q in 4096 8192 16384; do
  for amplitude in 0.00048 0; do
    node three_moment_cauchy_circle.js "$Q" "$((3*Q/8))" cut 0 soft "$amplitude"
  done
done
```

|Metric run|SHA-256|
|---|---|
|signed four-step original|3dc7b78c5ee4f17bee00d29df7c038ff9bffd7eeaacbf3688b8876eb92d1f6a7|
|soft three-step new metric|3902c3eb84315bbb17a60316e9b20a3f57928a3bdb901b757490a79df08d510a|

|Full angular $Q$|Radial RK4 steps|Waist amplitude|Relative rim Gram maximum|SHA-256|
|---:|---:|---:|---:|---|
|4096|1536|.00048|1.78094763e-5|7b9b71fbdc85f557273f2f0f9a695656053c9f9beb6f580e4b1f14c5d37164bd|
|8192|3072|.00048|2.69500757e-7|c1591671a55ec080dbc9e94c86414d68b26f988487675ea85694cddcbff85527|
|16384|6144|.00048|2.17860552e-9|2d7f53bd28545257bcffc35d1f4b3075d9ba5ef5a44fcbb9f094c9ed63bae961|
|4096|1536|0|1.79366997e-5|b6f16e6a59ee05e5cd5c163fdba38ed37ac8c37711d9dc593ebddc098dc20b09|
|8192|3072|0|2.71431191e-7|10cb5363e5b7eb19196b5a2f8948aebd5cbc3fb3c90f4892b9f268c413acb4a3|
|16384|6144|0|2.16730478e-9|04d11fcf313279269b266a0f3686bf5e59d4d8aefc483a2bd0275dd1d2fe823e|

For the three-step word the first curvature zero is at conformal time about .45170250443. All six runs end at the fixed strict-positive circle .4518025044302676, with radius .93510396753 and curvature .001123230697. The regular round tail has curvature .97708372976. The rotational reference has centered diameter upper proxy 2.88370378 and peak curvature 1.62175555. Those values belong to the reference. The original four-step metric is a separate comparison.

For amplitude .00048 the refined sampled peak Cartesian curvature is 2.97408540. The terminal minimum angular normal curvature is .40948407 and signed area functional is 2.93780335909. Independent rim tests use a spectral derivative on the full circle and a one-sided fourth-order radial derivative. For increasing resolution the largest Fourier coefficient of angular curvature in the upper 20% is 8.25e-7, 5.46e-9, 3.72e-12. The two final conformal Codazzi sup residuals fall from .02826/.01660 through .0003533/.0002396 to 5.62e-6/9.08e-7. The actual angular Cartesian derivative is taken from the independently developed positions. The three Gram maxima above concern the rim; the JSON includes the other sampled stations separately.

The radius perturbation is $.00048(f'''+f')$, where $f=\sin^3(3\phi)\exp[-t^2/(1-t^2)]$, $t=3\phi/\pi<1$, and $f=0$ beyond this interval. The three vanishing moments preserve the material period and the two marked axis radii. R1407 excludes extension of the zero-amplitude waist on this metric to the stipulated positive cap. The same argument leaves the finite perturbation open. For that perturbed word a sampled R423 boundary-order test at the displayed fixed circle gives an angular-curvature difference near −.01356 at a positive primitive-difference maximum for shift $38(2\pi/4096)$. Its full positive-cap matching, closed geometry and continuous error enclosures remain outstanding.
