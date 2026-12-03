# The direct Cartesian macro-waist fit fails at a verified physical mirror label

Public run [47026554237, job 143980781921](https://github.com/Rogerhu12/math-research-public/actions/runs/47026554237/job/143980781921) consumed the fine closed Hermite definition from run 47023571899. Its SHA-256 was ac9cd716f5a6107f6cd4e164ece99881d18567b14ab53d0c7301e319170f59ae. The new physical waist used $R=.299$, $b=.275$ and smoothing width $.04$. The compact material $p$, the fixed join width $.45$ and the single absolute spindle at $\sigma=.19,H=1.17$ stayed fixed. The lower $.10$ remained free in the optimization. The [waist calculation](../results/R938-the-constant-low-sector-selects-a-macro-waist-for-the-actual-compact-meridian.md) proves the marked material bound whenever a completed body meets the thickness constraint.

Two successive Cartesian corrections included all three position components, the true three Gram errors, curvature, signed support and the marked chord target. The first used 182 unknowns through angular mode 8, the second 323 through mode 12. The independent analysis on a third grid used the same binary position coefficients as the second. The [finite closed map](../results/R938-a-fixed-width-physical-two-jet-polar-join-and-an-integrated-Gauss-bound-for-the-whole-material-Gram.md) includes the actual nontruncated waist and one polar disk.

| Physical reading | First corrected map | Second corrected map | Frozen second map, denser position grid |
|---|---:|---:|---:|
| Maximum relative $tt$ error | .475394 | .821949 | .821949 |
| Maximum normalized $tu$ error | .399881 | .438885 | .323674 |
| Maximum relative $uu$ error | 1.24180 | 2.61343 | 1.52860 |
| Least sampled material singular value | .0883090 | .00708329 | .00622828 |
| Greatest sampled principal magnitude | 27,683.3 | 3,474,814.9 | 4,601,745.3 |

The two frozen position grids have different points. Their extrema need not be monotone. The fine grid measured $D_{\rm sampled}=2.7683084392$, material chord lower bound $.9007503957$, full-$O(3)$ RMS lower bound $.3321532934$ and a sampled Federer quotient of $.0266288836$. Dividing by the sampled diameter gave $.32537935$. This denominator is a lower bound on the diameter of the full image. The actual whole-image motion ratio and normal tube were not certified. The independent polar disk had all relative Gram errors below $9\times10^{-16}$. The largest principal reading and smallest singular value were both in the free bridge.

At the actual material point $t=6663826248632545/4503599627370496,\ u=0$, 112-bit ball arithmetic on the continuous finite definition enclosed
$$
 |Y_t|^2-1=-.82194875216204456444893321749\pm5.61\,10^{-30},
 \qquad |Y_u|^2/p^2-1=-.552777480426347715\pm3.66\,10^{-19}.
$$
This one mirror label excludes the required $10^{-6}$ on the frozen map. The freely adjusted axial meridian lost unit speed and the physical transverse tangent lost its prescribed length. Large curvature elsewhere and unresolved angular harmonics are additional issues. No attribution of the mirror defect to Fourier aliasing is required.

The run head was 9cf0f778181c547e36cd9e16b22d3d4d427185d1. The source blob was 82eb1c5695c1eee05268cc2bf69326c5c16672c6, SHA-256 bc31aef790353e85aa905411d707988a79e55f108ae28a3030a78881a66a9051. Configuration and workflow blobs were d51c1689eb550f032f8a2bc9df7a8d083bd51b60 and abcb9c0f538269b73fae9e2f684e72a796eac74f. The scientific outer receipt was 11,054,952,336 ns and contained the script's 10,040,911,922 ns. Summary 43,637 bytes, SHA-256 45ae27626bcca493bdd4bad5a35b5ff0e1315b99d4b061048c5cf2f9455dc61c. The official [artifact 15681409487](https://github.com/Rogerhu12/math-research-public/actions/runs/47026554237/artifacts/15681409487) was 33,755,612 ZIP bytes, SHA-256 b00e6713c33e487a43fd51c6a7def2d271ad249cc6ce6856809a68cdf66769ee.

The first 5,382,323-byte map has SHA-256 a24a333339cea94d75c09de366301274d7029e988bed007ce69a8b7a6ca5b482. Both subsequent 5,382,383-byte maps have SHA-256 f377f7f377b7f83c900419d67e5c480a9a34867119301e38d6ff309bc7a742b6; all six position-jet differences on the frozen handoff were zero. The last position grid has 3,469,328 bytes, SHA-256 ae83f518d2ec20a8e3f60234a4df2a06cc8e6628cd0c3e7bb0a973bd831c1bc7.

For a new radial design, two physical mirror meridians must satisfy the same Gauss law, end registration and space-curve turning budgets. The [quarter-chord parametrization](../results/R938-exact-circumferential-Gram-and-both-physical-mirror-axes-from-one-scalar-per-material-circle.md) can impose both resulting mirror jets and the full $uu$ coefficient. The remaining cross and transverse-speed equations and the global geometric tests still need an actual solution.