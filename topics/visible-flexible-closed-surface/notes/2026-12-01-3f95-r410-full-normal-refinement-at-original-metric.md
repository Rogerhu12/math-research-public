# A full-domain strict refinement of the original R410 metric

Run 46545439416, job 142294815638, rebuilt the eleven original physical stages. The complete input metric is R410's reference coefficient 796a59edc13bd53d8c6ce5e4697bcf163fa9672021bd8577069ca48911fc0dfe, archive e00e848a515e89bdf0af9199a6d16f0d1f805c05f2482affd7e9bfffde63fd78. Its literal parent is 1547c2bc7aa3328a95b3c3403225ab8f7a26239bdc0ca9d1e6bd38f3e976c520, archive 6e048c8f3729adfdcf157b21ce75bf2a71aa5db419dc902ddac35173977daef7. The run finished on 2026-12-01 at 01:07 UTC. The workflow is frozen at 7386048695 and its scientific sources at 50497e25d.

A 128-span coupled position solve produced bda52d2c7edeae0cee1f68e131f8d96173a6640ca28539479e6312b418ab599b. After doubling the actual radial space and increasing angular degree, the signed contact solves produced coefficient 3a3673415911ff7e42f332ea8afa6298f8f5ee31553a72cb9332dc313eca, archive 075688c70905ddbc7ee48fb27441352da162d5c7efff375f3c50c9f46294de2a. The reported terminal contact involved 22,102 unknowns and 516 stored lower diagonals. Its relative normal residual was below 7.69e−13. The three terminal sampled peaks were 21.18532, 22.17123 and 21.19719 parts per million.

The original parent has a certified single-point lower bound of 27.242910722631153 parts per million. The new child has a complete relative Gram upper bound of **27.242651270439567 parts per million** and its own point lower bound of **25.345616348849283 parts per million**. Each radial cell encloses the original ODE solution, true arclength, both signed tangents and their radial variation. A trigonometric Bernstein inequality encloses both Rayleigh signs between angular nodes. The four moving chart intervals have total rational mass four. The stationary charts and registered collar use their own unchanged metric, and rotation supplies the entire phase interval. Thus the two complete-domain errors decrease strictly at a common fixed metric.

| Angular count | Radial rows tested | Unresolved rows | Paid radial mass |
|---:|---:|---:|---:|
| 384 | 4104 | 4104 | 0 |
| 512 | 8208 | 7949 | 255/2048 |
| 768 | 15898 | 5041 | 283591/102400 |
| 1024 | 10082 | 372 | 8099/2048 |
| 1536 | 744 | 22 | 32757/8192 |
| 2048 | 44 | 0 | 4 |

The final independent experiment constructed two narrow Cauchy bands on charts 0 and 5. Their archives begin 34d018b7 and bb13685f. They share the literal coefficients of the equatorial signed-arclength knot. Their respective independent sampled maxima were .630914 and .101670 parts per million, with sampled absolute curvature below 2.283115. The bands have free outer boundaries. The closed 3a367341 field still has a point error above 25 parts per million. Its complete normal tube, material displacement and meshes need their own certification.
