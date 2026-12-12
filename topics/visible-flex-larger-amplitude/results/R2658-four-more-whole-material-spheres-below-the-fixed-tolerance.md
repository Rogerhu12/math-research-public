# R2658. Four more whole material spheres below the fixed tolerance

**Four more whole material spheres strictly below $10^{-11}$.** With the unchanged initial map of R2530 B and exactly the position space of R2634, the relative spectral Gram error is less than $10^{-11}$ at each of the four clocks represented by the binary64 numbers
$$
 .697,\quad .703125,\quad .776,\quad .856 .
$$
This holds simultaneously for every material point and direction, including both seam sides and the polar limits. Together with R2614, R2626 and R2638 this gives seven clocks on one common position refinement with that same bound, spanning the three indicated pairs and the single $.622$ clock. The intervening intervals still need separate control.

Use the real construction of R2614 on the fourth-layer positions of R2530 B higher, including the three earlier B layers evaluated on their unchanged cubic time rules. The final increments are the actual Cartesian coefficient vectors in R2634 parts 3 and 4. Use the dyadic knot vectors of both added layers. No component of the initial metric is fit to these measurements. The joint knot union has 1,234 shoulder and 802 disk intervals in each case.

Apply the R2594 integer convolution and Bernstein test to the two matrices $g\pm10^{11}(g_t-g)$, with its exact sign conventions, denominator clearing and analytic cancellation at the poles. The harmonic support, exact pole equations, coefficient bounds, $2^{-84}$ quantization and tail allowances are as in R2626. The smaller multiplier makes that same allowance valid here. Every one of the eight chart computations gives a strictly positive lower bound after all subtractions. The least exceeds $4.74\cdot10^{-6}$. This proves the claimed strict spectral inequalities with the prescribed labels. In particular it closes both ends of the short interval $[.697,.703125]$ on the same mesh.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/efb352828529bdd7b284df2c529ab2d27a0fe1b9/.github/workflows/larger-6b811939-streamed-native-hermite-and-exact-quadratic-restoration.yml) · [Public run 48954924037](https://github.com/Rogerhu12/math-research-public/actions/runs/48954924037) for the physical inputs. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/a2453adfe026e2ed9b4f56bc9c8cbeb5d629eff5/.github/workflows/larger-6b811939-whole-sphere-bounds-for-five-physical-triple-knot-positions.yml) · [Public run 48961437681](https://github.com/Rogerhu12/math-research-public/actions/runs/48961437681) for the independent interval proof, parts 0–7 in successive shoulder/disk pairs. The rows are part, chart, number of intervals, least certified margin, unresolved count and list, and SHA-256 of coupled-report.json.

```
0 0 1234 2.459281327698697e-05 0 [] 3e67b2197dea98b427a20e52e35bd2fe08d335c6acb2b61b4df3372ef874531e
1 1 802 0.021215741615739046 0 [] 14cc08a3b1cce36a4a4229c6114347934c2203da450a8510ce9ba7a6644f8839
2 0 1234 1.3559208251570346e-05 0 [] cfef0c7d7ba6067cfc5ad5d2edac788d1739366908d895d1199979622e58680e
3 1 802 0.0011036309134730754 0 [] d0dce3ae69fc63687a2ddd2b77cd362deeafb8259b86adf4d7f313bb3ceebf3d
4 0 1234 1.8780070812518585e-05 0 [] 985b1766b86f570822c481fb4cbe88c1550a3d47e84ce38f2a5dd77eddc922b9
5 1 802 0.0040425794508054036 0 [] 08026e677771b66ba79b92c44e23363f64993b3ffb7cd0ac791610836b47c5a6
6 0 1234 4.748655871213025e-06 0 [] 918dc4f483727cc006693982b2ffbaeafe6b357c49bf96c7979e49aa8714dcdf
7 1 802 0.030536393290118168 0 [] fbce032e386a689792cc5fbfc8ebfb0ae093e5c721c6ef3243e9c68f58ea3df7
```
