# A longer pole-to-shoulder disk closes its two designed meridians and develops a complete finite sphere

Run 47257977559, job 144790020446, first excluded the [preceding 1.19509 profile](2026-12-04-47253973505-the-first-complete-Hopf-disk-registers-the-shoulder-but-folds-in-the-rim-correction.md) in the reflected class. It then returned a different common radial metric, two spatial meridians at one pole and a candidate on the whole sphere. The completed sphere's finer sampled relative metric error was .46104413 and the tested ordered normal radius was at most .15862387. Both miss the targets. The computation reused the original 32,768-angle shoulder archive and the preceding disk's frozen coefficients, with zero repeated shoulder evolution or prior Gauss--Newton steps.

## The old profile and the new two meridians

On 1,536 radial bins the old meridian length has rational upper bound \(5517027573260357491/4611686018427387904<1.196315\). The true long shoulder requires at least \(1270098136/1052734375>1.206475\). With the reflected long material meridian this gives a **relative metric error of at least .01705889** for any completion satisfying the thickness requirement in that registered class. The bound covers the rational endpoint interpolation over the permitted true shoulder interval and the dyadic polynomial of the stored unsuccessful run. [Length and reflection argument](../results/R938-the-turn-from-the-long-waist-to-a-central-pole-forces-a-minimum-remaining-arclength.md)

The restored cut rows were \(s=.0345,.1005,.1695,.24\). The 96-longitude height and turning screen admitted respectively 265, 265, 263 and 265 of 562 profiles at each cut. After 50 actual two-meridian trials, the selected field used \(s=.1005\), \((a,b,x_c,\mathrm{bump})=(.36,.95,.15,0)\), polar height \(1.2324539545\) and remaining meridian length about 1.748649. Its dense intrinsic sample gave \(K\) from −1.61981 to 1.368. At the cut \((p,p_s,p_{ss})=(.81543671365,.01392883234,.17254640861)\). The discrepancy of the \(k\le16{,}382\) shape from the native computed \(H,Q/P^2\) was below \(5.94\,10^{-8}\) in both entries. The corresponding \(k\le512\) discrepancies on this same cut were .0498881 and .0499120. These are same-archive numerical comparisons. The true open shoulder and its swept marked patch are covered by the existing existence theorem.

The two planar meridians were shot on this metric at one pole. Their five held endpoint errors, in order of two headings, two radii and one height difference, were \((-2.24\,10^{-7},7.98\,10^{-6},3.64\,10^{-9},-6.93\,10^{-8},2.16\,10^{-8})\) to the indicated precision. Their peak curvature was 3.99116, maximum distance from the world origin 1.237505, and the two tested signed ball clearances were positive. At 379 shifted longitudes the independently evaluated pole-to-shoulder joint frame, chord and signed spin excesses were respectively −1.49992, −.163706 and −1.64492. These tests concern the two hard endpoint circles and the two constructed meridians. They leave the latitude compatibility of those proposed meridians and the full spatial disk to be checked.

## Whole disk and physical sphere

The mean-curvature fit started from a linear fit to the two meridians. It retained the full \(k\le16{,}382\) boundary field while moving 90 real coefficients. The direction check for the complete physical residual was \(1.93\,10^{-8}\). All eleven new steps accepted unit amplitude. The last working objective was .80422023; the peak discrepancy from the desired two radial curvature functions was still 2.02880. Thus the two constructed meridians are not exact interior traces of the fitted Hopf development. The independent shape audit at 94 radii and 32,769 material angles per half-circle measured Gauss peak 4.26878, RMS .70415, and peak absolute curvature 5.17738. The worst Gauss sample was near the long mirror at \(r=.6834271,\ u=.00003442\). The constant-curvature core's peak was .96633.

| Physical read | 112×220 development | 177×348 development |
|---|---:|---:|
| Raw peak relative metric error | .627021 | .627403 |
| Raw peak absolute curvature | 5.17216 | 5.16557 |
| Raw rim position and tangent mismatch | .075409 / .195981 | .075413 / .195982 |
| Corrected peak relative metric error | .460546 | .461045 |
| Corrected peak absolute curvature | 6.39309 | 6.43614 |
| Minimum relative area | .956232 | .956271 |
| Minimum oriented support | .069269 | .069200 |
| Sampled common-metric lower bound over quarter-phase shifts | .223892 | .223481 |
| Minimum ordered normal radius | .159146 | .158624 |

The finer corrected position's peak metric error was at \(s=.5668712,\ u=.0101964\); its curvature peak was at \(s=.2857431,\ u=2.6006324\). Its six rim differences from its own preserved positional input were below \(3.8\,10^{-16}\). On the core its actual metric error was .259574, and at the pole its two principal curvatures were 1.10132219 and .99374225. The core's pole Gauss error was −.27356961. The 7,490-point upper/lower cloud tested 56,092,610 ordered pairs and gave diameter lower bound 2.46490791. The thickness requirement would therefore already demand a radius above .24649079. The retained waist's measured material quarter displacement is .76555587; its true theorem supplies a lower bound .7518. The dense angular audit concerns the auxiliary shape. Each spatial position uses its own finite angular layout for the raw development and independently measured high-frequency shoulder correction.

## Reproducibility

Workflow trigger `5d6da3109d66e9ad80926682d25e8ae17dbe1fe9`, scientific entry `3eabd2854ed84a398cc4a9700ee0d7e06af19857`, configuration `de7f95a9a2e131e02451eb3978bae86ae501dfdb` and workflow `573261a5c46f821c8586a038ae07919d1369222d`. The 77,284-byte summary has SHA-256 `bf5e568e5c4349a8ad10e597af9dec0fdb34a2a59def55c29d585429c6fedf85`. The outer wall time was 102,011,730,159 ns, including 101,634,577,257 ns in the scientific program. Artifact 15804542329 has 20,563,257 bytes, ZIP SHA-256 `28371a783d631d60c8be5b754b5a08aa9678138342682a3ea64e5a46575e79bc`.

| File | Bytes | SHA-256 |
|---|---:|---|
| new-frozen-pole-to-shoulder-reference-and-meridians.npz | 250,004 | `773a630856be38e671857b97f0f60653d84f17238730a1ff6966444f0e1d913f` |
| whole-registered-spectrum-and-physical-fit.npz | 189,863 | `0bc8091f82513b8bfc68afe08e679719fffc0bc384a8ed812ad8877af310344c` |
| independent-shape-slices-from-the-complete-spectrum.npz | 2,853,629 | `da3705a09c3c79d2bfdc88d5f06e2ca672c264f4eb78225d60e70f6d3439cc4f` |
| whole-0.npz | 4,999,554 | `776c2f96f93b78c7d5891b9413bf1322bfe762bf02dd7ceddbe932b76ad62820` |
| whole-1.npz | 12,365,059 | `084dab47767ddee355c38d44cf4ec3d6e97592e285bf2be19404e50c0de04b28` |
