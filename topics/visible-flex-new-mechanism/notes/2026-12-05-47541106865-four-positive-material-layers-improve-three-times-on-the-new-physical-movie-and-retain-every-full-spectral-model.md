# Four positive material layers on the new physical movie

Run47541106865/J145739338045 completed successfully on the actual47537600200 physical movie and its unchanged475273 initial metric. Four actual material layers were accepted at three physical times. All three independent grids show smaller relative Gram error at those three times. The first nonzero time remained unchanged after its linear model reached the prescribed solver limits. The physical image is unchanged by these material maps, so its curvature and reach defects remain physical defects.

## Actual behavior and unchanged reference

The source is7933fc1faab4939da7155c2767aa87793cde69ba/blob8d52253fc5cb99a9d6e4aa75866a21ddc9f389d7; the configuration is1132c242909c231fd714542b6f88be425bc3bab4/blobd55ee51faef9e8b5c78fe884a77904bdda3b97d5. The actual workflow trigger isd965c11d417fa2495506456349da3d4a7e700497. The saved initial reference remains66bf54dc688eda2a8a16c0ed455720db31dd520992712bec8695b6a488824a5f, extending the earlier16,620-point reference only by29 already checked samples of the same I0.

The continuation reused the initial29-point cache and the complete16,649-point endpoint cache of47540468872. Its corrected comparison projects the actual acceleration on the saved physical normal. The second-form error is8.112878424615388e-12. The stored normal is unit to1.12e-16 and its scalar product with the material helper's tangent cross-product normal lies between-1.0000000000000002 and-.9999999999999999. This proves the earlier24.99 discrepancy was the compared normal convention. No old source point or failed linear model was rerun for that correction.

The physical time stations invert the source ease function. At ease .5, time .5, a full first step reduces the working peak2.1491274707959076 to1.0780036544741205. At ease .75, time .6405638352103529, a first full step reduces2.195332832370245 to1.4319199473755515. Its second full amplitude raises the peak to1.471679526838618 and is rejected; half amplitude reduces it to1.135605684471074 and is accepted. At the endpoint one full step reduces2.380721043344301 to1.9818784737636768.

The first nonzero time, .3594361647896471, remains at its working peak1.3205060304673593. Its first model, and the second models at the midpoint and endpoint, reached both configured35-second method limits. Those three complete matrices and all returned payloads remain retained. No claim of optimality or lack of a material descent follows from these solver limits. The code stops the unchanged frame without rebuilding an identical model.

| ease | physical time | layout | before | selected |
| --- | ---: | ---: | ---: | ---: |
| 0.25 | 0.359436164790 | 0 | 1.318493699 | 1.318493699 |
| 0.5 | 0.500000000000 | 0 | 2.146306526 | 1.051858276 |
| 0.75 | 0.640563835210 | 0 | 2.155611768 | 1.127976285 |
| 1 | 1.000000000000 | 0 | 2.261344759 | 1.950885383 |
| 0.25 | 0.359436164790 | 1 | 1.319619504 | 1.319619504 |
| 0.5 | 0.500000000000 | 1 | 2.149922995 | 1.048009523 |
| 0.75 | 0.640563835210 | 1 | 2.199652079 | 1.120770602 |
| 1 | 1.000000000000 | 1 | 2.285446137 | 1.997882500 |
| 0.25 | 0.359436164790 | 2 | 1.320661647 | 1.320661647 |
| 0.5 | 0.500000000000 | 2 | 2.143841011 | 1.073114754 |
| 0.75 | 0.640563835210 | 2 | 2.186170633 | 1.153990474 |
| 1 | 1.000000000000 | 2 | 2.378689889 | 2.005294078 |

The table concerns finite independent point sets. The largest endpoint selected error among them is2.0052940780476023. None is near the required1e-6. No continuum or all-time metric bound is asserted.

## True derivatives and positive maps

The first nonzero material derivative was checked on25 actual points at steps2e-5 and8e-6, with normalized discrepancies3.629673625284153e-10 and9.905688779838103e-10. At every tested material amplitude the principal curvatures of the pulled-back field and the source field at exactly the same physical points agree to at most3.907985046680551e-14. Differences between curvature peaks on different material sample sets are sampling effects, not a physical curvature improvement.

Every accepted layer is identity on the two hard open strips. Its exact Fraction certificate gives normalized derivative norm below69/100 and determinant at least961/10000. A two-layer composition is therefore globally positive as well. The accepted full direction is uniformly shrunk slightly into the original coefficient box; components are not independently clipped. The common coefficient family uses zero initial layers and convex quintic interpolation in physical time. This supplies a defined positive C2 material family, while leaving its unsampled metric values open.

## Full finite models and both physical loads

There are seven newly assembled sparse models, each201324 by770 with5375244 nonzeros, and ten solver calls. Four models return successful finite solutions. They retain every inequality, bounds, primal vector, raw dual payload, physical and reference metric covectors, and the two normal pressures2Q:II and2Q0:II0.

| model | primal objective | maximum stationarity residual | maximum primal row violation | current pressure maximum | initial pressure maximum |
| --- | ---: | ---: | ---: | ---: | ---: |
| endpoint, layer0 |1.35396938258|3.72e-10|1.98e-9|4.614860744|4.647124804|
| midpoint, layer0 |.882308710662|4.56e-17|7.45e-10|.409915431|.944442098|
| ease .75, layer0 |1.16318338554|4.44e-16|3.90e-10|3.183602492|3.323181995|
| ease .75, layer1 |.844738016963|1.34e-15|6.78e-14|1.785546333|1.301322684|

Primal-dual objective differences are at most6.67e-16, but the raw support weights include small negative floating entries, down to-6.33e-9. These are numerical finite-model loads useful for selecting physical directions, not directed continuum dual certificates. Each payload is tied to its own frozen base_W, base_q, base_angle and base_J. In particular a layer0 load belongs to the pre-layer geometry, and the second .75 load belongs to the one-layer geometry, not the final accepted two-layer map.

The root's pressure convention uses the normal cross(T_s,T_u), opposite to the original physical adapter's normal. Any recipient converting pressure to that other normal must reverse the scalar pressure too. Direct contraction of Q with the actual metric variation avoids this convention issue.

## Retention, cost and concrete continuation

Scientific time is390.571897837 seconds; outer subprocess time including imports is391.524610964 seconds. The continuation makes33 new full source calls on298380 points, obtains10 source-cache hits, tries five actual amplitudes and accepts four layers. It repeats zero unchanged models, old fits, old path banks, old pose selections and physical optimization steps. Together with the first audit run, the scientific total is402.978197910 seconds and the outer total404.892013760 seconds; these totals include, rather than add again, the individual solver times.

Archive15941363320 has454901589 bytes and SHA-256263772d57ac639f01ae57c3d575ea312f26dfe2424dde327ddf51b56b9f64b7a, with30-day retention. The57877-byte summary has SHA-256f2a1142608835badeb19719742df6d233a4f748cf255ed5036a20368366309ec. [Complete file and25-member transfer manifest](../computations/20261205-new-angular-complete-material-return-and-transfer-members.json), e1344da2721fa3caeceb393bf4497277b064070e/ec18a4c0d3bfbdb66c86e0d3b605f54ed2535359, pins every file.

The working accepted fields are covered-selected-2-0.npz, covered-selected-3-1.npz and covered-selected-4-0.npz. Independent fields are independent-k-i.npz with k=0,1,2 and i=2,3,4. Each stores original labels x,u, a complete pulled-back W, its current G, the unchanged reference_G and the source coordinates/Jacobian. The full-time material definition is7546 bytes, SHA-2568e57da756853a19ee95099748078980c8f3ccee8d37bb9079402c2e2e29ea1f5.

The physical branch has received these exact fields and frozen stresses. Its next ambient changes can act directly on the already accepted complete material jets, with the same G0, without repeating these ten material solves. Independently, the root is testing a previously unexamined necessary lower-hard-circle distance condition on this exact initial geometry, using the retained fields and the reach required by the topic. The three unchanged failed models are preserved; no blind repetition is scheduled.
