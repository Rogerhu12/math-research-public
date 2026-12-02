# Directed geometry of the actually returned signed material 2336

The first directed check of the final saved signed_3.npz completed in [run 46986817138](https://github.com/Rogerhu12/math-research-public/actions/runs/46986817138), job 143842694183. This is the signed state with SHA256 e957ae63ca10a249e990077b90d84eeaba0c933954ef5b7fab484a153a78373f, not the earlier zero-control material. Its own normalized geometry and weak waist window have now been enclosed.

## Whole initial geometry and the separate exterior test

The computation used 112-bit directed arithmetic and successive grids 32, 64, 128; the final cover has 2,432 actual cells. All bounds below concern the complete physical initial surface at the specified waist halfwidth.

| Halfwidth | Actual diameter enclosure | Maximum absolute principal curvature enclosure | Curvature times diameter / 10 | Conclusion |
|---|---|---|---|---|
| 47/400 | [2.225287602350848, 2.225287602350849] | [4.928069570321675, 4.968432591102103] | [1.096637211835929, 1.105619144809542] | Its actual initial curvature strictly excludes the required tube. |
| 1/200 | [2.004907139862820, 2.005208831218450] | Same complete meridian bound | [.988032186727863, .996274490899150] | The full signed-normal-tube criterion is strict for this actual thin-waist initial surface. |

The displayed decimal endpoints have been widened from the returned binary interval approximations; the saved report retains the exact dyadic endpoints at shift 112. The reference normal-tube proof and the executed criterion are the ones already recorded in [the three strictly thick inverse inputs](../results/R938-three-strictly-thick-inverse-inputs-from-the-whole-normal-tube.md), now evaluated on this signed state. The strict initial tube is not a through-time tube for an unknown flex.

The curvature of the part outside the editable first shoulder lies in [4.076425325464656,4.169815754889922]. Its curvature-diameter products remain below one for both halfwidths. Thus this particular fixed-exterior test does not exclude all local repairs; it is not recorded as a new exterior no-go.

## This material's own weak window still excludes the specified old terminal oval

The actual parameter chi lies in [2.574862862443790,2.574862862443792]. The window is the exact canonical interval from 3458764513820541/576460752303423488 to 75413091429121569/2882303761517117440. Its complete physical arclength is enclosed in [.05191457701569820,.05191531467189193]; the endpoint q lies in [13.753180409554425,13.753180409554428].

For this actual window, pK/5 exceeds .4142647495126957, whereas the full mixed-window upper side is below .1182414747443060. The actual mixed integral bound Xi is at most .001349019270565004 and the radius variation is at most .000534191942583361. The [weak positive-curvature-window obstruction](../results/R938-the-three-strict-inverse-inputs-exclude-the-original-planar-terminal-oval.md), with the actual signed quantities in place of the earlier bounds, therefore excludes the specified original marked planar terminal belt on a target-thick continuous path. Both halfwidths retain the conditional macroscopic witness if that terminal shape could be reached, but this necessary condition proves it cannot in the specified class.

This result neither excludes other terminal waists nor solves the signed material's cubic and fifth nonlinear equations. The first localized adjoint run is a separate true response calculation; its queued state is not a returned result.

## Exact provenance and cost

The checkout was 683b4cfcb25fb6002f4a95eda9e58073ff1e9936. The executed script is scripts/r938_check_the_true_final_signed_2336_tube_exterior_and_weak_window.py, git blob 4dbe1598c1ba7036287c3b24580d0b74c6005286, actual SHA256 90d68e930afa586de952b9a9dd36c84060176fc74b4d02e44d7884f07f38ffe2. Its only numerical dependency was the already reviewed whole-tube source with actual SHA256 633607be3115d6c139cf852507b7208c38f03df0ec4388d6e824c0d33d759c12.

The summary is 13,828 bytes, SHA256 b3dd12200b1f948922ab59f58bb9006d878ec8998fb26e71523c1e80f618fb94. Artifact 15666205016 is 4,253 bytes, ZIP SHA256 b9f39ff49e04c2d1a7a1ffd9c7a08eb353d2b267400dac48cd378ce430bb5719. The parent signed summary is 7792413fdebdd140ae59700037e09c299c74bd59092854aececf48df11754d13, and the exact parameter/control hex values are retained in the directed report.

The actual scientific entry, imports and report took 13,102,818,634 ns, containing 12,961,365,759 ns of script science. The two measurements are not added. No signed optimization or old zero-control check was repeated.
