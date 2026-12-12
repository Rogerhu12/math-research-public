# Sixty-two segments including the simultaneous displacement tests at 161 ppm

**Proved.** Keep the 64 short cubic positions, fixed metric $g$ and original time parametrization of the [central eight ninths](./R940-fifty-six-joined-cubics-on-one-metric-at-161-ppm-over-the-whole-central-eight-ninths.md). On
$$
      [0,1/24]\ \cup\ [1/18,17/18]\ \cup\ [23/24,1]
$$
the entire material spheres are $C^2$ embeddings, continuous in the spatial $C^2$ topology, with relative spectral error strictly below 161 ppm and tube radius at least $.298648>.1D_0$. At the single time $1-.032887/72$ one has
$$
       \delta_{\rm mat}>.30000102474 D_0,\qquad
       \delta_{\rm E}>.0000369372585D_0.
$$
In particular these estimates are unconditional for the physical positions in question. The only missing open time intervals of this certificate are $(3/72,4/72)$ and its reflection in $1/2$.

## Enclosure of the exterior pieces

Use [the first four short pieces](https://github.com/Rogerhu12/math-research-public/blob/497c340c8eea78f34036f4a48de7f22462428c22/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/497c340c8eea78f34036f4a48de7f22462428c22/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49005573914, archive 16639760859 SHA-256 b0fd9fdf3ccf63492c35c08fb89712fee1558a259f1b37248134b086421af8a7, disks.json SHA-256 619d845e714fcc7bf7ba0b777c2828ca159577442fdf2807a3e69e35803f4a52. File zero runs from position 0 to position 2. The extra replacement array applies only to $w=3$, so $w=0,1,2$ use precisely the first three short pairs of the original file. The ends are at the same three quarter positions as in [the short cubic construction](./R940-thirty-two-of-the-new-short-cubics-certified-at-161-ppm-on-the-seventeen-pose-metric.md). The checks use the same spatial and temporal polynomial arithmetic, pole divisions, positive cylindrical support and both signed focal tests as in that proof. The common spatial grid has 240 angular panels with Taylor degree 17 and 70 radial spans. The radius subdivision covered all $240\cdot70=16800$ initial cells with radius below $1.493224$.

All 240 angular panels ran to completion. The four-piece run has 2,648,554,743 accepted leaves in total, including work on the last piece. There are exactly two returned failures, with indices $(j,p,k,w)=(29,0,33,3),(30,0,33,3)$, both in the focal test. The procedure tests each $(j,p,k,w)$ independently and a failure only exits its own box recursion. The recorded panel count excludes any early termination of an angular residue class. Thus every box on $w=0,1,2$ passes, and the full tube follows by the same criterion as on the central interval. We make no claim here about passing a subbox that failed. Exchanging the horizontal axes in both material and image gives the other three segments because the actual central metric is symmetric.

Now the [volume and initial intercept calculation](./R940-the-first-short-cubic-has-a-positive-volume-slope-and-seven-synchronized-meshes.md) applies to the entire range $0<s\le .032887$ with $t=1-s/72$, giving $\delta_{\rm E}>.0011217sD_0$ together with $\delta_{\rm mat}>.3000000059D_0$ there. Its first tabulated time gives the stronger displayed pair. In particular the seven generated meshes of that calculation all correspond to covered positions.