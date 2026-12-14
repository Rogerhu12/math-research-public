# Finding and moving the dominant contacts of the 79 ppm physical family

## A finite search for the supports

[Source](https://github.com/Rogerhu12/math-research-public/blob/5caae5e303acdd35a5aa41043e9f9197e88abadf/topics/visible-flex-new-mechanism/scripts/r940_physical_supports_and_actual_time_atoms_of_the_maximal_material_contacts_in_the_79_ppm_movie.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/5caae5e303acdd35a5aa41043e9f9197e88abadf/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49276353126](https://github.com/Rogerhu12/math-research-public/actions/runs/49276353126). Archive 16745985993 SHA-256 4d01962809dca9b75a82c646f0943598527b0c3e2e028f073821c5f5c0f9899a, contacts.npz SHA-256 26aa7f41aad3c091d667b7b6a461527fd6de2ecdf3bb1ff1f9e13d07417969a8.

The [40-span closed physical motion](../results/R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) uses a 72 by 5649 real displacement table with binary64 row-major SHA-256 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. The search restores all 123 local terms, the polar controls and the actual affine and cubic history. Its extra middle control on each link is the arithmetic mean. This reproduces the old affine displacement. It then forms the first forms at ten subintervals of every link in both halves, comparing both halves at the same material label after reversing the appropriate coordinate. It uses eight subdivisions per radial cell and 960 angular subdivisions per quadrant. The symmetry reduces the search to 481 angular samples. Duplicate samples, if present, are counted as evaluated.

The following are numerical search results. The local upper estimates use trace and two traceless coordinates. The lower estimates use matching weighted projectors, allowing up to four time contacts. At each queried material label we optimize its own common comparison, which need not be the comparison produced by a uniform certificate.

| Search cutoff in ppm | Retained samples | Samples using four nonzero weights |
|---:|---:|---:|
| 74 | 42998 | 32173 |
| 75 | 923 | 584 |
| 76 | 71 | 23 |
| 76.5 | 39 | 9 |
| 77 | 10 | 4 |
| 77.25 | 3 | 3 |
| 77.4 | 1 | 1 |

The largest local estimate is 77.47957468 ppm at $(v,\phi)=(.27245,.7215845626214056)$, with matching score 77.47957146. The largest discrepancy of upper and witness scores over all retained samples is .01470 ppm. The three entries above 77.25 are on $v=.27245$ with angles between .71994 and .72323. The known all-time lower bound 77.64180913 ppm at $v=.27245$, $480\phi/\pi=110+2/9$ already exceeds this sampled maximum. In particular the count does not locate all true peaks. It suggests testing the reflected meridian derivative around knot 45, since the heavy positive contact at 97.14 reverses to 44.86.

No finite cutoff in this search by itself proves separation or a diameter estimate for a component of the true maximum set. Those hypotheses in the [local change of materials test](../results/R940-a-positive-local-optimum-under-material-changes-needs-a-connected-set-of-expensive-labels.md) require separate analysis.

## One direct change at physical knot 45

[Source](https://github.com/Rogerhu12/math-research-public/blob/ac2053a426c7a2f62c3ea5507abf6aa4f14471bb/topics/visible-flex-new-mechanism/scripts/r940_a_single_physical_meridian_derivative_correction_at_knot_45_of_the_79_ppm_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/ac2053a426c7a2f62c3ea5507abf6aa4f14471bb/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49277984813](https://github.com/Rogerhu12/math-research-public/actions/runs/49277984813), job 151613094852. Archive 16747416752 SHA-256 5f2f2f07143dc4a4dbfe157ac6c1a35c121864695d3001e4eba7b2d1df676095, support.json SHA-256 6a5f532d07ffc15ae91c3add6a99f03279abc4c0cfa517d3cb6c709491106445.

The actual time of the rigorous four-direction contact is 97.14. The link 44 of the first half, sampled at .86, supplies that upper contact after the reflection in time and the exchange in space. Write $x=480\phi/\pi$ in this **first-half** label. Use the sum of centered cardinal cubics at the integers 128 to 132, supported on $[126,134]$, and denote it by $b(x)$. Take $\psi(v)=v-.27245$ on the closed radial cell 76. Continue this to the left and the right by quintics matching the value and first two derivatives there, and reaching value and both derivatives zero at mesh knots 73 and 79, namely $.246$ and $.309$. Extend by zero. The first correction adds to vertex 45 before the common spatial scale
$$
            -.55\cdot10^{-6}\ b(x)\psi(v)\, (.294,.874,2.079).
$$
The three numbers are fixed decimal coefficients selected by rounding a local meridian velocity for its direction. Interpolate the extra term affinely in time. Add it with weights $i/3$ to the four cubic controls on link 44, and $1-i/3$ on link 45. Apply the old reflections and reversal. No endpoint is changed.

On all 48 affected material cell pairs the original two-sided curvature and displacement tests at $.298749$ and $.00014$ pass. The 77.64 ppm test for the full trajectory passes on 46 pairs and is undecided on $(128,76),(129,76)$ using the first-half angle index of the modified field. An undecided test is not a lower bound. In the common-tensor search the supplementary trial center is chosen using two-dimensional polygon cuts. It has no direct evidentiary role. Only the old interval checks of the strict matrix signs can accept a box.

## All 285 physical Bernstein controls allowed to move

[Source](https://github.com/Rogerhu12/math-research-public/blob/53c057ff1d26224fa0fb5c2da55f086583e10e31/topics/visible-flex-new-mechanism/scripts/r940_four_free_bernstein_increments_per_piece_on_the_79_ppm_physical_movie.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/53c057ff1d26224fa0fb5c2da55f086583e10e31/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49275094471](https://github.com/Rogerhu12/math-research-public/actions/runs/49275094471), job 151603064274. Archive 16748268405 SHA-256 bd308b8d9da4818112bf0344ae33ca28317a361e3bf7683de58d0657bdb6965f, quartic-pressure.npz SHA-256 21086bb026e8cdc3362e98ac04e004cdeb61a20120ddcb789526fe5af5f0e034, binary64 row-major 285 by 5649 control table SHA-256 6d8ad583b9fefbe9eb48a0aeb1eebdca50e45bc7b297ae11a64257aa31e28193.

Start again from the original 72 by 5649 table. Degree elevate the original affine displacement between vertices to degree four. Allow all $4\cdot71+1$ vertex and interior Bernstein rows of this displacement to move. Keep the same middle exchange constraint, second-half reflection, 123 local terms and underlying affine or cubic position histories. The term at knot 45 in the [separate 77.64 ppm proof](../results/R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md) is absent in this fit. No comparison metric is held fixed.

At each sampled highest cost the search prices up to four physical squared lengths with matched directional weights. It splits their first variations using the true degree-four Bernstein weights. Both the local displacement rows and the assembled inequality use their square roots. Repeated appearances of a vertex share one displacement. Add geometric rows and keep the old contact inequalities when updating. This is a numerical optimization with a target of 74.75 ppm, 105 projection iterations per solve and regularization factor .12.

| Angular subdivisions per quadrant | Radial subdivisions per cell | Time subdivisions per link | Current peak estimate in ppm | Coarse focus estimate |
|---:|---:|---:|---:|---:|
| 380 | 3 | 4 | 77.16560 | .999795 |
| 480 | 4 | 5 | 77.17596 | .998628 |
| 560 | 5 | 6 | 75.85733 | .998099 |
| 640 | 5 | 7 | 75.56949 | .997930 |
| 740 | 6 | 8 | 76.57422 | .997866 |
| 840 | 7 | 9 | 76.42284 | .997861 |

The retained table is the one evaluated on the 640 grid. An independent check of that table at 960 angular, nine radial and twelve time subdivisions gives a free comparison peak estimate of 76.398735 ppm at $(v,\phi)=(.27443333333333336,.7314020396638736)$. At sampled locations the focus ratio is at most .999032, displacement from the base is below .00012194, initial radius is at most 1.49321523 and the initial axis difference is above .89648619. The score array digest in evaluation order is 003c703c94f4a651198c9081bd850f18a7a0322e108737582d31268615813696.

All these figures are sampled estimates. The sequence changes both the input and the grid. It does not establish fixed-input convergence, or exclude a larger peak at an intermediate time.

## Four linked meridian derivatives and the other high labels

[Source](https://github.com/Rogerhu12/math-research-public/blob/3ce5aabcb4e74099c0838faa270d60926cfc7c6a/topics/visible-flex-new-mechanism/scripts/r940_a_four_vertex_meridian_test_on_the_first_spectral_peak_and_locations_of_the_remaining_contacts.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/3ce5aabcb4e74099c0838faa270d60926cfc7c6a/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49280573162](https://github.com/Rogerhu12/math-research-public/actions/runs/49280573162), job 151622012356. Archive 16749146093 SHA-256 b1eb82ec5d01cc2122c49de1f124cbbfe6baffa7591fe5c41cdbf9b0b919d6fd, support.json SHA-256 a902f65b7413980b9e39375c9ac4c7ba0d159ed8e293bcc9c5dd0093e4af9d4f.

The script reads the archived contacts from the initial search and reports representatives separated by .010 in $(2.28v,\phi)$. The coordinates below are for the common comparison labels, $x=480\phi/\pi$. The time notation $r$ is a first-half time, and $r^*$ means the exchanged material side at full time $142-r$. These are approximations used for choosing new spatial controls.

| $v$ | $x$ | Search price in ppm | Dominant upper and lower times |
|---:|---:|---:|---|
| .27245 | 110.25 | 77.47957 | $44.9^*$, then 3 and 9 |
| .275425 | 54.75 | 77.09579 | $3^*$ and $38.3^*$ |
| .28435 | 96.75 | 76.95500 | $4^*$ and 0 |
| .1549625 | 36.25 | 76.32626 | $37^*$ and .2 |
| .17225 | 65 | 76.25111 | 0 and 57.1 |
| .21202 | 73.5 | 76.23179 | $0^*$ and $43.1^*$ |

At the first group, use the same radial $\psi$ as before, widen the angular sum to centers 126 through 134 and change knots 44 and 45 on that side. Change 3 and 9 on the opposite side with the reversed angular weight. The tested fields are proportional to the rounded local meridian derivatives. No tested pair of common positive and negative amplitudes passes the desired 76.5 ppm check on all four middle cells. With respective coefficients $(-.90,-.90,.90,.90)$ in millionths the full 72-pair scan leaves just $(u,k)=(127,76),(128,76),(129,76),(130,76)$ unresolved there. All changed parts pass the two curvature signs at $.298749$ and movement at $.00014$. This diagnostic has no monotonicity implication in the amplitudes. It motivates the independent angular fields and knot controls.

## Independent meridian and angular changes in the first group

[Source](https://github.com/Rogerhu12/math-research-public/blob/5b3a8b38d3f96933eaf9b326dc631d9a35f32052/topics/visible-flex-new-mechanism/scripts/r940_two_local_position_bases_and_an_independent_vertex_choice_at_the_dominant_forty_span_contact.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/5b3a8b38d3f96933eaf9b326dc631d9a35f32052/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49281329029](https://github.com/Rogerhu12/math-research-public/actions/runs/49281329029), job 151624622241. Archive 16749076894 SHA-256 2a20fc8cb6acfc9cc00e8a3fedfa66413acf0b6badf26deb95fed11b623eef68. The output hashes are 511b3b95d0ad258ac2f7f33ffceb8d0cbc0d32ec4544432871cad5d0cd29574f for chosen.json and 3fc9ac3e8d8876c9607dee54254549ddd78dc5c4cca5012260299997ab7c9d32 for support.json.

Starting from the unchanged 79 ppm physical input, the two scalar displacement bases in common labels are
$$
   2.25\,\psi(v)\sum_{i=107}^{113} B(x-i),\qquad
   \eta(v)\sum_{i=107}^{113} \frac{i-110}{150}\,B(x-i),
$$
where $\eta=1$ on the central radial span 76 with the same zero-end Hermite extensions as $\psi$. Each basis carries an independent constant spatial vector at each selected knot. An exchanged first-half control uses $240-x$ in its own quadrant coordinate. The weights vary affinely between vertices and vanish at the two end vertices of the independent half motion.

The numerical search uses the actual time powers, whitening by the old reference differential. It seeks independent pointwise comparison tensors and physical coefficients using extremal tangent directions as linear inequalities, with a penalty on the absolute values of the coefficients. Intermediate values labelled CUT include the currently chosen tensor variables, which can be poor even if good pointwise tensors exist for the same physical inputs. Those values do not estimate a final optimum. The program keeps the best attained trial in this heuristic, rounds its spatial vector entries in units $10^{-10}$ and deletes entries of two such units or less. Three knot-side entries remain.

A separate check reconstructs the exact decimal multiples in the two spline bases. It adds the fields to both the position and displacement lists. A change at knot $t\le43$ enters the corresponding affine vertex. On either neighboring cubic link the contribution to the four position controls has the usual weights $0,1/3,2/3,1$ or their reverse, including at the 43 junction. For each affected pair it rechecks both sides with the same common-tensor and geometric tests as in the [single knot proof](../results/R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md).

**Interval result on the changed patch.** Of the 60 pairs $105\le j<115$, $73\le k<79$, the first passing thresholds are 75.75 ppm on 51, 76 on six, 76.75 on two and 77 on one. All pass both curvature signs at $.298749$ and movement at $.00014$. The largest upper bound is assigned to $(111,76)$. Thus 77 ppm is certified on this region. By the unaltered region scan of the single knot proof, 77.64 ppm holds on the full motion, keeping the same tube and endpoint tests. A global 77 ppm claim would require additional verification elsewhere.

## Time-degree eight on the actual 285-control table

[Source](https://github.com/Rogerhu12/math-research-public/blob/685e46fd6cec21664c2daad856cb9664d340eefd/topics/visible-flex-new-mechanism/scripts/r940_tensor_and_curvature_enclosures_of_the_whole_quartic_physical_links_on_the_285_control_table.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/685e46fd6cec21664c2daad856cb9664d340eefd/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49281833141](https://github.com/Rogerhu12/math-research-public/actions/runs/49281833141), job 151626373347. Archive 16748564538 SHA-256 16ed3799273ae24ac2badc8923e82b6b796af0df4bcecfa53b65254c28bd932f, support.json SHA-256 fd89bfaa86c6acb75534e431fe099ff77cb25992648640ece749563b5df8b997.

The verifier checks the 285 by 5649 digest above and exact symmetry of row 284 including its last polar scalar. In the 72-control reader it sets just the extra displacement layer and the three polar scalars to zero. The 123 earlier local terms persist. It reconstructs the 285 controls by the original radial spline matrix and the four active angular columns at a time. As in the old reader, sparse Cartesian rows each select at most one signed binary64 scalar. The polar rows use the original 102 quintic Hermite spans. Elevate the underlying affine or cubic positions to degree four and add the five corrections at indices $4j$ to $4j+4$ on each independent link $j$. The adjacent endpoint is the same control. For the geometric displacement window add the old affine interpolation of the compact terms to these five corrections.

For the common-tensor test use $1+2\cdot71\cdot5=711$ spatial differential controls in the paired cell. The two signs are checked as in the [single-knot proof](../results/R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md), with the same outward tensor products. Products in time now have degree eight. For each ordered pair of time indices $a,b=0,\ldots,4$ add their product to control $a+b$ with weight
$$
    \binom4a\binom4b/\binom8{a+b}.
$$
The common block has $1+142\cdot9=1279$ entries per spatial coefficient, including the reference. Midpoint subdivisions use all nine time coefficients. For geometry the same two curvature signs now use $5\cdot4\cdot6=120$ position jets on each independent time cell. Use radius $.298672$ and displacement bound $.00014$ relative to the uncorrected family.

**Interval checks on the 42 pairs in the source.** Forty pass at 76.5 ppm, and $(110,76),(111,76)$ pass at 77 ppm, with a total of 61 angular boxes, 1093 radial tests and maximum temporal depth eight. Both geometric signs and the movement bound pass on both members of every pair with 8112 accepted leaves. This includes the old local curvature issue at $(4,19),(4,20)$ over the **new** time controls. No estimate on an untested pair of this family follows from the 72-row calculation.

## The other two groups and one alternate choice in the first group

Use the two bases above, replacing 110 by $c$ and the summation interval by the integers $c-w$ through $c+w$. Replace $.27245$ in the linear profile by $v_*$. In the radial profile column below, the four numbers are the left zero jet, two ends of the linear interval, and the right zero jet, all expressed as mesh indices. Each program uses the last numerical coefficients from the sampled linear fit, then checks the rounded parameters by interval arithmetic. The first group's wider choice here is an alternative to the preceding field on the same labels.

| $c$ | $w$ | $v_*$ | Radial profile | Nonzero knot-side terms | Strict price in ppm | Paired cells | Geometric leaves |
|---:|---:|---:|---|---:|---:|---:|---:|
| 55 | 4 | .275425 | 73,76,77,79 | 9 | 76.5 | 72 | 12617 |
| 97 | 3 | .28435 | 74,76,78,80 | 1 | 76.5 | 60 | 9428 |
| 111 | 4 | .27443 | 73,76,77,79 | 3 | 77 | 72 | 10339 |

Each price in the table applies to the indicated patch. All pass the full two curvature signs at $.298749$ and the $.00014$ window. The three regions are disjoint in paired labels, so these prices hold simultaneously if all three changes are used.

* [Script](https://github.com/Rogerhu12/math-research-public/blob/9ae562b2a4883b3d191f1c865283b8c0da4e36ce/topics/visible-flex-new-mechanism/scripts/r940_a_local_two_direction_physical_fit_on_the_other_forty_span_contact_at_angle_55.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/9ae562b2a4883b3d191f1c865283b8c0da4e36ce/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49282407681](https://github.com/Rogerhu12/math-research-public/actions/runs/49282407681). Archive 16748972983 SHA-256 c5939517b91f98bd4f964e397ee0ecc815fe1ff3170d524fb833f64658307d4c, chosen.json SHA-256 2fbb990be629658de8da1c0776978cb4d1dd3abf7fb4c504f7d1acc82220176c, support.json SHA-256 8e1bef0bb988aa06cf369e3a3d07625caba6245ac37745a6c5ab2eba26973096.
* [Script](https://github.com/Rogerhu12/math-research-public/blob/7ba9b33de52975a6e21a369e096e6cb49101a480/topics/visible-flex-new-mechanism/scripts/r940_a_local_two_direction_physical_fit_on_the_other_forty_span_contact_at_angle_97.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/7ba9b33de52975a6e21a369e096e6cb49101a480/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49282461258](https://github.com/Rogerhu12/math-research-public/actions/runs/49282461258). Archive 16750115271 SHA-256 528165983ede657c7e9db3c9ac4ba2059aed7ab6a6a5243c1a8ddd1dc92626af, chosen.json SHA-256 ab4254e6b06abb7b94f46fd0afffa77c2397075279bce25898deb4803dfa72e7, support.json SHA-256 467fc2a6f5c37884ceccb7f14dd25b6b41180ff39795cf2cc51019e516c178a1.
* [Script](https://github.com/Rogerhu12/math-research-public/blob/285e910595d3247d9931d2fda1d25b8ac4e775f8/topics/visible-flex-new-mechanism/scripts/r940_a_local_two_direction_physical_fit_on_the_other_forty_span_contact_at_angle_111.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/285e910595d3247d9931d2fda1d25b8ac4e775f8/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49282788457](https://github.com/Rogerhu12/math-research-public/actions/runs/49282788457). Archive 16748789116 SHA-256 cbd6dd3946fdd3847553511b09e99d1de46792b58fd8ea94afc91bd8eca21725, chosen.json SHA-256 c05fc1d829b40868e786a4cc8ac537a6bfd6b3c13237160677aa5530279b51ec, support.json SHA-256 8c117e0fe3d3a7c357acea0794f4d82a6056e75a4d9b6d92cedbe8f7e7ad810f.

## Seven simultaneous changes and two remaining pairs at 76.5

Use the notation and angular and radial formulas of the [three-patch proof](../results/R940-three-disjoint-physical-patches-lower-the-uniform-price-of-the-entire-142-link-motion.md). Retain the changes at 55 and 97. Replace the change at 110 by the new field centered at 111 below. Add four additional disjoint patches.

The [new field](https://github.com/Rogerhu12/math-research-public/blob/2a48402ffbf37791235bfeaed65041974ab5e964/topics/visible-flex-new-mechanism/scripts/r940_local_true_four_direction_cuts_on_all_interior_vertices_of_the_three_main_spatial_patches.py) uses the [workflow](https://github.com/Rogerhu12/math-research-public/blob/2a48402ffbf37791235bfeaed65041974ab5e964/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) in [run 49284181181](https://github.com/Rogerhu12/math-research-public/actions/runs/49284181181), job 151634416259. Archive 16751305426 SHA-256 158242d96964b9657f5d19289335a0d1a643fcd293f8ef1a99c4e31adc54668e, chosen.json SHA-256 1613754c4b34c521ed8496753f934d830da60104ba1a13ee5d1b5fc59b92fee2, support.json SHA-256 d19171737086c1c6fe39bbb163dba8027c7c1f4927cf69e6b5e2939a39572bd7. The parameters are $(111,4,73,76,77,79,.27443)$. Instead of independent trial tensor variables this search uses intersections of weighted direction chords at current physical positions to eliminate the unknown comparison tensor from each linearized row. It allows both vector coefficients at all 140 interior knot-side choices. A last independent interval check of the three retained entries gives 67 pairs below 76 ppm, two more at 76.25, one at 76.5, $(112,76)$ at 76.75 and $(111,76)$ at 77. There are 133 angular boxes, 2427 radial tests and 10339 geometric leaves.

The [other four changes](https://github.com/Rogerhu12/math-research-public/blob/6eb8f5a8a9b79f801dc3496e061325780978db88/topics/visible-flex-new-mechanism/scripts/r940_four_separated_secondary_pairs_of_motion_contacts_away_from_the_main_parallel.py) use the [workflow](https://github.com/Rogerhu12/math-research-public/blob/6eb8f5a8a9b79f801dc3496e061325780978db88/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) in [run 49283724096](https://github.com/Rogerhu12/math-research-public/actions/runs/49283724096), job 151632844612. Archive 16750356960 SHA-256 2b6278e25f37f8df6c66e3980d7b0e03f14724c56e5905ea8360b0ea3674e09d. All have $w=2$.

| $c$ | $l,a,b,r$ | $v_*$ | Knot-side entries | Paired cells | Geometric leaves |
|---:|---|---:|---:|---:|---:|
| 36 | 53,55,56,58 | .1549625 | 3 | 40 | 15140 |
| 65 | 56,58,59,61 | .17225 | 2 | 40 | 9223 |
| 73 | 64,66,67,69 | .21202 | 2 | 40 | 5680 |
| 60 | 40,42,44,46 | .097 | 2 | 48 | 14696 |

| $c$ | chosen-$c$.json SHA-256 | support-$c$.json SHA-256 |
|---:|---|---|
| 36 | c01b9177bc5c907f75bbbe167b9037f18348fc43555be3d500f5d250be312b34 | b05bd7999e8d856f4a9e5a62f7516b31b87a618bebdd6f49e312040228977cf8 |
| 65 | 680b0a483171e2c64e0f162214757bf634f15ca8808a10140cf2656677175ba3 | 70a10d5579cea1d82802415e17d264974ba8779f76a6f9bcfd6b9c7c0f66a564 |
| 73 | c065d84b919159dd13590a91e36caf84cc7e328abf3191bafcf8f295ad014a63 | ef330440c741cf91ad6ea278a26c44223a78d8dc4ed1f127c0364224474d4bce |
| 60 | 917128a1c8c4976e79aab2f5a6eaa520d4e2dad79f2e18421861a6b6b39e8a74 | bda17c9b0abf1684de9a1922bbb5a2e6ed75bf0cb5dcb16890e1dd78790c1670 |

**Interval result.** All 168 pairs of the four additional patches pass at 75.75 ppm. All these jobs also pass the complete two curvature signs at $.298749$ and the movement check at $.00014$. The seven paired rectangles have disjoint interiors. Patches meeting at an edge agree with the underlying motion through order two there. In the original sublevel scan, the only pairs without a 76.5 ppm certificate outside the three main patches are $(64,58),(65,58)$, both in the new $c=65$ rectangle. Thus this one physical motion has a 77 ppm global certificate, including the same tube and displacement conclusions. All but $(111,76),(112,76)$ now pass the 76.5 ppm tests. On their closed complement formed by all the other closed pairs the strict comparisons can be joined to one smooth metric, by the same compactness and convexity argument. It can be chosen to give 77 ppm globally as well, by taking the stronger local comparisons near this compact set and adding the weaker ones only on the remainder.

## A ten-field variant of the same first group

[Source](https://github.com/Rogerhu12/math-research-public/blob/b8bb47e1b0655b6438ff0dc7dccbe5c477c4bbce/topics/visible-flex-new-mechanism/scripts/r940_ten_angular_jet_fields_at_every_true_interior_vertex_for_the_leading_meridian_contact.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/b8bb47e1b0655b6438ff0dc7dccbe5c477c4bbce/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49284582377](https://github.com/Rogerhu12/math-research-public/actions/runs/49284582377). Archive 16750472186 SHA-256 9926ca509542dd9fce20da8f11100444d29da9d4d8c37a61feb1ae2196235948, chosen.json SHA-256 ea063750bfe367ad2d14644a496fb6da8972f6807ea9cfb4075a16a65cecede6, support.json SHA-256 73bc58b8f64b9658cd73230653a914a9d6e8252b3552e3be9c175644f3793ad2.

At center 111 retain the broad two bases and give each of the four integer centers 109 to 112 its own two fields, $P(v)B(x-i)$ and $Q(v)B(x-i)/150$. All 140 interior knot-side controls are eligible. The new search samples 16 subdivisions per link and uses the matching-direction update. It again keeps only three nonzero knot-side records. On the 72 changed pairs this independent trial accepts 68 below 76 ppm, one further pair below 76.25, $(110,76)$ and $(112,76)$ at 76.75 and $(111,76)$ at 77. It passes all curvature and movement tests. Its last large sampled estimate is only about 75.9164 ppm. The more expensive certified thresholds leave open both sampling and enclosure issues. This variant does not improve the uniform bound.

## Repeated deeper steps on the unconstrained 285-row field

[Source](https://github.com/Rogerhu12/math-research-public/blob/093c5cc166c2c89527efdd9a714297bc156d06b4/topics/visible-flex-new-mechanism/scripts/r940_continue_the_full_285_position_motion_by_repeated_angular_and_time_pressure_updates.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/093c5cc166c2c89527efdd9a714297bc156d06b4/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49283240037](https://github.com/Rogerhu12/math-research-public/actions/runs/49283240037), job 151631181858. Archive 16752668008 SHA-256 fa67ff71eda05f58a47bf932ae211bfac5145f0554a4898934ace6b2b07be4fe. The next-quartic.npz SHA-256 is e6f76756b1354cc2c9315abd418928a9b720676a9b029c36f9ffc72679706f51, binary64 control table SHA-256 c9dcbea1deb8ecc88b133cf3c76ab8791b4a7af9dc63145639de2885fc18fc87.

Start from the first 285-row table above. Keep the accumulated separating directions and aim for 73.45 ppm with regularization .077 and 115 projection iterations. The first step uses .53 times the correction, later steps .61 times the proposal plus .39 times the last accepted increment. Within each radial strip select the largest sampled peaks first.

| Angular, radial and time subdivisions | Sampled envelope in ppm | Sampled focus ratio on the guard grid | Cumulative constraints |
|---|---:|---:|---:|
| 400, 4, 7 | 76.26594 | .997930 | 13008 |
| 480, 4, 9 | 78.49357 | .997908 | 27001 |
| 560, 5, 10 | 80.72633 | .998135 | 41392 |
| 660, 5, 12 | 77.65029 | .997962 | 56438 |
| 720, 5, 7 | 76.97331 | .997906 | 72074 |
| 800, 6, 14 | 77.69850 | .997919 | 86872 |

The saved table is the 720-grid iterate. At 960 by 9 by 16 the independent sampled peak is 79.624418 ppm, near $(v,\phi)=(.26914444444444446,.6201372998492352)$, with focus ratio 1.00007941, spatial displacement estimate .000131506, initial radius 1.49321590 and axial gap .89648624. The evaluation digest is e618ddde4628aa7b30efc7cae5a9bd313939e326c84376b1ac28f51360a14133. The focus estimate exceeds the test limit. This iteration is discarded. The first 285-row field and the separate [76.5 ppm family](../results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#three-meridian-powers-in-the-seventh-region) are unchanged.

## All angular sectors of the first 285-control field

Return to the quartic-pressure.npz table with control hash beginning 6d8ad583 above. It is unchanged by the deeper trial. For each $p=0,\ldots,4$ the checked paired-cell indices satisfy
$$
  0\le j<120,\quad 0\le k<102,\quad \lfloor j/6\rfloor\equiv p\pmod5 .
$$
The two physical angular cells are $j$ and $239-j$. The four assigned sectors, six consecutive columns each, therefore have 2448 pairs and 4896 physical cells per job. This partition only reorganizes the degree-eight tests above. It retains radius $.298672$ and the total displacement bound $.00014$ relative to the original uncorrected base. Each job outputs support.json with both the geometric and the spectral tests. A zero level denotes a failed comparison, never a zero error.

Group zero uses [source](https://github.com/Rogerhu12/math-research-public/blob/30178b7a1907659126c2d74cc6667f1019b80e74/topics/visible-flex-new-mechanism/scripts/r940_verify_the_true_quartic_285_displacements_with_both_geometric_signs_on_each_angular_pair.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/30178b7a1907659126c2d74cc6667f1019b80e74/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) in [run 49285109924](https://github.com/Rogerhu12/math-research-public/actions/runs/49285109924). Groups one to four use [source](https://github.com/Rogerhu12/math-research-public/blob/866beb0028c7ed4c3bbf009c78154cc86a1f9275/topics/visible-flex-new-mechanism/scripts/r940_verify_the_true_quartic_285_displacements_with_both_geometric_signs_on_each_angular_pair.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/866beb0028c7ed4c3bbf009c78154cc86a1f9275/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) in [run 49285272036](https://github.com/Rogerhu12/math-research-public/actions/runs/49285272036).

Group 1, job 151638189879, accepts 2448 pairs at 76.5 ppm and both geometric signs throughout on 671328 leaves. The total movement test passes in every physical cell. Archive 16752572864 SHA-256 ff93c2f8f2019dbac1510f6749b312da6dec1d2b6f88056632a20b046f93704a. The support.json SHA-256 is eaaab675798d69033ea41f66d2b55f92013df9cb07b7e9680c252b3e03a8f6a6. This covers sectors 1, 6, 11 and 16. It makes no inference about the unchecked sectors.

Group 0, job 151637630631, accepts its 2448 pairs at 76.5 ppm with both geometric signs on 744649 leaves. The displacement test also passes throughout these sectors. Archive 16752479242 SHA-256 aa2fb6845830c7d598b7e30ee158afd971c448842289fd3d164574b4c1e61752. The support.json SHA-256 is e904f8d4ea8ec3e2f47e669a7c189d69ba671765aaf3c56fd9bc7524dd45ffe6. The two disjoint groups 0 and 1 now cover 4896 pairs.

At $j=k=0$ evaluate the first and last Bernstein positions of the first quartic at angular argument $-1$, and the paired initial position at angular argument $1$ in cell 239. The radial position index is zero. With the physical scale restored, the enclosed half-chords satisfy
$$
 X_0-Y_0>.896486196131,\qquad
 X_0-X_1>.000793779564 .
$$
These are the true positions of the free 285-control solution. Conditional on whole-family embedding and $D_0<2.986716$, they give a common time with $\delta_{\rm mat}>.3001576D_0$ and $\delta_{\rm E}>0$. In fact the final link by reversal and axis exchange takes the originally short axial pair through a half-chord interval ending at $X_0$ and of length at least $.0000005$. Monotonicity on the link is unnecessary. On that interval the material inequality follows from $.896486196131-.0000005>.3001576(2.986716)$. Avoid the critical values of the initial radius function on the same interval, as in the [original endpoint proof](../results/R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md). The three mirror symmetries and uniqueness of the inversion center are unchanged.

## Interior quartic changes on the free 285-row table

**Interval result on a whole rectangle.** Use the first quartic-pressure.npz table. The full 285-row position formulas and time-degree eight comparison are unchanged outside $106\le j<116$, $74\le k<79$. Modify the positions inside these 50 pairs as follows. Use the [eight angular products in their stated order](../results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) with center $111$, width **three**, radial knots $(74,76,77,79)$ and the midpoint center on the inner span. Thus sum from 108 through 114. For positive angular power $k$ the weight is $(i-111)^k/[3^{k-1}c_n]$ with $c_0=150$ and $c_n=3$ for $n=1,2,3$. The two outer zero two-jets now occur at knots 74 and 79.

The second integer of each $(s,t)$ record is now a **quartic control index** $0\le t<284$. Put its vector field, with scale $10^{-10}$ as above, in control $r$ of every link $\ell$ with $4\ell+r=t$, $0\le r\le4$. In particular, both occurrences of an interior joint move together. The displacement array from the uncorrected base receives the same addition. The shared middle, all mirror positions and the polar jets stay fixed. As in the earlier formula the spatial argument is $x$ or $240-x$ according to side, and both sides are used before the second-half exchange. No fields from the 72-row changes are applied.

[Source](https://github.com/Rogerhu12/math-research-public/blob/9ce84ee7260faba74f5c198903e9d8db26140a75/topics/visible-flex-new-mechanism/scripts/r940_interior_time_controls_and_spatial_products_at_the_highest_quartic_contact.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/9ce84ee7260faba74f5c198903e9d8db26140a75/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49292111228](https://github.com/Rogerhu12/math-research-public/actions/runs/49292111228), job 151661943938. Archive 16753454615 SHA-256 268bd37baa5140bdaa047e6fbb72a9a57bb4abd911a2cf2aa5c852219ddbeaba. The 17 records are in chosen.json SHA-256 99c23998e84c73b36270c05f3ce80457ca604f0e0b0b9a968825341e2ed3dd65. The support.json SHA-256 is abc6e28dd7f83def12b2d81033a7d3b4f78fda5965c88611fa18e30c7ffc2879.

The numerical search allows all vertex controls before the middle and also independent interior Bernstein controls on links 0 through 4 and 42 through 47. After rounding, every changed pair passes the complete strict two-sign metric comparison at 75.8 ppm, with 93 angular boxes and 1643 radial tests to maximum time depth eight. Both geometric signs pass on 7189 leaves with radius $.298672$, and the full movement test is below $.00014$. Thus the two unresolved pairs at 76.5 ppm in the 42-pair pilot, $(110,76),(111,76)$, are now included in this stronger test on a different field. This local verification must still be combined with all exterior pairs of the original 285-row field.

### Three complete residue classes

Group 2 of the original table, job 151638189151 in [run 49285272036](https://github.com/Rogerhu12/math-research-public/actions/runs/49285272036), accepts 2448 more pairs at 76.5 ppm and both curvature signs on 651928 leaves. The displacement window passes throughout. Archive 16756001721 SHA-256 f05cbfaef01a95b49cbc7e8e6fffe294fead4abc0f04774521351f012a06f2ac. The support.json SHA-256 is a24ec927b443548fdac2e78e018c1b0f390d6b27c8878a9ae15e51e1b161a9ca. The group contains sectors 2, 7, 12 and 17. Thus the original table passes on 7344 pairs, with 2067905 geometric leaves. For a motion including the 50-pair change, the new support certificate takes precedence on every overlap.

### Fourth residue class and the two high cells

Group 3, job 151638189750 in [run 49285272036](https://github.com/Rogerhu12/math-research-public/actions/runs/49285272036), accepts sectors 3, 8, 13 and 18. On the original 285-row table exactly $(110,76),(111,76)$ have first passing level 77 ppm. The other 2446 pairs pass at 76.5 ppm. Both geometric signs and the movement checks pass throughout, with 714640 geometric leaves. Archive 16756875182 SHA-256 80fb376d4d92a2dd3be319ee1ee75bef3a83d1c979c9269be2ac410f3ae25dbd. The support.json SHA-256 is 975a7fd4dfc7f752760d737a67fc3260d1bd35c223ba8397ccc8683e2a5eef60.

Thus 9792 pairs have been checked on the original trajectory, with 2782545 geometric leaves. The 50-pair quartic change covers both high cells. With that change use its own time, curvature and movement certificates throughout its support, including the ten pairs in group 2 and thirty in group 3. Its ten pairs in group 4 are also covered. This gives the 76.5 ppm and geometric tests on 9802 distinct pairs of the changed trajectory. The remaining 2438 pairs are outside the support.

## Spatially distributed contacts with a moving penalty center

**Numerical trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/7e3aa92d621df675342e5452f0e4401695b8a27c/topics/visible-flex-new-mechanism/scripts/r940_continue_all_quartic_controls_from_the_last_accepted_state_with_spatially_distributed_pressure.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/7e3aa92d621df675342e5452f0e4401695b8a27c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49289012798](https://github.com/Rogerhu12/math-research-public/actions/runs/49289012798), job 151651221044. Archive 16755573988 SHA-256 4ea7b2586884e616090b3c83208749c8d1bc3927d23bba5f25ea1a1890156a65. The distributed-quartic.npz SHA-256 is 3e9f543af70e11aec9005883ae1fa4dd622d04c48e244e90e53000f1dd8d0eac, control digest 1288688a5bc097b35c0978de2ef5ebd01667436cc3135c75589762e110b144df.

Start from the first 285-control table and reset the center of the quadratic penalty to the updated position table after each step. Reserve three quarters of the available contact rows for the largest samples in distinct two-by-three blocks of each angular and radial grid. Set the provisional target to 67.5 ppm, use 120 projection cycles and regularization .055, and start with a .34 step followed by .44 steps.

| Grid | Peak estimate in ppm before the step | Maximum linearized constraint value in ppm after the inner solve |
|---|---:|---:|
| 320, 3, 4 | 76.3971 | 67.7867 |
| 400, 3, 5 | 93.5200 | 68.1332 |
| 460, 4, 7 | 101.8746 | 67.9283 |
| 530, 4, 6 | 114.3045 | 68.3088 |
| 590, 5, 9 | 113.4214 | 68.3424 |
| 670, 5, 8 | 112.7346 | 68.4648 |
| 720, 6, 11 | 108.4296 | 68.4599 |
| 840, 7, 12 | 105.1504 | End of trial |

At 960 by 9 by 14 the independent peak is 105.76615 ppm at $(.2717888888888889,.6299547768917033)$, with focus 1.005237 and movement estimate .000236736. The score digest is 571e0f93b797ca1b16a439e08aa1e7fc4264b65d2d6aae911846865b9dc35042. Discard this table. The gap between the two columns persists even with over a hundred thousand accumulated constraints. The next trials permit the objective level to adjust while keeping the geometric limits separate and incorporate additional contacts after removing one of the dominant time neighborhoods in turn.

## Coupling all three mirror lengths to the physical controls

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/a330c0e0c962a901f33ec27852fce4af2505f6af/topics/visible-flex-new-mechanism/scripts/r940_three_physical_mirror_arcs_in_the_coupled_285_control_projection.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/a330c0e0c962a901f33ec27852fce4af2505f6af/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49289859322](https://github.com/Rogerhu12/math-research-public/actions/runs/49289859322), job 151654160839. Archive 16757406888 SHA-256 dcbae2614f2e32158dc265126a2e3edd99d9de2dd75eaabd244a71e8d8c92b7f. The mirror-power.npz SHA-256 is e367b71fc564b34942a2491c117d16f2757c08cbb41e6019761d85d00d9d1fb6 and the control table SHA-256 is bf989ad23a9f278862a5ffd6ae950c216dc4f2746c71da39bd7c50bd980912d8.

Take the two waist-to-pole meridians and a waist quadrant. Observe the actual lengths at the quarter nodes of the 71 independent quartic links. There are 285 sampled poses, and the common middle has identical meridians, leaving 854 rows. Differentiate each length by pairing its unit tangent with the derivative of the variation. Each control enters through its true quartic Bernstein weight at the observation time. All meridians have one unknown common length and all waist quadrants a second one. The three mirror planes remain fixed throughout.

For clarity, let $r$ be an unconstrained projection on the control variables, $H$ the positive block diagonal quadratic cost in that step, $A$ the matrix of arc variations, $D$ the two length indicators and $b$ the required change including the linearization offset. Project onto $Ax=b+Dc$ while leaving $c$ free. Set
$$
 S=AH^{-1}A^T,\qquad y=b-Ar.
$$
Whenever $S$ is invertible the unique projection is
$$
 c=-(D^TS^{-1}D)^{-1}D^TS^{-1}y,\qquad
 x=r+H^{-1}A^TS^{-1}(y+Dc).
$$
Indeed this gives the required lengths, and the multiplier $S^{-1}(y+Dc)$ is orthogonal to both length indicators. The correction is therefore orthogonal in $H$ to all feasible differences. In the implementation each independent factor supplies its columns of $H^{-1}A^T$ without a global dense matrix. The largest recorded residual in the linear length equalities is below $2.72\cdot10^{-20}$.

Start at the first 285-row table. Each projection aims to remove a fraction of the current length deviations, successively $.25,.35,.5,.75,1,1,1$. The position step accepts .45 of the first proposal and .63 of each subsequent proposal. The inner solves use a 72.5 ppm target, regularization .078 and 95 iterations. The meridian integral uses interpolatory quadrature at the left eight samples on every span and the waist uses nine closed nodes on each angular interval. The last evaluation changes these counts to nine and ten, respectively, and uses 20 time subdivisions per link. The length column is $10^6(L_\max-L_\min)/(L_\max+L_\min)$, with both meridians pooled. It measures length spread, not tensor error.

| Accepted updates | Meridians | Waist quadrant |
|---:|---:|---:|
| 0 | 15.30917 | 8.79824 |
| 1 | 13.58703 | 7.80849 |
| 2 | 10.59137 | 6.08696 |
| 3 | 7.25546 | 4.16979 |
| 4 | 3.82751 | 2.19987 |
| 5 | 1.41640 | .81421 |
| 6 | .52411 | .30153 |
| 7, independent evaluation | .19439 | .11228 |

The independent length digest is 70b8582eedd5fceaaf4f8a775abbb92563e3c71eb3b03f3dabe1d45879c34bf1. The independent full tensor test at 960 by 9 by 14 gives 130.435428 ppm at $(v,\phi)=(.2797222222222222,0)$, focus 1.000778 and movement .000153119, digest 621cc3e93ef0a3401d9c0d065b58f41aa44336e76b8585a835dfa985045faaf7. The worst sampled label lies on a meridian despite its small total length spread. The physical table fails the independent test. A subsequent fit needs to control the local strains along the mirror and off it simultaneously.

## An angular field crossing the middle label and a second exterior correction

**Interval results on four regions.** [Source](https://github.com/Rogerhu12/math-research-public/blob/a2518529c9324ebcf70b137d1f47c3d84be1cd67/topics/visible-flex-new-mechanism/scripts/r940_crossed_spatial_corrections_and_the_angular_midpoint_on_the_remaining_four_regions.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/a2518529c9324ebcf70b137d1f47c3d84be1cd67/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49293291819](https://github.com/Rogerhu12/math-research-public/actions/runs/49293291819), job 151666015988. Archive 16759155255 SHA-256 b9f3eb74746d7f33515a1ed0d92401ef82bc3fcb5cdd4eff3f4f0a65bfae0d6f. The underlying physical field is the original 72 by 5649 table with all earlier compact terms. Each region is an independent alternative on its stated support.

Use the [eight fields in the third modification of region 111](../results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) with parameters $(c,w,l,a,b,r)$ in this table. In the formulas replace 111 by $c$, use $i=c-w,\ldots,c+w$, and replace $4^{k-1}c_n$ by $w^{k-1}(150\text{ if }n=0,\ w\text{ otherwise})$. Use $v_*=(v_a+v_b)/2$, $d=(v_b-v_a)/2$ and outer zero two-jets at $v_l,v_r$. The time interpolation, spatial scale, true side coordinates and vector order are the same.

| Parameters | Angular pairs | Radial cells | Records | Passing threshold in ppm | Geometry leaves |
|---|---|---|---:|---:|---:|
| $(55,4,73,76,77,79)$ | $[49,61)$ | $[73,79)$ | 3 | Inconclusive | 12616 |
| $(97,3,74,76,77,80)$ | $[92,102)$ | $[74,80)$ | 34 | 76.3 | 9430 |
| $(110,2,56,58,59,61)$ | $[106,114)$ | $[56,61)$ | 13 | 76 | 5955 |
| $(120,2,64,66,67,69)$ | $[116,120)$ | $[64,69)$ | 4 | 75.5 | 2840 |

| Center | chosen-$c$.json SHA-256 | support-$c$.json SHA-256 |
|---:|---|---|
| 55 | 816768fe27b8f023958780d4aa924b3e56d5de913805f5f7e071d3a969cf0f7a | 2a19ba94f3d9c6dcf2cc29931585e5828fc6f9f21c67d6e3aee23172dd96286e |
| 97 | 8e4967225ed0eb67c77db37cab48d66bcd4f8e5d20b3a304547304725b95a7c6 | 19b52a3b1b204356ea5e7c51f8dcc44b7f076377e4613c4fe21ade165ca196bb |
| 110 | 63145052330d77b4ba68105c7d796ef5ddae8433cc8a54693523cafd6144c908 | 703bd73f5ab197c0d583a60a695f5198fbbfd3cb88edec69106e7f1254042e11 |
| 120 | 5e137bdddf6e3b89334796606bf14b11d021894f0665d7d7f663216913fbe261 | 98e285792bbf06a272f6aa8d77bb6f108c5db112533a7a4c9c0f849ae1946bd8 |

At $c=120$ interpret the two sides **piecewise**. Use side zero on $x\le120$ and side one on $x\ge120$. For angular exponent $k$ the second vector is exactly $(-1)^k$ times the first at the same time. Since $B$ is even, the weighted angular spline at $240-x$ is $(-1)^k$ times that at $x$. The two formulas thus represent one and the same spline crossing the central material angle with continuous two-jets. The code evaluates the appropriate side on each physical panel.

The full two-sign curvature checks at radius $.298749$ and movement checks at $.00014$ pass in all four regions. The first row fails to certify $(52,76),(53,76)$ even at 77 ppm, so discard it. The second row has only $(100,78)$ above 76.2 ppm at the tested levels. The two last rows permit direct changes to the [seven-region physical table](../results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) without overlapping any of its supports. The row at 110 passes on 40 pairs in 79 angular boxes and 1143 radial tests to time depth eight. The row at 120 passes on 20 pairs in 35 angular boxes and 254 radial tests to time depth eight. Their initial position changes from the original 79 ppm field are below $7\cdot10^{-8}$ and $8\cdot10^{-9}$, respectively, by the same six-coefficient radial bound. Thus the two changes together preserve $D_0<2.9864602$ and all three mirror histories. They remove both remaining exterior pairs above 76 ppm from the seven-region calculation. On their new physical positions the stronger 75.75 ppm threshold has only $(110,60),(111,60)$ left unchecked in these two regions.

## Sixteen disjoint changes and a three-cell angular quintic

**Interval result.** Keep the [76.4 ppm seven-region motion](../results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) and the two exterior corrections at 110 and 120 in the preceding section. Add seven more real position fields. A single smooth comparison on the resulting closed motion has relative spectral error below **75.75 ppm on 12218 closed cell pairs out of 12240**, below **76.4 ppm throughout**. This is a statement on the full time intervals. The previous $D_0<2.9864602$, reach at least $.298749$ and simultaneous $\delta_{\rm mat}>.30018D_0$, $\delta_{\rm E}>0$ still hold.

[Source](https://github.com/Rogerhu12/math-research-public/blob/b9deb7491fc11a8d9e45072adc9c1d977a979cf9/topics/visible-flex-new-mechanism/scripts/r940_seven_short_angular_intervals_and_a_three_cell_quintic_on_the_full_physical_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/b9deb7491fc11a8d9e45072adc9c1d977a979cf9/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49298547906](https://github.com/Rogerhu12/math-research-public/actions/runs/49298547906), job 151684374432. Archive 16759181838 SHA-256 686bb32ccf54326be44fda9f1c12a33c01dce483873cd9b1d0fe81b4a1f61436.

Use exactly the eight fields and time histories of the preceding section with these parameters $(c,w,l,a,b,r)$. The last row rechecks precisely the same 27 records as the seven-region result. Do not add it twice.

| Parameters | Angular pairs $j$ | Radial cells | Pairs |
|---|---|---|---:|
| $(16,2,59,61,62,64)$ | $[12,20)$ | $[59,64)$ | 40 |
| $(44,2,58,60,61,63)$ | $[40,48)$ | $[58,63)$ | 40 |
| $(49,2,30,32,33,35)$ | $[45,53)$ | $[30,35)$ | 40 |
| $(66,3,74,76,77,79)$ | $[61,71)$ | $[74,79)$ | 50 |
| $(103,2,74,76,77,79)$ | $[102,105)$ | $[74,79)$ | 15 |
| $(104,2,69,71,72,73)$ | $[100,108)$ | $[69,73)$ | 32 |
| $(117,1,59,61,62,64)$ | $[114,120)$ | $[59,64)$ | 30 |
| $(111,4,73,76,77,79)$ | $[105,117)$ | $[73,79)$ | 72 |

For $c=103$ the angular support between the two existing fields at 97 and 111 has width only three cells. Replace the angular spline of exponent $k$ multiplying $P_n$ by two quintic pieces. Take $x$ to be the actual side coordinate, $d=-1$ on $[102,103]$ and $d=2$ on $[103,105]$, $y=(x-103)/d$, $C_0=150$, $C_{n>0}=2$. In order $k=0,1,2$ use
$$
1-10y^3+15y^4-6y^5,\quad
d(y-6y^3+8y^4-3y^5)/C_n,\quad
d^2(y^2-3y^3+3y^4-y^5)/(2C_n).
$$
At $x=103$ these have matching two-jets on the two sides, with outer two-jets zero. All sixteen open supports are disjoint. The higher angular coefficients are included in the enclosures. For example, the geometry routine affine_angle retains the first four local powers and separately encloses the entire residual polynomial on the normalized angle interval for inclusion in every angular Bernstein coefficient. The metric test uses the true position derivatives in the same local polynomials.

| $c$ | Records | chosen-$c$.json SHA-256 | support-$c$.json SHA-256 |
|---:|---:|---|---|
| 16 | 2 | 1d8f299869bcd38e799d79e39010006a9deb4a58ebbc00112c8213c6d97be507 | dc7aa9d092bfe5157fe771da9688d2516c7e991b8f4f2906ef564b233be2c5f2 |
| 44 | 10 | beaf0818af6d3a63448d340812e3f9923c0faf09fa807f052487411c10500ed3 | d4f716aa98e8f80b2da7c7b62853833b53a6eb75c6bc33241ca884e1760e2701 |
| 49 | 2 | c00d123671e9de4184d63ecfdc9a2d9a4c0fd4ec6b265bb84c1096e253031594 | f4057b01ec8dc6c48cfd9db711eec3c19438531ee639cd236bbe26e993d68695 |
| 66 | 3 | f5c1ee16081bcf3b63e3813b68ce4746663480b2e55f7e19b3314b12125999d6 | 751a13c9e7b70ef196177194578f745ebd5e805b1cf900ad9451939276a8b84d |
| 103 | 9 | a165279ddc0186199696a5da47e1d01fe17de38dc9a65edc2d1f6ea4f5cbcee4 | 01cd034072612cd73afbc50665d91ba542489e2cc7bb7b93280c042ef57e0b24 |
| 104 | 4 | 6579a7d1881f987574cde879a6085b972ab165087f11575a750a39aefb42a065 | c8f771a3c3091e1e90cfa0b831afb92fa1af4ce065964316acb8f3f815aae73b |
| 117 | 1 | 7b71f2e487959ae7af99a54e79081a68acda4b6495fd10140851ec0c5f12dbfa | 1df29e3f97d9a5b563ad612aa860fb089a5432d57e3649f5bd83911222151a4d |
| 111 | 27 | 5dbcddfaec5f401468ba26cc603b3e9adbfda195c4b2821ac7291f5cd2b06a9e | 9e1f72d1fb169286fee3cc94d7d5a51473f445da91aff0488779084136fa222b |

Of these 319 pairs, 313 pass at 75.5 ppm and the other six in region 66 at 75.75 ppm. Together they took 587 angular boxes and 7006 radial tests to maximum time depth ten. The two curvature inequalities and the movement test all passed, with 105954 geometric leaves. The largest initial position bound across these eight rows is below $10^{-7}$. Only one alteration can act at any point. The old diameter estimate and the same geometric proof therefore still apply.

To check the exterior, the [three sublevel tables](https://github.com/Rogerhu12/math-research-public/actions/runs/49279578613) have a total of 45 pairs outside the certified 75.75 ppm level. After removing the original seven supports and the two exterior supports at 110 and 120, the remaining list is
$$
(15,61),(16,61),(44,60),(48,32),(49,32),(62,76),(68,76),
(69,76),(102,76),(103,76),(104,71),(117,61),(118,61).
$$
The seven new regions cover this list. Hence the 11561 unchanged pairs outside the 679 altered pairs pass at 75.75 ppm. Inside them, the only exceptions to this stronger level are sixteen pairs in the retained 72-pair region at 55, four in the retained 60-pair region at 97 and the two at $(110,60),(111,60)$ in the exterior correction at 110. Their weaker comparisons are valid at 76.4 ppm or better. As in the seven-region proof cover the closed stronger set first and allow weaker comparisons only off that set, then interpolate the comparison tensors by a smooth partition. The counts concern validated upper bounds, without claiming lower bounds at the twenty-two exceptions.

## A common adjustable ceiling with independent geometric limits

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/5fda2af991747bbe8325eeac69814b210ab6f6c8/topics/visible-flex-new-mechanism/scripts/r940_a_variable_common_peak_inside_the_285_control_motion_with_separate_geometry_limits.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/5fda2af991747bbe8325eeac69814b210ab6f6c8/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49293787425](https://github.com/Rogerhu12/math-research-public/actions/runs/49293787425), job 151667747398. Archive 16762390753 SHA-256 4e41d1925c4a0ba76b76ff679dc750025f9c12aabab25091c9b050f2cf2f09d2. The minimax-quartic.npz SHA-256 is d4f0c4e8500701443ef7f35311683a1192527d8fca6e00536ace769861683682, control digest 360dfb6ba2849cfc4cf2fa4c7080302d5a565a5f003d56bb8f52d1df66999d73.

Start from the first 285-control field. To adjust the common cost during each projection let $v_i$ be the reflected residual of a directional pressure row at a 63 ppm base cost and let $d_i$ be the sum of squared incidences. Minimize
$$
 \rho u+\tfrac12\sum_i (v_i-u)_+^2/d_i,\qquad u\ge0,\quad \rho=.019.
$$
Only pressure rows enter the sum. Keep the geometric bounds separate. For positive $v_i$ in descending order, the minimizer is the largest of zero and the prefix quotients $(\sum v_i/d_i-\rho)/\sum(1/d_i)$. Indeed the active prefix solves the first derivative equation. At a positive optimum any shorter prefix removes values no smaller than the optimum, and any longer one appends values no larger. The zero case follows from the right derivative. Use regularization .045, 120 inner projections and steps .56 on the first proposal and .67 on subsequent ones.

| Grid | Current sampled peak in ppm | Final inner ceiling | Final linearized peak |
|---|---:|---:|---:|
| 320, 3, 4 | 76.39708 | 69.45567 | 69.70518 |
| 400, 4, 7 | 101.00836 | 71.18071 | 71.40587 |
| 480, 5, 10 | 90.83990 | 71.60380 | 71.72118 |
| 540, 5, 8 | 88.03705 | 71.86707 | 72.01618 |
| 640, 6, 9 | 85.18029 | 72.06928 | 72.23083 |
| 740, 6, 10 | 81.39234 | 72.22280 | 72.38131 |
| 840, 7, 12 | 82.87484 | End of trial | |

The table retained at grid 740 gives an independent 960 by 9 by 14 peak of 82.264895 ppm at $(v,\varphi)=(.26914444444444446,.6201372998492352)$. The focus estimate is 1.000749 and the sampled displacement estimate .000152333. The evaluation digest is 3d04b458ab9e4ae1b9d2e216e35b785a1079d840a4f67024e54f1fede8d0e04e. Discard the table. Adjusting the ceiling by itself leaves a gap above the linearized costs. The [full signed matrix updates](./R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md) address changes in the active eigendirections.

## Keeping the best nonlinear step on a fixed whole-sphere grid

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/c72dd3156262ba31eac5c9be635318e687729fa2/topics/visible-flex-new-mechanism/scripts/r940_accept_quartic_steps_by_the_actual_quadratic_gram_law_and_retain_longer_trial_contacts.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/c72dd3156262ba31eac5c9be635318e687729fa2/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49299817142](https://github.com/Rogerhu12/math-research-public/actions/runs/49299817142), job 151688841636. Archive 16761718321 SHA-256 8c8bb9660b9e8b181c70b1b5d4108d5385d633d774142949285662cf60cb6c1b. The bundle-quartic.npz SHA-256 is af9799129209e1d3879981bde9313616f92db02a50e2d1813da48c66a10496bc, control digest 5504bc9d14e5dc92751a91a7300e6e7348ed910c91598b66ca45106f12029c41.

Start from the [unmodified free quartic table](../results/R940-free-quartic-control-of-every-link-in-the-thick-mirror-motion.md). The same local terms and underlying histories are present. At each iteration add alternate contacts after excluding the immediate neighborhood of one dominant time on each side. Use a 72.5 ppm base, a .012 penalty on the adjustable common ceiling, regularization .092 and 105 inner iterations. Only the trial displacement is obtained from the linearized rows. The actual position $X+\alpha V$ has Gram matrix
$$
 G(\alpha)=G(0)+\alpha D+\alpha^2 Q,\quad
 Q=2(G(1)-G(0))-4(G(1/2)-G(0)),\quad D=G(1)-G(0)-Q.
$$
Evaluate these matrices at $\alpha=0,1/32,1/16,1/8,1/4,1/2,1$. Choose the least expensive step on one common grid of 540 angular subdivisions, five radial subdivisions per cell and eight time subdivisions per link. Also generate rows at the longer trial $\min(1,\max(.24,1.8\alpha))$ using the next separation grid. In particular a rejected step can generate useful contacts. The number of constraints below includes the geometric guards.

| Separation grid | Separation peak | Full step on fixed grid | Accepted fraction | Accepted peak on fixed grid | Constraints |
|---|---:|---:|---:|---:|---:|
| 360, 3, 6 | 76.34689 | 86.47119 | 0.03125 | 75.43613 | 7019 |
| 480, 4, 7 | 77.35375 | 80.72170 | 0 | 75.43613 | 15912 |
| 500, 4, 8 | 75.55843 | 82.14444 | 0 | 75.43613 | 26578 |
| 560, 5, 9 | 76.72898 | 76.64606 | 0.5 | 75.06138 | 37955 |
| 660, 5, 10 | 76.15322 | 75.71808 | 0.125 | 74.91500 | 50484 |
| 750, 6, 11 | 76.10047 | 74.75501 | 0.5 | 74.64934 | 63831 |

The fixed sampled objective has gone from 75.57227 to 74.64934 ppm. The final 960 by 9 by 14 independent evaluation gives **76.48069 ppm**, near $(v,\varphi)=(.26914444444444446,.6201372998492352)$. The focus estimate is .999462 and the sampled displacement estimate .000126577. The independent evaluation digest is 73078849929931a91593aa8b06ef2140bffaa7f155d88d54c4f011ee855336e1. Thus the improvement on the acceptance grid does not transfer to the finer grid. This table serves as a candidate for subsequent pressure updates. It has no whole-interval certificate.

## Replacing a time neighborhood to expose competing contacts

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/793b3d12f810157e342df7f36523025b978f822c/topics/visible-flex-new-mechanism/scripts/r940_alternative_time_contacts_and_shoulder_guards_in_the_global_285_position_fit.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/793b3d12f810157e342df7f36523025b978f822c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49298042443](https://github.com/Rogerhu12/math-research-public/actions/runs/49298042443), job 151682595286. Archive 16763176943 SHA-256 59f8983594bc725530bd6f51331adf8b1fbb00006d6cd4ad0d06ea2bc3fb7d17. The alternate-time.npz SHA-256 is 26c4a7d6825a83412e35704a57c0d3a53b4e98dcc870bb3613a58bfb5371b765, control digest 0a4a355303ad855ca875f904be8d8de1174c2255b66a0a6d7bcccbbf5935f54c.

On the first 285-control field take up to 160 of the largest sampled lower witnesses per working strip. Choose the largest signed weight for each sign separately. Exclude the sampled times within $\max(1,\lfloor s/3\rfloor)$ indices of that time in the same half of the clock, where $s$ denotes subdivisions per link. In the comparison kernel replace those rows by copies of the same pose index in the other half. When a copy binds, price it at its actual source time. Keep the resulting alternate cuts and the originals. Add a separate shoulder guard, use a 68.5 ppm base with ceiling penalty .026 and 110 projection iterations, regularization .068, and step lengths .45 then .48.

The successive sampled peaks on the seven grids in the script are 76.34689, 88.80967, 84.57585, 82.31510, 78.73012, 79.80119 and 79.00754 ppm. The retained table from the 660 by 5 by 10 grid has a focus estimate .998198 on the geometric guard. The independent 960 by 9 by 14 test gives 82.99834 ppm at $(v,\varphi)=(.26914444444444446,.6201372998492352)$, focus 1.000984, movement .000130989, score digest 2d8a7bedb4c4d04bda62eb5881b9ee4b788898c816f5ad7de4a73c2123be23c1. The displacement is small but the focus and spectral tests fail. Discard this candidate. The same fine-grid label appeared in the independent test of the actual step search above.

## The first four speed moments of all three arcs

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/628ea1785bc3345a4153b09dcaa69dcdb0da7a58/topics/visible-flex-new-mechanism/scripts/r940_the_first_four_physical_speed_moments_on_every_mirror_in_the_joint_quartic_fit.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/628ea1785bc3345a4153b09dcaa69dcdb0da7a58/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49303589213](https://github.com/Rogerhu12/math-research-public/actions/runs/49303589213), job 151702032633. Archive 16765036309 SHA-256 5882b247ad256c3b134b76bb688d5ccc0c3c19065cbd66fa42278c4dece35a91. The mirror-moments.npz SHA-256 is 564361007b1781809cc0a6ef5a859095cc2a88f5ec8bcef5832a65e788c5390f, control digest 037634e84f9f2650e441255ed14020518420e1a1080da98f1e030192f9d3d696.

Use the first 285 physical rows. Extend the three-arc length constraints above to weights $\cos(j\pi v)$ along each meridian and $\cos(2j\varphi)$ along the waist quadrant, $0\le j\le3$. Reflection interchanges the two meridian integrals and multiplies the waist moment by $(-1)^j$. This leaves four common meridian targets and two common even waist targets. The odd waist targets must be zero. Delete the second meridian moments and both odd waist moments at the shared middle, where those conditions are automatic. The constrained solves have $12\cdot285-6=3414$ rows. The largest equality residual reported at the inner iterates is 4.24575e-20.

Each step seeks to remove a fraction of the deviation from the current common profile, with fractions $.12,.15,.2,.25,.35,.4$. The actual displacement uses .35 of the first update and .4 of each later one. Use 85 iterations, regularization .12 and target 74.35 ppm. The first two columns after the step index price length spread as in the unweighted arc solve. The others use half-range divided by mean arc length in ppm, except that the odd waist columns use the maximum absolute moment divided by mean waist length. The last line uses the independent quadrature rules and 20 time subdivisions per link.

| Step | Meridian length | Waist length | Meridian 1 | Waist 1 | Meridian 2 | Waist 2 | Meridian 3 | Waist 3 | Whole sampled peak on working grid |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 15.3092 | 8.7982 | 5.8146 | 7.3667 | 9.8882 | 6.1965 | 5.7174 | 6.5590 | 76.0904 |
| 1 | 14.6662 | 8.4287 | 5.5704 | 7.0572 | 9.4729 | 5.9363 | 5.4772 | 6.2835 | 75.6399 |
| 2 | 13.7863 | 7.9229 | 5.2361 | 6.6336 | 8.9045 | 5.5801 | 5.1486 | 5.9065 | 76.6321 |
| 3 | 12.6835 | 7.2890 | 4.8170 | 6.1027 | 8.1922 | 5.1336 | 4.7367 | 5.4340 | 78.1410 |
| 4 | 11.4153 | 6.5600 | 4.3351 | 5.4922 | 7.3731 | 4.6202 | 4.2630 | 4.8906 | 81.7872 |
| 5 | 9.8173 | 5.6414 | 3.7281 | 4.7228 | 6.3410 | 3.9733 | 3.6662 | 4.2058 | 113.4113 |
| 6 | 8.2509 | 4.7566 | 3.1315 | 3.9667 | 5.3266 | 3.3393 | 3.0796 | 3.5339 | 148.7118 |

The independent arc array digest is 8bb2a04e09f4774d7830be8efefb395733fdf58b25c19848f4dbc236e23f0972. Every monitored arc spread decreases. The separate tensor evaluation on the 960 by 9 by 14 grid gives 147.55886 ppm at $(v,\varphi)=(.2770777777777778,0)$, focus .999414 and displacement estimate .000109108. The score digest is ad5b81a65c150e9fe33af3f64406095729c5ebc48bfc4ca2e9cb24e22c34bf3c. The pressure has concentrated on a meridian again. Discard the candidate. Decreasing these integrated discrepancies alone is insufficient to control the pointwise tensor error.

## Double-grid step acceptance on the full quartic position table

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/c64786b1cc885dd25bf31efb8b19a500017e3105/topics/visible-flex-new-mechanism/scripts/r940_reprice_the_actual_285_control_step_on_the_fine_high_pressure_belt_and_the_whole_cap.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/c64786b1cc885dd25bf31efb8b19a500017e3105/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49308755090](https://github.com/Rogerhu12/math-research-public/actions/runs/49308755090), job 151720270372. Archive 16772265372 SHA-256 ebeedcda1a44a140572f49983cabce32600c867db4a87b55eb0a57ee7bee3afc. The belt-quartic.npz SHA-256 is df77751d84f647ebf1fd4bdf31a02ff75f7e980e79b9d05f66d6dd334d8e3b9c, control digest 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe.

Take the preceding bundle controls with digest 5504bc9d14e5dc92751a91a7300e6e7348ed910c91598b66ca45106f12029c41. Use 106 inner iterations, target 72.2 ppm, regularization .11 and shared slack cost .012. At every iteration add the 960 by 9 by 14 samples of radial cells $72\le k<81$ to the selection pass on the actual accepted surface. Take the largest price of this belt and of a fixed whole 540 by 5 by 8 test. The two prices can exchange order. In particular a step chosen by either price alone can miss the current maximum.

| Step | Whole before | Belt before | Full proposal on whole | Full proposal on belt | Accepted fraction | Combined after |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 74.64934 | 76.48069 | 80.11282 | 78.43329 | .25 | 75.60691 |
| 2 | 75.60691 | 75.55418 | 79.49970 | 77.16846 | .125 | 75.44846 |
| 3 | 75.44846 | 75.24741 | 76.34357 | 75.32858 | .25 | 75.31030 |
| 4 | 75.31030 | 74.85079 | 75.43921 | 74.52164 | .5 | 74.91015 |
| 5 | 74.91015 | 74.40522 | 74.60662 | 74.18860 | .5 | 74.60546 |
| 6 | 74.60546 | 74.22897 | 74.44514 | 73.97410 | .5 | 74.35222 |

The actual displacement field is still one table of 285 by 5649 coefficients. A new whole **1080 by 10 by 16** audit gives **75.12352051 ppm** at $(v,\phi)=(.2408,.63122741280)$. The peak has moved from the former point at $v=.26914444444$. The same audit gives focus .999970621, displacement .000131416, normal variation .00245382, starting radius 1.49322146 and axial gap .89648630. The sampled price against the ordinary middle alone is 122.525868 ppm. The audit digest is 4812f61e963badf148c943f7d0fc55f6f1c03cedfa008495da4a7491cd2c06a1. The new focus value warrants a separate fine check. The sampled free price is below the certified 75.75 ppm of a different motion, but no whole-motion upper bound for this new table follows.

## Whole-octant material witness search on the two actual tables

The [single mirror-orbit identity](../results/R940-one-octant-orbit-certifies-the-entire-three-coordinate-quarter-displacement-for-both-rigid-components.md) makes the best orthogonal registration explicit on the three-mirror motions. Indeed suppose $F_t$ are continuous embedded positions with the same three material involutions acting by the three coordinate reflections, after aligning the frames. If coordinate $j$ of $F_t(p)$ vanishes, injectivity forces $p$ to be fixed by the corresponding involution. That coordinate is then zero through the entire motion. Otherwise its sign is constant. Thus the sign hypothesis for all three products holds at **every** label for any two times $s,t$. With each orbit equally weighted, both the best maximum over proper rigid motions and that over all orthogonal registrations with translation equal $\max_p |F_t(p)-F_s(p)|$. The identity realizes this upper bound, and the eight-point average at a maximizing label supplies the lower bound, also when some points repeat. For the initial diameter, central symmetry likewise gives $D_0=2\max_p|F_0(p)|$.

For the original 72-row motion the final position is obtained by exchanging axes and replacing $\phi$ by $\pi/2-\phi$ at the initial position. Apply the same calculation to the independent 285-row table of the [first full signed matrix run](./R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#the-first-79208-signed-matrices-on-the-free-quartic-controls). Its numerical tests remain conditional on a full embedding check.

[Source](https://github.com/Rogerhu12/math-research-public/blob/3badc89825008c38952e565f424f8a61617ac1c9/topics/visible-flex-new-mechanism/scripts/r940_orbitwise_optimal_orthogonal_registration_at_the_actual_endpoint_exchange_of_the_thick_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/3badc89825008c38952e565f424f8a61617ac1c9/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49320761209](https://github.com/Rogerhu12/math-research-public/actions/runs/49320761209), job 151763067376. The first run 49320501023 stopped at an incorrect check for absence of the old compact terms at time zero. The corrected evaluation uses the original physical position iterator including these terms. The control digests are 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566 and f33abd3f0362c2fa11b5e027233e160a27e2092929ce202cf0a9014941e4c470.

| Angular intervals | Radial samples per cell | Labels | 72-row sampled diameter | 285-row sampled diameter | Orbit norm digest |
|---:|---:|---:|---:|---:|---|
|240|2|49164|2.986421266|2.986422049|7336734923582e636c71c8decf84ec865f040d6a3203d1fbcc089c6a46074162|
|480|4|196248|2.986436493|2.986436946|ca2b2dd2fe787bc536f360a46be450d5db6d57a624fa8ef5fc3a37a8ae794b61|
|960|8|784176|2.986438174|2.986438634|f8166499b6f5cec0e654893a532605c382a3c7a3b86d8d26a6b42037b2cdce08|

All three grids return the same waist-axis maximizing label $(0,0)$ on each table. The maxima are respectively .8964847606390088 and .8964862160412921. Exclude the two small corners where $v<.004$ and $\min(\phi,\pi/2-\phi)<.025$. The remaining sampled maxima on the finest grid are .8963465881 and .8963480397, both at $(.004125,0)$. Each [sixteen-field repair](../results/R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md), including the extra two-cell changes, is outside these corners and moves the initial point less than $10^{-7}$. The final position has the same bound by exchange. The repaired orbit norms therefore change by less than $2\cdot10^{-7}$, with zero change in the corners. No sampled improvement is visible over the known axial witness. The 72-row witness divided by the repaired diameter bound 2.9864602 is about .300183060, compared with .300185274 using the fine sampled diameter. These are sampled extrema, without a continuum upper bound from the grids. The endpoint exchange alone also does not establish positive image distance there. The existing argument near the endpoint selects the simultaneous time for the two displacement tests.

## A second Cartesian spline partition with all 285 rows free

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/ea9038bd8705bfd665e397a98e44c83444c7840d/topics/visible-flex-new-mechanism/scripts/r940_a_second_cartesian_partition_at_the_true_contact_belt_of_the_free_quartic_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/ea9038bd8705bfd665e397a98e44c83444c7840d/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49309784864](https://github.com/Rogerhu12/math-research-public/actions/runs/49309784864), job 151723888000. Archive 16772282598 SHA-256 6907f6c920c91434cfd23bba0617d31d17c2f268751a89ed47aa40cfdd135858. The second-partition.npz SHA-256 is bf376ff6bbe0ee68ebfb6dab1bea04f242ca8c5716fca2e12aaa7aaa53be83b5, control digest 9e89d41510650f51207c1c13811db9e862dcdd1282d12a55bdbd67b13cf0a5bb.

Keep the 285-row bundle table with digest 5504bc9d14e5dc92751a91a7300e6e7348ed910c91598b66ca45106f12029c41 and its entire 40-interval angular partition. Add a separate field with 60 angular intervals, 37 radial knots and 6277 coordinates per row on all 285 controls. The new radial list includes every knot from 70 through 81. The output file is the **added** field. The original table and its pulse terms are still necessary. The new variables include their own exchange constraint at the central time and polar profiles. The first signed data is reevaluated on the actual sum before another proposal.

Use 95 inner iterations, target 72.6 ppm, regularization .15 and slack cost .009. With the two step grids from the preceding experiment the successive accepted fractions are .25, .125, .25, .5, .25, with prices 75.820445, 75.582244, 75.106034, 74.699704, 74.471475 ppm. The independent 1080 by 10 by 16 audit gives 75.18115318 ppm at $(.2971,.77667151714)$, focus .999413331, displacement .000127408, normal change .00246377, radius 1.49322099 and axial gap .89648627. The audit digest is edb60eefa68ed4c927f9977a8dc466292081ec84a8a83c4ce308c6fab950983d. Compared on this same audit grid, this trial has a smaller focus than the single-partition update with a spectral price higher by about .058 ppm. The estimates do not give full-time bounds.

## Nonuniform angular knots on the actual second partition

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/b0242f2c06095ad74bbe70aed0b51878b6d66ea5/topics/visible-flex-new-mechanism/scripts/r940_nonuniform_physical_angular_splines_on_the_alternating_real_quartic_controls.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/b0242f2c06095ad74bbe70aed0b51878b6d66ea5/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49312932879](https://github.com/Rogerhu12/math-research-public/actions/runs/49312932879), job 151735071822. Archive 16775722127 SHA-256 186ebbacd21b453578f7f487554dd2ecb6196b6d64c6ad00e804f520c30a6f07. The nonuniform-angles.npz SHA-256 is 5db1199ba70333e68cc14faff7cd1c793e6ef67cfd25f467f93c6e9278e0aee5, control digest 6a74b354e662dc675265eb918061b1405436c243cf4a51d36149f12b9696c082.

Keep the same fixed bundle controls as for the uniform second field. The added table now has 285 rows of 6134 coefficients. Use the radial knot indices $0,12,19,21,36,50,62,67,70,\ldots,81,86,95,101,102$. The 94 angular intervals come from reflecting the following list by $j\mapsto240-j$ in units of $\pi/480$.
$$
 0,5,10,15,16,18,22,28,31,33,35,37,40,43,46,48,50,52,54,56,58,
$$
$$
 60,62,64,66,68,70,72,74,77,82,87,90,92,94,95,96,97,99,102,104,107,109,111,113,115,117,120.
$$

Each proposal gets 104 iterations, with target 72.8 ppm, regularization .23 and slack cost .01. The accepted fractions .25, .125, .5, .5, .5 give 75.602197, 75.379941, 74.687832, 74.422209 and 74.234634 ppm on the paired whole and belt selection grids. The separate 1080 by 10 by 16 audit finds **75.104529 ppm** at $(.2971,.77667151714)$, the same maximizer as with the uniform second partition. It finds focus .99937247, displacement .000126743, normal change .00246539, radius 1.49322097 and axial gap .89648625. The audit digest is 2e0c4ab3b119868da4a85a3fe14a5a99ec48a8edfd1823758938f43f97200527. The added table and the retained bundle table must be combined in the position derivatives. These prices give a sampled comparison between search spaces, with no continuum conclusion.

## Certified local quartic update around the new maximum at angle cell 96

**Interval bound over these 50 cell pairs.** Apply this change to the [two-grid 285-row motion](#double-grid-step-acceptance-on-the-full-quartic-position-table), digest 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe. Use its actual degree-four physical controls, the signed angular pairing $j,239-j$, and the [two-sided curvature and all-time comparison tests](../results/R940-free-quartic-control-of-every-link-in-the-thick-mirror-motion.md). The entire altered region is
$$
 91\le j<101,\qquad69\le k<74.
$$
These are cells in the initial quadrant and the corresponding paired cells, with all of their mirror copies. On all 50 pairs the new spectral comparison holds below **74.3 ppm**, both focal signs pass at .298672, and the displacement control relative to the uncorrected base is below .000102247. There were 7260 geometric leaves and no unresolved tests. These bounds do not cover the rest of the sphere.

Use the eight [angular products](../results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change) with powers $(1,0),(0,1),(2,0),(3,0),(1,1),(0,2),(1,2),(2,1)$. Here $c=96$, $w=3$ and the middle radial span $k=71$ is $[.230,.242]$. The nonconstant radial polynomials are $2.25(v-.2408)^n/(n\, .006^{n-1})$ there. Extend the two-jets to zero at nodes 69 and 74 by quintic Hermite interpolation. The constant radial mode uses the same extension of value one and zero first and second derivatives. For angular degree $m=0$ weight each of the seven centered cubic cardinal splines by one. For $m>0$ weight the spline at $i$ by $(i-96)^m/(3^{m-1}C_n)$ with $C_0=150$ and $C_n=3$ for $n>0$. The extensions are spatially $C^2$ and vanish with both jets at the outer boundary. They miss the axis markers.

Each of 18 records in chosen.json assigns a side, a true control index $0\le t<284$ and eight integer triples. Multiply by $10^{-10}$ before geometric scaling. Modify that control in every link with $4i\le t\le4i+4$ and in the displacement check. This includes both incidences of every changed interior joint. Row 284 retains its exchange symmetry. The linear program and floating search serve only to propose the integers. The final test constructs all positions anew from the binary64 table and these integers and checks the complete Bernstein and interval systems.

[Source](https://github.com/Rogerhu12/math-research-public/blob/58802b08d579639741171a91ed8e37aec7c9b043/topics/visible-flex-new-mechanism/scripts/r940_restore_the_real_high_belt_contact_by_local_quartic_rows_and_all_three_material_variations.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/58802b08d579639741171a91ed8e37aec7c9b043/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49328964474](https://github.com/Rogerhu12/math-research-public/actions/runs/49328964474), job 151792533725. Archive 16777900005 SHA-256 658d768d6bc801e4236104a49c968d7a24e14e146dacf75febaf8877137ee980. The chosen.json digest is abead0cf93538bc6fc2749b33dccabdaa460aed560691e6b88949c7b977b4cdd and the support.json digest is 8969afe957f1e6a3cf779944835124d09083a4b15ffc1c7cc9723057bdfd5a92.

## Whole-sector check of the first two-grid table

**Interval bound on group one.** Use the unmodified [285-row two-grid table](#double-grid-step-acceptance-on-the-full-quartic-position-table), digest 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe. Keep its compact terms. Use the [all-time verifier for 285 controls](../results/R940-free-quartic-control-of-every-link-in-the-thick-mirror-motion.md#full-coverage) with the new binary64 digest and comparison thresholds. Group one takes $\lfloor j/6\rfloor\equiv1\bmod5$, all 102 radial cells and both paired angular cells with their mirror copies.

[Source](https://github.com/Rogerhu12/math-research-public/blob/b0a51287e9113d24a62af65eec7ab568676fa69c/topics/visible-flex-new-mechanism/scripts/r940_verify_the_two_grid_quartic_updates_across_the_tight_orbit_of_the_new_pressure_point.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/b0a51287e9113d24a62af65eec7ab568676fa69c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49323463761](https://github.com/Rogerhu12/math-research-public/actions/runs/49323463761), job 151772800678. Archive 16782407396 SHA-256 dca30aa2f445abf2375115dfbb9b13bced6f3a9bff6d80b33075944885b4144a. The support.json digest is df4df513157e5ddd6e11267b316068f104407f3edb5b9f6f4b2dd1abb272b148.

Of the 2448 pairs, 2444 pass at 74.75 ppm, two more at 75 and the last two at 75.25. The latter are $(37,50)$ and $(96,71)$. These are verification thresholds, not lower bounds. The real-control check gives both curvature signs at .298672 on 672612 geometric leaves with no unresolved rows and the movement bound .000131106. The separate [18-record change](#certified-local-quartic-update-around-the-new-maximum-at-angle-cell-96) covers $(96,71)$ and replaces *all* tests on its complete support. The other high pair is outside that support. No claim for other groups is made here.

## Enlarged high-resolution belt and the separate focal constraints

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/d7da2b1b215a10328db9e2c04b3f87990a362cb9/topics/visible-flex-new-mechanism/scripts/r940_price_the_real_quartic_control_updates_on_an_extended_fine_band_including_the_new_peak.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/d7da2b1b215a10328db9e2c04b3f87990a362cb9/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49321187953](https://github.com/Rogerhu12/math-research-public/actions/runs/49321187953), job 151764628899. Archive 16781732641 SHA-256 eb52a5225852ac5ad530aaec4bbdd132f370628809f748ddd95e1867c8ab64ce. The extended-belt.npz SHA-256 is a9254fedf996625d879b58072ba33bbbd0a9277d50e4eb77785241f885337ad3, control digest fa157ff7ac968be20340d0e956b7ff44b59facb42bcb5668133463ee7b7c3095.

Continue from the [two-grid 285-row table](#double-grid-step-acceptance-on-the-full-quartic-position-table). The whole selection grid is 720 by 6 by 10. The 1080 by 10 by 16 belt now includes $64\le k<82$, covering the last exposed contact at $k=71$. The whole focal grid has 720 angular intervals, four samples per radial cell and six subdivisions per time link. The shoulder check also uses the denser grid on cells 16 through 24. There are 128 inner iterations per proposal, target 71.5 ppm, regularization .115 and shared slack price .018.

The accepted fractions are .125, .125, .5, 0, 0 and 1. The 1080-grid belt price decreases from 75.123524 to 74.029298 ppm. The larger price on the two grids finishes at 74.808103 ppm. The independent whole 1200 by 12 by 16 audit finds **75.077933 ppm**, focus .99873746, displacement .000129011, normal variation .00253537, initial radius 1.49322084 and axial gap .89648626. Its digest is f0cd1bb1fde66eaa82b903e2f045e0f7afd7c5863023b572653b4365c1abcb6e. The sampled maximizer $(.12190833333,.24478242759)$ is near the maximum of the [independent mixture test](./R940-eight-signed-physical-matrices-and-a-free-metric-in-the-quartic-control-update.md#mixing-both-physical-search-results-before-the-maximum). The enlarged-belt controls constitute a distinct motion from the one under the whole-sector interval tests. Its sampled focus is encouraging but remains unverified outside the grids.

## The second real quartic repair also clears its entire support

**Interval bound.** Start from the same unmodified [two-grid motion](#double-grid-step-acceptance-on-the-full-quartic-position-table). The other exceptional pair of [group one](#whole-sector-check-of-the-first-two-grid-table) is $(37,50)$. Apply the [eight fields with true quarter-link controls](#certified-local-quartic-update-around-the-new-maximum-at-angle-cell-96) using $c=37,w=3$, radial indices $(48,50,51,53)$, middle span $[.121,.1319]$, center .12191 and half width .00545. Use the new seven integer records and the same scale $10^{-10}$. All 50 pairs on $32\le j<42$, $48\le k<53$ pass at **74.3 ppm**. Both curvature signs at .298672 pass on 8765 geometric leaves without an unresolved test. The movement bound on this region is .000047039.

[Source](https://github.com/Rogerhu12/math-research-public/blob/26a4a937b7ac3d5cca7568bb468ca1c2eda8eb23/topics/visible-flex-new-mechanism/scripts/r940_reach_the_second_exposed_contact_at_quartic_belt_cell_37_with_real_compact_fields.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/26a4a937b7ac3d5cca7568bb468ca1c2eda8eb23/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49337468392](https://github.com/Rogerhu12/math-research-public/actions/runs/49337468392), job 151823122568. Archive 16780984662 SHA-256 4675139786e8f1d3655334d316e05261e9fd4fb4a333109ef7b7a42b581a81bc. The chosen.json digest is 36b35a9721df09fb5b6247ffa32d90a80a502f9545266d9f618e8437fcd0ead1 and the support.json digest is 7fa54fdc0a1ba75cbb690eac6e3b3db8002c2f143cbee4b7a4670c17b47fb48e.

The two repaired regions are disjoint, including their opposite angular sides. Thus their 25 records may be applied simultaneously. In group one the first support changes columns $36,\ldots,41$ at five radial indices and the second changes $96,\ldots,100$ at five more. Replace the 55 corresponding old tests, including both pairs above 75 ppm. The other 45 changed pairs lie in group zero. The resulting motion passes at **75 ppm on all 2448 pairs of group one**, with the same .298672 two-sided curvature test. The individual comparisons need only furnish strict local feasibility. The partition-of-unity argument for a single tensor remains available once all groups pass.

## Axis sector and true terminal chords of the two-grid motion

Use [the same real controls as for group one](#whole-sector-check-of-the-first-two-grid-table), before both local changes. Group zero takes all $j$ with $\lfloor j/6\rfloor\equiv0\bmod5$. The 2448 pairs split as 2443 at 74.75 ppm, three further at 75 and two further at 75.15. The .298672 two-sided test passes on 745603 geometric leaves and the movement bound is .000111506. The [two simultaneous local changes](#the-second-real-quartic-repair-also-clears-its-entire-support) replace 45 pairs here and 55 in group one, and all 100 replacements pass at 74.3 ppm. This yields a strict 75.15 ppm comparison throughout both groups. It does not yet cover the other three.

The actual interval values at the initial time and the first shared joint give
$$
 X_0-Y_0>.89648629622149,\qquad X_0-X_1>.00079821520517.
$$
The new local supports miss both axes. Thus on the time-reversed exchanged last link there is a full interval of terminal half-chords for selecting the simultaneous material and image test, exactly as in the [earlier quartic position proof](../results/R940-free-quartic-control-of-every-link-in-the-thick-mirror-motion.md#two-displacements-at-one-time). An upper bound on the entire starting diameter and the geometric test on all remaining groups are still needed.

[Source](https://github.com/Rogerhu12/math-research-public/blob/58b5fe73d2d9c5a0d407324ab9935bdda0a88d4b/topics/visible-flex-new-mechanism/scripts/r940_cover_the_initial_axis_and_every_time_of_the_new_physical_quartic_pressure_field.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/58b5fe73d2d9c5a0d407324ab9935bdda0a88d4b/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49331274076](https://github.com/Rogerhu12/math-research-public/actions/runs/49331274076), job 151800802231. Archive 16784458408 SHA-256 b29611049900367541bb097f76f9f7d091b4338ab3e0532c555f71abcddde73d. The support.json digest is a14677eb822d046c30f2d6faa2e76fd0f74fb11449bee3b1318e5c064c293233.
