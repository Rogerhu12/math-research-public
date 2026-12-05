# New physical movie jets retained before an oriented second-form audit

Run 47540468872, job 145737364314, trigger 25a43444c62c737621b617ba87561db8b237c981. The calculation stopped before any material model or optimization because its second-form comparison used a different normal convention from the saved physical film. The failed comparison is retained; it is not evidence against the physical movie. A continuation restores every already evaluated source point and checks the second form directly in the saved normal convention before solving.

## Fixed physical object and actual cost

The physical object is the complete47537600200 angular scalar movie on the original475273 actual initial immersion. Its adapter is blob b70ddeca46cec6047b7d60f08886813f4daf9895. The source script is blob 54845358872f3da85aaef3f479ad6caae7afd9ae, and the complete configuration is 57b4f36dd06a2b8495ca6fa3071d66a519f6083b. All 94 source blobs and the 20 required retained members passed their pins. The first restoration downloaded 15 parent archives totalling 1,402,490,121 bytes, then saved one compact complete input archive for subsequent use.

The 16,620-point complete initial working reference was restored unchanged, with coordinate-and-six-jet hash ff12be3e1fc7ba96e4a9ae403f4413378edb9ff8364ec4b4153dde2a037a26f1. The new endpoint archive supplied 29 additional sites selected from the actual metric and curvature extremes and a spread of points. Their newly evaluated initial metric differed from the retained G0 by at most 9.28804748703814e-14 in the stated normalized matrix-entry test. The combined 16,649-point reference hash is 66bf54dc688eda2a8a16c0ed455720db31dd520992712bec8695b6a488824a5f. This is a larger sample of the same actual initial metric, not a newly selected reference geometry.

The physical time stations are 0, .3594361647896471, .5, .6405638352103529 and 1, which invert the original ease values 0, .25, .5, .75 and 1. They must not be replaced by the ease values themselves. A first complete evaluation at the endpoint covers all 16,649 sites. Together with the 29 new initial sites, this costs exactly two complete source calls and 16,678 source points. Scientific time is 12.406300073 seconds; outer subprocess time including imports is 13.367402796 seconds. There were zero linear models, zero solver attempts, zero material trial steps and zero physical optimization steps.

## What the failed audit says

At the new endpoint the four working point groups have relative Gram peaks 2.3768125430683176, 2.1790746961626835, 2.267833897251786 and 2.380721043344301. The maximum absolute principal curvature on this working set is 3.110966939880399. These finite values do not establish a continuum metric or reach bound.

At the 29 retained comparison sites, positions agree to 4.440892098500626e-16 and tangents to 7.837697504897712e-15. The original second-form comparison reports 24.992469941717488 and correctly stops the run. The material helper uses N=cross(T_s,T_u)/|cross| and II=-N dot X_ij. The original physical fields orient their normal as X_u cross X_s. The saved field source 8658a9c2b11a5170ce2ccf479496483374a64afd explicitly propagates the supplied normal and uses II=-N dot X_ij; it does not replace that normal by the other cross-product order.

The corrected source, commit 7933fc1faab4939da7155c2767aa87793cde69ba / blob 8d52253fc5cb99a9d6e4aa75866a21ddc9f389d7, loads the saved N, checks it is unit and everywhere aligned or antialigned with the actual tangent cross-product normal, and compares -saved_N dot actual_acc against the saved II. Both the original cross-convention difference and the aligned comparison are emitted. This preserves the audit threshold rather than relaxing it. The numerical aligned result remains to be read from the continuation.

The material covectors and normal pressures themselves continue to use the consistent cross-product convention of their own complete linearization. Reversing the normal reverses the scalar pressure 2Q:II and the normal together, so the corresponding physical vector does not change.

## Complete retained inputs and continuation

| Archive | Bytes | SHA-256 |
| --- | ---: | --- |
| 15941163157, complete evaluated source jets and partial audit | 7,958,482 | 2ca0f5c1c396eaff0becb7c0200c7f23ea1c6669f536b972bc8fa8b33c2ce977 |
| 15941665142, all 20 needed original input members plus manifest | 47,957,824 | a2cc6a4adfa027c8d0f62d3dfb4252313591684245c1f5880e8ffb69554e2919 |

Both archives have a 30-day retention. The 3,550-byte partial summary has SHA-256 a68fef807d8d079478ef620e5e10edaa3875bcef629515cfcc7b3a6992fa26d5. The selected endpoint field covered-baseline-4.npz has 2,844,047 bytes and SHA-256 b2c52393723166aeda8d3922418ad73d2db63eb9b4e0c93784a7efa9ac97e9df.

The continuation configuration is commit 1132c242909c231fd714542b6f88be425bc3bab4 / blob d55ee51faef9e8b5c78fe884a77904bdda3b97d5. It restores the compact complete inputs and the two actual-common-frame caches from the partial archive: only 55,916,306 total download bytes. Each cache validates its physical definition and coordinate digest. The original 16,678 evaluated source points will be cache hits. No previous physical fit, path bank, pose selection or PDE is rerun.

Workflow .github/workflows/visible-r939-resume-new-angular-full-material-from-retained-jets-20261205.yml was created at b46732568c6380eedee8f633fe76c58947bccbcf. That creation did not run: a global output-directory rename also changed the literal push/configuration paths. Commit d965c11d417fa2495506456349da3d4a7e700497 corrects those exact paths and is the first actual trigger; there are no additional scientific calls from the untriggered creation. Its creation is the necessary numerical continuation authorized by root README section 2. The full spectral matrices, every solver result, both actual normal loads, positive material coefficients, true Armijo trials and three independent grid comparisons remain the prescribed deliverables of this experiment. They are finite diagnostics on one unchanged physical movie, not the full topic completion criteria.
