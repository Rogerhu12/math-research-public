# A thick motion retains the 0.81 ppm end tensors and the same area tolerance at every material point

> **Corrected certificate.** The [order-19 primitive and affected-panel retest](./R940-correct-half-turn-enclosures-for-the-end-disks-and-the-full-thick-paths.md) completes the interval proof below. Use its angular constants and retested panels in place of the original even-order half-turn step.

**Proved.** The [enlarged two marked spheres](./R940-enlarged-cartesian-fields-give-a-whole-sphere-0-81-ppm-tensor-window-on-the-two-marked-ends.md) are joined, with their prescribed markings, by a continuous motion of $C^2$ embeddings in the $C^2$ topology of a closed sphere. For $g=(G_0+G_1)/2$ set $\epsilon=.81\cdot10^{-6}$. The motion satisfies
$$
 D_0<2.98,\qquad\inf_t\operatorname{reach}F_t\ge .298,\qquad
 \delta_{\rm mat}(0,1)>.89981294492,\qquad \delta_{\rm E}(0,1)>0.
$$
The complete end tensors lie strictly between $(1\pm\epsilon)g$. For every material point and every time the area density divided by that of $g$ lies strictly between $1-\epsilon$ and $1+\epsilon$. In fact the area density varies affinely between the two marked ends. This estimate controls the product of the two stretches. Controlling each stretch in the interior remains open.

## Tube of the actual unscaled family

Use the same definitions $Y_0,Y_1,Z_t,k,\lambda$ as in the [preceding area-form construction](./R940-one-initial-area-form-through-a-complete-thick-motion-of-the-third-pair-of-mirrored-spheres.md), replacing the input by the enlarged pair. In particular $Z_t=(1-t)Y_0+tY_1$ uses **body** longitudes, with no quarter-period shift in the physical interpolation. Orientations, the waist mirror and the polar limits are as there. The code checks positive area and vertical speed, the horizontal cylindrical inequality, both signed focal inequalities and polar heights, using the same scaled polar fields as in that proof.

* [The first enclosure](https://github.com/Rogerhu12/math-research-public/blob/b6a4bdade250f80eaa0df453d7b5e078d03918f3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b6a4bdade250f80eaa0df453d7b5e078d03918f3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48881773737 uses the original half-turn of 4096 angular panels and unscaled radius .30329. It returned 16463230 accepted leaves and 81686 unresolved focal tests at depth 17. The report tube-4096.json has SHA-256 cb4449f07815f5433b433ae1cd4fd96c12f9e9e048c6ea8731cec8796b28ec2d, archive 16575001602 SHA-256 543efee9f5599be41f5bdf294e8c25c092f366279ee9fa54eda1bf6d5d8c8275. Every angular panel with even one unresolved leaf is listed once. The affected indices are precisely 188–207, 292–353 and 3741–3802, inclusive, with the first index 0.
* [The second enclosure](https://github.com/Rogerhu12/math-research-public/blob/34a5c5c8aaa2893feadd2afbc4ba2014d085c7dc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/34a5c5c8aaa2893feadd2afbc4ba2014d085c7dc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48886929759 covers **every radius and time again** on all 144 listed panels at unscaled radius .30276. It uses four closed restrictions per angular Taylor interval, with the same order-12 derivative enclosure on the parent panel. It accepted 3806131 leaves at maximum depth 17 with no remainder. Its tube-4096.json has SHA-256 1f21da9e8c266d83da62c6a754acb66eedb0a114be92c7aa1779c88b39266cd9, archive 16573993456 SHA-256 56f04741e4027686653871502e863950171564d4974eb9165658ad7a52384290.

On the complement the tests at .30329 imply the same ones at .30276 by monotonicity of the cylindrical test and convexity of positive definite matrices. The [tube criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) gives reach at least .30276 before scaling.

## One area schedule for the prescribed markings

Use [the area enclosure](https://github.com/Rogerhu12/math-research-public/blob/92afc1ffb91255f9488c5f5d79b00320946d9bc7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/92afc1ffb91255f9488c5f5d79b00320946d9bc7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48884263292, archive 16573706692 SHA-256 8f69bf18a07616cb6c6b8c69acbb7323d86f1b3372394616177881adaf45b619, area-1280.json SHA-256 933efbb1aae024f2bc05a77eb50606c6b390da3eb416ec91549b9220f8ae2879. There are 1280 angular panels, five time slabs and 1,126,400 leaves. With the same defect and vertical derivative notation as the preceding construction, its outward bounds give
$$
 .54308<F<.86394,\qquad B>13.96290,\qquad A_0<25.429,\qquad
 |\Delta|<.023803,\qquad 1\le k<1.000071.
$$
Here $A_i$ are total end areas and the desired total area is $A_*=(1-t)A_0+tA_1$. At scale $k=1,\lambda=1$ the area is $A_*-t(1-t)F$. The end tensor inequalities give $|A_1-A_0|<2\epsilon\,25.429/(1-\epsilon)<.000042$. Thus either $A_*$ or $A_0$ can be used as the desired area. With the actual horizontal scale the area at $\lambda=1.0156$ exceeds either target since
$$
 .0156\cdot13.96290-.86394/4>.0018.
$$
For the lower side use $\mathcal A(k,.993)\le k^2 A-(k^2-.993^2)B/2$. The increase $(1.000071^2-1)26.051$ is smaller than $(1-.993^2)13.96290/2-.000042$. These two brackets use the reported integrals directly, with narrower scales than the preliminary trials in the script. Area is strictly increasing in $\lambda$, so the prescribed total area determines a continuous $\lambda(t)$ inside the bracket. With $A_*$ both end scales are exactly 1. The linear image reach estimate gives
$$
 .30276\min\{.993^2/1.000071,1/1.0156\}>.298.
$$

In the material chart prescribe
$$
 a_*(t,v,\phi)=(1-t)a_0(v,\phi)+t a_1(v,\phi+\pi/2),
$$
where $a_i$ denote the body densities. Use the same latitude cumulative transport and circle area angles as in the preceding proof, with the lift at the end chosen to recover the exact quarter-turn. The hypotheses at the waist and poles are unchanged. Thus the resulting marked family has the stated regularity and exactly the stated density. Both end densities divided by that of $g$ are in the open $\epsilon$-window because each is the square root of the product of the two relative eigenvalues there. Their convex combinations satisfy the same strict inequalities, including the limits at the poles. The end maps are unchanged, giving the claimed diameter and both witnesses. Using the alternative constant $a_0$ would change the final scale or markings and is unnecessary for these conclusions.
