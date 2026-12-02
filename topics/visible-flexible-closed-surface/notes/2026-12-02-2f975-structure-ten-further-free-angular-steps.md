# Ten more nonlinear closed-waist steps in the free angular mean

**Finite numerical evidence.** The solver and all four evaluation meshes are those of the [24-channel continuation](2026-12-02-2f975-structure-four-curvature-contact-steps.md). Actual physical angular channels increase first to 44 and then 68. The 257 original radial rows remain. Each candidate is compared to its own angular-mean form, with the exact fixed marked collars.

## 44 angular channels

This direction has 11,308 physical unknowns. Starting field `d4e5d7182158a6e9e44ef060697e25711c5c0d522a58020765d1347e1fc8ae7c`. Parameters beyond the original positional arguments were `--restart "$input" --nm 44 --steps 6 --damping .00005`. Output JSONL SHA-256 `67dc8d08511549e8e3c6578bcc789173ff40697f49c00361e947df8d8a108ebb`.

| Step | Fraction | Original three and fourth peaks (ppm) | Coefficient SHA-256 | Archive SHA-256 |
|---|---:|---|---|---|
| 1 | 0.4 | 19.50790, 21.61588, 20.85876, 21.88047 | `e66858fcc2357ab35f3f25afe1fc938d5d48157e56cf8dfcd1d2b6a0a6eee126` | `98f2ad848a96a1cd6303be8eab7417b2ea5e8cddb71f97d7ad76a84279eb4e28` |
| 2 | 0.25 | 17.64017, 19.14484, 18.44307, 19.51166 | `10d66489ee67c9ca0f54af74108bdedac6b0c42fe361d69a5849a4cef5ff4ebb` | `e3deb3bd1abb45eb086fdb6e0f280f3c348811d356bd211e5dcacdb713673e32` |
| 3 | 0.25 | 16.23055, 17.47670, 17.21347, 17.85547 | `3f070f77db83314959435af28e1ac24d05061594084134810bf3956d6229e44e` | `0d96ed4e7d194e8cb87c36d50a2b006fdae43ed2bbb1263a556e27926ef61dd2` |
| 4 | 0.15 | 15.59855, 16.74779, 16.97409, 17.13034 | `9700ea06e7449f57913360a8d465382fe7f6d87ac52ec5c7f1d532551764c69f` | `fcecc47620f44423d36043b492024773db8c36b6912a4702401ca14c04f5b309` |
| 5 | 0.06 | 15.37113, 16.48618, 16.88508, 16.86885 | `8c72007c5037e7c8c844f4fbf8d395467653eb0709f80f10d278308f6e6a44a2` | `f4d160592438bb75408c05a9c20b7b77bf4e56195b65cb754427401ad642cba5` |
| 6 | 0.65 | 13.00518, 13.97178, 15.93186, 15.73136 | `b045e9edcdd25da7925b1798eb5e87f2d00ba1290f0dc74be2e68ff02d250e44` | `27f17a63298cd13269fc97881afad618246b189ff8f86c38654dd2e3c8a6aa75` |

Last exact material-triangle lower bound 195936643520898856938491/1000000000000000000000000. Maximum absolute curvature sampled across all four layouts was 2.6999057554 on chart 5 at v=0.0527944487, u=0.1234501178. On mesh four the final support minimum was 0.4270768050, and sampled diameter upper estimator was 3.6875933738. All six requested steps were accepted.

## 68 angular channels

This direction has 17,476 physical unknowns. Starting field `b045e9edcdd25da7925b1798eb5e87f2d00ba1290f0dc74be2e68ff02d250e44`. Parameters beyond the original positional arguments were `--restart "$input" --nm 68 --steps 12 --damping .000015`. Output JSONL SHA-256 `7d8a28f7dcecbe27cf61175cb9ce5d2f23ba957fd861d22ca67b023db612bf04`.

| Step | Fraction | Original three and fourth peaks (ppm) | Coefficient SHA-256 | Archive SHA-256 |
|---|---:|---|---|---|
| 1 | 0.04 | 12.58131, 13.66994, 15.61861, 15.42115 | `28e74bfb9d2707002e265cb0f3ecb763d9a1643b0aff36150cc316ab202ce4bc` | `fa3c4cd8e76df202ee66fb4262181cc0c27996ac746dd80668d3b8d7eb0526e7` |
| 2 | 0.01 | 12.47953, 13.59694, 15.54438, 15.34760 | `249ce3500c1f8dcb55df84a74462beb84ea7282adc4456e4af7bf539b0583a3b` | `949f92f492b779defa184b5cdb6c4da81353bce776885c5e63d0ce4402c41724` |
| 3 | 0.005 | 12.42874, 13.56007, 15.50701, 15.31059 | `45f2dc15c4548ae7e16f11a306beb21356831f7b44642f027aee7c9d256ce30a` | `0ef95a3aa70317a6c14582c1e1f0d562b47b29ba50057609b41dabb68cb1d012` |
| 4 | 0.005 | 12.37863, 13.52410, 15.47068, 15.27459 | `ebf3d86059edf4c40f15b6bd49b0e2afdf9ca1f17000125b5619a167aa462bc4` | `48506bf8bb08ad99c14267d2aeccac0aa1aed6be279020905a314aab605c6e67` |

Last exact material-triangle lower bound 48984487847595808185201/250000000000000000000000. Maximum absolute curvature sampled across all four layouts was 2.6998522441 on chart 5 at v=0.0527944487, u=0.1234501178. On mesh four the final support minimum was 0.4270737662, and sampled diameter upper estimator was 3.6875933227. The fifth proposed 68-channel step had no accepted fraction.

The four-mesh maximum fell from 23.69153 ppm (d4e5d718) to 15.93186 ppm (b045e9ed) and finally 15.47068 ppm (ebf3d860). These are finite observations during discovery, with a varying reference. The new full-domain error and normal tubes remain unproved.
