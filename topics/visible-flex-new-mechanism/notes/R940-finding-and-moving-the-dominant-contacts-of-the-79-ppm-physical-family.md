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

The largest local estimate is 77.47957468 ppm at $(v,\phi)=(.27245,.7215845626214056)$, with matching score 77.47957146. The largest discrepancy of upper and witness scores over all retained samples is .01470 ppm. The three entries above 77.25 are on $v=.27245$ with angles between .71994 and .72323. The known all-time lower bound 77.64180913 ppm at $v=.27245$, $480\phi/\pi=110+2/9$ already exceeds this sampled maximum. In particular the count does not locate all true peaks. It suggests testing the reflected meridian derivative around knot 45, since the heavy positive contact at 97.15 reverses to 44.85.

No finite cutoff in this search by itself proves separation or a diameter estimate for a component of the true maximum set. Those hypotheses in the [local change of materials test](../results/R940-a-positive-local-optimum-under-material-changes-needs-a-connected-set-of-expensive-labels.md) require separate analysis.
