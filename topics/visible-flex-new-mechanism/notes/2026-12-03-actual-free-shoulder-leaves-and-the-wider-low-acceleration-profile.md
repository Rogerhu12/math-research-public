# Actual joint shoulder design and the new width-0.11 profile

## The actual width-0.06 free-height and material-leaf fit

Root read [run 47000905195](https://github.com/Rogerhu12/math-research-public/actions/runs/47000905195), job 143892960638. Source `49fefe275384dc90ce4000b840c340ec0966469d`, checkout `0676813e766bc1122fefde1e110274125a20d132`, source SHA-256 `37751cd69a512a36d0599a4589de28e06d404d7d6ffca11712eea101deb54db6`. It directly updates the actual cdea0fe position two-jets with physical height and transverse registration fields. It does not repeat the Gibbs solve. Each side uses 30 variables, fits the alternate 36 longitudinal stations, and then reads all 72 original stations.

| Retained actual candidate | Sampled phase log-Gram | Entire-phase bound on longitudinal interpolants at stored transverse leaves | Sampled largest principal magnitude | Sampled ordered shoulder normal radius / D upper |
|---|---:|---:|---:|---:|
| Original actual flat shoulder | 0.6234232749845001 | 0.6366710734091994 | 9.214740550519927 | 0.04950624989151572 |
| Quarter damping | 0.4407928743278038 | 0.45005214092878854 | 7.547644488552204 | 0.06030418662674717 |
| Half damping | 0.371798097560036 | 0.38016670779581113 | 7.032177370484975 | 0.06587126274733973 |
| Full damping | 0.2970620965403771 | 0.3049700950320035 | 7.908654338278781 | 0.06078800372472648 |

These are genuine changed initial shapes and leaf registrations. They improve the measured objectives but remain far from the required error and thickness. The bounds in the table concern explicitly defined longitudinal interpolants on the stored transverse leaves; they do not cover the actual full spatial surface. Each new coefficient set separately satisfies the exact whole-height and transverse-monotonicity guards, hence defines a legitimate closed embedded height graph with the independent true diameter bound. The prior mixed-normal exclusion for the original shoulder does not automatically apply after these changes.

The protected-ribbon numerical control returned 0.00007687481810681673, whereas the true analytic protected metric has zero distortion. This quantifies a numerical representation error in the recovered spline frame and interpolated leaf readout. A later comparison near 1e-6 must restore the true Hermite/Frenet positions and derivatives and account for interpolation error; the present numerical representation cannot itself certify that tolerance.

The two side fitting norms changed from 2.7425305174214327 to 1.1169139382733804 and from 2.543130605034433 to 1.0888979509022918 on training stations. On all stations they changed from 3.633012263937807 to 1.4707752338346647 and from 3.536365741211794 to 1.519185709736097. Both stopped at the prescribed first-fit limit of 14 function evaluations. These numbers are not a convergence claim.

| Stored actual state | Bytes | SHA-256 |
|---|---:|---|
| leaf-height-0p25.npz | 279994 | `c5485a974eb7a08734bd8ff2d8492bb8f9771f26b08bdc72e3dcaa7c154b7a97` |
| leaf-height-0p5.npz | 280053 | `028f7d51df1964b4725d68b41dfbe1f889bc3a300472ac3d1a29bacb12aaca7c` |
| leaf-height-1p0.npz | 280184 | `cfcf91b9bfbca42548c12a328a8a20971809f682ef8bccd146a5b74df22160eb` |

Summary 54937 bytes, SHA-256 `36d6811d37c6f27088ee429cec44f5b854f47ede5466e0ee4d39ed1e621794d8`. Artifact 15670222208, 859789 bytes, ZIP SHA-256 `0ac1d546eea859a5a7394f70d7bfcd91bf07a38e557008f94ab4dc62d8c63f10`. Outer time 1561502229 ns; contained scientific time 1061330919 ns.

## The genuinely new width-0.11 smooth profile

Root separately read [run 47001012597](https://github.com/Rogerhu12/math-research-public/actions/runs/47001012597), job 143893341662. Source `937801ef37827af769e4bd28a66c8dc3250ae4d7`, checkout `90ce8fd72745521f9bc00913cd375e7912780376`, source SHA-256 `ad419073e26ea3aa210f26e462b46b017dfe84b7e8123dec4e67cb7e219cead0`. The unchanged seven protected rows are copied from the actual prior state; the new outer material labels are evaluated on the wider profile.

The largest sampled principal magnitude is 9.929411668016249 at (s,u)=(1.0527263258835486,-0.06067307692307693). Its inverse divided by the independent diameter upper is 0.045892147328121996. The minimum ordered shoulder normal-radius sample is 0.10167036024556012. The true-column height maximum is 0.016354313109110733 and the minimum sampled area is 0.9867714543035698. The fixed-seam normal-radius sample is 0.2656482868175882, ratio 0.14400463436967129 to the protected diameter lower. Thus the new fixed seams do not exhibit the original narrow obstruction in these samples, but the actual shoulder still needs a different shape.

The registered leaf phase log-Gram sample is 0.9643812793641461; the continuous-longitudinal-interpolant bound at the stored leaves is 1.0686984740528267. Widening with this particular low-second-derivative cutoff did not solve the metric problem. The true whole-profile existence, global diameter and mixed-normal-chord exclusions remain valid independently. In particular its height relative to the true ruling, about .01635 in the samples, is different from its rigorously bounded displacement from the old analytic entropy surface, less than .00862.

The complete `width_011_near_minimum_acceleration.npz` is 1008393 bytes, SHA-256 `58896e6df965bd8ecc3a89ab9a06adc0237fd0a0e1c7c628cbeb6822bebc0b11`. Summary 26413 bytes, SHA-256 `c7a1a4a6c0e4f5cc43d4d14ab4d69db05875c70b4a18e35c39a4039210d950b4`. Artifact 15670177371, 1022036 bytes, ZIP SHA-256 `5e66beecbc91d6a7c2e70d9703cbc93423cb802971a2598572fd3a3971b12cf0`. Outer time 14625491377 ns; contained scientific time 14010894151 ns. Each contained time is included in its corresponding outer time and is not added again.

The next actual whole-surface input includes the complete remaining analytic annulus and its physical material foliation. It must also change the shape where the current shoulder curvature is too large. No further single-cutoff widening is implied by these returns.
