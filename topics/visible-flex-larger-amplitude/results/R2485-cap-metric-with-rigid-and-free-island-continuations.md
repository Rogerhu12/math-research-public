# R2485. Direct cap metric errors with rigid-island and freely fitted physical continuations

On the fixed R2151 reference metric, a complete Cartesian cap correction in quintic splines at scales 8, 14, 22 and 31 gives the following independent material-grid checks. The cap displacement extends by the exact native shoulder two-jet, and the held grid has 169/249/227 sample parameters for shoulder radius, cap radius and angle. Entries are maxima of the whitened Gram operator norm in ppb. The near-parabolic column restricts to $|K|<.012$. The last column is the largest sampled absolute principal curvature over the cap and checked shoulder.

| $t$ | Cap | Near-parabolic | Shoulder | $\max|\kappa|$ |
|---|---:|---:|---:|---:|
| 5/256 | .345531 | .341564 | .164626 | 2.998129 |
| .0199404296875 | .349134 | .346171 | .160509 | 2.997897 |
| .31640625 | .664192 | .663797 | .192969 | 2.875248 |
| .443359375 | 1.048980 | .987663 | .457099 | 2.845910 |

Every cap maximum occurred in the negative island. All six shoulder/cap position and derivative matching checks were below $2.7\,10^{-15}$. The fits are physical position corrections, and the maxima are numerical mesh measurements. To reproduce, use commit 6fd16998304f20d88a1acde39d9e74d14fdbd5e9, run 48934785530, artifacts `full-material-disk-0` through `full-material-disk-3`. Each JSON pins the corresponding coefficient archive.

A second construction fixes the whole rectangular island core $r/R\in[.37,.92]$, $q/\pi\in[.166,.334]$ as a rigid copy of its initial material. An optimized six-parameter pose, a quintic transition and five Cartesian spline levels join it to the same cap and shoulder. At 5/256 the transition's held maximum is 599367.49 ppb and the full checked curvature maximum is 3.0429481. At .31640625 these are 21992818.73 ppb and 4.902737. The seam two-jets still match within $3.4\,10^{-15}$, and the metric is exact on the core by construction. This quantifies the cost of this particular finite-width rigid graft. The free cap fit above uses the actual nonrigid motion on the island. Public commit 609c0fde1b3b6b757af0f4ffca24c261ddfa89f0, run 48939019362, jobs 150519216740 and 150519216810.

| Public Actions artifact | Result JSON SHA-256 | Downloaded archive SHA-256 |
|---|---|---|
| full-material-disk-0 | `577620535e09841bbb4fa020c240dc2adc723f6f15a2c15cc7576abc2cf51ffb` | `6759d9f3e69ae2f9b24dee8374a519c1d69d95cdaed2478539fb57cbb7cfce10` |
| full-material-disk-1 | `10fa0b3b9803de3d73fb95ec52270fae3ef744acd5871572e8f0c02dbe054da4` | `06d85eb1c58c0526a0d328ba468d69099b13102f976343f67ad27c74e12c4b8f` |
| full-material-disk-2 | `6913face8d146372f155fdb993c1144007e25b72ab69bcc6a3fb1bb211f2b6ac` | `c1a7895da606d46c7513d88741ef261e10495677269101a57855d21649b8ee94` |
| full-material-disk-3 | `ffaab0ecff93025a4419acf07768755b7b8cddff819fc6fa57eaf9f72ab279d6` | `d4e0bd4152e44067a786bcf3b7f61514a06400d782d34f9005dd1ce1ff482d1e` |
| connected-island-0 | `397e2d7bc363cbff766081b9a61c4ac0ed67b0ed0f6c1f6128de1bc44267ef77` | `3843d0d48ee45b624e06eefce59ceedbe94d65f40ab2212f504b9fb428a93e85` |
| connected-island-1 | `5dbb3c189c7a6a803d9b43a89e11aec2410c5294ada6a5a74b7ea0a0ccf6c3dd` | `ca6c68ea755ffb5eb3c5dc2689cc6d4e5d9c57d42e60742500b9c2efa92fb851` |
