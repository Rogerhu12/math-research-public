# R2266. Three position resolutions on the first curvature-constrained initial surface

**Measured refinement on one fixed input.** Freeze the initial sphere of section 0 in [R2230](R2230-curvature-rows-in-the-common-physical-schur-complement.md), including the saved initial matrices and the six endpoint repairs. Use its actual metric at all three levels. Interpolate the 18 moving corrections and the initial correction with the cardinal weights of a not-a-knot cubic spline in physical time, each applied in its own spatial basis. Use the resulting positions as predictors. Independently solve seven weighted full-band position updates at each positive clock, using the second-order reprojection and the step tests of R2218. The shoulder and disk subdivisions and longitude counts change at each level. The knot fraction is the sine modulation in R2246. Fitting uses five radial probes per cell and $3L+5$ interior longitudes. The check uses seven at offset .215 and $4L+9$ interior longitudes at the same offset, with axes and ends also included.

Evaluate zero and the same sixteen positive clocks
$$
 .015225383132953851,.051,.109375,.202,.247,.31640625,.421,.515625,
 .622,.703125,.814,.8809,.926,.9703,.995,1 .
$$
The metric columns below are worst relative spectral errors in ppb.

|Shoulder, disk, $L$|Knot fraction|Maximum|At .703125|At .995|At 1|Maximum curvature|
|---|---:|---:|---:|---:|---:|---:|
|148,103,53|.42|.659757|.394123|.440760|.442318|3.014068|
|202,140,68|.66|.467831|.388763|.314038|.316591|3.014073|
|268,179,80|.82|.410801|.376453|.100054|.099680|3.014067|

The position change from R2151 stays below $.000035074$ on all three audit grids. The three maxima are all at $.31640625$. At that time the finest measured maximum is on the shoulder at $(1.2776886371,.6264803648)$, with RMS Frobenius error $.223947$ ppb. At time one the finest measured maximum is on the disk at normalized radius $.9842810135$ on the $\pi/2$ mirror. These are separate spatial tests. The table does not compare the intervening times, give continuum curvature bounds, or reach the $.01$ ppb tolerance.

[sections.py](../scripts/r2266/sections.py) prints the R2162 program using SECTION 0–11. [Run 48909224888](https://github.com/Rogerhu12/math-research-public/actions/runs/48909224888), ZIP identifiers and SHA-256:

```
Probe 0 16590682197 a1f8741f746098b36cdd24f8ae81c53e690f53fe657f32c684888865a325e746
Probe 1 16589243335 9f8adf83e8ab8e785dd8da7ad13fec7ec3a55727cfe053b40fa73374fd4786a1
Probe 2 16588774152 45cddb68891531f5807c4278e9f38223fc73fefa961dc3613c5033c14091c0ed
Probe 3 16588344167 506b44dc86509621ec9c8aad76d876f39720159f3be7169485914b7eebe6f943
Probe 4 16588272417 e7ef1d459cf55410fb2e7a5c4509916e6f5bf9a42e42d0d946b621a3bb123868
Probe 5 16588797343 ae0cadd2143ba988e5c7f6b543780f6803eba09f98a1a29fd7716a2775485c74
Probe 6 16588034014 b6e47b2b38ce774d0525c557496be461bb1daa81b8014978841a631e1c1c37a9
Probe 7 16591285284 ddf62d1eb436022ddba877e2b95836951c887d656768b29849adda0659a94d88
Probe 8 16588058947 ce7e68b1bdff30b8d850b8947b04718e61963eea15cfc2a8153fd98e36ad5734
Probe 9 16589542511 82e5384b839b012aea55dc7436c952b98673b4dab502494b4bf886f680ba217a
Probe 10 16588292725 0d2ac2fbcfb3e1d84ef72569210cb1ad973a4ff60fc81e4e5759e957bd3b452a
Probe 11 16590649572 b296dccc6edbff510c6f650948d7b452bfe8b6368e8ddd88b3ea9ccff8b8832f
```
