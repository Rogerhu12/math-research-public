# A single fixed full tensor on an entire thick motion by physical chords

> **Corrected certificate.** The [order-19 primitive and affected-panel retest](./R940-correct-half-turn-enclosures-for-the-end-disks-and-the-full-thick-paths.md) completes the interval proof below. Use its angular constants and retested panels in place of the original even-order half-turn step.

**Proved.** There is a continuous path in the $C^2$ topology of $C^2$ embeddings of one closed sphere with a single metric $g$ satisfying
$$
 (1-\varepsilon)g<F_t^*e<(1+\varepsilon)g,\quad
 \varepsilon=0.00627,\quad D_0<2.9838,\quad \operatorname{reach} F_t\ge0.2984
$$
for every material point and every $0\le t\le 1$. At a common time $t_*<1$ we have $\delta_{\rm mat}(0,t_*)>.3D_0$ for both rigid alignment signs and $\delta_{\rm E}(0,t_*)>0$. The tensor bound is still above the required one ppm. It gives no convergence claim.

## One surface and a fixed comparison form

Use half-1.npz from the [spatially enlarged controls](../notes/R940-the-frozen-physical-center-on-enlarged-real-disks-and-full-spatial-time-tests.md#the-same-fixed-center-with-nine-inserted-radial-knots-and-32886-cartesian-variables). Its SHA-256 is df785c2ca8347dd805369d9bdc535fc63919d32936eb0d10131c2c38964468c0 in archive 16573706414 SHA-256 fbc39fba492499f8bc633e49913ee0488f942fdebbf482255698902af13a2aa1. The [regeneration script](https://github.com/Rogerhu12/math-research-public/blob/8e2e414ef65a281e303c793d7d6ce2af6ec92ac4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8e2e414ef65a281e303c793d7d6ce2af6ec92ac4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48880689466 gives the input to the verifier below. The proof treats these numerical coefficients as defining data. It does not assume a numerical minimum or use convergence of the solver.

Use the exact finite binary numbers from the control file and the nominal decimal knots and constants. Use the first 19 poses, indexed $j=0,\ldots,18$. The angular speed of each waist is $C=1.0477$ and its outer normal angle is
$$
 a_j(\phi)=\phi+\sum_{b=1}^8 w_{jb}\sin(2b\phi)/(2b).
$$
Write $n_j=(\cos a_j,\sin a_j)$, and let $O_j$ be the unique centrally symmetric primitive of $C(-\sin a_j,\cos a_j)$. Use $v\in[0,1]$ from waist to pole, $x=1-v$, $L=2.285732426255858$, $K_0=-1/4$. Write $e(u)=1-10u^3+15u^4-6u^5$, $f(u)=u-6u^3+8u^4-3u^5$. For the open clamped quintic basis $B_i$ on the specified knots (indices starting at zero), take $b_0=B_2$ times the product of the first two positive knot distances from 0 divided by 20. Define $b_1$ analogously using the third basis function from the end and the positive distances to 1.

Each upper map has the following form before adding the Cartesian free fields:
$$
 Y_h=e(v)O_j-K_0L^2 b_0\frac C{a'_j}n_j+L f(x)(\cos\phi,\sin\phi),\qquad
 Y_z=L f(v)+H_j e(x)-L^2 b_1(\lambda_j\cos^2\phi+(K/\lambda_j)\sin^2\phi).
$$
Here $K$ is the saved positive scalar and $\lambda_j=\exp(\eta_j)$, with $\eta_{\rm center}=\tfrac12\log K$ imposed exactly. The three additional fields use $B_3$ through the fourth from the end, in increasing radial order. For each radial coefficient the angular factors in the three coordinates are $\cos((2l+1)\phi),\sin((2l+1)\phi),\cos(2l\phi)$ respectively for $0\le l\le20$. The unused opposite parities and polar phase are checked zero. The formula yields an ordinary polar two-jet. Remaining order-three terms and their polar derivatives through order two extend $C^2$ in Cartesian coordinates, since their angular factors are smooth. At the waist $Y_{j,v}=L e_z$ and the second derivative is horizontal. Reflection across the waist is $C^2$.

On the first half interval interpolate the **positions** linearly with equal durations. On the second use
$$
 F_t(v,\phi)=R_{-\pi/2}F_{1-t}(v,\phi+\pi/2),
$$
where $R$ rotates the horizontal plane. The first, third, fifth and seventh waist coefficients vanish at the center. The checked Cartesian coefficients there satisfy $X_l=(-1)^lY_l$ and $Z_l=0$ for odd $l$, on every radial row. Thus the two formulas agree at the center. Reflection produces the lower disk for all times. Put $g=F_{1/2}^*e$ once and for all. It is quarter-turn invariant. Coordinate plane symmetries reduce every spatial check to the first quadrant of the upper disk.

## Whole cells in material space and time

Use [the interval verifier](https://github.com/Rogerhu12/math-research-public/blob/99a2793fae26dee88254ea634dc7152e9d34a899/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/99a2793fae26dee88254ea634dc7152e9d34a899/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48887659463, archive 16578115116 SHA-256 5f954db3fce2b8ad401c11aef7baaa032b71ef19d8bd47bff9e3ac1f85c2059c, line.json SHA-256 8204ba8a13b3c84213befbcb554c3990f540fb43437252fec8233d17e852c8fa. The angular Taylor and radial Bernstein arithmetic is as in [the two-end calculation](./R940-two-actual-arclength-end-spheres-have-a-complete-tube-and-a-common-full-tensor-below-135-ppm.md#whole-domain-verifier). In the primitive, the last interval coefficient bounds the appropriate Taylor remainder also for each derivative taken separately by polynomial differentiation. For derivative order $i$, use Taylor to order $d-i-1$ with the enclosed derivative of order $d$. The primitive constant uses the half-turn integral. All angular restrictions keep the same last-coefficient enclosure. Polynomial products in the same angle are made before evaluation of the Gram differences, the squared initial radius, and the Gram of the difference of the two differentials. Radial subdivision uses de Casteljau.

In the scaled frame $U=Y_v/L$, $V=Y_\phi/C$ with an extra division of $V$ by $x$ on the last span only, write $G_i$ for the Gram matrices at the two segment ends, $D$ for the Gram matrix of the differential difference, and $W$ for the central Gram matrix. The exact metric at fraction $s$ is
$$
 G(s)=(1-s)G_0+sG_1-s(1-s)D.
$$
The two strictly positive forms $\varepsilon W\pm(G_i-W)$ are checked at the ends. Since $D\succeq0$, the upper bound extends immediately. To check the lower bound split the time segment into 4 equal parts. On each $[u,v]$ the middle quadratic Bernstein coefficient is
$$
 \varepsilon W+(1-(u+v)/2)(G_0-W)+(u+v)(G_1-W)/2-((u+v)/2-uv)D.
$$
The code verifies its positive definiteness. At an internal join the adjacent middle controls average to the actual value, so all lower controls are strictly positive.

For the tube let $T=V\times U$. The signed tests are positive definiteness of
$$
 |T|G\pm R\,(T\cdot \partial_{ij}Y)_{ij}
$$
in the same scaled frame, using raw second partials with their respective scale factors. For angular and mixed terms the tangential changes $Y_{\phi\phi}\mapsto Y_{\phi\phi}-xY_v$ and $Y_{v\phi}\mapsto Y_{v\phi}+Y_\phi/x$ preserve the contractions. The polar jets justify exact division of the last-span Bernstein polynomials by the removable factors. The area uses $\sqrt{\det G}$ with each Gram entry bounded by its three quadratic controls. If $T_0,T_1$ are the two end crosses and $M=V_0\times U_1+V_1\times U_0$, the cubic controls of $T\cdot P$ for an affine second partial are
$$
 T_0\cdot P_0,\quad (T_0\cdot P_1+M\cdot P_0)/3,\quad
 (T_1\cdot P_0+M\cdot P_1)/3,\quad T_1\cdot P_1.
$$
On a time bisection the central Gram is $(G_0+G_1)/2-D/4$ and the new difference Gram is $D/4$. Both children must pass. The same boxes check positive height velocity and $|T|\langle T_h,Y_h\rangle>R|T_h|^2$ off the pole, with the vanishing factors divided out on the last span. Pole heights exceed $R$ by linearity. Initial radii are strictly below 1.4919.

All 480 angular panels passed, with 2135269 accepted spatial leaves across all 18 first-half chords, maximum radial depth 8, maximum additional angular depth 3, and no unresolved cell. The [cylindrical test](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) proves embedding and reach throughout.

## Both witnesses at the same time

The terminal image is congruent to the initial one. For the two opposite material points on the waist at angles $0,\pi$, the difference of the initial and terminal half-chord lengths lies in $[0.8988140595752464666240218257275166659513488 +/- 7.88e-44]$. This strictly exceeds $.3D_0$ and lower bounds the aligned uniform error even allowing reflections. The strict inequality persists at all sufficiently late times.

Take such a time strictly inside the last segment. The two adjacent waist maps have angular velocities of norm $C$ and distinct first angle coefficients, hence their velocities differ on an open arc. The waist length of the interpolated map is strictly less than $2\pi C$ by the strict triangle inequality there. Positive waist curvature and negative Gaussian curvature on the waist persist from the terminal map by compactness and $C^2$ continuity. The [mirror waist recovery lemma](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) therefore rules out congruence to the initial surface. Compactness of the images then gives a strictly positive unmarked distance at this same time.
