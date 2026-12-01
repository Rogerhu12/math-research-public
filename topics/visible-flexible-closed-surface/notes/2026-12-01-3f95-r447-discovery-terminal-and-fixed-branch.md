# First full discovery terminal and the actual fixed-input branch

The first discovery run 46594979824, job 142461717581, used the frozen science tree 45ddd50dfd75d139ba2ce47de7fafbf66ef181c8 and workflow c35c9d78a7684f95057c69fc7f364d6b64e81188. The complete decoded job log has SHA-256 acdaa3c6bf4e2e2751bbcb5ce0faf84ec9f9cf856da8ccc61c2e03920f46b0d2. It completed six accepted whole-field steps at 12 radial spans and six at 24 spans, plus the independent observations of each terminal field. Its objective was I_h(c)−I_0(c) in the old fixed whitening units. None of these twelve steps is claimed as refinement of a fixed g.

| Level | Final coefficient SHA-256 | Actual archive SHA-256 | Largest three-grid peak | Material lower observation |
| --- | --- | --- | ---: | ---: |
| 12 | 665ab0306c169ae43b6968fa4d4c2737e70901ea40503e9f95f2c179617fdeb8 | ba3b82f79508158f91f6049a4975f9e88a41c05ccb141bbf261c4a51edbbea13 | 0.003893289207165011 | 0.18701874366650162 |
| 24 | dc3ef2415c60ee58450c9e4f8623a39626531154d4a60535b79a68e687195caf | dcc431ae0bfc7b1c3fb744b9cdb9e849bc9b119dafd33ead5fc9b0be15341bf4 | 0.003789179836114302 | 0.18658610921078278 |

Both levels retained all six charts and all Cartesian, angular and temporal coefficients. The 24-span level had 7,776 actual unknowns. Its final three-grid maximum curvature was 2.7217435219482695, above the historical search cap 2.7118. The independent 19-phase observation of dc3ef241 had peak 0.003562332803117454, curvature 2.720203149912257, diameter sample 3.6657761710060734, material lower observation 0.18658610921078278, and normal-pair debt 0.00007311277887867007. These are finite observations. They do not prove the complete geometric constraints or the original target tolerance.

The program then attempted to freeze this input and failed at frozen.space.material(frozen.controls): the bare reconstructed DiscoverySpace did not yet have the material_floor search attribute. The final traceback was AttributeError at the freezing entry, not a numerical failure of the twelve preceding accepted fields, and not a fixed-metric nonlinear result. No fixed24/48/96 step ran in this job. The already published successor cb9edb56 sets the five metadata budgets before this call; run46599202076 continues with that correction and its actual continuous initial-form comparison.

## The first-layer input really has been frozen in a separate job

Run46605410236/job142496815949 selected the six-step 665ab field once and froze its literal initial form. Its archive is ba3b82f79508158f91f6049a4975f9e88a41c05ccb141bbf261c4a51edbbea13, the fixed metric is 746502472d8c0129c053348fb654d198faa43b3554ee3ba3ce044d0fd78f0695, and the complete frozen family is 080f05776e7c3388a5a3e85266dad9418da1cfd9c64c07c35aacfb9eea44f3cc. The fixed physical fixture verified the nonzero initial tangent and the Jh-only differential. This is distinct from the paired Jh−J0 discovery problem.

The actual fixed input has a wrong coorientation branch on some of its own initially positive-Gaussian-curvature material regions. The initial fixture debt was 0.5038906080745795, at chart1, x=0.6180555555555578, u=2.4519589007362543, h=0.3447897937314798, where its own target Gaussian curvature was 0.006081653563602357. Its geometry recovery is therefore not automatically a strict Gram improvement.

| Actual fixed12 acceptance | Increment coefficient SHA-256 | Increment archive SHA-256 | Maximum Gram observation | Maximum curvature observation | Normalized coorientation debt |
| --- | --- | --- | ---: | ---: | ---: |
| 1 | ae4057f41331b6f95d7b259cc829b9160c40e1ec49fc833cc78f589bffd0a0fd | 172701bc0e1b661400864d22da256101e76753d326bf64d3761804e54d7b6089 | 0.018826260052131547 | 2.78587602972186 | 0.18352904186881394 |
| 2 | f91f9d8181dcd89d45262d237c3415330c416a35751193bcc7f4fd9e2feb59f9 | eb965d911db00f0022989cdb9041452ebccdf806fc55bf731b2e2b7e0840dcbf | 0.024294559904870994 | 2.811925974185171 | 0.17692841711185445 |

These increment identities belong to the frozen 665ab parent, not to a standalone replacement of its native input. The complete position includes both tensors. At step2 the normalized maximum geometric/metric merit was 0.17692841711185445, but the measured Gram error had risen to 0.024294559904870994. The material lower observation was 0.18969450796290288. The original fixed metric, physical parent and time interval remain unchanged in this job; the reported acceptances only lower the stated restoration merit.

## Continue choosing a viable initial geometry without changing a frozen target

The separate actual-own-initial branch run46611757754/job142518503877 computes every trial's initial Gaussian curvature from that trial's own complete position. Its 54 independent initial-eigenvalue checks differ by at most 8.881784197001252e−16. The nonzero physical fixture changes the initial Gaussian curvature by 0.0002864577290009329 and selects 7,119 actual positive-curvature material points; it therefore does not borrow the old metric's mask.

Its first accepted 2,052-variable discovery field is 77dc06026312da391e3aa06d3f1e47c3d0658818db8f336524d1ff3177b61789, archive 3fbb0745846e5cae2fc4a3db6e0ab875c9b3b1ee70ac13f8c0556c8595897cd0. The actual normalized merit fell from 0.05061367458359701 to 0.044685490936199355. The three-grid Gram peak is 0.004763343446479594 and maximum curvature is 2.656537725679451; a nonzero coorientation debt remains. This is a newly selected physical input, not an improvement for the previously frozen 74650247 metric.

The additional initial-curvature-release branch, run46617951771/job142539859750, retains the same full nonlinear observer. It proposes moving a weak initial principal curvature through zero while retaining the other principal sign, instead of forcing the future second form onto an expensive elliptic branch. Its true initial position and induced metric may change only during discovery. Every nonlinear trial recomputes the actual initial mask and all complete metric/geometry/material observations. Source ec6a5faeedab97f7bf76dc8d2a0d6c5d805e99c68d225ee6804938ad7fb299ec and runner 2efee3ef3f4c4896f79e8f59ff0f427821c12b9da66c5ff93b14cfcac40c3ad4 are frozen in tree 9cdf0fbf47d5d28386f26305e97a1ccd020b4aac. Compilation has passed; its actual nonzero release fixture and new physical acceptances are still pending in this record.
