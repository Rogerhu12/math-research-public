# One antipodal material pair almost determines the three-sixteenths displacement of the entire waist

**已证明材料位移上下界和六个更大相位的路径排除，已计算两次全初体修形。** On the original 960-cell marked waist, let $d$ be the minimum, over every translation and every orthogonal transformation in three dimensions, of the greatest waist displacement when its material advances by 180 cells ($3/16$ of the circumference parameter). Then
$$.85167130355317 < d < .85168493908815.$$
This improves the [previous interval](R939-the-largest-tested-native-advance-that-survives-the-initial-path-test-cannot-supply-the-required-material-displacement-on-the-whole-waist.md) enough to pay $.3D$ for any new initial sphere of diameter at most $2.838904345$, provided the two endpoint waist positions and this material marking agree with the tested ones. The statement concerns the true moving waist marks. It does not supply a second endpoint, the change of image or a common metric.

## The lower and upper bounds use the same entire original curve

Subtract the positions of each antipodal pair of material labels and divide by two, obtaining planar vectors $A_i,B_i$ at the two marked endpoints. For any candidate rigid motion $(Q,b)$, the maximum of its two endpoint discrepancies is at least $|QA_i-B_i|$. The translation disappears even if the physical curve is not exactly centrally symmetric. For nonnegative weights summing to one, set $C=\sum w_iA_iB_i^T$. The lower bound on the squared discrepancy is $\sum w_i(|A_i|^2+|B_i|^2)-2\|C\|_*$. The three-dimensional orthogonal Procrustes maximum equals the nuclear norm of the embedded planar matrix. In two dimensions that norm is the larger of
$$
 |(C_{11}+C_{22},C_{12}-C_{21})|,\qquad
 |(C_{11}-C_{22},C_{12}+C_{21})|.
$$
Indeed these are the maxima over plane rotations and plane reflections. The unrestricted spatial maximum cannot exceed the nuclear norm and reaches it by extending a planar maximizer.

A linear program with added unit directions proposes weights on all 480 differences. Every accepted certificate recomputes the two vector lengths with outward arithmetic and weights of denominator $2^{36}$. For 180 cells exactly one antipodal pair receives positive weight. The reported lower bound consequently already applies to those two original marks. For the upper bound choose the single spatial yaw of .9833083569725432 radians. Since the shift is an integer cell count, the difference of the two position curves on each cell uses the same quintic Bernstein basis. Every point lies in the convex hull of the six differences of controls. Their outward Euclidean norm maximum over all 960 cells gives the upper bound, including points between nodes.

For a fractional advance $q$ in the following table, the material shift is $2\pi q/960$. De Casteljau evaluation uses the exact rational subdivision fraction, the stored original endpoint jets and an interval enclosing the two angular step conventions. On row 23 use the same true initial path upper bounds as in the [marked two-point obstruction](R939-one-marked-pair-on-the-certified-initial-native-shoulder-excludes-its-material-quarter-turn-for-every-terminal-cap-pose-and-free-bridge.md). With an unchanged physical terminal row 23 and two marked endpoints $i,j$, the tested squared excess is $|\Delta F_{\rm end}|^2-(1000001/999999)U_{ij}^2$. A positive entry rules out one-part-per-million approximation by any common metric, including on a new source for which the marked paths have been transferred without length increase. The nonpositive entries only concern this test on the one sampled native rim.

| Initial-waist advance in cells | Directed waist lower bound | Sampled native-rim pair with the largest lower excess | Directed lower excess, rounded down |
|---:|---:|---:|---:|
| 180 | .85167130 | 23, 24 | −.00002591 |
| 180.25 | .85234799 | 23, 24 | −.00002591 |
| 180.5 | .85301846 | 17, 35 | +.00124774 |
| 180.75 | .85368270 | 17, 35 | +.00254104 |
| 181 | .85434071 | 17, 35 | +.00381281 |
| 181.25 | .85500631 | 17, 35 | +.00506314 |
| 181.5 | .85566789 | 17, 35 | +.00629217 |
| 181.75 | .85632543 | 17, 35 | +.00750001 |

## Changes to the actual closed initial sphere

We released the two horizontal factors in the [earlier contraction](R939-a-nonexpansive-spatial-contraction-preserves-the-entire-original-waist-and-leaves-the-two-polar-material-disks-exactly-spherical-intrinsically.md). In the upper half set $Y_i=\cos(\theta_i(z))X_i$ for the two horizontal coordinates, $C\theta_i'=a_i$, and $f'=\cos((\theta_1+\theta_2)/2)\sqrt{1-s^2}\exp(-b)$ with $C=1.485$. The spline controls enforce $|a_i|\le s<.91$ and $b\ge0$. At the upper end impose the common integral of $a_1$ and $a_2$ by one exact rational control correction using the B-spline masses $(t_{j+6}-t_j)/6$. The retained top and bottom caps are exact similarities of the original disks. Their new material radius is $1.10\cos\theta_1(.923)$, while every waist point and marked shoulder opening stays fixed. On the containing cylinder, Schur complementation bounds the squared transverse slope contribution by $(X_1^2a_1^2+X_2^2a_2^2)/C^2\le s^2\le1-(f')^2$. This proves nonexpansion, including the limiting case where one horizontal factor is one by continuity or its vanishing derivative.

A new 167-angle material layout exposed a principal curvature of $-3.74233$ on the previous isotropic contraction. Using the sharper marked diameter budget, the first physical correction used the two original layouts. Its new independent layout recorded $-3.60930$ even though the training layouts had $|\kappa|<3.517$. The second correction included that third layout. At the end the shape had polar height 1.36280280 and cap scale .98707598.

| Final evaluation layout | Origin radius | Range of principal curvatures | Greatest measured penetration for $r=.2821$ |
|---|---:|---:|---:|
| First | 1.41776772 | [−3.52811, 3.53479] | below $2\,10^{-16}$ |
| Second | 1.41827796 | [−3.52298, 3.52918] | below $2\,10^{-16}$ |
| Third | 1.41839193 | [−3.52879, 3.53181] | $.000003566$ inward |

All three participated in this last step. The last reported near pair violates the requested ball even at .2821. That radius is also smaller than one fifth of the sampled origin radius. A certified diameter and the corresponding two global rolling balls remain to be established for this new initial input. The full closed reach of the original reference and of the separate small [certified compression](R939-a-genuine-vertical-deformation-of-the-certified-initial-spindle-strictly-decreases-its-diameter-and-retains-a-uniform-complete-normal-tube.md) does not transfer automatically.

Run 47546730434, job 145756912575 used 133.346 scientific seconds. The two new physical stages used 14 and 11 direction solves and 63 and 47 real full-amplitude trials. The first directional differential checks had errors below $6.1\,10^{-7}$ and $8.1\,10^{-8}$. Archive 15944185597, 8,626,744 bytes, has SHA-256 `0dec3a0b67324cf0fb2e16969855095ba8c659750d0395ec776209ced718cf2a`. It retains the 480-point dyadic witnesses, the new true material reference, and both sets of complete $(X,N,I,\mathrm{II})$ fields. [Rigid displacement and path verifier](../scripts/r939_enclose_the_optimal_rigid_material_displacement_of_the_certified_waist_including_fractional_shoulder_advances_against_the_old_true_paths.py) · [Two actual axes and full physical comparison](../scripts/r939_allow_independent_physical_contraction_of_both_horizontal_axes_of_the_reduced_diameter_spindle_and_recheck_its_focal_peaks_on_a_new_material_grid.py)
