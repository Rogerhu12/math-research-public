# Run 61. Complete terminal return of the three wide-track torus fits

[Run 46199049676, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/46199049676) used source `543a8b49fd7ca1e7791d8d290c3f3aa039dd51dc`. [Job 141146870558](https://github.com/Rogerhu12/math-research-public/actions/runs/46199049676/job/141146870558) succeeded. Scientific PID 3038 returned exit zero at 2026-11-29T00:15:39Z. Each of the 18 original stage records explicitly reported `complete`. Each family's original terminal evaluator returned all 69 requested physical measurements without any phase exception and all seven complete meshes.

The first three numerical columns below use the returned 4-, 8- and 16-interval stage diagnostics. The remaining columns use the independent physical closure measurement over 69 phases. Held distances are unaligned finite mesh lower bounds in the source's world units.

| Family | 4-interval Gram | 8-interval Gram | 16-interval Gram | Closure Gram | Closure absolute curvature | Ordered inverse normal chord | Held lower | Possible extra contacts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cartesian | 0.5200639583151532 | 0.9931951732648169 | 1.0469342895575977 | 1.0250990161591482 | 27.258737012077084 | 30.755270289723132 | 0.4650128456638313 | 0 |
| length-locked | 0.5029663166266203 | 0.6299524800774576 | 0.6120017658525457 | 1.0238144851320035 | 41584.74905821513 | 221.43422014941606 | 0.4650875216500062 | 0 |
| mirror | 0.5258247443441568 | 0.7068881498052779 | 0.6593676862373117 | 0.6229378425366627 | 22.351143422392273 | 28.673743729178433 | 0.4642513192866675 | 0 |

The mirror family had the smallest terminal physical Gram defect, 0.6229378425366627, more than 620,000 times the allowed $10^{-6}$. Every family's 8-interval stage defect exceeded its 4-interval defect. The independent 69-phase results and the observed refinements supply no convergent metric candidate. The length-locked space also developed a very large sampled curvature, 41584.74905821513, despite its moderate stage Gram score. The motion and finite contact counts alone do not satisfy the simultaneous metric and thickness conditions.

## Original input and output identities

The terminal note is `notes/run61-wide-track-torus-46199049676-1.json`, 12152 bytes, SHA-256 `bd602bcc8520a7a912d0e2b47dc7267d5ad19e7137949f55f0302476626815ad`, Git `20e51c8308dcaee5c67a0e6bd637211073203a56`. The request and immutable numerical source identities are recorded in this note. The 271-file inventory covers all original stage states, phase geometry files, three indices and 21 meshes.

| Complete object | Bytes | SHA-256 |
| --- | ---: | --- |
| Scientific program stdout and stderr | 188977 | `eab428419dd969a7d9fc4a05c49fbaa5188fa42efd9a1c2d27bc0075ab6df79f` |
| Decoded complete workflow job transcript (UTF-8) | 375134 | `eb12a91f5bca352a0d8e2877250ea7aee884a343a603e1a6b028e6c31585b0e4` |
| Scientific summary | 29202 | `75e73b40467e72d90ef47f058cc5e55b189e0019e43211056a00dfb11f754311` |
| Inventory of 271 runner files | 38897 | `e4b9c776d9a713a7e2095189a9a136d93557232b4f333c8cd0f175eb72c7d017` |
| cartesian closure index | 32059 | `e682154b620c311516623e715fd300b098f6277d2e567c821f4d50c1c541a73f` |
| length-locked closure index | 32063 | `886c77b120bad85237e67733b5ae8fe105fd3e2516dc16bdfb864cda10f077bd` |

The final coefficient identity for each closure was returned by both the scientific process and the terminal observer.

- cartesian uses `2d14dd4634f6eea4bf2f065c99e8f0a02e58d7551ede93d8434330bc17a2b6e5`.
- length-locked uses `ecc3c9e24a865d483a9c442353788b6279c4dffd7108b9db629cef472b9a2f99`.
- mirror uses `6d6b718e571350a77741a2f84de7da036a04720cae3812061cc39f81747bbb54`.

The original live note (Git `72f4144cedab7c9e567b100cf8936c821f296cc9`) supplied the first two closure index identities individually. The original identity-only observer recorded the whole terminal inventory hash without enumerating its 38,897-byte manifest. The individual whole-file hashes of the mirror index and 21 meshes were therefore unavailable in the published terminal note. Each of the 21 actual meshes was counted by its own family's successful terminal export.
