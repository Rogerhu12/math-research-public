# Moving the certified spatial contact points of the lower polar annulus

A change in the complete spatial position and its two material coordinates reduced the maximum inward radius-0.36 ball penetration on two independent grids from 0.062009 and 0.062044 to 0.057445 and 0.057467. The corresponding relative metric errors fell from 0.185027 and 0.184720 to 0.184324 and 0.179496. The maximum principal curvature increased, and both final grids still violate the required reach.

The preceding [integer position certificates](../results/R938-five-neighboring-spatial-points-exclude-a-positive-reach-surface-through-a-neighborhood-of-the-registered-lower-polar-annulus.md) rule out any thick surface within 0.002 of all the listed **earlier** positions. Two independent certificates are now stored permanently, including their exact hexadecimal world coordinates, integer slabs, diameter and rational vertex maxima. [Portable proof inputs](../computations/20261204-two-portable-integer-certificates-for-the-normal-tube-of-the-frozen-lower-polar-annulus.json)

## Physical update

The input is the fine complete position file from run 47429317943, SHA-256 `5bac7cb7cfef257a1bd56a7ca3495353472353cdfd1e10e42fc50bdfd2abe4cd`. Its single rotational metric has SHA-256 `6f1735952787217068cceacdd71ebbb781af4c143675a7be5751d810740cb668`. The new columns translate both ends of a contact pair in opposite directions along the actual normal-ball ray, or tilt the tangent plane at the source through the derivative of a normal displacement. A smooth spatial window has value one and zero first and second derivatives at its center. Its value and first two derivatives vanish at its outer edge. The columns include the four symmetry copies and are supported in the free annulus. Directions from thirteen measured pairs provided thirty new spatial columns. All earlier spatial coefficients were held fixed.

The saved spatial and material six-entry fields were recovered at 103 points with maximum differences below $1.34\times10^{-11}$ and $1.62\times10^{-11}$. The recovered coordinates of the finite reach witnesses differ by at most $3.32\times10^{-13}$. An independent derivative check for the contact depths, including motion of both endpoints and rotation of the source normal, gave $7.66\times10^{-11}$. Three distinct joint directions were solved and three amplitudes tested for each. The first direction was accepted at amplitude 0.28. The remaining two directions moved the deepest inward contact in the wrong direction or missed the acceptance bounds.

| Complete-field measurement | Grid 0 | Grid 1 |
| --- | ---: | ---: |
| Largest actual displacement from the previous position | 0.004307 | 0.004294 |
| Relative metric error | 0.184324 | 0.179496 |
| Largest absolute principal curvature | 4.389807 | 4.408247 |
| Largest absolute Gaussian curvature discrepancy | 8.537180 | 8.497197 |
| Inward ball penetration | 0.057445 | 0.057467 |
| Outward ball penetration | 0.017323 | 0.017403 |
| Two failures of intrinsic chord bounds | 0.022550, 0.022643 | 0.022758, 0.023078 |
| Error forced by the measured material shear under diagonal rescaling | 0.171498 | 0.171817 |

On the finer grid the deepest inward ball is now centered from working labels $(0.7051282051282051,5.316082107817987)$ toward $(0.355,5.1797553071796)$, across a chord of length 0.54364778. On the other grid the source is at $x=0.70833333333333$ and the target at $x=0.355$. Both earlier sources were near $x=0.8$. The finer-grid curvature peak remains near $(0.432128,5.355108103514755)$. The largest change of the working radial second derivative on the finer grid was 4.157954. A small positional change at these radii can therefore have a substantial curvature cost.

The numerical lower bound on the full material-chart determinant is 0.7802889. At the independent analytic cap opening all six trace errors stay below $4.0\times10^{-10}$, and the independent left second-angular trace error is $8.05\times10^{-6}$ rounded up. Each output file stores all six working and material derivatives and the function coefficients, including the complete new spatial basis. The earlier 0.002 positional exclusion concerns the earlier files. Certifying the same exclusion for the modified files would require a separate finite-point evaluation.

## Reproduction

| Component | Git blob |
| --- | --- |
| Paired spatial displacement and normal tilt | `c04fa0f6d6603a750b019673a7e1a8b552cc5aad` |
| Joint physical and material update | `b3da30fc1fa499d197fd3e66008a768dda845137` |
| Configuration | `3c075ebf2d77cfa93af7c6d98af7eca3d3b423a3` |
| Workflow | `ce298a138bdd84e81fcc55789e0fad3d82d4a6ac` |

Run 47433052707, job 145391053143, head `c909659772415b292b03f8ca9afa9e1985a01545`. Its predecessor 47432834915 stopped at the configuration hash check before loading the model or solving a direction. The corrected invocation took 189.891609293 seconds for the numerical section and 190.492124807 seconds including imports.

| Output | Bytes | SHA-256 |
| --- | ---: | --- |
| Fine complete position and both material labels | 21,793,150 | `eba618875bf48b79596d5a230b630a00093855a9368e1df53b5fa6cdd560728c` |
| Coarser complete position and both material labels | 16,990,335 | `6afcb48743ab1e49936a05fb697b44184493229e4115c336e34e14a9237e8711` |
| JSON summary | 26,158 | `6962f22f6adc520b602da897972310242b7857847e2824212d89a57829b7bac1` |
| Archive 15895470320 | 38,755,858 | `8b75ddeba919362c12db5832a8274a48107d789d1038ccb6a983c34a961db36e` |
