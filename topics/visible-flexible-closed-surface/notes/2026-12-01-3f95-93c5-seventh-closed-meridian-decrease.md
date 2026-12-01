# A seventh complete strict decrease on the original closed R395 metric

The sixth additive physical field has SHA-256 `93c5bd81d6bdeef00d20fa51393ddeea207dc27853909b4b16d7bcd99f85766e`. It is added to all five Cartesian groups in R458, ending in e7c42f, before applying the unaltered f0006a78 material map. Its 56 meridian spans and spatial frequencies through 17 give 2,915 additional Cartesian coefficients. The inner equatorial parity pairs and outer clamped two-jet retain the closed surface and its material equator. The actual physical solver accepted two steps on each of four radial–angular grids, giving eight steps in the archived position. Curvature proposals used the native Hermite knots and all four earlier physical span counts together with the new count 56. The arclength tables give 85, 8 and 39 extra radial sites on charts 3, 4 and 5. All their entries agree bit for bit with the sites used in the actual solve.

The complete signed Gram certificate at 1,536 angular nodes and 2,048 reference panels per regime gives
\[
  \epsilon(\mathrm{93c5}) \le 0.08403000000000001
  <0.08410781402047975<\epsilon(\mathrm{e7c42f}).
\]
This comparison includes the entire closed material torus and all phases from 0 to π/2. It uses the finite-degree fourth-order angular estimates and radial mean-value enclosure as in R458. The marked support is localized in true meridian arclength. The 1,334 closed terminal leaves have total exact width 13273736040497248972947137341947904/2^112. The retained 9ac32734 band has its original complete bound from R443, below 0.000000598751.

| Level | Tested | Paid | With mark terms | Unpaid |
|---:|---:|---:|---:|---:|
| 0 | 176 | 13 | 0 | 163 |
| 1 | 326 | 127 | 10 | 199 |
| 2 | 398 | 31 | 0 | 367 |
| 3 | 734 | 331 | 0 | 403 |
| 4 | 806 | 780 | 0 | 26 |
| 5 | 52 | 52 | 0 | 0 |

The parent witness uses chart 5 at radius 0.5182006543075246, angle (12109·2π/16384), phase zero and vector (1, 0.064453125). The new field itself has a true lower bound above 0.08332485118323027 at radius 0.26669061707523245, angle (11985·2π/16384) and vector (1, 0.3515625). The complete Gram receipt is `36b690c3031735f92812dc3a26b72d07d76d4c45095b2d05a877bcf063e1f04f`. The new-field point receipt is `0826f98cf60e9b96e38ac724a2b63a2fba77a61fc2e3892c32c04c007914a85f`.

| Independent radial × angular grid | Angular offset | Added physical knots | Gram peak | Largest absolute curvature |
|---|---:|---|---:|---:|
| 74 × 113 | 0.371 | no | 0.08345435858721 | 2.593907627024 |
| 103 × 157 | 0.873 | no | 0.08347379915964 | 2.594234819364 |
| 169 × 211 | 0.347 | no | 0.08349457490656 | 2.594677963416 |
| 117 × 192 | 0 | yes | 0.08325696591219 | 2.595539155032 |
| 143 × 223 | 0.293 | yes | 0.08344365886102 | 2.595514906288 |

The directed initial diameter is below 3.831524375079434. The fixed material equatorial chord gives an O(3)-invariant displacement above 0.19300000000663. The four geometrically distinguished mark centers have vertical transversality above 0.1171746244351. The endpoint chord joining centers 2 and 3 changes by more than 0.1389955450044. The complete normal tube for this new physical field is an independent calculation.

```sh
node scripts/3f95_short_waist_d2_sixth_physical_group.cjs solve INPUT INPUT/angular17-radial56.json
node scripts/3f95_short_waist_d2_sixth_physical_group.cjs gram INPUT 93c-gram.json
node scripts/3f95_short_waist_d2_complete_free_equator_tube.cjs INPUT 93c5 size 93c-size.json
node scripts/3f95_short_waist_d2_complete_free_equator_tube.cjs INPUT 93c5 tube 93c-tube.json
```
