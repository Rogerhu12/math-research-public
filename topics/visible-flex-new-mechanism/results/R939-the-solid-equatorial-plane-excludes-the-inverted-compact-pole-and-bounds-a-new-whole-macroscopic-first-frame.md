# The solid equatorial plane excludes the inverted compact pole and bounds a new macroscopic pair

## A necessary interior and exterior ball condition

**已证明。** Let $\Sigma=\partial\Omega$ be a closed embedded $C^2$ sphere, where $\Omega$ is its bounded complementary component, and assume $\operatorname{reach}(\Sigma)\ge r$. Reflection in a plane $\Pi$ exchanges the two material hemispheres and fixes precisely their common simple waist $\Gamma$. Let $K\subset\Pi$ be the closed Jordan disk bounded by $\Gamma$. All open three-dimensional balls $B(p,r)$ centered in $K$ at planar distance at least $r$ from $\Gamma$ lie in $\Omega$. All such balls centered in the exterior of $K$ lie in the exterior of $\overline\Omega$.

Indeed, the horizontal plane meets the surface transversely on $\Gamma$: the outward normal is fixed as a vector by reflection and lies in $\Pi$. Reflection preserves $\Omega$. The unbounded planar component lies in the exterior of the solid, and crossing the waist enters $\Omega$. If a planar point has distance less than $r$ to $\Sigma$, its unique closest point must be fixed by reflection. It must therefore be on $\Gamma$. This proves the ball inclusions, also when the planar distance to the waist equals $r$.

Write $K_{-r}=\{p\in K:\operatorname{dist}(p,\Gamma)\ge r\}$ and $E_r=\{p\in\Pi\setminus K:\operatorname{dist}(p,\Gamma)\ge r\}$. For any point $X$ on the sphere with outward normal $N$ put $C_\pm=X\pm rN$. With horizontal projection denoted by the subscript $h$ and $\Pi=\{z=0\}$ one has
$$
 \operatorname{dist}(C_{+,h},K_{-r})^2+C_{+,z}^2\ge4r^2,\qquad
 \operatorname{dist}(C_{-,h},E_r)^2+C_{-,z}^2\ge4r^2 .
$$
Each comparison pairs an interior and an exterior open ball. Both signs have to belong to their actual global complementary components. When the waist contains the planar disk of radius $b>r$ centered at the origin, the first inequality in particular implies
$$
    \big(\max\{0,|C_{+,h}|-(b-r)\}\big)^2+C_{+,z}^2\ge4r^2 .
$$
The planar disk of radius $b-r$ lies in $K_{-r}$. This necessary condition holds independently of all material metric assumptions and the shapes of the unknown joins.

The [true wide waist](R938-a-short-exact-wide-shoulder-and-a-positive-polar-cap-form-a-closed-thick-sphere-with-the-full-material-sweep.md) has $b>.417$. Two ring-23 marks give the lower bound $D_0/10>.27644225$. Set $r=.27644$. The selected compact pole from the [previous hard trajectory](R939-a-true-pole-separation-change-gives-the-required-macroscopic-gap-and-tests-the-six-moving-hard-polar-placements.md) is at height $.63$, over the origin. Its actual registered outward normal has $N_z<-.99203217$, with $|N_h|<.1260$. The up-to-reflection orientation is fixed by the unchanged waist and by the material gluing to the polar disk. The horizontal coordinate of $C_+$ is less than $.035$, inside the planar disk of radius $.417-r$. Directed evaluation gives $\operatorname{dist}(C_+,K_{-r})<.35576263$, whereas $2r=.55288$. Consequently **this last retained inverted compact pose has no thick closed completion with its registered material reflection and orientation**, including arbitrary choices of both joining surfaces. The strict margin exceeds $.19711737$. The six earlier finite surface-pair tests did not see the interior ball at this point of the plane.

## A different compact pole, with the full cap inside the diameter budget

Six physical pole trajectories change their initial and final positions and the true embedded shapes of both intrinsically spherical disks. For the selected trajectory $S=1.02$, cut $.71$, $h=.93-.17w$ and intrinsic tilt $.13-.32w$, where $w$ is the fixed quintic time interpolation. The compact pole is at height $1.01666867318$, and the extended pole is $.944$ higher. The new compact disk lies inside the origin ball of radius $1.469301$ by a directed enclosure of the entire cap in its true labelled spherical chart. The protected shoulders are inside radius $1.427238$. The compact world map applies a smooth radial map that equals the identity through $1.488$ and maps all of space into radius $1.4985$. Consequently the **complete initial image** has $D_0\le2.997$. The final pole chord exceeds $3.92133734$. The same two endpoint images therefore have
$$
 \delta_{\rm mat}\ge .944>.3D_0,\qquad \delta_{\rm E}>.46216 .
$$
For the first inequality compare just the two marked poles before and after rigid alignment. For the second, the Hausdorff separation modulo Euclidean motions is at least half the difference of diameters. These are bounds on the actual complete endpoint maps returned below. Their regularity, thickness and common metric must be tested separately.

The six hard trajectories used $21,20,31,14,26,8$ evaluations. The chosen one had zero positive residual on the work grid at the design radius $.29965$, and a positive weighted residual $.0159234$ on the independent nine-time grid. Three subsequent joint searches each made $22$ evaluations of the three conical placements. The best placement still exhibits opposite-side normal-ball conflicts with both hard components in the compact frame. Each stage then built both full Cartesian bridges from positive-degree-nine Bézier interpolation and the actual end jets, returning both true open collars exactly on the indicated end grid. Two independent radial/angle layouts include the thin transitions. Results for the larger layout follow.

| Time | Measured diameter | Largest measured principal curvature | Smallest relative eigenvalue against the common reference | Largest relative eigenvalue |
|---:|---:|---:|---:|---:|
| $0$ | $2.965753$ | $1073.63$ | $.00189462$ | $1.99796162$ |
| $.5$ | $3.403704$ | $65036.47$ | $.00013655$ | $2.01097815$ |
| $1$ | $3.921337$ | $3580.93$ | $.00203838$ | $1.99810538$ |

The single unrestricted material tensor used on all three measured images is $g=(I_0+I_1)/2$ evaluated at the same material points. The measured eigenvalues are positive on each tabulated layout. Relative errors exceed one across time and all three shape operators greatly exceed the allowed norm. Both ordered-ball tests also fail on each stage. The size and material-amplitude estimates do not imply a solution. The sampled joins and cone placements do not admit a favorable conclusion about either thickness or strain.

## Source

[Official run 47484188223, job 145561904771](https://github.com/Rogerhu12/math-research-public/actions/runs/47484188223/job/145561904771) completed in 20.598 seconds. [The input configuration](../computations/fit-three-real-cone-placements-and-two-curved-joins-for-a-macroscopic-cap-motion-with-the-solid-waist-plane-20261205.json) has SHA-256 `46b2ffb43f7862effb40e8a4067bf59be2de015d47b0934225b9f169444e24a7`. Archive 15918030320 has 6078460 bytes and SHA-256 `d8d12bca10a87845b7e59586722f8e848e0712cdfcac3bf0aa09f7479f44f2e1`. The 49905-byte summary has SHA-256 `8844148320cbb72b7cdb0a81dcfe76dcefc078912de7d6645c67f7a46b2cfd4e`. It identifies the six complete position/two-jet arrays and the separate directed hard certificates.
