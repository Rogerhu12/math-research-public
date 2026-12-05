# Eighteen spatial Poisson fields and both material coordinates do not close the static polar bridge on its fixed reference

Run 47482081604, job 145555118809, continued the fixed-waist Cartesian field and selected conformal reference from [run 47477104326](../notes/2026-12-05-47477104326-distributed-cartesian-normal-fields-and-both-material-coordinates-on-the-enclosed-polar-metric.md). It restored the defining physical field, the capacity calculations and the reference hash `94afc829581b1fb47bc571ee37b448c479655b06eb384b7402de1aef6eeb5df6`. The eighteen new Cartesian displacement fields were derived from differences of the actual and reference conductivities and the bounded mean-curvature Poisson equations. Both positive material labels, real curvature and the two ordered normal balls entered the physical updates. The first stage accepted 24 of 26 directions and the second accepted 23 of 27.

| Held quantity | First layout, last stage | Second layout, last stage |
|---|---:|---:|
| Relative Gram error | .164515575 | .164515684 |
| Generalized first-form eigenvalue range | [.858726, 1.164516] | [.858726, 1.164516] |
| Peak absolute principal curvature | 3.26982648 | 3.26982644 |
| Two signed normal-ball penetrations | .00772067 / .00132287 | .00772067 / .00132285 |
| Antipodal sample diameter | 3.600000897 | 3.600000897 |
| Lower bound with the two radial reference factors free at fixed labels | .134393 | .135666 |
| Squared single-capacity residual on the fixed reference | 35.1901124 | 34.2646793 |
| Sampled two-boundary relative-error lower quantity | .0259997 | .0261520 |

The last finite displacements from the preceding stage were .00224636 and .00224624 on the two layouts. The first-stage Gram errors were .169763 and .169789. The earlier parent field had errors near .1583. These updates reduced some curvature and ball defects while leaving larger metric errors than the parent. A separate reference-only fit changed the single-capacity residuals to 34.979525 and 34.038390. Its 624-cell reference curvature enclosure was $[-2.15377,2.68098]$ and its conformal length was fixed by construction. The finite physical field, generalized moment fits and sampled boundary lower quantities do not certify an exact immersion or an impossibility theorem.

Archive `15918802373`, 189056096 bytes, SHA-256 `e71a9a7f7d83c9d91569bd55f488d4f26ee959d9ab91bc4382bcb4511d8962d3`. The terminal stage definition has SHA-256 `96c5d4491d6842dfddceedab0b7015617a2ad0cd4f1937ed32b51505a3fc419b`; the two final complete six-jet files have SHA-256 `298ffacb9fc7852f08fbcc206e7a4e5dceffe32ae962274879d340f4edca36f9` and `6b161e667e64f3121f5c0c7ce98c8d9b5ce5c8a403d9e9d0991c427aa17014c1`. The separate alternative reference is `66435a840eb305193ba9c9ad3602ce97bcd18f1c6b805d9c24a415272ab819e9`. Source `adf02a6a1d06730bdd9551c779781ea1401d20d8`, input SHA-256 `d8085eef664b8e0590fd3674847833bec78d2a88122021d0844926291b4a8fd5`, trigger `1bcafd869bcc9b0c4d08fddd56aee57d8ea3b11d`. Scientific time 2947.246 seconds. [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47482081604)
