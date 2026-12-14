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
