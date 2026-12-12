# One complete motion at 161 ppm after joint-in-time focal repair on the short cubics

**Proved.** There is one connected closed material sphere $M$, a single metric $g$ and a path $F_t$ continuous in the spatial $C^2$ topology over the entire interval $0\le t\le1$, with all $F_t$ embedded and
$$
 \begin{aligned}
   (1-.000161)g&<F_t^*e<(1+.000161)g,\\
   D_0&<2.986448,\qquad
   \operatorname{reach}(F_t)\ge .298648>.1D_0.
 \end{aligned}
$$
At $t=1-.032887/72$ simultaneously
$$
   \delta_{\rm mat}>.30000102474D_0,\qquad
   \delta_{\rm E}>.0000369372585D_0.
$$
At $t=1/2$ the unmarked discrepancy exceeds $.0149872958D_0$. The estimates are for continuous material and time variables. The gap to one ppm and the fixed-input refinement requirement remain open.

## Single data prescription

Use the [seventeen third-level positions and their central metric](./R940-seventeen-closed-poses-strictly-improved-on-the-same-center-to-127-ppm.md) and the [short cubic construction](./R940-thirty-two-of-the-new-short-cubics-certified-at-161-ppm-on-the-seventeen-pose-metric.md). Keep files 1 through 7 and all quarter positions, including the ones in file 0. For file 0 use the two interior vector fields of each of the four rows of ports-repaired.npz specified below. Use the common formula on each short time interval, with $s$ its affine parameter from 0 to 1,
$$
      (1-s)Z_w+sZ_{w+1}+4s(1-s)\{P_w+(2s-1)Q_w\}.
$$
The second half of the path is the same material and physical exchange as in the preceding results. Thus the following choices fix every time.

|Files|First-half values of $36t$|Independent short cubics|Data|
|---|---|---:|---|
|0|$[0,2]$|4|ports-repaired.npz|
|1 through 3|$[2,4],[11,14],[9,11]$|12|[unchanged central proof](./R940-fifty-six-joined-cubics-on-one-metric-at-161-ppm-over-the-whole-central-eight-ninths.md)|
|4 through 7|$[4,6],[16,18],[14,16],[6,9]$|16|[original short cubics](./R940-thirty-two-of-the-new-short-cubics-certified-at-161-ppm-on-the-seventeen-pose-metric.md)|

Use [the joint repair and rigorous verifier](https://github.com/Rogerhu12/math-research-public/blob/2ae295ce22ee74aa7e5a85495323b78b65333fd9/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2ae295ce22ee74aa7e5a85495323b78b65333fd9/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49008546923, archive 16641631773 SHA-256 b134f35e590c1a7a48f923e58e13cacd2b222013c042a60613173f181d2f2508. Output SHA-256 values:

* ports-repaired.npz — ff044b86e967f652aea54e2f1e19594ab9dd5d8effc1dd811831e72f310c4a5c
* disks.json — cade463e711352e784f825913e76ee142de0dca7912b30328b0cdcd6d081e76c

The trial before repair had [two failed focal boxes](./R940-sixty-two-joined-segments-including-the-two-simultaneous-displacement-tests-at-161-ppm.md) on the last short piece. Start at the same four pairs. In the numerical part, form a correction $4s(1-s)((1-s)a+sb)$ to the position on one such interval. Stack the active signed focal linearizations with the two scalar factors at the 23 interior fractions of denominator 24. Solve the regularized projection using the two spatial Gram normal matrices at fractions 5 and 19 of that denominator. A step of scale $\lambda$ adds $\lambda(a+b)/2$ and $\lambda(b-a)/2$ respectively to $P_w,Q_w$. The first two pieces did not trigger the repair threshold .998. The last two accepted unit steps, reducing their sampled focal maxima from .999391 and 1.000488 (rounded up) to below .996108 and .996277. This describes how to obtain the arrays. The following separate inequalities prove the assertions without relying on convergence of that procedure.

## Covering the whole parameter product

The interval stage reads the repaired pairs as exact dyadics. It removes the earlier replacement flag before assembling the positions. The radial spans, signed mirror rules, second-order vanishing at the pole, angular expansions and initial scale are unchanged. The actual endpoints of every interval are fixed because the correction vanishes there, so all spatial derivatives through order two agree at the joins. At the central join use the symmetry of the unchanged middle.

For each of 240 angular panels and 70 radial spans use Taylor degree 17 in angle and the radial Bernstein coefficients of the spatial jets. The exact four time controls are
$$
  Z_w,\quad (2Z_w+Z_{w+1}+4P_w-4Q_w)/3,\quad
  (Z_w+2Z_{w+1}+4P_w+4Q_w)/3,\quad Z_{w+1}.
$$
Use the previously established degree-six Gram conversion, relative signed matrix tests, regularized pole identities, nondegeneracy, height, cylindrical support and both signed focal tests. These imply embeddedness and reach on the complete sphere by the [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md). The first file completed all panels with **2,646,205,558** accepted leaves, maximum time depth 10, extra radial depth 12, extra angular depth 7 and no unresolved cell. The separate initial radius check covered 16,800 cells at radius $1.493224$. Together with the **2,486,204,824** positive leaves on the unchanged portion this covers all 32 independent cubics with **5,132,410,382** positive leaves. The exchanged 32 use invariance of the metric. The coverage has no exceptional angle, material pole or intermediate time.

## Displacements and mesh generation

The repaired arrays agree exactly with the original first pair $P_0,Q_0$. The other positions used by the [volume polynomial and seven-mesh computation](./R940-the-first-short-cubic-has-a-positive-volume-slope-and-seven-synchronized-meshes.md) are also unchanged. That computation gives both stated displacements at the same time and also $\delta_{\rm mat}>.30002116121D_0$, $\delta_{\rm E}>.0000332548178D_0$ at $1-.029598/72$. The entire verification of embedding above discharges its embedding conditions. Regenerate the seven synchronized PLY files from run 49005109414 at the linked script revision with the listed hashes. Each has 4,592,229 bytes. All seven are meshes of this one complete path.