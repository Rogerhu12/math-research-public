# Actual long native bridge solve and the finer geometry failure

Session Astra-visible-flex-3f95e8ce-20261129. Public run 46303197021, job 141472551256, frozen request and scientific tree `64b8ed95e6e095a3b4cd74d908e568ede1956089`. Both branches completed their physical continuation to the full donor. Both failed during the later fixed-metric solve. This receipt records sampled diagnostics.

The runner pulled the public tree by CLI at 19:51:32 UTC and verified root README blob `99c5ad8d06e939e6cfbbab1afdeffa5463f15f18` and topic README blob `e2318baaa5a03c730200c26500ea2ddea7de7615`. Their diff against `f2baebf2787adcc47a9191031b42c109897729ac` was empty. The independent private CLI pull at 19:52:11 UTC produced HEAD `b4518018f33b363239f8a511ad731806079d8a55` and verified its root README blob `1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a`.

The true finite gentle donor was rebuilt at angular resolution 6144 and radial resolutions 960/128. Its payload SHA-256 was `5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90`. The physical receiver came from the original R21 prefix SHA-256 `359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0` with original $W=0$. Both branches used the actual upper receiving-cap certificate at scale $.8$, the same incoming cut $.7292000000000001$, and registration 1. The trial meridian lengths ranged from $.75$ to $1.06$.

| Actual branch | Receiving cut | Height | Bridge length | Full-donor dynamic common Gram peak | Fixed 48 common peak | Fixed 96 common peak | 24-step spectral common peak |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 1.8714999999999997 | .16288965514498227 | .9264 | .004291522590174 | .0152775590945520 | 2.757550304443086 | 2.5396466506838924 |
| B | 1.871499999999875 | .16288965514498227 | .9263999999999 | .004291522590145 | .0152775590953852 | 2.757550303428287 | 2.539646649735518 |

At the native initial state the true original Gram peaks were $6.461\times10^{-10}$ or smaller on the independent sample. Both reached all eight positive continuation stages. The endpoint six-jet observer reported maxima below $7.17\times10^{-15}$ on the left and zero on the right. Each branch froze its own actual C²-germ metric. The table compares each fixed 48 field only with successors of its own target.

| Branch | Frozen definition SHA-256 | Frozen NPZ SHA-256 | Common target-array SHA-256 |
| --- | --- | --- | --- |
| A | `36c129e8c9bb7e5c14d298e0078a51ff2abe77462d28c27f0646bc415916bf33` | `629898017d8ec3ed882914baa6f65cd097d82ed2efac22b037bd4c5164b8c5d3` | `d29692a5494877812f7960666b9c697d5feb14d8b66fb0bbeeaff00e9765760c` |
| B | `5f6fa4cb4deddac305d9051175b1708533be2947d3b8d54dadeaf21ed302a5b6` | `cb136965b799ba0630a74e3c99073d67f9d3d2520472a49d5ec754d6ed09527c` | `5c3704cb22aad9a87bd15e0943bfe72ec5e59345d3a24082ced443dad3a1dda5` |

| Branch | Fixed 48 NPZ SHA-256 | Fixed 96 NPZ SHA-256 | Last saved spectral NPZ SHA-256 |
| --- | --- | --- | --- |
| A | `0ec238c013bbd506e481bd0b1c0b097b6ccd83d8aac4d509b6b47f24ed9edd84` | `8d63e1fc55f6ecdb36ac2c243f4dfee45f3dbb8608d1f1b868f3d5e630657553` | `6e095118afa43f55ac8bda8e7ed57387fefa82ea50e46336e9578fb970d873cd` |
| B | `2619c935ad0ef4bbbe8f3803734b8c7ffc20bcd811c8439e2c60bb2b6c67a9f4` | `82873908fe8eccdfd1119f1f5ba5d149ab01df8446a2577b8a7135710fbe104b` | `1b0be5ba99e833b8e8133b3e4cfe1ceb5d24ad44c48c66164d0b75e8ba3a3de3` |

Two events explain the jump. At the variable 32-to-48 least-squares transfer, branch A had common Gram error about $.002697$ but common curvature $9.3240$. Scaling its coefficients by one half restored the sampled geometry and increased the metric error to about $.1077$. At the later fixed 48-to-96 transfer, the 48 field still had common error $.01527756$ and common curvature $8.77989$ or less. The 96 training sites found curvature $8.98191$ in this physical field. Scaling its coefficients by one half again restored sampled curvature and raised the true sampled Gram peak to $3.42045$. The final frame routine then rejected a stretch-defect target above one. The last spectral training peaks were respectively $2.5429314470582547$ and $2.5429314462541655$.

The two selected placements differ by at most $1.3\times10^{-13}$ in their physical coordinates. Commit `9e580bd5e02862916db04efaee56fe4ddf9967c5` supports excluding this placement, tolerance-based physical deduplication, exact knot-insertion/zero-mode embeddings 24→48→96, inclusion of the future 96 geometry sites before freezing, and comparison of the actual candidate C²-germ targets before choosing one. The revised restoration logic first attempts local geometry recovery when a globally scaled feasible anchor would worsen the metric peak. These changes define a new experiment. The failed run gives no positive refinement or continuous bridge certificate.

[Original run and full logs](https://github.com/Rogerhu12/math-research-public/actions/runs/46303197021/job/141472551256)
