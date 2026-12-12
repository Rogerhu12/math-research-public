# R2678. One common refinement crosses the threshold on nine material spheres

Keep the R2530 B initial surface and the **same four spatial configurations** of R2666. Let $E_i(t)$ be the true all-direction, whole-sphere maximum in ppb, as there. The fourth uses the R2634 native knots at every time in this comparison, with no alternate choice at the early clock. The set is
$$
 S=\{.015225383132953851,\ 81/256,\ 133/256,\ .622,\ .697,\ .703125,\ .735,\ .776,\ .856\}
$$
with decimals interpreted as binary64. For every $t\in S$,
$$
 E_3(t)>.01>E_4(t).
$$
At **each of the first two** clocks we have in addition $E_1(t)>E_2(t)>E_3(t)$. Over the whole nine-clock set the true maximum drops from above $.07949468$ to below $.01$ in the fourth configuration. This is a single comparison with shared spatial rules. No estimate between these clocks follows merely by taking their maximum.

**Upper bounds.** R2614, R2626, R2638 and R2658 give seven of these upper bounds. For the early clock use R2634 part 0 in place of the final field in R2630. At $.735$ use the exact same construction with its own stored vector. Apply the R2594 integer convolution test of R2658 with multiplier $10^{11}$ and the same $2^{-84}$ quantization to both signed matrix fields on the union of the dyadic and graded breaks. The first two records below are at the early clock and the last two at $.735$. The test on each side covers the full continuous radius and angle. All four least margins after rounding are above $3\cdot10^{-5}$ and each unresolved list is empty. Thus the strict upper bounds use no spatial sampling assumption.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/efb352828529bdd7b284df2c529ab2d27a0fe1b9/.github/workflows/larger-6b811939-streamed-native-hermite-and-exact-quadratic-restoration.yml) · [Public run 48954924037](https://github.com/Rogerhu12/math-research-public/actions/runs/48954924037) for the physical positions, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/a2453adfe026e2ed9b4f56bc9c8cbeb5d629eff5/.github/workflows/larger-6b811939-whole-sphere-bounds-for-five-physical-triple-knot-positions.yml) · [Public run 48961437681](https://github.com/Rogerhu12/math-research-public/actions/runs/48961437681) and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/769036bee3946845b0c1b492ff69998388b1cf11/.github/workflows/larger-6b811939-exact-material-tests-of-the-remaining-five-triple-knot-positions.yml) · [Public run 48965982484](https://github.com/Rogerhu12/math-research-public/actions/runs/48965982484) for the two pairs of signed upper bounds. Each record gives part, chart, cell count, minimum remaining margin, unresolved count and indices, and SHA-256 of coupled-report.json.

```
8 0 1234 4.534076151563104e-05 0 [] b1978b100ecc5120c881d4798f039036cc4d5b068756d31b55132db8f5e53394
9 1 802 0.5205390309464809 0 [] 834395b353359a90276fb2fefe65c6823de3cf1d17038e4a09d69ed5de024ea7
0 0 1234 3.0471375568197917e-05 0 [] 627e9ef0d690d0ff1821e7d85fd473dd1bce0f8e780289c0ae3c670ad04f79f5
1 1 802 0.0040092946593958045 0 [] 817d5aa5bf778dd347a72376238b4b27b0f8ac9363a982ca4308b9cf0aa17c6f
```

**Lower bounds.** Use R2630 without changing its first three positions, R2666 at $81/256$, and R2626 and R2638 for $133/256$ and $.622$. For the remaining five clocks these are the independent point witnesses. The angles and radial parameters are exact binary64 numbers. Divide the disk radius by the full chart radius for the table.

Time|Chart|Parameter|Angle|Value at level three
---:|---|---:|---:|---:
.697|Shoulder|0|0|.051037190840560596
.703125|Shoulder|1.6870408129679095|1.1985222037853471|.0394688025850033
.735|Shoulder|1.6870408129679095|1.2123415263084694|.032563733348158826
.776|Disk|.7576880033596942|0|.028333991527183387
.856|Disk|.7490137324561651|.0008475851147514984|.03091208436847889

Using the R2614 generalized eigenvalue formula on the exact tangent expansions, 640-bit balls give errors below $10^{-15}$ ppb relative to the displayed binary64 values. At the waist use the first radial segment. These computations retain the original three common B layers and select the $(434,284,83)$ physical position on top.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/0c6d2fc5448b5a76e7738fd149587b5e0c1393da/.github/workflows/larger-6b811939-signed-material-witnesses-on-the-nine-later-fine-clock-positions.yml) · [Public run 48964581220](https://github.com/Rogerhu12/math-research-public/actions/runs/48964581220), parts 0–4. SHA-256 of the five coupled-report.json files in part order ($.697,.703125,.776,.856,.735$).

```
d200f67f118f52f8f95dbe2a6968aade8d9900cdb672b0b77ac46fea158d3eff
4f4e606203269866f2ab5ae3c084799bb6337ab185ada9ed06322e342a10fe75
143a8fbd36683b6287c00d1a353b38a70da6677d1c564ca951bd459278543c69
b1ee0f4d17e07c566a657b9ebc42e49e992f41b9286888ee7772e8cb936fb28d
91557f769333fd51f7199b918b5167f22a82f3571fbc8c5a3f1d17e729038672
```
