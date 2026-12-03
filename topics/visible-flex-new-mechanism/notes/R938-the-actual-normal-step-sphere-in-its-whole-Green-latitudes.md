# True whole Green latitudes of the actual registered normal-step sphere

## Object and status

This is the actual output of public Actions run [47081988189](https://github.com/Rogerhu12/math-research-public/actions/runs/47081988189), job 144168016632, triggered by commit 902f1f5cc5b2a233318461af90458e0fd67b1f69. It reads the three complete upper-cap position fields of [the 2fa normal step](R938-the-actual-registered-normal-step-and-the-remaining-latitude-obstruction-on-the-complete-wide-sphere.md), adjoins the unchanged original 69-ring shoulder and actual waist cylinder, and reflects the resulting upper disk across the physical waist plane. Three new Green solves are on this same physical object at the three held discretizations. It repeats no old PDE, fit, or Green solve.

The measurements remain numerical. In particular, the recovered density is an approximation to the smooth intrinsic Green coordinate, and the deepest polygonal contours have substantial conjugate-flux error. Neither the displayed nonzero metric defect nor the unproved continuous six-jet shoulder join is upgraded to a rigorous statement by this reading.

## Whole field and the actual level curves

The three upper meshes have 7,537 / 20,257 / 53,185 vertices and 15,024 / 40,416 / 106,176 triangles. The original prefix and the new cap share exactly one material joining circle, which is included once; the largest positional discrepancy at the common samples is at most 1.338e-15. The existing reflection/Fourier parity gives central inversion for the whole sphere. Thus twice the largest sampled origin radius is a true sampled antipodal chord lower reading for its diameter, namely 2.933277362849409 / 2.93333306039232 / 2.933357210061671. It is not a diameter upper bound.

The half-sphere Green solve uses constant Dirichlet data at the real equator and the polar source with total flux $-2\pi$. Its free-equation residuals are below 1.05e-12, and the integrated boundary flux discrepancies below 4.00e-11. The source also extracts 97 actual piecewise-linear level curves in each mesh. Every curve passes the degree-two adjacency and single-cycle test, the winding check and the unique axis-intersection registration. Along a curve, its angle is obtained by integrating the conjugate flux, then normalizing its total to $2\pi$.

That final normalization supplies a latitude seed. It does not certify an exact conjugate coordinate when the computed flux itself differs from $2\pi$.

The recovered density comparison over the whole returned band is:

| Angular samples | Upper rings | Recovered log oscillation $\Omega$ | Corresponding $\tanh(\Omega/2)$ | Peak Green height | Largest contour flux discrepancy |
|---:|---:|---:|---:|---:|---:|
| 48 | 157 | 0.35011766847503745 | 0.17329222585029375 | -0.31223701203846943 | 1.1481492659155226 |
| 96 | 211 | 0.36242096053782097 | 0.17925270749490332 | -0.3374982861333824 | 2.094229536871885 |
| 192 | 277 | 0.362066269030915 | 0.17908105467741228 | -0.3415953875345348 | 1.3086578618756661 |

The fine peak has $Q_{\min}=0.7053640216901778$ and $Q_{\max}=1.0131101972547838$. Its initial-density quarter-shift reading is 0.43629412062610085. The medium and fine recovered common errors are about .179; replacing the native circles by the actual intrinsic level seeds has not removed the large defect of this physical surface.

The largest fine original-material variation along one actual Green latitude is 0.05096938365821091: at $H=-0.7355944244723549$, its original $t$ ranges from 0.6856233542183278 to 0.7365927378765387. This cycle has flux 6.283438721025744, a discrepancy of only 0.00025341384615806817. Thus a real whole-circle re-registration can cross a substantial native-latitude interval even where the flux is well resolved. A pointwise change of angular speed on each frozen native latitude misses this motion.

The un-recovered facewise density has maximum log oscillations 0.747205716779928 / 0.8101532045014889 / 0.8252269890062475, with peaks progressively deeper toward the pole. The largest flux discrepancy over all 97 contours is 1.1481492659155226 / 2.094229536871885 / 1.3086578618756661, respectively. These deep polar readings are not a continuous obstruction certificate. The registered Green range ends at -4.611500357798938 / -5.14310263354862 / -5.296278952479906 and omits the two final polar sample rows; the exact polar disk still requires its own smooth chart.

## Reproduction and exact output identity

Entry script: [r938_read_the_actual_normal_step_whole_sphere_and_trace_its_true_Green_latitudes.py](../scripts/r938_read_the_actual_normal_step_whole_sphere_and_trace_its_true_Green_latitudes.py), Git blob 4e7a4bd737ad98b6bf442955eb0bbdca82146f65, SHA-256 b0842b482d344101cb42815c804e08944211b3c7ae43c74f72b5ef931f787447. Parameters: [read-the-three-actual-normal-step-spheres-in-their-true-Green-latitudes-20261203.json](../computations/read-the-three-actual-normal-step-spheres-in-their-true-Green-latitudes-20261203.json), SHA-256 595c2893741f21c3c83fa428cbe968ee006dd47e5015b44ae22c7ebdd2ad97a5. The workflow is .github/workflows/visible-read-the-actual-normal-step-whole-sphere-and-its-true-Green-latitudes-20261203.yml.

Inputs are guarded by the complete official identities of normal-parent artifact 15704838260 and the 8bf prefix parent 15698565278. The summary is 100860 bytes, SHA-256 c66f721ce0215a7ca68e11a43e63c3a50773227a31e4866db658bcd2db6ff906. The temporary artifact is 15705938034, 7064178 bytes, archive SHA-256 25c34a496ebcdf6feb8443b38c71b8babbf841b9f85e0fbdb5eb3c76f35e70a6.

| Stored output | Bytes | SHA-256 |
|---|---:|---|
| actual-normal-step-whole-upper-position-0.npz | 267211 | 95ca34daf0f581e474a5fd29ab4df7617754b32091c04d2b8367c818d46e6019 |
| actual-normal-step-whole-Green-0.npz | 221093 | 68f460f8076e9b1fb33f1d5f5cb74fad55f009044fb75c963f6e38abc525838e |
| normal-step-true-Green-latitudes-0.npz | 667150 | 1faa986f6a288852029fbcf48017ace034a5739c10b83dc7ddd2df0620f1f073 |
| actual-normal-step-whole-upper-position-1.npz | 728976 | d38c3605d5af86ac421174cc4f25315fa6d5e40773ef98bc6170189e288a1f4b |
| actual-normal-step-whole-Green-1.npz | 591448 | 22a08413d6b939e306e7c64715c43ff58e8ec63f0dffba065631e32affe2e65c |
| normal-step-true-Green-latitudes-1.npz | 661328 | 74d64269ab3f1b160e1829dc5542b4dc3f8d7595d95885dd8881fabfa03f5322 |
| actual-normal-step-whole-upper-position-2.npz | 1968828 | 129e0f3a30c4c2ee49ba9560f63c0a9a797361d2fd30b98229bde339995d7904 |
| actual-normal-step-whole-Green-2.npz | 1567477 | a91a58f879d5425afcc2bdb9363ffeb8e6300ed074671419edbc6306a4fe161c |
| normal-step-true-Green-latitudes-2.npz | 667879 | 3b988006f530ae42a40960aca887b30a048c9b84fcf28647fc1f464de8aa0c32 |

The outer actual runtime was 5500901492 ns including import; the contained inner runtime was 4974115272 ns. These are nested and are not added. The archived source, parameters and hashes identify the exact computation; numerical arrays remain in temporary Actions artifacts.

## Continuation

The complete position is now allowed to move throughout the far cap, with independent regular polar coordinates, in the c96a Cartesian successor. The whole-period metric, diameter and normal geometry must pass together on a single limiting body. These three Green charts do not provide the missing closed isometric carrier.
