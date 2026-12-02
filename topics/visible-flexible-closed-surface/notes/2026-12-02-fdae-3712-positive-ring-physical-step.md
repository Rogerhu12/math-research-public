# A physical decrease on 3712 with both elliptic circles recertified

**Numerical Gram evidence; proved positive definiteness on two entire material circles.** The actual 37120c53 field on the frozen R435 metric `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d` has a ten-grid joint peak of 3549.00784331 ppm. One accepted Cartesian step, in the original 512-span/degree-97 representation with 50,274 controls, gives **3479.40627671 ppm**. The new field's label witness is greater than .1960089291073, its sampled maximum absolute curvature is at most 2.698083332. The new field does not yet have a complete metric or normal-tube certificate.

The objective is the full ten-grid signed spectral smooth maximum with temperature 35 ppm. Its physical native adjoint gave −2.8529504568966 versus −2.8529504534844 from the actual centered difference. A Sobolev inverse with length .015 and nominal 90-ppm step accepted the full fraction. During acceptance, 17 radii v in [.28,.32] and 385 angles on each flat chart retained positive shape matrices, with sampled minimum eigenvalues .00073172085 and .00065812301. These neighboring observations alone are not the full-circle proof.

The physical ring is r=1.02+.1v=1.05 at v=.3. Its native coordinates are (r−1)/flat=5/12 on chart4 and (rf−r)/flat=7/12 on chart1. An earlier trial ec33d4a2 mistakenly froze native x=.3. It lowered the sampled Gram but did not establish preservation of the R471 circles. Correctly freezing all spline controls that meet the intended rings and a neighboring row suppressed the tested a925 direction and gave no accepted step. The present step releases those controls, tests the correct rings, and certifies the accepted new field itself.

The existing directed consumer uses 8192 arclength panels and 12,288 full angles on this literal new field. Its outward spline/arclength enclosures and angular Bernstein bounds give:

| Chart at v=.3 | Lower bound on oriented L | Lower bound on unnormalized det II |
|---|---:|---:|
| 4 | .001127735073 | .0000007787869110 |
| 1 | .000723963354 | .0000001290063126 |

Both matrices are strictly positive definite on their whole circles. The original co-rotating phase formula transfers the statements through every phase. The proof method is the [original directed repair consumer](2026-12-02-2f975-fixed-restored-two-complete-latitudes.md); the bounds above came from the accepted field's own receipt, not the parent's. Positive definiteness at every other radius with positive intrinsic curvature remains unproved.

The field coefficient SHA-256 is `ebff7412e4cd9957c748911a8f18ab11888ede5643eaa8085b789ca21341a661`; NPZ `e23a4a23cfcb3fae0735878fe3c3911a340797d1a21869bba58d482afa984da0`; optimizer stdout `d6d44f73259e2b1473b9d6cd1d6fd2ae31bf9c8ba3e2cd5968f6f3d72bfe0572`; directed JSON `330f9d0436b9b7f584f8f24d9023704f0f40b936e262adeff1bc5bdfe1e12455`; source `fa014ce277d825403c8e847fbff3c232891659d4ff06ecc4826f42986d146635`.

Use S for the topic scripts directory, G for the R435 reference `positions/waist-design.npz`, and P for the 37120c53 positional archive of SHA `138bc057d734a6f0ab898dcbcabd83211ec1e5431f1651a3d479aa6add4679cb` from [the three signed-curvature steps](2026-12-02-2f975-fixed-three-signed-curvature-steps.md).

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u "$S/fdae-fixed-branch-walls-softmax.py" --scripts "$S" --parent "$P" \
  --allow-parent 37120c53be85cfff6e7d3aa39a2c60e73c139d7c60e3ec479c2904e0fdbb110a \
  --reference "$G" --out 3712-walls01 --spans 512 --degree 97 --temp-ppm 35 \
  --step-ppm 90 --steps 1 --ell .015 --gains 1 .3 .1 .03 .008 .002
python -u "$S/2026-12-02-2f975-fixed-directed-flat-ring.py" \
  3712-walls01/step-1.npz "$G" ebff-ring.json --arc 8192 --n 12288
```

The executor was replaced after this experiment. The producer was reconstructed and its complete byte SHA matched the original exactly. These results count the already observed accepted step once; restoration is not a new physical step.
