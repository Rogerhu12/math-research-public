# The rigid right rim excludes the selected wide-annulus metric at one part per million

**Proved for the specified metric and registered rim.** The exactly defined terminal radius of the wide profile `6c0c6be9` is larger than the radius of the prescribed Smyth disk by at least $4.8784643\,10^{-7}$. Consequently the angular tangent to every point of that rigid rim has squared length at most $0.999997933560$ times its target value. The required lower inequality is $0.999999$. This excludes the metric at the requested finite error regardless of the interior world position, the normal tube or a common rotation of the two labels. Independently, the entire registered finite Fourier rim yields the same exclusion. Retaining its image with an arbitrary degree-one angular reparametrization still fails the necessary circumference inequality, since the upper bound applies to the full original rim and hence to its total length. Moving the circular material boundary to a different spatial curve would change the input.

## What was fixed

The bridge parameters are the exact binary numbers in `retained-two-physical-meridians-and-radius.npz`, SHA-256 `6c0c6be9149ac10b0fda50b9c0c0894b831c16995907d88dbe0519371a6ac954`. Each of the two finite planar Bézier curves uses its own true normalized arclength to determine its signed curvature $f_i(x)$ on $0\le x\le1$. The stored common $L,p_0,v_0$, splines $W,Q$ and smooth activation $\Gamma$ define the scalar law
$$
a(x)=f_0f_1\left[W\frac{f_0f_1}{\sqrt{(f_0f_1)^2+\delta^2}}-Q\Gamma\right],\qquad p_{ss}=a(s/L).
$$
These curves specify the scalar law only. The argument does not constrain the interior of a candidate surface to contain them.

The positive disk uses $P=.37$ and the archived values $W_0=0.19414208294858415$, $c=0.5865746136314921$. The source `independent-pole-disk.npz` has 3,470,299 bytes and SHA-256 `3502963f9a78950ff8b9d167bb15ef02ad7dc8a57cf448179af48d45bc9d5a05`. These parameters define one exact regular differential equation. If a different disk is defined by the real roots of a separate shooting problem, its parameters require their own enclosure. The disk cut is $a_R=1.929127911022494-1.4435$. Its height translation and quarter turn preserve its angular metric. The registered Fourier primaries are in `registered-cylindrical-boundaries-and-original-spectrum.npz`, 69,443 bytes, SHA-256 `a01768ffbbd5f55f910788fc5ebc0cf820b7c883942055a3c2a7c5a73e0814ca`. [Analytic radius definitions and the physical cut](../results/a-complete-rotational-reference-with-curvature-below-six-for-the-actual-wide-shoulder-and-smyth-disk.md)

## Directed calculation

The source uses the endpoint identities
$$
p_R=p_0+Lv_0+L^2\int_0^1(1-x)a(x)\,dx,\qquad
v_R=v_0+L\int_0^1 a(x)\,dx.
$$
On each planar-parameter panel it encloses the speed integral by the even terms of its Taylor series through order four and a sixth-order remainder. The mean value theorem with a strictly positive speed interval validates inverse arclength. For both curves the parameter speed has a positive lower bound, respectively 1.35152 and 1.15567. The two true generating lengths lie in $[1.55708542935662,1.55708542935731]$ and $[1.55708542935694,1.55708542935724]$.

There were 7,597 inverse queries on each curve. The integration accepted 3,789 smooth panels with a fourth-derivative Simpson bound and 10 threshold panels with a second-derivative midpoint bound. It subdivided 3,786 panels. One terminal panel reached the configured depth limit with its rigorous remainder retained. The final interval widths include that remainder. The previously saved 6,156 first-order cells and the thirteen tilted paths were not recomputed.

For the analytic disk, the 120th-order expansion in $q^2/4.5$ bounds the regular function $w$ and the primitive of $\exp(w/2)$. The coefficient norm bounds $\sum|w_j|\le.6$ and $\sum|[e^{w/2}]_j|\le e^{.3}$ give directed tails. Inverting the positive radial primitive encloses $q\in[1.4185692424828746,1.4185692424828755]$. For the finite rim, integer convolution of all dyadic angular derivative coefficients gives the exact constant Fourier coefficient of $\lVert X_u\rVert^2$. The remaining coefficients give a uniform bound on oscillation over the entire period.

| Quantity | Outward interval |
|---|---|
| Terminal bridge $p_R$ | $[0.4721608585907435,\ 0.47216085869379915]$ |
| Terminal bridge $v_R$ | $[-0.9247322418346174,\ -0.9247322417063801]$ |
| Analytic disk $p_D(a_R)$ | $[0.4721603707443092,\ 0.4721603707443095]$ |
| Disk slope in the bridge orientation | $[-0.9247327382854515,\ -0.9247327382854512]$ |
| $p_R-p_D$ | $[4.878464341445869,\ 4.87949489835738]\,10^{-7}$ |
| $v_R-v_D$ | $[4.964508339972881,\ 4.965790712178269]\,10^{-7}$ |
| Analytic right disk, $\lVert X_u\rVert^2/p_R^2$ | $[0.9999979331228773,\ 0.9999979335594112]$ |
| Finite right Fourier rim, $\lVert X_u\rVert^2/p_R^2$ | $[0.9999979331208417,\ 0.9999979335614821]$ |
| Finite left Fourier rim, $\lVert X_u\rVert^2/p_0^2$ | $[0.9999999356491273,\ 1.0000000643078057]$ |
| Finite right Fourier rim relative to the analytic disk | $[0.9999999999979635,\ 1.000000000002072]$ |

The archived ordinary quadrature had reported terminal radius 0.4721607517464984. The directed integral determines the actual value of the frozen scalar law. The left angular bound lies inside the specified band. The right angular bound excludes the prescribed pair. A different complete reference with exact donor jets may use the already returned physical world as an initial surface. Using a new reference changes the fixed-metric problem. The earlier five tilted geodesics and eight composite routes supplied no obstruction at those tested offsets. [Tilted-path comparison](2026-12-04-47286038960-five-tilted-wide-geodesics-and-explicit-rim-paths-at-thirteen-nonzero-offsets.md)

## Execution and recovery

The initial input loader verified all four archives but attempted to obtain the radial samples from the separate hard XYZ archive. A scalar disk evaluation ran before this lookup and its result was not persisted. No Bézier inversion or bridge moment was completed in that job. The corrected loader verifies the curve controls, knots, $W,Q$, activation endpoints and length against the stored cylindrical chart, reads the sampled initial conditions from the correct profile archive, and uses a finer 120th-order disk read. No spatial optimization ran in either job.

| Official run and job | Outcome | Inner / outer nanoseconds | Summary bytes and SHA-256 | Artifact ID, bytes and ZIP SHA-256 |
|---|---|---|---|---|
| [47288268811 / 144890159091](https://github.com/Rogerhu12/math-research-public/actions/runs/47288268811/job/144890159091) | Input lookup failed | 45916477 / 765179918 | 672, `262ae9fa874ef0d4c4530e2c17f5803259ac6d41e68608616a09e6364bd9714a` | 15817699581, 1209, `0357c0bb415561e3d24e22a11c96df8d9c05a598ac5f5828189fd1f1834519ac` |
| [47288479117 / 144890846551](https://github.com/Rogerhu12/math-research-public/actions/runs/47288479117/job/144890846551) | Both moments and both complete angular boundaries verified | 13465923479 / 13982909867 | 5432, `e5e5d5841c1bf69c8a3d1e2b2271a0bb07dbbcceb806a0946c453dde44b96e4b` | 15819755004, 4594, `5ce03672652e37bfcb674362cffc0c3b4b6db2ade5b26db9dfb492e87cd89778` |

The moment kernel is blob `a83e42fefa730ced70ad224440cb522de6fc70c9`, the corrected comparison source is `f65c2fa497544efe31424b948e4b7c4c7885eb5c`, and the corrected configuration is `849c26a0d05bc8df76cf7bca5b8ac6eda5e29334`. The original trigger is `1c5cb3e5a2547b21ee00aa92898cb508e85dab18` with configuration SHA-256 `4645010397f6945e4c2bb198e8c5f9a015f51aa15307ca75be90079b8819c717`. The successful trigger is `be5103547ed98c4baa45c6183ea77efdae0ec44f` with configuration SHA-256 `19ab529b7babafb3ac3ad5a4a67baa1bfcf007a6df85a744ad7d3bbfaf2f3d2d`.
