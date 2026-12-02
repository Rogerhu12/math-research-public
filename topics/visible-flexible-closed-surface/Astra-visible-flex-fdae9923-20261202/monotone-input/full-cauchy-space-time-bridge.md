# Whole fixed-metric Cauchy splice and independent physical waist corrections

Each canonical result uses the full material tensor of [R9031](../../results/R9031-two-moving-cylinders-exact-common-cauchy-collars.md), native physical spline 57bbf4a5ab996e8ad28a64a469e607eea117baf259dc01796db8544f66ca42ef. All phases use the same initial \(E,F,G\) with full angular dependence.

[two_primary_splice.py](two_primary_splice.py) integrates true Cartesian Cauchy data from both cuffs at 13 physical times, using 1024 radial steps per unit, 144 angles, maximum physical frequency 69 and a 128-span radial sampling lattice. Subtract the 48c74a59 comparator in the original material coordinates, interpolate the difference by radial quintics and cubic time splines, and taper to zero. The cutoffs equal one on \([0,11/32]\) and \([59/64,1]\), and vanish by \(15/32\) and \(13/16\), respectively. The correction preserves the actual two-jet on both extreme cuffs. The concatenated correction controls have SHA-256 a3b9745da31156b81ec540b08b3c10ad806e5d209744c8dd542da393bd5e788e, runner archive 39b80a158ad80a287422b839e9b3b5805d5d0ec5219e52630d83a2d1b8e29438. Shifted 67×29×19, 101×37×23 and 137×47×27 full-domain peaks were .04121588, .04140095, .04243143. The last grid's protected inner/outer bands had peaks 3.8345e-6 and 8.8284e-4. The directly integrated protected outer nodes at the 13 times had maximum 1.83e-6. The off-node check includes the actual interpolation error. [Run 46912545318](https://github.com/Rogerhu12/math-research-public/actions/runs/46912545318)

[two_primary_bridge.py](two_primary_bridge.py) adds 27846 space-time positions supported between \(11/32\) and \(59/64\). Forty quintic radial spans, maximum frequency 24 and twelve cubic time spans preserve the complete protected regions and first time slice. Eight accepted updates give four full-grid peaks [.01149297515,.01327205068,.01307658849,.01301126531]. Sampled maximum physical curvature is 7.59221210. Terminal coefficients are 82f6557b275e4d2d190f07d8c8f0a370f0817b0651fa5ae397bee464bda9e8a4, archive c21bf726638fae334e0ed7ab2ba04142377c296ef62bab9037ab0f528ee3add0. This improves the Cauchy splice but stays above the 48c74a59 field's whole Gram error. [Run 46913617914](https://github.com/Rogerhu12/math-research-public/actions/runs/46913617914)

[two_primary_free_inner.py](two_primary_free_inner.py) independently adds physical sine and cosine tangent angles of frequencies 3,6,9 on the inner waist. The centered integral \(C'=iR\exp(iu+if)\) preserves the exact constant speed, period and whole cylindrical metric. Each true continuation is compared with \(X,X_y,X_u\) of 48c74a59 at \(7/16,15/32\) using component weights \(1,.06,.25\) and section weights .45,1. The two-section RMS values below are distinct from the whole-splice Gram observations.

| time | initial RMS | tuned RMS |
|---:|---:|---:|
| .25 | .00002784086 | .00002486289 |
| .50 | .00008917003 | .00007719850 |
| .75 | .00010988729 | .00010038928 |
| 1 | .00005423448 | .00005188618 |

The actual half-time tangent corrections are (.00117072259,.00025161809,-.00108779725,-.00021321016,.00043446930,.00030910493). Waist curvature ranges from 5.80030 to 6.00021. The full physical control arrays at all four nonzero times are printed by the canonical job. [Run 46914003861, job 143576828730](https://github.com/Rogerhu12/math-research-public/actions/runs/46914003861/job/143576828730)
