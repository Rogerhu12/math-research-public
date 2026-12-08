# Partial full-time focal coverage of the three-layer dynamic-radius torus

On the physical torus after the three pressure and two dynamic-radius corrections, run `48001633802` completed all eight focal jobs at radius $19/20$. Their 117,530,814 verified inequalities closed 76,211,637 adaptive cells, corresponding to exactly $13,302,137,903/68,719,476,736$ of the normalized full space-time domain. The 1,562,158 remaining mixed-level cells and their material/time addresses are in the following archives. A cell still present at the budget boundary is undecided.

| Shard | Job | Tests | Closed cells | Remaining cells | Closed measure | Artifact | SHA-256 |
|---:|---:|---:|---:|---:|---|---:|---|
| 0 | 147258095767 | 19262129 | 12265778 | 754754 | 1009991613/68719476736 | 16142862441 | `10fd26d6205d70f72ee124b01a899749b8ab732dc79e95bdbedf824371c38a2f` |
| 1 | 147258095660 | 15402824 | 10081353 | 98749 | 30271081/1073741824 | 16142759332 | `a9bba7683b3b47d72430d8b62a084e2a992231d09b02d368d78606147933a1a5` |
| 2 | 147258095729 | 11836230 | 7760274 | 55432 | 39005/1048576 | 16143410590 | `7f764e6fe6b9bfd69419e64292c1c2458f098fb092aa640558796bbbd4964841` |
| 3 | 147258095676 | 14809138 | 9799173 | 4772 | 67108439/2147483648 | 16143038097 | `dad6714faf31ebf346e738cd481ea71bbbab2fde8393f2ffd030df8568758c17` |
| 4 | 147258095622 | 13971465 | 9064456 | 164191 | 666780437/34359738368 | 16142527537 | `9996b01e0d5d5bc6fd609067e9a9d408696234216ba3406aa43c83c8200318ea` |
| 5 | 147258095700 | 13824675 | 8907860 | 271775 | 21153091/1073741824 | 16141978642 | `2bbcbaeb24c928e555e37bd339e3bf900a0ebc2e8899de075fb2e586549e4014` |
| 6 | 147258095709 | 14086456 | 9152038 | 140162 | 14769657/536870912 | 16143640177 | `f826c349d584c587547cca9ac944836f463347496e364d6f1f4f95a724f7c135` |
| 7 | 147258095617 | 14337897 | 9180705 | 72323 | 134152573/8589934592 | 16142388383 | `9974f019a25833892d868a6b784b9ad6ca1cb3e13cebfd314f5a79b464db6319` |

The separate initial support-width job `147258095444` ended with failure and published no geometry artifact. Its log endpoint returned `404 BlobNotFound` at 07:10:44 and 07:11:47 UTC. The available step metadata ends in the original scalar support computation. The cause of termination was unavailable. The [direct recovery](../scripts/r940_recover_only_the_missing_three_layer_initial_width_and_two_terminal_witnesses_using_the_verified_integer_diameter_kernel.py) uses the exact vectorized support representatives and integer point-diameter tree already tested on its [fourth-layer physical successor](2026-12-08-a-certified-integer-point-diameter-and-quadratic-surface-support-error-for-the-returned-period-corrected-torus.md). The last layer in the recovery is the identity. It checks this original three-layer shape's full initial diameter and both terminal witnesses independently of the fourth-layer values. The all-time ambient normal-radius transfer down to 0.2899390834, before the fourth map is applied, is already present in the fourth-layer certificate.

## Independent complete geometry result

The replacement run `48008601836/J147280859006` returned the missing physical bounds. For the true original dynamic-radius three-layer torus, $9.4825347459\le D_0\le9.4863071088$. At the common terminal time the two registered marks give $\delta_{\rm mat}\ge3.2902929966$, while a true terminal chord of at least 12.9433734860 gives $\delta_E\ge1.7285331886$. The all-time weak reach bound remains 0.2899390834 on this precise image family. The .95 focal work remains partial as quantified above. All 294,912 representatives were enclosed within 0.000218 of their stored integer centers. The exact squared integer diameter was 89,926,734,173,432 in squared millionths, at rows 128512 and 19585. The integer tree visited 254,792 node pairs and tested 21,755,304 exact leaf pairs. The archived geometry is `16143294121`, 564 bytes, SHA-256 `b6bf4a816efcc8945d88cd3355e986611ad2fa2ba2177532e8fed96897317f27`.
