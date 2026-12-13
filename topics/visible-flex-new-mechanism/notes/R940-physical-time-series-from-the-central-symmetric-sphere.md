# Time coefficients from the middle of a thick sphere

## The first six signed gap coefficients on a fixed physical sphere

**Numerical evidence.** Use [the six coefficient solve](https://github.com/Rogerhu12/math-research-public/blob/c8135e3af8911ae4dfb3e62944ba2aeb468c7bd4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c8135e3af8911ae4dfb3e62944ba2aeb468c7bd4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49063940667, archive 16658134934 SHA-256 373a8874e7b70889a21b719095629c5ab6fc9fc3f343ac9ee8cafbc92ef555bf. Its constant term is the actual six-level middle position of [the 72 ppm seventeen positions](../results/R940-seventeen-complete-thick-spheres-below-72-ppm-with-a-physical-sixth-level-middle.md). Keep that term and its entire metric. Use actual signed waist half-chord difference $h$ as the variable. For the coefficient of $h^n$ let its two partials in the central orthonormal coordinates be $A_n,B_n$. At level $n$ subtract the source
$$
               \sum_{j=1}^{n-1}
         ( A_j\cdot A_{n-j}, \sqrt{2}\, A_j\cdot B_{n-j}, B_j\cdot B_{n-j} )
$$
from the desired zero right side and solve the same linearized isometry equation. Alternate the sign of the material and physical exchange at each step. In odd degrees permit also the antisymmetric polar quadratic, in even degrees the central height and the isotropic polar quadratic. Only the first odd order has prescribed axial difference one. Each solve penalizes a weighted sum of squared positions, derivatives and second derivatives with the displayed schedule, then projects the two eigenvalues toward a smaller interval. This is a local test for an analytic branch in a **specific** regular coordinate.

A common test grid of 450216 points gives the following at schedule index 1 ($\mu=1.4\cdot10^{-7}$). The focal ratio means the larger absolute curvature times the prescribed guard radius. For the unperturbed center this sample gives .99212106 or less.

|Angular intervals|Order one peak|Order two peak|Sixth truncation at $h=.001$, ppm|Focal ratio there|
|---:|---:|---:|---:|---:|
|40|.00324546|.07145|3.24628|.993551|
|80|.002727|.05500|2.73674|1.000405|
|120|.00192282|.053632|1.92346|1.038375|

The files jet-0-1.npz through jet-2-1.npz in order have SHA-256

- 6a89250523c4524ba8bee842b0fcccdd46824406babc51555caab9f2dd034985
- ca6fd7c3ee1390708081f1dd2f5cb58d0eb102e7dec5e01132e50ea27b34c566
- 6b152e4b705ee0f1b1f96989ef3e832c6a8bd0eb9244972b64f74c26efcb2ae4

The first two coefficients improve but the spatial second derivatives of the first correction grow substantially. At 120 intervals the checked maxima of the radial second derivative components in degrees 1 through 6 are approximately $359,18031,2.60\cdot10^6,4.75\cdot10^8,9.41\cdot10^{10},2.27\cdot10^{13}$. The ratio test already fails at .001 on the two finer choices. These computations do not show nonexistence, divergence for a canonically normalized exact branch, or a precision floor on any broader class of spheres. The direct next change is to move the actual central surface together with the leading odd field and enforce a spatial curvature window at finite amplitudes, instead of repeatedly applying this fixed inverse.