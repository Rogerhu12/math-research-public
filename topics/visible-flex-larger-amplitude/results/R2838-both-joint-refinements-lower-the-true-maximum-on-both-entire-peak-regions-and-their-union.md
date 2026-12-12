# R2838. Both joint refinements lower the true maximum on both entire peak regions and their union

Take the three actual embedded paths in R2794, with the third extended as in R2774. The two **strict joint refinements** now hold on each entire component of R2738 and on the union. These are open bounds in ppb on the true space-time maxima for the fixed degree-eight scheme and the original B initial metric.

Closed times|26 clocks|38 clocks|62 clocks
---|---:|---:|---:
$[1/3,3/8]$|$(467.69,787)$|$(37.9289,81)$|$(.52842466,9.86)$
$[5/8,2/3]$|$(566.448,931)$|$(321.785,520)$|$(.78190,8.90)$
Union|$(566.448,931)$|$(321.785,520)$|$(.78190,9.86)$

Use R2782 and R2794. Only the top right entry needs more work. Use intervals 20 and 21 of R2738, split at the stored $17/48$. In both apply R2758 at 41 nodes with $d_9=12$, spatial grid $72,480$, and the very same arithmetic reserves. On both intervals all 1234 shoulder cells have sampled correction below 1.307 ppb and extended initial defect below .0423. On all 812 disk cells use 1.183 ppb and .078. The mass, frame and transformed speed checks are below $.013,4.8,.00176$. The result is
$$
 1.415\left(\max\left\{\frac{1.62(1.307+.5)}{.9577},
 \frac{1.266(1.62)(1.183+.5)}{.922}\right\}+.013\right)+.013+4.51<9.86 .
$$
For the lower bound use the R2726 point calculation on the shoulder at time $.34205104166666667$, $x=1.2699605745556104-2^{-40}$ and angle $.6341733170269214$, reading the decimals as binary64. The result is $.5284246632381484$ ppb within $10^{-10}$. Also the third-grid quartic at $.33996770833333334$, $x=2^{-40}$ and the same angle gives $34.0190205415678$ within that tolerance. Hence time degree alone also gives a strict decrease on this whole early component of the third grid. No bound across the complementary times is inferred.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d9e3db0aef8cb8dc00675b0c592e08ff38f75fb6/.github/workflows/larger-6b811939-the-full-physical-time-and-sphere-on-the-third-b-grid-at-both-peaks.yml) · [Public run 48971834449](https://github.com/Rogerhu12/math-research-public/actions/runs/48971834449) parts 4–7 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/014bce08e52de59add6266163490515dda3caa5b/.github/workflows/larger-6b811939-verify-the-residual-at-the-new-common-clock-on-both-of-its-closed-neighboring-pieces.yml) · [Public run 48974316131](https://github.com/Rogerhu12/math-research-public/actions/runs/48974316131) part 1. The coupled-report.json SHA-256 values in that order are

```
dfd53de1c1f661a795d86f3495215beb4c6792d17945995dc991b149e6a86a9c
3e3203d25632b2518c47d21a096885c4e81f52b98b0d287a29cd92b63ef05472
4f1070c133d40b3bd04035402c5da6bb08f73e76f180a3a8567f0875466ec349
dd2bb7c3431f14d18fc41794cba0a544cd1cb06552d85c9a7836e1f719aea741
c2e62af3be3c6e398f20eff0de6a8c9fd12e92b2a87a9efe487c833fc2784294
```
