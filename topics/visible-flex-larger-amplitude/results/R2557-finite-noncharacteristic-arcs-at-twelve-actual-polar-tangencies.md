# R2557. Finite noncharacteristic arcs on both sides of twelve true polar tangencies

At each of six fixed times on the R2151 sphere the two previously isolated characteristic points of the actual cap's parabolic locus have finite, two-sided material arcs on which their null line separates quantitatively from the curve's tangent. Each arc lies strictly inside one native material cell. The arc is a graph $r(q)$ on the displayed half-width about the certified center, and has exactly one tangency there. For every point on it,
$$
 \left|\frac{v_r}{v_q}-r'(q)\right|\ \ge m\,|q-q_*| .
$$
Here $q_*$ is the actual isolated tangency longitude, $v$ is the chosen nonzero null direction on the curve, and $m$ may be taken as in the table. Each row uses the physical radius $r$ and longitude $q$ in radians. Coordinates are rounded center labels. The archived rigorous root boxes and the exact dyadic half-widths specify the domains. The derivative of the signed slope difference at the contact is positive on the outer branch and negative on the inner branch. This verifies the local simple-contact requirement on actual, positive-length arcs at those six times. It does not interpolate the results in time or cover the rest of the parabolic circles.

time | outer $(r,q)$ | $q$ half-width | $m>$ | inner $(r,q)$ | $q$ half-width | $m>$
---|---|---:|---:|---|---:|---:
0.0 | (1.0521080, 0.7918643) | $2^{-11}$ | 2.7987 | (0.5039289, 0.7772133) | $2^{-11}$ | 0.5409
0.01953125 | (1.0521268, 0.7916769) | $2^{-11}$ | 2.9726 | (0.5039228, 0.7779050) | $2^{-11}$ | 0.5777
0.31640625 | (1.0523254, 0.7887800) | $2^{-11}$ | 8.7491 | (0.5040828, 0.7881035) | $2^{-11}$ | 0.3272
0.443359375 | (1.0523512, 0.7875561) | $2^{-11}$ | 11.2247 | (0.5042818, 0.7923124) | $2^{-11}$ | 0.0723
0.703125 | (1.0523006, 0.7852035) | $2^{-11}$ | 7.5191 | (0.5049277, 0.8006268) | $2^{-12}$ | 1.5958
1.0 | (1.0521306, 0.7829275) | $2^{-11}$ | 1.2283 | (0.5059739, 0.8095196) | $2^{-12}$ | 0.4176

**Interval proof.** In the moving material cell let $D$ be the numerator of the Gaussian curvature and $H=v\cdot\nabla D$. The verified Newton root enclosure for $D=H=0$ remains inside a box on which the flat material Gram determinant is positive, $D_r\ne0$, and $v_q\ne0$. For half-widths $a,b$ in radius and longitude, the directed lower bound
$a\inf|D_r|-|D(r_c,q_c)|-b\sup|D_q|>0$ gives opposite radial boundary signs for every longitude and a single analytic graph. If $J=\partial(D,H)/\partial(r,q)$, differentiation on the graph yields $dH/dq=\det J/D_r$, of strictly fixed sign throughout the whole box. On that graph $H=v_qD_r(v_r/v_q-r')$. Integrating $H$ from the true zero before dividing gives the estimate with $m=\inf|\det J/D_r|/\sup|v_qD_r|$. At the zero the slope difference derivative equals $\det J/(v_q D_r^2)$. The same enclosures determine its sign. This calculation does not differentiate an interval enclosure of the slope away from the root. The smallest recorded separation already exceeds .00001767 once the longitude is at least a half-box away from its center, after deducting the original root radius.

**Reproduction.** Run `arcs.py` with parts 0 through 5 at commit `651137f3a302fd2e1ef873aa080828c35dbe18be` on the public spatial-four-fans branch. It restores the pinned native Cartesian jets and prior contracted root boxes, and tests half-widths $2^{-22},\ldots,2^{-4}$ with six radial-width trials at each size. Retain the last passing width for each root. The digit at the end of each artifact name `finite-material-characteristic-arcs-*` equals its part. [Immutable source](https://github.com/Rogerhu12/math-research-public/blob/651137f3a302fd2e1ef873aa080828c35dbe18be/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [Public run 48943541645](https://github.com/Rogerhu12/math-research-public/actions/runs/48943541645)

Part | Artifact ID | Detailed JSON SHA-256
---:|---:|---
0 | 16605117078 | `17673f8d93759b1d2b851129e342cc06f9493805b11bb342ec8a6e795283e77a`
1 | 16605256669 | `440c438341e9ed18d4e3e885bfd57b1f73685a61b2d5b1504973167af886a313`
2 | 16607007203 | `0e5b94b8f9cb4678cc0dd3ff871562da339a3a31ab32305ca785f4230567fbc1`
3 | 16606479439 | `725289d7a59f806676f8a8e769bbbaec53863286ff969c59ee5298ee1b94614b`
4 | 16609438480 | `cfd8b4f38dd8abb2d2f58309dbed480b2aa76e51afcae9023315efa5a6863f64`
5 | 16608988240 | `7cccbffaaa2b6cebcd89dec7c290af41ee8868171d1e07af86bde2fc46989907`
