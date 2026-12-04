# Area-weighted Gauss-hull directions reduce spindle curvature while one measured normal-ball penetration increases

The two-ended radial necessary test did not exclude the frozen spindle metric. Sixteen new distributed shape directions subsequently reduced the largest measured metric error from about $0.2247$ to $0.2212$ and the largest absolute curvature from $4.7226$ to $4.6488$. The deeper ordered normal-ball penetration increased from $0.02018$ to $0.02350$. This position still exceeds the curvature–diameter limit and fails both sampled ball directions.

The input was the [entire position after the two integrated Codazzi exchanges](R938-both-integrated-codazzi-equations-move-the-complete-spindle-while-its-held-curvature-remains-above-budget.md), with unchanged shoulder, spindle and material definition SHA-256 `62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77`. All earlier shape and Cauchy solves were retained.

## True radial necessary condition

Write $Z=P\langle\ell\rangle$ for the signed latitude mean in the target orthonormal frame and $B=5/H$. The waist supplies $-1-B(P_L-2.56/\pi)\le Z_L\le-1+B(P_L-2.56/\pi)$. The angular normal variation of the small tapered spindle rim bounds $|Z_R|$ even on the expanded rim, since the normal is constant along each ruling. The taper estimates for $\ell,m$ bound the small-rim speed by $(.21+2^{-38})[\max\{\sqrt{1-.94^2 .6^2}/(.35\cdot.94\sqrt{1-.6^2}),.94/.35\}+\sqrt{.00005^2+.00002^2}]$. This bound was paired with the previously certified right lower bound for $|Z_R|$.

The computation applied $Z_t=P_t\langle n\rangle$ and the [pointwise convex Gauss hull](R938-the-convex-hull-of-the-gauss-and-curvature-conditions-decides-relaxed-codazzi-feasibility-between-the-two-spindle-rims.md) in forward and reverse arclength order. In a cell proven to have $K>0$, the required negative form gives $-B-K/B-\bar\ell\le\bar n\le K/\bar\ell$ with $\bar\ell=Z/P<0$. In a proven negative cell both sum and difference bounds apply. Cells with uncertain sign retain the full radial curvature budget. Each cell first included the maximum possible change in $Z$ throughout its interior. Intersecting the resulting windows at shared ends made each pass valid without any interpolated shape field.

The $1,308$-cell and $5,232$-cell runs each performed four complete forward and backward passes. Both enclosed a possible mean interval throughout. The finer computation bounded $\sup |K|<5.062414$. Its terminal window, as outwardly serialized, remained within $[-.6589,-.5411]$ up to the precision of the displayed interval. This necessary test did not construct even an averaged solution. The integral shape solve therefore proceeded.

## Actual position changes

For each candidate the six target-area-weighted residuals measured the three normalized Gram entries, two distances in signed shape coordinates from the Gauss-hull inequalities, and the physical Gaussian curvature discrepancy. The linearization retained the seven pointwise physical test families and both weaker integrated Codazzi families. The Sobolev norm of a variation penalized its vector value, its two intrinsic first derivatives and its three covariant second derivatives. It supplied potential directions for ten constraint families. Nine nonzero vectors remained after removing zero responses at each step. An LP on those nine directions supplied one physical change in the 888 Cartesian coefficients.

Both incoming area-RMS values were approximately $.519$. The final work maximum was $.48062992$. A centered directional check of the initial bulk derivative differed by $4.53\times10^{-7}$ and $2.67\times10^{-7}$ on the two working grids. The 16 new directions, with 16 reduced LPs, 144 working amplitudes and 45 larger probe amplitudes, were all accepted. The factors in order were $.105,.55,.064,.03,.16,.105,.25,.105,.38,.16,.25,.38,.16,.105,.55,.064$. The two probe clouds had 31,282 and 42,096 sites, and the reserved sets had 6,432 and 8,916. The full end discrepancies were zero for all six jets at both rims.

| Final measurement | First whole material grid | Second whole material grid |
| --- | ---: | ---: |
| Maximum metric error | .221185516 | .221134237 |
| Largest absolute principal curvature | 4.648493464 | 4.648760189 |
| Curvature times $2H$ | 11.342163177 | 11.342813979 |
| Two directed ball penetrations | .023308714, .002905094 | .023493868, .003006387 |
| Minimum normalized area | .845604964 | .845604964 |
| Gaussian curvature discrepancy | 7.681872412 | 7.672087167 |
| Positive-annulus signed-shape deficit | 3.465401378 | 3.171762946 |
| Wrong-sign samples on positive annuli | 6,303 | 8,515 |
| Area RMS, finest returned quadrature | .484310774 | .482068101 |
| First and second weak residuals on that quadrature | .178973341, .227208347 | .144403857, .218434971 |

The curvature peaks moved to $t=.86596$ on both grids and the largest Gaussian discrepancies lay near $t=.0462$ and $.0468$. The reserved normalized metric errors were $.22086289$ and $.22097773$, with largest absolute curvatures $4.64849346$ and $4.64875431$. The first grid's signed-shape peak also increased slightly from $3.44334$ while its opposite-sign count fell. Each value is an evaluation of one finite position. The true hard-end/radial necessary test and the numerical position diagnostics have different quantifiers.

## Receipt

[Official run 47289736340, job 144894977060](https://github.com/Rogerhu12/math-research-public/actions/runs/47289736340/job/144894977060) succeeded at `fa63f0322bacc785f9caac0cab6a237637e6990d`. The bulk, radial and driver kernels had Git blobs `9779ed1b70a1cb40be5e5d8b6d853c30e2b88a98`, `f4f8e66278de93c744956982f14b1bbd19bd6618` and `d8e2bb920e3020219d3b4308e69e0f16ba9038d0`. The configuration and workflow blobs were `217142002071393ff05be792fc7ab32d388cff65` and `c185fa17538bc07f2ab29bde39e87bb9fb317248`. Configuration SHA-256 was `adac108b5a465c25a0cf7638c5a77ca0b2dc2fbacc03e03491bf36493fce0322`. The inner timer used 532309076476 ns, included in the outer 533154994385 ns. ZIP artifact `15819869942` had 18166924 bytes and SHA-256 `4301110d6ceb7707b2c687ffb1e9f7b0d4b1f11c7751d17ad34a30d2a6050fc7`.

| Saved file | Bytes | SHA-256 |
| --- | ---: | --- |
| `area-gauss-hull-sobolev-controls.npz` | 38939 | `a0fd77c1048d8f0af449bd19ec66ae6c2d359fc0fec710aa3d1c9a998f03d301` |
| `summary.json` | 1086998 | `ec964e15ac454ed6894a9644492cb4041512d4c197fa9898d33c394986bbc409` |
| `whole-spindle-after-area-gauss-hull-refinement-0.npz` | 7561065 | `51cc9ad0e7811099cb726aa53a30c178625291abe77af6eefb771c8f3d7f5c47` |
| `whole-spindle-after-area-gauss-hull-refinement-1.npz` | 10392792 | `02cf7695da75a840cc77216357da136a34888b9598f6f24a9d477409abf24625` |
