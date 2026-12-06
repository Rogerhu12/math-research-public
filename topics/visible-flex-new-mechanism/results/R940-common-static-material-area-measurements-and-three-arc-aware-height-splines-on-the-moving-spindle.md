# Common material area quadrature and three arc-aware height splines on the spindle

The common initial surface has certified diameter in $(3.55801837,3.56055]$. Its positive-time free annulus can be evaluated on the original cylinder after removing the subsequent positive material registrations. The physical fields, including the true cap change and all compact shape corrections, retain their original order. At 104 independent points distributed among anchors 1, 3, 5 and 8, this evaluation composed back with the material map matched the stored position, both tangent columns, normal and oriented area. The maximum difference was $4.22\times10^{-15}$. These measurements use the continuous physical family recorded in [the two-spline result](R940-two-actual-spindle-height-splines-on-a-measured-area-level-and-three-short-chords-of-the-physical-surface.md).

## Area at the same static nodes

For two first fundamental forms $G_t,G_0$, the difference of the square roots of their determinants was evaluated as the determinant difference divided by their sum of square roots. Shared hard-disk contributions cancel. Each entry is the absolute signed difference $A_t-A_0$ for one annulus. Reflection doubles this number on the complete closed sphere.

| Anchor | 6,912 nodes | 20,800 independent nodes | Additional height coefficient giving zero on the finer rule |
|---|---:|---:|---:|
| 3 | −0.000718556423 | −0.000722245214 | +0.000598511551 |
| 5 | −0.001255763806 | −0.001147872363 | +0.000934736506 |
| 8 | +0.001216417009 | +0.001145588245 | −0.000919762439 |

The respective initial annulus quadratures were 12.8994786741 and 12.9062981962. The extra coefficient multiplies a compact physical speed on the height interval $[.25,.67]$. Its exact area factor at a point with unit normal $N$ is $\sqrt{N_z^2+(1+cB)^2(1-N_z^2)}$. These quadratures and their scalar zeros are numerical. The previously enforced average of two moving-grid rules leaves a measurable mismatch on the independent static grid. Run 47609864652, job 145956827407, took 861.170578 seconds including imports. Artifact 15971730898 has 2,880,640 bytes and SHA-256 `bc28a9469fd7474d818f942007929a54d68e654d4bb581ad0d4f6eca292db6a4`. It retains the weights, original area, true positive-time normal height component, height and area difference at every point of both rules.

## Arc-aware positive height changes

Run 47610013367, job 145957300016, used the actual 961-point material arcs, both orders of saved far ball pairs and the normalized signed short chord. At each trial it restored the root of one measured area constraint and tested eight full material layouts, their closed triangle meshes, the closed spectra and the physical normal clouds. One new finite step at anchor 5 and five at anchor 8 passed. The following statistics use the accepted positive speeds. The finest new material registration at anchor 8 is retained throughout.

| Anchor | Previous arc peak | Accepted arc peak | Largest sampled reciprocal short radius | Largest curvature on eight original grids | Minimum speed lower bound | Upper-cap translation |
|---|---:|---:|---:|---:|---:|---:|
| 5 | 2.866467 | 2.860966 | 2.839169 | 2.827276 | 0.9717899 | −0.002122986 |
| 8 | 3.033471 | 2.894275 | 2.839155 | 2.816715 | 0.9345816 | −0.002663173 |

The complete signed local curvature requirement is at most $10/D_0 < 2.8106$. Each arc still contains points beyond it. At anchor 8 the two far normal-ball searches gave margins below zero. Short chords still exceed the required reciprocal radius. At anchor 5 the far searches also retain positive deficits around $1.4\times10^{-5}$. The largest closed-spectral test ratios were 1.0078145 and 1.0231356. The finest stored material Gram peaks were 0.4230460 and 0.6195695. A global one-ppm comparison remains open. Artifact 15971254498 has 327,107,957 bytes, SHA-256 `de77159f7d6eaca2f8d2d18947669dda268c5093e394f8334f937b32375c9b9e`. It includes the six newly accepted controls, the final physical world and closed-mesh fields and both ordered chord searches. Scientific time was 648.940306 seconds and outer time 649.812134 seconds.

## A two-dimensional check of the inherited physical groups

Starting at the two adverse arc points, four shifted rectangular grids in the actual material tangent scales supply 3,694 new genuine points per anchor. The earlier material source and 60 saved arc points were restored with two-jet errors below $9.60\times10^{-14}$. On the complete local domain, the absolute curvature maximum at anchor 3 reached 4.058845. At anchor 8, after the new fifth height step, the two-dimensional check reached 3.034603. The final one-dimensional arc misses both values.

Reducing selected original spatial groups gave local candidates with peaks 3.002249 and 2.268276. Their fourth shifted layouts gave 2.944406 and 2.264548. These are whole-neighborhood measurements for proposed fields. Their use in the full moving spindle requires the independent curvature, area, metric and rolling-ball comparisons on the other layouts and hard pieces. Run 47613386453, job 145967942209, took 49.735700 seconds including imports. It saved the original physical source fields before optimization. Artifact 15972830627 has 7,854,697 bytes, SHA-256 `319e9a44c4e0d8b9c35e0ef1a8796cddf2bb039d920a2482cc0815f8288ce3dd`. The earlier HiGHS proposal in run 47610821659 ended with solver status 15 and supplied no accepted coefficients.

## Independent area transfer after the accepted physical speeds

The complete positive-speed family now uses the three registered splines at anchors 3, 5 and 8. Its physical adapter is `faf34b907505c8c03460f45c137f073c4aeb915c` and its complete input is `3ee06c208c5880c623b6e6cc03e6f8b7b850bea8`. Given the old height, the unique original height follows by inverting the old positive clock. If $v$ is the ratio of the new speed to the old speed there and $\mu$ is the old normal's vertical component, the new area multiplier is $a=\sqrt{\mu^2+v^2(1-\mu^2)}$. The new vertical component is $\mu/a$. Thus the previous static quadratures can be transported without reevaluating an annular surface point. The actual two heights, both 961-point arc extrema, the rigid displacement of each full polar disk, and the fixed lower hard points were checked.

| Anchor | New coarse area difference | New fine area difference | Coefficient balancing both rules | Remaining coarse and fine differences |
|---|---:|---:|---:|---:|
| 5 | −0.001225926146 | −0.000932543396 | +0.000878608912 | −0.000146671, +0.000146671 |
| 8 | +0.001210245604 | +0.001132273546 | −0.000941057673 | +0.000038963, −0.000038963 |

These additional balancing coefficients are uncommitted numerical proposals. The discrepancy between the two static rules is already larger than one ppm of the annulus area. Run 47613587018, job 145968562378, took 16.208879 seconds including imports, with zero new annular points. Artifact 15972093053 has 2,897,400 bytes and SHA-256 `15bbea2b0ee422a0a0e74d7606666f32717424e02bfb22a1791cd56353ce48e5`. It retains the full updated arc jets and both transformed static rules.
