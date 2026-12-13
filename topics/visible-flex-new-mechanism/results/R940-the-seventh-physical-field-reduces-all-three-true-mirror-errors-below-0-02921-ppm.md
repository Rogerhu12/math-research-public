# The seventh physical field reduces all three true mirror errors below 0.02921 ppm

**Proved.** For the [seventh field with 32 equality rows](../notes/R940-physical-middle-corrections-and-cubic-paths-on-the-refined-disks.md#thirty-two-line-and-area-conditions-on-nine-moving-physical-disks), let $d=I(18)/I(j)-1$ in each row. The maximum absolute value over the seventeen positions and three true mirror lengths satisfies
$$
                     .02919<10^6\max |d_{\rm lines}|<.02921 .
$$
The true area row has $10^6\max |d_{\rm area}|<.000612$. The common metric obstruction from the [mirrors at the sixth level](./R940-integrated-mirror-lengths-force-over-fourteen-ppm-after-the-area-solve.md) has thus been substantially reduced by moving the physical fields. No equality of true integrals follows just from equality on the training grid.

## Integral proof

Use [the directed integrator](https://github.com/Rogerhu12/math-research-public/blob/98cb0db31057d4ccff890c14eb9acef6d91e4638/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/98cb0db31057d4ccff890c14eb9acef6d91e4638/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49054606494, archive 16653898485 SHA-256 d5472c937ba49c22bc4a902d1ef7aa65f9193912c5573c3fca2c8c2ae01031cf, quadrature.json SHA-256 f105d3b56af584346f1ef88b1b8405302fea2c78210d1e2f750f29bc2e390832. Restore the same pivot-3.npz as at the sixth level, and the seven-field local-0.npz with SHA-256 6dfad8232a62c4751a44d6d31e953431c56038243f3350fee1d58e16810356b4. In each of the nine independent maps use **all seven** fields, including the physical middle corrections. The last has 60 angular intervals and 28 radial additions. Apply exactly the same 184-bit integral proof as for the sixth field, taking the new union of radial knots and still 240 angular panels per quadrant, Taylor order 17 and Gauss order 12. All angular meshes divide this count. The component derivatives at the two meridian ends and at the first radial endpoint give the three length integrands as before. The area cross-product and curve velocities passed the positive complex-radius tests on the subdivided cells. In particular the integrals use regular differentials, including the analytically divided polar frame.

The table gives strict **upper bounds** on absolute residuals scaled by $10^6$, the row-sum norm of $P=J^T(JJ^T)^{-1}$ and the scaled max norm of $Pd$. The middle targets have zero discrepancy there by definition.

|Label|Area|$L_x$|$L_y$|Waist|$\|P\|_\infty$|$10^6\|Pd\|_\infty$|
|---:|---:|---:|---:|---:|---:|---:|
|0|.000547|.029210|.025942|.002026|21.101|.096440|
|2|.000458|.024151|.023510|.001715|23.602|.087701|
|4|.000252|.021234|.020389|.001718|24.976|.068382|
|6|.000417|.018643|.017539|.000431|25.683|.052326|
|9|.000250|.016110|.015928|.006866|25.758|.084204|
|11|.000092|.012241|.011710|.000747|31.163|.031435|
|14|.000612|.008457|.007939|.001437|35.175|.017749|
|16|.000162|.004287|.003819|.000363|37.758|.008040|
|18|0|0|0|0|38.597|0|

The $x$-meridian discrepancy at zero is in $[.0292\pm.00000999]$ ppm. Its actual length is in $[9.1483704990\pm3.97\cdot10^{-11}]$, with middle length $[9.1483707661\pm5.43\cdot10^{-11}]$. Exchange permutes the rows of the other eight poses. Every area is below $23.071$.

## Exact correction on verification of the geometric window

Here are two explicit sufficient windows for using the [six-column fixed point](./R940-a-six-column-ambient-correction-with-full-time-control-of-area-and-three-mirror-lengths.md). The degree of the ambient coordinate functions is three and $s$ is the same physical scale as in the integrator, between .93233 and .93234 by the value in the [sixth-level geometric calculation](./R940-seventeen-complete-thick-spheres-below-72-ppm-with-a-physical-sixth-level-middle.md) with the identical pivot.

* If $|X_i|/s\le1.8$ for every coordinate on every pose, one can use $C=38.60$, $c=.09644\cdot10^{-6}$, $\delta=.410\cdot10^{-6}$ and $\eta=5.22\cdot10^{-13}$. Indeed $(1+1.8^2)(c+C\eta)<\delta$, $3.1\delta^2<\eta$ and $6.3(1+1.8^2)C\delta<1$. The four targets become exact with change of Gram below $.821$ ppm relative to each uncorrected pose.
* Even a whole-surface embedding check with reach at least $.298743$ and the given mirror symmetries alone suffices for a coarser window. Put $R=.298743$ and let $b$ be the largest absolute coordinate in any one direction along a coordinate axis. Its range is $[-b,b]$. The compact connected family of centers $X-RN$ of inward tangent balls, with $N$ outward, attains all coordinates from $-b+R$ to $b-R$ if $b>R$. Each corresponding planar slice of the enclosed solid contains a disk of radius $R$, using limiting closed balls. For almost every such coordinate the boundary curves have total length at least $2\pi R$, for example by orthogonal projection onto lines in the slicing plane and integration over their directions. In detail, every direction sees a projection interval of length at least $2R$ on the component containing the disk. The total variation over its boundary is at least $4R$. Integrating over a half circle gives at least $4\pi R$ while a unit tangent integrates to 2. Coarea for the coordinate on the surface, whose gradient norm is at most one, gives $23.071>4\pi R(b-R)$. Thus $b/s<7$. Take $\delta=5\cdot10^{-6}$, $\eta=7.75\cdot10^{-11}$, so $50(c+C\eta)<\delta$, $3.1\delta^2=\eta$, and $6.3\cdot50 C\delta<1$. Formula (2) of the correction proof yields reach above $.29873838$. An initial diameter below $2.98716$ would then give corrected reach ratio above $.10000699$.

These last implications separate the purely integrated calculation from the full geometric and spectral checks. The middle is unchanged and the corrected endpoint images are still related by exchange. Reaching one ppm **for the correction** does not imply one ppm for the original or corrected balls of Gram forms against a common tensor, and the intervening times are separate.