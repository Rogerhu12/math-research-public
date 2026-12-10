# Intrinsic curvature, angular forcing and physical polar-disk reach

All sources use the frozen R1600 material and metric. [R1614](../results/R1614-the-true-horizontal-dihedral-polar-disk-has-reach-greater-than-05509.md) proves the quantitative result on the actual horizontal $X=4$ solution. The entire positive cap Dirichlet disk satisfies the intrinsic boundary maximum principle. Interior calculations in polar and Cartesian charts are independent. The combined Cartesian calculation covers the origin. The zero-amplitude R1610 35-entry rational word is included literally in the rim source.

The [source runner](../scripts/r1614/sources.py) verifies each complete Git byte identity with `--verify`, or emits an exact original source with `NAME --emit PATH`. The [literal edits](../scripts/r1614/physical_sources.json) use the retained [first point source](../scripts/r1614/point_first.py) and [R1610 inward source](../scripts/r1610/inward_caps.py). Python 3.12 and python-flint 0.8.0 were used in the native interval jobs. Set `SCIENCE_INPUT` to the listed label and run `python sources.py NAME`. The two waist searches used NumPy 2.2.6 and SciPy 1.15.3, single-threaded. They import the topic's original R1600 `cap_transport.py` and R1604 `physical_normal.py`, Git blobs `df0ac1659438b7f4463295d52cfaddfa0ca21eb8` and `4dc1019c9a4cf98053adc628f9a6421a2b07c03c`.

| Exact source | UTF-8 bytes | Git blob |
|---|---:|---|
| `curved_waist` | 8783 | `ba2b1644128c41f19d114b7ef3c8f968016a814f` |
| `rotating_waist` | 8026 | `cad7505bc9047b6e2bb7c75ef181ec437b9a8523` |
| `point_first` | 7409 | `80fbfcc3c03006e8197640564a573bef0e11dbff` |
| `point_recentered` | 8209 | `ae510bc618e9ac1774224d735413f30957438e06` |
| `point_diagonal` | 8215 | `44b4887a1b2c98a87dde808fb26dde12be936998` |
| `cartesian_first` | 12093 | `0d8c1121d31942a3ca8d3145b98dee0bba9cea53` |
| `compact_polynomial` | 9605 | `ed1286b0f257290847c89fb365effa5a0d69aa0f` |
| `angular_points` | 10308 | `33378d95baae1f6c0ae67469e00c34c1ea5536d2` |
| `angular_disk` | 19674 | `948fc1c861aeabf9e6791ebde10a71cc7e376c5b` |
| `true_rim` | 11753 | `7de193e2e48cbce75f4aecde6f1f42ac4542d33f` |
| `outward_true_rim` | 12023 | `7d87adca855221bb917a2c65488f3401dc7173be` |

## Full intrinsic sign and angular barriers

Each explicit upper test is strict at every accepted point of its stated closed box. The direct polar sweep on $[4,6]$ and the newer joint Cartesian sweep on $[6,\infty]$ are enough for the theorem. The `polar_4_5` and `polar_5_6` forcing jobs do not recompute the intrinsic sign.

| Source and physical input | Run | Job | Result | Output SHA-256 |
|---|---:|---:|---|---|
| point_first, fixed 14 latitudes | 48585140699 | 149289395672 | Stopped on a nonfinite original jet before writing a final JSON | No final output |
| point_recentered, same 14 | 48585572520 | 149290911889 | 224 finite original marks; 14 diagonal balls remained unresolved | `38a1e713edf5b519c9a96899b7f85cb0af9758e354d4663b652cd56836588671` |
| point_diagonal, only the 14 missing marks | 48587228897 | 149297000682 | All 14 recovered with directed nonnegative square | `4299ffa27f0be094af03819fb18e9d4a2e36ce705ee5a9dbd5834ea7f5038cb2` |
| cartesian_first, ray | 48587713429 | 149298720550 | Entire continuous $x\ge10$ strictly negative | `f8b2b9f082c4eaa1f51c862701513eff5dab31052c2ef158e5353c4496bfc2cc` |
| cartesian_first, compact | 48587713429 | 149298721263 | First group failed at the original angular width | `80836adba13fbdf504a1669059e322a3d16b6230f43d77a069dff4a2c89df849` |
| compact_polynomial, 17_18 | 48589281203 | 149304355054 | Whole specified compact slab strictly negative | `68e318baff156833f728a310744993b5d3658415c9be318702f94cad5ad4ccd3` |
| compact_polynomial, 16_17 | 48589281203 | 149304355709 | Whole specified compact slab strictly negative | `e33cf8b8d979c97d1065c531e748e22b982c8e14dae8aba02507549988bd7350` |
| compact_polynomial, 18_20 | 48589281203 | 149304355749 | Whole specified compact slab strictly negative | `ba8c461e11759786db40a083cdf3f05179d47bf864bdf1aa18efd1decb8dc021` |
| compact_polynomial, 20_24 | 48589281203 | 149304355834 | Whole specified compact slab strictly negative | `aeddfb8a300c3ca64166c926f87f51c67db5c1728660b7f747900c42cb96736b` |
| compact_polynomial, 24_32 | 48589281203 | 149304355985 | Independently verified the entire slab $[6,8]$ in the polar polynomial chart | `c29cf3a6f1973e340a4d5d8b64e425b2c634762a5af7b79b855b1ebf6fac8b8b` |
| compact_polynomial, 32_40 | 48589281203 | 149304356143 | Independent original compact-only obligation still running at preparation | Pending |
| angular_points, 13 latitudes | 48590132947 | 149307433493 | All 325 angular marks finite; all tangent directions enclosed at each mark | `2530d048da1463c1b78df5cf1ba3622f0aefacc1e4477609fb97d5fafd3d715a` |
| angular_disk, cart_6_7 | 48590970644 | 149310451239 | Both angular coefficients and negative intrinsic quantity on the entire domain | `7125a2102261ef0a0d72f9d85312615c335340dd2808ca8dbe117eff7649bc48` |
| angular_disk, polar_5_6 | 48590970644 | 149310451648 | Both angular coefficients on this entire domain | `86f9308f821bfc29273af6d48db06d3130a68d2036062665f4c690933c8fdda6` |
| angular_disk, cart_7_8 | 48590970644 | 149310451747 | Both angular coefficients and negative intrinsic quantity on the entire domain | `f965fbd47a33f56a15a2bc6e9edc373c182dbe2c359ab2e66bfd52cd0d928dc4` |
| angular_disk, ray | 48590970644 | 149310452006 | Both angular coefficients and negative intrinsic quantity on the entire domain | `c98dd0904a9e97fe090e96a5a61635fcb0831a78c5a0d34ec504449174d69044` |
| angular_disk, polar_4_5 | 48590970644 | 149310452062 | Both angular coefficients on this entire domain | `cf3ddb5ecc50243b50dea0630aa48bb71b7fdbbfdc45c25280674494c7af72ec` |
| true_rim, horizontal $X=4$ | 48591384990 | 149311944314 | Original signed convention mismatch; its reported trace is not a bound on the true disk | `5a3fa640289845381925b55d2cd281d18e22bb2130415897dc008ed1586d23e8` |
| outward_true_rim, horizontal $X=4$ | 48594915157 | 149324736225 | All 64 angular boxes and full turning; $T<1.815053$ | `1d9528eff5ae760d7e2b8115ae867925b4d55656a00d914f9f4b5bf06564a07a` |

The first terminal verification combined the positive outward radial derivative with the inward correction. Its original output is retained for reproduction. The corrected source reverses that correction, checks that the total projected turning enclosure contains $2\pi$, and obtains the trace bound used in the theorem.

The point sweep and its guarded corrections used 17 angles between zero and $\pi/4$ and the original 14 cuts $3,3.25,3.5,3.75,4,4.25,4.5,5,5.5,6,7,8,10,12$. The whole-cap certificate uses no fitted point data. In the angular forcing test the conservative thresholds .12 and .22 apply simultaneously to arbitrary allowed gradients. Every auxiliary tangent direction is included. For the horizontal cap all-time R1610 normal comparisons specialize to the exact zero-amplitude word. This gives the trace and normal-cone reach of the true disk. Positive curvature and the chosen gradient make every vertical plane section a convex arc, including limiting tangencies.

## Actual moving interface data and free-waist developments

The `curved_waist` source uses $X=4$, seven explicit pairs of fourth/eighth harmonic controls, three original approximation orders, and at most 20 nonlinear optimizer calls after the pilots. Its original cap seed files come from run 48572760571, `RUNNER_TEMP/polar-seed/{3,4}/disk_to_normal.json`, checked against the full SHA-256 values given literally in the source. The same two reports are reproducible by the retained [R1604 original source](../scripts/r1604/physical_normal.py) under its published parameters and dependencies. The `rotating_waist` source uses both true height modes at seven phases $0,\pi/12,\ldots,\pi/2$, two cuts $3.5,4$ and two fitting orders $5,8$. Each fitted seed is developed inward at angular orders $8,16,32$.

| Native source and input | Run | Job | Physical outcome | Output SHA-256 |
|---|---:|---:|---|---|
| curved_waist 7_12 | 48584543774 | 149287151670 | Finite best mixed amplitude 0.217838; fine order 32 stopped at $x=1.66094$ | `d0eae232dfe5fd7377266905af71cb50b7c2d1b5592bf689d1b375a313a1fb69` |
| curved_waist 7_16 | 48584543774 | 149287152526 | Finite best mixed amplitude 0.102439; fine order 32 stopped at $x=1.93515$ | `79b60427929c5f94bc1e92e9afbb1be840837258500b521fa553550d502c94b8` |
| curved_waist 5_8 | 48584543774 | 149287152698 | Finite best mixed amplitude 0.100362; fine order 32 stopped at $x=1.86254$ | `6d20ce092f151ebe8db2686c860297fc8e8b4b5ec430cff50459bf6938467a7a` |
| rotating_waist 28_8 | 48585907727 | 149292149076 | Physical initial control reaches waist at all orders, six nonzero phases meet a development guard | `7efc3d28d7b7c1dc042df772ad18ce2a12384f3b56d0ce7ec4eb5c76bc415b0e` |
| rotating_waist 32_8 | 48585907727 | 149292149719 | Physical initial control reaches waist at all orders, six nonzero phases meet a development guard | `491a938e32d7a9eb6551ea17be9508c59c68e32ed66d59be21247bf0e35425fb` |
| rotating_waist 28_5 | 48585907727 | 149292149947 | Physical initial control reaches waist at all orders, six nonzero phases meet a development guard | `424b75c925cf4abb52d4569780cd8797ae1aaa9ae40dd5e1c2c47c0bae53bcfc` |
| rotating_waist 32_5 | 48585907727 | 149292150197 | Physical initial control reaches waist at all orders, six nonzero phases meet a development guard | `0b9dd06fcc4bcc81af2a25831d78d12df919a8c84df0cb0d26238826cb2f8628` |

The rotating cap solutions exist by R1610 for every phase. The fitted fine terminal at $X=4$ had normalized determinant residual $6.33612\,10^{-7}$ and sampled curvature below $1.317653$. Its three developments stopped at $x=2.33463,2.38074,2.37310$. They supply actual annular initial values; they do not give an embedded closed continuation or a proof of its nonexistence. The horizontal endpoint curvature result above uses the exact cap and directed enclosure throughout.
