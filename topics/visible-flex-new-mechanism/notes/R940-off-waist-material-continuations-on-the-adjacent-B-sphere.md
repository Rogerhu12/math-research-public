# Physical continuation at an off-waist material label on the adjacent B sphere

**Status.** The figures below are numerical retests on two different full-cap grids. The original closed-motion estimates and their hypotheses are summarized [in the neighboring-family comparison](../results/R940-the-adjacent-large-amplitude-B-motion-and-every-labelled-point-on-its-planar-waist.md).

We fix the original first fundamental form $g_B$ at time zero and use the actual terminal B sphere as the starting physical surface. On the training mesh the selected label has outer radial coordinate $.9366860339627336$ and angular coordinate $\pi/2$. Its original point is $(0,.8871501121,.2438500969)$ and its terminal point is $(0,1.4669569404,.2475913123)$. Both heights exceed $.24$, which also bounds its intrinsic distances from the respective waist planes below. All three material mirrors are retained.

The [complete-position calculation](../scripts/r940_continue_the_true_adjacent_B_endpoint_with_an_off_waist_material_label.py) restores the old physical endpoint, its two angular charts, their Hermite seam, the spectral position layers, and the nested spline corrections. On the independent grid the original terminal price was $.00001204$ ppm and the largest absolute principal curvature was $3.019912$ rounded upwards. Its largest displacement was $.6649999831$ at the waist. The sampled initial and terminal $x$-axis half-chords were $1.3751323886$ and $.7101324056$.

In the new continuation every physical coordinate can move on the entire sphere. We add Cartesian polynomials of bounded total degree, odd in their own reflection coordinate and even in the others. They are evaluated on the actual terminal position. A linear condition specifies the additional displacement of the selected material point projected onto the direction of its original motion. At each target we recompute the three nonlinear Gram entries, their two eigenvalues relative to $g_B$, and the two actual principal curvatures. The independent grid uses different radial and angular samples and includes both charts and the material axes. The regular polar frame is sampled near the polar endpoint.

| Additional projected displacement at the fixed label | Degree 7 independent Gram peak (ppm) | Degree 11 independent Gram peak (ppm) | Degree 11 sampled maximum absolute curvature |
|---:|---:|---:|---:|
| .00025 | 43.773 | 9.532 | 3.02037 |
| .00075 | 146.501 | 29.697 | 3.02133 |
| .002 | 409.194 | 80.181 | 3.02512 |
| .012 | 2618.467 | 519.158 | 3.14157 |
| .065 | 16559.763 | 4657.191 | 4.17710 |

At $.002$ the degree-11 state already fails the necessary local curvature bound for reach $.330694$. The tested family gives a direct cost for changing this interior label with these finite fields. Its prices leave open other complete physical position fields, other interior orbits, and changes of the initial shape. [Run 49322705968](https://github.com/Rogerhu12/math-research-public/actions/runs/49322705968)

## Deeper physical fields and full-cap screening

A [second continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/49324885215) changes the actual physical coordinates using the initial sphere, the native quarter, middle and three-quarter spheres, and material radial functions times twelve angular harmonics. The local material functions vanish to second order at the chart seams and the polar center. The earlier three poses were individually remeasured against the fixed initial metric. Their independent sampled peaks were below $.000242$ ppm. The signed first variation of the large principal curvature enters the marked-point solve, and the output is remeasured from its actual Cartesian two-jet. For the two $+x$-meridian labels selected at lower heights $.45$ and $.70$, an additional projected displacement of $.00006$ cost $1.9182$ and $2.2292$ ppm on the independent grid. At $.00025$ the corresponding costs were $8.3337$ and $9.7015$ ppm.

For the numerical search we also compared fixed material reflections simultaneously on both known spheres. For a subset $S$ of the three axes let $J_S$ change those signs and let $F_S$ denote the corresponding coordinate projection. Every pose gives $2|F_S(p)|=|F(p)-F(J_Sp)|$. In a reference pose of reach $R$, any true pair with chord $c<2R$ bounds the material distance above by $2R\arcsin(c/(2R))$ times its metric comparison factor. On a graph of material points we can choose the smaller edge price over the known poses. The triangle inequality through $q,J_Sq$ then gives
$$
  d(p,J_Sp)/2\le D_{\rm graph}(p,q)+R\arcsin(|F_S(q)|/R)
$$
for exact common metrics and $|F_S(q)|<R$. For spectral error $e$, divide each right-hand physical length from its own pose by $\sqrt{1-e}$. In any new exact realization each signed chord and the focal bound supply the converse lower coordinate constraint. The [two-pose graph](https://github.com/Rogerhu12/math-research-public/actions/runs/49324168546) calculated seven such reflection bounds. The extrema of the actual material displacement under the same three material mirrors agree with the maximum coordinate displacement in their aligned octants, by averaging the squared registration error over each reflection orbit.

A [three-mirror scan](https://github.com/Rogerhu12/math-research-public/actions/runs/49325262512) also propagated curvature signs along both vertical meridians. On each interval where $K\ne0$, the signed planar normal curvature retains the sign of its initial value throughout a continuous exact isometry and has magnitude between $R|K|$ and $1/R$. The common pole height ties the two meridians. On the finer grid, after transporting their coordinate bounds to the cap, $8{,}871$ of $24{,}852$ material boxes still reached the threshold. The largest old displacement among those boxes was $.45310$, and the largest box upper displacement was $1.14986$. This sign calculation samples $2{,}720$ meridian intervals and lacks interval enclosures for their full curvature ranges. It supplies candidates for actual displacement calculations. It does not exclude all off-waist witnesses.
