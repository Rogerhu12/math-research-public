# The released polar disk closes its single shoulder and pole and fails the spatial metric and normal-ball tests

The complete new polar disk in run 47332444186 has one regular pole and agrees with the saved native shoulder on an open collar. Its two independently sampled Cartesian developments have relative metric errors 3.64374 and 4.19915. Both have positive violations of each ordered radius-.25 ball test. The scalar equation also fails before spatial development. This branch therefore supplies a failed full trial and a reusable scalar definition. Global existence for other disks and the prescribed limiting family remain open.

## Physical and material definitions

Only the original relieved shoulder and a positive-width part of its ruled continuation are held. The data start at native ruling distance .008. The matching collar has width .0007, and the spatial transition has width .0011. The input consists of the saved 16384-angle development and its registered position and normal. The former receiving cap, its curvature, rim and frame impose no conditions. The squared-distance origin is `(0,0,.61)`. The curvature controls determine a smooth rotational metric with a common regular pole. The scalar has the regular polar Fourier powers and a free anisotropic quadratic term there. The degree-eight curvature polynomial, seven independent metric controls, 64 scalar controls and two polar parameters define the candidate.

For the selected metric the radial length from pole to shoulder is 1.2680755502796046, including the .0007 collar. The exact rational reconstruction gives nonnegative Bernstein curvature controls, zero curvature at the collar, exact end radius and slope relative to the supplied finite native values, and a whole-disk Gauss curvature upper bound 3.000300712045293. The pole-to-collar radius is `9432694536367197432609040436049181157787/7442698838782720489162485359371305877504`. The selected pole height 1.235 reaches the top of the design interval. The angular spread of its position is zero. The two polar principal curvatures are .36650653046 and .67946583554. The pole scalar defect measures below 1e-16.

## Work and independent measurements

The weak Poisson direction used five amplitudes. The accepted amplitude was .025. Eight subsequent joint linear programs each used five amplitudes, with successive acceptances 1, 0.35, 1, 0.35, 0.15, 0.15, 0.35, 0.065. The working merit decreased from 55.442253 after the Poisson step to 40.207639. Each accepted candidate became the next program's starting point. All previous two-rim and prescribed-core solves were reused solely through their saved data or source.

| Quantity | First independent read | Second independent read |
| --- | ---: | ---: |
| Maximum absolute scalar Gauss defect | 12.925973 | 14.832503 |
| RMS scalar Gauss defect | 1.021062 | 1.028376 |
| Minimum squared support in the scalar formula | .1178267 | .1176689 |
| Violation of lower shape-tensor eigenvalue | 9.00163 | 38.20191 |
| Violation of upper shape-tensor eigenvalue | 31.17112 | 30.01853 |
| Strongest defect station in normalized pole-to-collar radius | .97052775 | .96576821 |
| Its material longitude, radians | 5.70646096 | 2.56322978 |
| Relative spatial metric error | 3.643740 | 4.199154 |
| Minimum normalized spatial metric eigenvalue | .653511 | .653123 |
| Maximum absolute spatial principal curvature | 3165.61 | 1438.24 |
| Maximum spatial origin radius | 1.335446 | 1.335465 |
| Minimum signed support about the world origin | −.048492 | −.048666 |
| Positive and negative signed normal-ball defects | .0125992, .00062218 | .0116913, .00022157 |

The scalar reads use 279 and 507 angular labels. The spatial reads use 142 by 103 and 214 by 157 radial and angular stations respectively. Each reads the same selected parameters with a separately evaluated radial development and angular stencil. Agreement at the original six shoulder traces is exact in the literal finite donor collar. Independent collar stencils differ from the donor by up to 9.56e-6 and 1.013e-5. The angular second-derivative stencil differences over the whole disk reach 12.82 and 9.68. The precise curvature peak therefore has substantial numerical variation. The two reads both detect large metric, curvature and ball defects, and give distinct scalar witnesses before any spatial stencil. The raw position mismatch at the shoulder before frame alignment was .6221 or smaller. No support floor or affine rotation fallback was activated. A common signed-support and normal-tube certificate is still missing.

## Receipts and reproducibility

Run 47332134596, job 145038180754, stopped before reading a scientific input because the entry subscripted a Path object. Its outer time was 687922406 ns and its contained timer read 471789 ns. It evaluated no scalar direction, amplitude or world. The corrected entry joins the filenames to the input directory. Run 47332444186, job 145039255227, used trigger `a253dc7ed27cf8410a17e0e674333c3c2d5b6699`, entry `e2eb230c7c78dd11abe5ac641c96e2fee63ae2fe`, core `ae19c82ec2dff51e3470a20fb0a341430e81edb3`, spatial development `f71899df0a62fc3b9bb394b77341b492c74137c1`, configuration `587858718b9683f5d68e3ed68e06dbf490fe48e3` and workflow `79565be16da69a71045110d33d7455627555be9d`. The outer timer of 28377267644 ns includes 27898152706 ns on the contained timer.

| Saved object | Bytes | SHA-256 |
| --- | ---: | --- |
| Selected complete polar scalar and metric | 8869 | `f2f2ac74cbf340b28809afd9cdc5394b59cb65f95315206e73e72d6406b30078` |
| Entire spatial disk, first layout | 2321935 | `4b4e5cfb89ecd09acff5a02c5505963c13f4d4ae2c7993866d006d134cf4da65` |
| Entire spatial disk, second layout | 5335339 | `1f79a629bc3d276fc8935a2fe0fde5542e59b616b78691c153d776d8f71b41aa` |
| Full JSON diagnostic and all trial records | 59719 | `0055088432122d77b2fd64cddbece618f2655c2a8dda1fc32e7e49a8148964cf` |
| Artifact 15838389864 | 7768465 | `1bd67e54c4c50dc816b67b489237e4971a6c3e7669ade40083ad64c9978f2daf` |

The separate input contracts are recorded in the corrected configuration. The field names and mathematical scope of the disk construction are given in the result on one registered flat shoulder and an anisotropic regular pole.

[Completed run](https://github.com/Rogerhu12/math-research-public/actions/runs/47332444186) · [Failed input registration](https://github.com/Rogerhu12/math-research-public/actions/runs/47332134596)
