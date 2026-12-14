# Two disjoint position fits give a 76.1 ppm comparison throughout the thick sphere motion

**Proved with interval bounds.** A continuous $C^2$ motion of embedded spheres has a single smooth common metric with relative spectral error strictly below **76.1 ppm** at every time, material label and direction. The reach stays at least $.298749$ and $D_0<2.9864602$. At the same time $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$. All changes here concern Cartesian positions with the actual material labels fixed. The one ppm threshold and fixed-metric refinement remain open.

Start from the [seven-change sphere at 16831d120](https://github.com/Rogerhu12/math-research-public/blob/16831d1202b5b1a07f230f6598497bee5c550c62/topics/visible-flex-new-mechanism/results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change). Retain all seven fields, including its specific angular products at 111 and the original two-field inputs at 55 and 97. Add the following two corrections. Their paired supports are disjoint. Both vanish on neighborhoods of the three mirrors and at the initial, middle and final times.



## Physical amplitudes at interior meridian knots

Use the same $v,\phi,L,C$ and $x=480\phi/\pi$ as in the [previous finite update](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md). Within the first half of the clock, use side coordinates $x_0=x$, $x_1=240-x$. Define $H=C\pi/480$. The two rectangles in paired-panel indices have the following parameters. Upper bounds are exclusive.

| Region | First panel $a$ | Stop $b$ | First radial cell $c$ | Stop $d$ | Vector amplitudes per vertex and side |
|---|---:|---:|---:|---:|---:|
| 55 | 49 | 61 | 73 | 79 | 135 |
| 97 | 92 | 102 | 74 | 80 | 105 |

For every integer $a+2\le i\le b-2$ use the centered cardinal cubic $B_3(x_s-i)$. Multiply it by three meridian functions at each interior knot $c<r<d$. These vanish off the two adjacent cells, and on either such cell with other end knot $r'$ let $\Delta=v_{r'}-v_r$, $y=(v-v_r)/\Delta$, $D=L\Delta$. The three functions in order are
$$
 H(1-10y^3+15y^4-6y^5),\qquad
 D(y-6y^3+8y^4-3y^5),\qquad
 \frac{D^2}{2H}(y^2-3y^3+3y^4-y^5).
$$
They prescribe the value, first derivative, and second derivative independently at $v_r$ with respective normalizations $H,L,L^2/H$. All other two-jets at the two endpoints are zero. Thus every product extends by zero as a $C^2$ function. Order these products lexicographically in $(i,r,\text{function number})$. A record $(s,t,A)$ contributes their sum with the Cartesian vector coefficients in $10^{-12}A$ to the unscaled position on side $s$ at time vertex $t$. The contribution is zero at all unlisted vertices. Between time vertices interpolate the contribution affinely, including within a cubic link, by adding the interpolated changes at control fractions $0,1/3,2/3,1$. Reverse and exchange coordinates for the second half exactly as on the original input.

The fitting process recomputes the common comparison from the sampled time history at each label after every accepted step. For each retained time and label the three strain rows are the two diagonal entries and $\sqrt{2}$ times the off-diagonal entry of the linearized Gram matrix in a common frame. The spatial row Gram matrix multiplied entrywise by the temporal row Gram matrix gives the dual normal equations with diagonal penalty $.0008$. Endpoints and the middle pose are excluded from the update. The search uses 20 time subdivisions, an initial $11\times41$ grid per paired cell, at most 36 selected labels plus a sparse guard there, and at most 550 active time-label samples per side on each step. Seven steps on the first rectangle and one on the second generated the integer records. The sampled maxima do not certify the result.

## Interval acceptance and recovery

[Program](../scripts/r940_independent_radial_two_jets_against_all_three_strains_without_enlarging_the_real_support.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/721d6144edf7f900e6f142b2636201cc9e3d0f3e/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 721d6144edf7f900e6f142b2636201cc9e3d0f3e, [run 49302119347](https://github.com/Rogerhu12/math-research-public/actions/runs/49302119347). Use the two baseline position inputs and the original 40-span array in the [previous finite update](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md), with chosen-55.json and chosen-97.json from the respective sections there. The two auxiliary perturbations of the seven-change input end below these rectangles, and the main field at 111 is angularly disjoint. The original two fields retained here have parameters $(55,4,73,76,77,79,.275425)$ and $(97,3,74,76,78,80,.28435)$ at scale $10^{-10}$.

| Region | Job | Archive | Archive SHA-256 |
|---|---:|---:|---|
| 55 | 151696874236 | 16760900889 | 72205caebc28c44c2ab5659cc7f497a896440c0b1e4991c668a2753d180a9d34 |
| 97 | 151696874592 | 16759369637 | 7e9a7c45c5e521dc1c202c3e21f98cdd018fc6ae8c5ccb19d354b8bfb3f97d84 |

| File | SHA-256 |
|---|---|
| strain-vertices-55.json | cee6d739c1ca90ad5798e70fc1b95315fc7efe896fc4c32c8fe9d2f35634ab87 |
| strain-support-55.json | dfe00d8882bae445f1551b162734b45233cd239944faa20ecf9c14a898f220c4 |
| strain-vertices-97.json | 2d95adcc3ab81cac16f5b86a8fbfd4ad3867b72550ec0d543eecd9147496645d |
| strain-support-97.json | f9c510257bd7dc31a0131f697c2db24b31f88b80e001e1e4d2076e8e19eb8c85 |

There are 37 and 13 nonzero vertex records, respectively. Apply the [full metric and curvature acceptance](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md#acceptance-of-the-finite-update) to the complete updated positions. In region 55, of the 72 paired cells, four exceed the target of 75.75 in the recorded bounds. Pairs $(52,75),(51,75),(54,74),(57,76)$ pass at $75.95,76.1,75.85,75.85$ ppm, respectively. In region 97 of the 60 paired cells the only higher bounds are $75.95,76,76.05$ ppm at $(95,76),(96,76),(97,76)$, respectively. All other paired cells in these rectangles pass at 75.75 ppm. The two jobs used 151 and 110 angular boxes. Their two-sided curvature tests at radius $.298749$ pass on 12617 and 9428 leaves, including both physical members of every pair. The respective movement bounds from the original base under the $.00014$ test were below $.00002395$ and $.00009604$.
## Exterior and assembly

The [baseline enclosure](https://github.com/Rogerhu12/math-research-public/blob/16831d1202b5b1a07f230f6598497bee5c550c62/topics/visible-flex-new-mechanism/results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#bounds) uses the following eight pairs above the old 76 ppm test outside the region of 111. The actual field at 111 itself passes at 75.8 ppm. Of these eight pairs, six belong to the two new supports. For the other two we use the unchanged entries of [run 49286800069](https://github.com/Rogerhu12/math-research-public/actions/runs/49286800069), job 151643497721, [source and thresholds](https://github.com/Rogerhu12/math-research-public/blob/434cb86482f2a59d79d06d39be033f8b028a60d1/topics/visible-flex-new-mechanism/scripts/r940_recheck_each_remaining_pressure_above_76_on_the_whole_seven_perturbation_sphere.py). Its earlier field at 111 does not enter these two pairs. Archive 16750479119 SHA-256 25ffbf2c79d88449722e1b465a6934d15d844bd43dcf2a90323e7c60fed2c567, support.json SHA-256 58af2eb55bdb47f72e40d7a85b4a06dfaf1866466abe16ec9bc6c2ca984585c4.

| Pair | Threshold in ppm | Angular boxes | Radial tests |
|---|---:|---:|---:|
| $(110,58)$ | 76.1 | 4 | 102 |
| $(119,66)$ | 76.1 | 3 | 36 |

The integer fields on both new supports vanish through order two at their boundaries. Each accepted pair uses one positive comparison for each spatial Bernstein control with both inequalities strict for every time link. Convex combination gives a common tensor at each point. By continuity in the labels and compactness of the time interval, local constant extensions in charts remain strict nearby, and a finite smooth partition of unity preserves the two matrix signs. This yields the claimed global comparison.

The [position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) applies to the unchanged regions together with both new geometric checks, since all use the same reference positions, movement bound and curvature threshold. The new fields are zero at the endpoints and along all three mirrors. The original diameter, axial changes and the critical-value argument for the simultaneous displacement conclusions therefore carry over unchanged.

## Alternative with only fifteen position records

One can attain the same complete 76.1 ppm bound while changing just fifteen side-vertex records on top of the seven-change sphere. Use the [twelve-record fit](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md#correction-on-the-pairs-95-96-and-97) on the paired rectangle $92\le j<101$, $73\le k<79$. It passed 76.1 ppm on its full support. On the other rectangle keep the [three-time fit](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md#actual-positions) at $2,35,36$ but **replace the angular continuation**. On $59\le x\le 60$ set $Q_k(x)=[H(x-X_*)]^k$. Use the unique quintics on $[58,59]$ and $[60,61]$ joining its two-jets at the inner ends to zero two-jets at the outer ends. Extend by zero. Keep $P_n$ and all five product normalizations, and take the same 45-column fit at the same 50 labels. Only the three vertex coefficients on side zero are needed here. On the training rectangle the functions are unchanged. Take step $.0055$, round to integers after applying the $10^{-6}$ factor and multiplying by $10^{12}$, then use the resulting records in $10^{-12}$ units.

[Source](../scripts/r940_keep_the_fitted_contact_jet_and_shorten_both_angular_collars_to_one_true_panel.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/28d83515f451874c08472118c8b9173444c0b2e7/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 28d83515f451874c08472118c8b9173444c0b2e7, [run 49302852714](https://github.com/Rogerhu12/math-research-public/actions/runs/49302852714), job 151699450689. The physical array and chosen-55.json are unchanged. The eight trial steps are $.0055,.0065,.00475,.004,.0038,.0075,.008,.0035$. For the indicated accepted step, all 18 paired cells with $58\le j<61$, $73\le k<79$ pass 76 ppm, including 16 passing 75.75 ppm. Both physical members of the pairs pass both principal signs at radius $.298749$ with 3102 leaves, and the position test has maximum bound below $.00002395$. The metric test uses 44 angular boxes.

| Object | SHA-256 |
|---|---|
| Archive 16760921295 | 329424218a6d46897211c0b76f10e230b4e35a2c99ab1cace2f886ee006060c5 |
| strain-vertices.json | 00d24ecb2aaa9ee66462e75f984c86fba9712a3e4f419f26ae170e0373110935 |
| strain-support.json | 56c8b914ea4e321762852f594e5978aa5ba15b01b76929f25c685607676d633d |

For this alternative two additional unmodified pairs need the 76.1 ppm exterior bound in the preceding assembly. The same job 151643497721 supplies it for $(52,74)$ with 2 angular boxes and 33 radial tests, and $(50,75)$ with 4 angular boxes and 46 radial tests. The four high pairs $(59,76),(95,76),(96,76),(97,76)$ are in the two updated rectangles. The proof of the common metric, complete geometry and simultaneous displacement is unchanged.
