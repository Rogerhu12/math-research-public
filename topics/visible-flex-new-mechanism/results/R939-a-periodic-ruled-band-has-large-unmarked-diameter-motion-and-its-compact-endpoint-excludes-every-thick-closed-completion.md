# A periodic ruled band with a large unmarked diameter change and an obstruction to every thick closed completion

The two endpoints of a marked periodic band have the same intrinsic metric and rigid-quotient Hausdorff distance at least 0.43766509111849965. The upper bound for the compact initial diameter is 1.163515338769016. The shape change itself supplies over 30 percent of that diameter. Nevertheless, the compact endpoint cannot occur in **any** closed embedded surface of reach at least one tenth of its own diameter. This second assertion uses the interior of a hypothetical closed surface. It applies to every genus.

## Actual common-metric ruled band

Let d be a unit spherical curve of unit speed v and period L, set e=d_v and f=d×e, and take γ_v=f. A periodic primitive exists when the vector integral of d×d_ξ over its original period vanishes. The immersion Y(r,v)=γ(v)+r d(v), −0.12≤r≤0.12, has Y_r=d, Y_v=f+re and hence

$$I=dr^2+(1+r^2)dv^2.$$

This is the standard negatively curved ruled Ricci metric. The constant-torsion primitive and standard local classification have established sources. The specific horizontal polynomials, fixed material origin, measured change in image diameter, closed returns and closed-completion obstruction below concern the present band. [Bates and Melko, *On curves of constant torsion I*, §1](https://arxiv.org/pdf/1206.7086). [de Carvalho, Domingos and Santos, ruled Ricci surfaces, §3.2](https://arxiv.org/html/2405.04255v1).

For parameters (A,B,c,e₅,f₅,g₇), define horizontal components
$$x=A(\cos ξ+c\cos3ξ+e_5\cos5ξ),\qquad y=B[-(3c+5e_5 f_5)\sin ξ+\sin3ξ+f_5\sin5ξ+g_7\sin7ξ].$$
Multiply both by the same positive λ, and take the positive square-root height making the director a unit vector. The horizontal parts of d×d′ have zero integral by the symmetry at ξ+π. The integral of the third component is zero because the matching Fourier products give −(3c+5e₅f₅)+3c+5e₅f₅=0. Thus the primitive closes identically in space. The spherical length is strictly increasing with λ while the director stays regular in this chart; its integrand squared is λ²|p′|²+λ⁴(p·p′)²/(1−λ²|p|²), where p=(x,y).

The [input coefficients](../computations/constant-period-ruled-band-with-physical-unmarked-motion-and-two-closed-returns-20261205.json) are exact decimal numbers. The compact vector is (0.449321521507195, 0.38524274134316977, 0.01027786260241201, 0.335223588944981, 0.17784503319993966, 0.055627556114633096). The expanded vector is (0.7607046528141835, 0.3526365562040885, 0.07013583327041498, 0.10704727287740454, 0.09848638516473007, 0.037623860570777656). At each endpoint λ is the unique root giving L=6.723337565436895. The true material angle is integrated spherical arclength starting at ξ=0 for both surfaces. The sampled interpolating path takes the affine interpolation of the six coefficients and solves the same normalization equation at each time. The two endpoint roots are certified. At all 25 measured times the positive normalization root and positive-speed director were recovered; all-time existence of this root and an embedded normal tube are distinct from the exact common-form identity wherever the regular roots exist.

Writing k=(d×d_ξ)·d_ξξ/|d_ξ|³, one has e_v=−d+k f and f_v=−k e. For the normal (r f−e)/sqrt(1+r²), the orthonormal second form has entries 0, −1/(1+r²) and k/sqrt(1+r²). In particular, at r=0 the largest absolute principal curvature equals (sqrt(k²+4)+|k|)/2. A second asymptotic line which is a graph over v has d(arctan r)/dv=k/2. A common marked periodic graph of this kind for all frames would force their spherical curvatures to agree throughout, determining their director frames up to an orthogonal transformation. The straight generators are the shared asymptotic family.

## Directed endpoint positions and diameter

[Run 47571989425, job 145836691061](https://github.com/Rogerhu12/math-research-public/actions/runs/47571989425) enclosed the length at λ=0.99987 and λ=1.00013 for each endpoint. It integrated the director and γ velocity on 1024 native angular intervals. The certified midpoint remainder per scalar integral is Δ³ sup|g″|/24. The endpoint positions on both r=±0.12 rulings were enclosed in integer boxes of scale 10⁸. On an angular cell the linear interpolation error is at most Δ² sup|(γ±0.12d)″|/8. Every r at fixed ξ lies on the segment between those two curves; their convex hull therefore bounds the entire band diameter from above. Actual endpoint pairs give the lower bounds.

| Entire band | Diameter lower | Diameter upper | Angular interpolation contribution to a single position |
|---|---:|---:|---:|
| Compact | 1.1602510174997 | 1.1635153387691 | <0.000027569 |
| Expanded | 2.0388455210060 | 2.0433046287161 | <0.000023631 |

Half the difference of the expanded lower bound and compact upper bound exceeds 0.43766509111849. Any Euclidean rigid motion preserves diameter, including reflection, so this bounds both unmarked and marked motion below. It exceeds 0.3 times the compact upper diameter by more than 0.08861048948. No material shift is used. The sampled minimum signed normal-ball radius of the band on 25 new times, three ruling values and 384 angles was 0.1424227533. The largest sampled curvature was 6.172525892. These figures cover only the reported points.

## Two possible closed interiors

Suppose a connected embedded closed surface contains this entire compact input, and take r equal to one tenth of its own diameter. Reach at least r puts each interior radius-r normal ball in its bounded solid. The diameter of a bounded solid equals that of its boundary. If its outer normal is either continuous choice on the band, the two corresponding interior ball centers must thus satisfy |ΔX±rΔN|≤8r. Put c=±ΔX·ΔN, G=64−|ΔN|². Each such ordered pair implies
$$r\ \ge\frac{c+\sqrt{c^2+G|\Delta X|^2}}{G}.$$

[Run 47572523699, job 145838370898](https://github.com/Rogerhu12/math-research-public/actions/runs/47572523699) loaded the certified compact endpoint boxes. It selected one pair for each of the two possible orientations and evaluated its true normals with the directed scale interval. Native angular indices below refer to 1024 equally spaced angles; the second coordinate in each pair gives the sign of r=±0.12.

| Interior center sign | First point | Second point | Necessary closed target radius |
|---|---|---|---:|
| − | (1010,−) | (527,+) | ≥0.18702793703 |
| + | (756,+) | (269,−) | ≥0.19029953842 |

At ξ=2π·293/512 and r=0 the true principal curvature is greater than 6.16769189386. The reach of any smooth completion is therefore at most 0.16213520733. This contradicts both interior choices. Time reversal also fails: the expanded initial diameter would be at least 2.038845521, making the required radius exceed 0.20388 while the compact later frame retains its focal obstruction. The first four-point attempt, run 47572281605, stopped at its certificate assertion and produced no result file. The successful reader uses the actual archived row order and reports both enclosures; it performs zero new position integrals.

## Explicit closed return surfaces

The same run 47571989425 tested periodic tori X=γ+R(q)d+Z(q)e using smooth closed stadium cross-sections. A positive-width straight boundary with Z=0 contains the original exact band. Each profile has flat sides and semicircular turns with continuous curvature tapered to zero at both joints. Direct differentiation gives
$$I_{qq}=R'^2+Z'^2,\quad I_{qv}=RZ'-ZR',\quad I_{vv}=R^2+Z^2+(1+kZ)^2.$$
The first two components remain fixed; the last depends on the changing director. At times 0,1/2,1 the code measured every curvature site, two-dimensional Gram error, and a strided ordered-pair sample for four physical profiles. With turning radius 0.055 the terminal relative errors were 3.15009 and 2.81812 on the two sides and respective initial bending peaks 19.56804 and 19.28680. At radius 0.115 the compact-frame peaks exceeded 2930 and 11113. These numerical failures are independent of the rigorous all-completions obstruction.

The first [geometry source](../scripts/r939_bound_the_complete_diameter_change_of_a_moving_periodic_ruled_band_and_test_two_actual_closed_returns.py) has blob e4149d3f977974dd9bfe5c4d5390c55edd22db65. Its artifact 15954840831 has 8015601 bytes and SHA-256 f86fa4f9c53c08cf5c0b9227e09f0d674bc4342fdd8a782fee91fa9f954dbfa9; summary SHA-256 3d2c28343bc3229e79b71c13d620a4a4885c10a50edc7f1e5346bbd2012b1cd2. Its configuration also retains the original candidate-selection parameters and prior exploratory readings. The [four-point verification](../scripts/r939_compare_two_opposite_interior_ball_orientations_with_one_true_focal_point_on_the_compact_periodic_ruled_band.py) has blob fac73cee009908a758b31066a0bebc0f09358ac9. Artifact 15954437959 has SHA-256 ab84b0e9c7909b34a2d913373713946b483521d24fff22fc6fed728da97c4f73; summary SHA-256 26211092cccb6954e45d18855fd9f5dc15173058a38260705bcca409573720d3.
