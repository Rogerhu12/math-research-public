# Complete physical Hermite mirror-waist and Cartesian boundary budgets

[Full original manifest and recovery information](https://github.com/Rogerhu12/math-research-public/blob/c1e0f027f81f51fcbcbc3bf307176b01637a9085/topics/visible-flex-larger-amplitude/notes/2026-12-10-r1581-physical-mirror-waist-and-cubic-boundary-budgets.md)

All calculations below use the actually matched physical polar controls $\rho=.6949298205590119$, $Q=1.4857721556998982$ from [R1577](../results/R1577-a-complete-finite-Hermite-disk-with-a-regular-flexible-pole.md). Its archived selection has cap transition width $.025$ and plateau $.015$. Only the verified upstream artifact supplies that parent. Each subsequent sphere uses a newly normalized physical radius and its own real cone and curved waist. The original output lists one root per input bracketed in 32 sampled cuts. Finite brackets do not count all possible roots. Each entry under $CD$ and support/D gives all three installed vertical-cylinder lengths, in order $0,.12,.28$ times the waist radius. These are sampled physical sizes and curvatures, not continuous enclosures. Width is the true terminal meridian length divided by the cone terminal radius.

Inputs in run order, with columns Slope scale, Turn width, Ease. The linked original contains all 30 output rows for Core end $T$, Straight cone length, Maximum computed waist-height residual, Three $CD$ values, Three support/D values.

```
0.45 | 0.1 | 0.06
0.45 | 0.1 | 0.15
0.45 | 0.35 | 0.06
0.45 | 0.35 | 0.15
0.45 | 0.65 | 0.06
0.45 | 0.65 | 0.15
0.45 | 0.95 | 0.06
0.45 | 0.95 | 0.15
0.45 | 1.25 | 0.06
0.45 | 1.25 | 0.15
0.85 | 0.1 | 0.06
0.85 | 0.1 | 0.15
0.85 | 0.35 | 0.06
0.85 | 0.35 | 0.15
0.85 | 0.65 | 0.06
0.85 | 0.65 | 0.15
0.85 | 0.95 | 0.06
0.85 | 0.95 | 0.15
0.85 | 1.25 | 0.06
0.85 | 1.25 | 0.15
1.4 | 0.1 | 0.06
1.4 | 0.1 | 0.15
1.4 | 0.35 | 0.06
1.4 | 0.35 | 0.15
1.4 | 0.65 | 0.06
1.4 | 0.65 | 0.15
1.4 | 0.95 | 0.06
1.4 | 0.95 | 0.15
1.4 | 1.25 | 0.06
1.4 | 1.25 | 0.15
```

The [physical meridian and frame producer](../scripts/r1511-explicit-outer/hermite_mirror_waist.py) is literal Git blob `031f6873c46fe63e8996dd761b40957fcb1fdfa4` (8940 B). Native [48516949005](https://github.com/Rogerhu12/math-research-public/actions/runs/48516949005), job 149049401197, trigger `7801dcad34713c338bf7c7122421c87f0fc7088f`. All 30 returned. [Artifact 16391035977](https://github.com/Rogerhu12/math-research-public/actions/runs/48516949005/artifacts/16391035977) preserves all 90 closures and the meridians, 3517789 B, SHA-256 `4b3ff19356ba6066396ec73abc30898e986468d9225077a8805e197f28861efa`. Earlier linear and finite-state budgets retain their own inputs.

## Forward Cartesian integration at the $2/5$ zero

The marked input is slope scale $.45$, width $1.25$, ease $.06$, cylinder $.12$. At each order the three actual linear metric source rows are denoted $A,B,C$ after dividing the $ss$ and $qq$ sources by $2$ and $2r$ respectively. In one complex mode $j>0$ put $U=a-C$, $\omega=f+(p/c)C$. Direct differentiation of Cartesian positions gives $rU_s=-(j^2-1)pU-j^2c\omega-ijB$ and $\omega_s=A/c-(p/c)U_s-\theta_s C/c^2$. The regular Cartesian parabolic pole solves the polynomial plane compatibility first, then integrates both horizontal components. This includes all angular metric terms at each retained order. The large high-harmonic shooting terms and finite quadratic waist residual affect the interpretation of the finite-resolution diagnostics.

Inputs in run order, with columns Refinement, Weights. The linked original contains all 8 output rows for First-height residual, Second-height residual, Cubic cosine two, Cubic sine five, Largest other uncorrected cubic.

```
1 | 1, 0
1 | 0, 1
1 | 1, 1
1 | 0.75, -0.5
2 | 1, 0
2 | 0, 1
2 | 1, 1
2 | 0.75, -0.5
```

The [forward producer](../scripts/r1511-explicit-outer/hermite_mirror_cubic_jets.py) is Git blob `40958d731fdb01d37543a8e6a60a057627353d39` (10236 B). Native [48519236034](https://github.com/Rogerhu12/math-research-public/actions/runs/48519236034), job 149057295539, trigger `c8e7b44e903f72e9d8be8e30ecbae89b19412280`. All eight polarizations/resolutions returned. [Artifact 16390528264](https://github.com/Rogerhu12/math-research-public/actions/runs/48519236034/artifacts/16390528264), 9960 B, SHA-256 `fc65181931002faf34fd1a2663f2a5875afee139e7b3cf25b347955a06940394`.

## Two-point boundary solve with twelve physical shapes

The two-stage Gauss equations keep both endpoints and eliminate the two interior stages per element. The parabolic-pole homogeneous line and the actual terminal height form two boundary rows for each nonresonant frequency. At each reference, both grids retain all three forcings $(1,0),(0,1),(1,1)$. Each reported matrix has rows for real modes two and five. The pure-amplitude cubic coefficients occupy the diagonal, and subtracting the respective pure terms from the joint forcing gives the off-diagonal entries. Direct enforcement of a zero discrete boundary value does not itself certify intergrid accuracy. The exponent of a whole fixed-g family has not been determined by these numerical rows.

Inputs in run order, with columns Slope, Width, Cylinder, Elements per section. The linked original contains all 24 output rows for Largest computed first-height residual, Cubic response matrix, row major.

```
0.45 | 0.65 | 0.12 | 24
0.45 | 0.65 | 0.12 | 48
0.45 | 0.65 | 0.6 | 24
0.45 | 0.65 | 0.6 | 48
0.45 | 1.25 | 0.12 | 24
0.45 | 1.25 | 0.12 | 48
0.45 | 1.25 | 0.6 | 24
0.45 | 1.25 | 0.6 | 48
0.85 | 0.65 | 0.12 | 24
0.85 | 0.65 | 0.12 | 48
0.85 | 0.65 | 0.6 | 24
0.85 | 0.65 | 0.6 | 48
0.85 | 1.25 | 0.12 | 24
0.85 | 1.25 | 0.12 | 48
0.85 | 1.25 | 0.6 | 24
0.85 | 1.25 | 0.6 | 48
1.4 | 0.65 | 0.12 | 24
1.4 | 0.65 | 0.12 | 48
1.4 | 0.65 | 0.6 | 24
1.4 | 0.65 | 0.6 | 48
1.4 | 1.25 | 0.12 | 24
1.4 | 1.25 | 0.12 | 48
1.4 | 1.25 | 0.6 | 24
1.4 | 1.25 | 0.6 | 48
```

All 24 boundary discretizations and all 72 physical forcings returned. Each printed quadratic and nonresonant cubic boundary value is zero in the solved algebraic system. At these inputs all four cubic matrix entries were negative at both resolutions. True amplitude tuning or an obstruction on all admissible metrics does not follow from this finite sample. The [element producer](../scripts/r1511-explicit-outer/hermite_mirror_multiple_jets.py) is Git blob `7445a066d96d53b4ae26faf1fb4d59646b99def9` (7875 B). Native [48520808617](https://github.com/Rogerhu12/math-research-public/actions/runs/48520808617), job 149062725536, trigger `7aa67ebebe43fd00966cdf751d612b572ba4cf3e`. [Artifact 16390339807](https://github.com/Rogerhu12/math-research-public/actions/runs/48520808617/artifacts/16390339807), 4285 B, SHA-256 `193fcae1cb48ada4488f13a7ab3a5a7d2c3eea4b0dc561585af9e52b8321c194`.

## Change an actual interior metric annulus

Multiplying the radial slope by the exponential of two independent compact logarithmic-radius pulses changes the physical metric, including its curvature. A separate untouched straight annulus allows analytic elimination of its length. The producer screened all $9\times9=81$ pairs of pulse coefficients. Seven had a scanned core cut and positive straight length meeting both primary height rows. Five also passed the sampled $CD<10$ and ordinary support $>D/10$ screens. All five were therefore selected, and three physical forcings on each of two element counts returned. The reference screening and endpoint equations remain numerical. The iteration does not establish convergence of a fixed-metric phase family.

Inputs in run order, with columns Pulse coefficients, Elements per piece. The linked original contains all 10 output rows for Core cut, Cone length, Sample $CD$, Sample support/D, Cubic matrix, row major.

```
-0.18, 0 | 32
-0.18, 0 | 64
0, 0 | 32
0, 0 | 64
-0.18, 0.75 | 32
-0.18, 0.75 | 64
-0.4, 0.75 | 32
-0.4, 0.75 | 64
-0.18, 1.1 | 32
-0.18, 1.1 | 64
```

The [new pulse producer](../scripts/r1511-explicit-outer/hermite_physical_detuning.py), 7718 B, is Git blob `b403ebcc7b27e66a5ccedc21bce6f9d6ce7c1d11`. Native [48521687047](https://github.com/Rogerhu12/math-research-public/actions/runs/48521687047), job 149065761756, trigger `c1de79937cff3dcc1fbff4833327bf0977001777`. [Artifact 16393470374](https://github.com/Rogerhu12/math-research-public/actions/runs/48521687047/artifacts/16393470374), 3524 B, SHA-256 `e396ce0511f9ad7e7b48fb3562fd5de6a3f4c907266073ec264029730f394528`. The meridian inputs, their terminal receipts and all selected and unselected physical parameter pairs can be recovered there. Several entries of the mode-five row changed sign relative to the unchanged cone, while all sampled mode-two entries remained negative.
