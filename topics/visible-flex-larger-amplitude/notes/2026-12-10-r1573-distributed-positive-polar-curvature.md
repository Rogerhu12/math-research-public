# Width and curvature in 24 real polar connections to the fixed finite core

The [positive-cap proof](../results/R1573-a-positive-polar-cap-matches-both-physical-lines-of-the-Hermite-core.md) gives exact two-mode transmission after a thin smooth jump. A separate native calculation distributes the meridional curvature over a positive, finite-width cap with the same cut, radial scale, two unscaled physical heights and Cauchy slopes. Its complete literal is [finite_core_distributed_positive_pole.py](../scripts/r1511-explicit-outer/finite_core_distributed_positive_pole.py), 8401 B, Git blob 173dac663a08924c17ab1776f842ae3d33d32bff. Source commit 0f869705d4ea7d7496d313aafc33e7600b0b5659 and workflow trigger aff0185b63b2cce4912d450fa60006e34c7f4bd2 reconstruct its parents from the retained R1563, R1566 and R1569 modules. The two rational checks used [the mode-line enclosure](../scripts/r1511-explicit-outer/finite_core_positive_pole.py), 3971 B, df0e74e9cdaca16c7a64933bce3eef5cc64f419e, and [the independent physical scale enclosure](../scripts/r1511-explicit-outer/finite_core_positive_pole_scale.py), 1542 B, 472b7008d69fac8a020dc56fe0b7bac75a2e507e. Their separate original runs and directed outputs appear in the proof.

The density is the true tilt derivative in scaled radius. The pole is genuinely parabolic on an open disk and the outer density agrees on a positive collar with the extended Hermite core. Normalized nonnegative gated cubics distribute the intervening tilt increment. The number of coefficients, polar slope choice and curvature allowance vary. Every seed LP and subsequent fit ran to its declared natural stopping condition (at most 90 SLSQP iterations). Each returned field was reconstructed on a separate 2401-station grid at the exact two boundary heights. Full actual first fields at eight amplitude/weight combinations plus the separate pole jets were evaluated by the retained physical producer. Approximate derivative mismatch at the cut remains a real geometric seam.

| Cubics | Pole factor | Curvature allowance | Steps | Independent slope discrepancy, mode 2 | Mode 5 | Reference curvature |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 0.04 | 4 | 12 | -0.30051056 | 0.07617248 | 2.857083 |
| 7 | 0.04 | 8 | 12 | -0.30051054 | 0.07617255 | 2.857083 |
| 7 | 0.04 | 24 | 12 | -0.30051054 | 0.07617255 | 2.857083 |
| 7 | 0.04 | 120 | 12 | -0.30051054 | 0.07617255 | 2.857083 |
| 7 | 0.35 | 4 | 12 | -0.30324109 | 0.07701180 | 2.806787 |
| 7 | 0.35 | 8 | 12 | -0.30324108 | 0.07701186 | 2.806787 |
| 7 | 0.35 | 24 | 12 | -0.30324108 | 0.07701186 | 2.806787 |
| 7 | 0.35 | 120 | 12 | -0.30324108 | 0.07701186 | 2.806787 |
| 13 | 0.04 | 4 | 14 | -0.19420034 | 0.04128518 | 4.003634 |
| 13 | 0.04 | 8 | 14 | -0.13163662 | 0.04977413 | 5.818488 |
| 13 | 0.04 | 24 | 14 | -0.13163662 | 0.04977413 | 5.818488 |
| 13 | 0.04 | 120 | 14 | -0.13163662 | 0.04977413 | 5.818488 |
| 13 | 0.35 | 4 | 13 | -0.19599596 | 0.04173447 | 4.003672 |
| 13 | 0.35 | 8 | 14 | -0.13454388 | 0.05107878 | 5.740938 |
| 13 | 0.35 | 24 | 14 | -0.13454388 | 0.05107878 | 5.740938 |
| 13 | 0.35 | 120 | 14 | -0.13454388 | 0.05107878 | 5.740938 |
| 21 | 0.04 | 4 | 17 | -0.16806189 | 0.05052362 | 4.003760 |
| 21 | 0.04 | 8 | 16 | -0.08250672 | 0.02706481 | 8.013184 |
| 21 | 0.04 | 24 | 20 | -0.06285253 | 0.02020409 | 11.085844 |
| 21 | 0.04 | 120 | 20 | -0.06285253 | 0.02020409 | 11.085844 |
| 21 | 0.35 | 4 | 16 | -0.16957735 | 0.05108379 | 4.003758 |
| 21 | 0.35 | 8 | 14 | -0.08573502 | 0.02811042 | 8.019268 |
| 21 | 0.35 | 24 | 18 | -0.06741603 | 0.02179657 | 10.849281 |
| 21 | 0.35 | 120 | 18 | -0.06741603 | 0.02179657 | 10.849281 |

Some independent curvature maxima lie slightly above the training constraints. No word solved both actual lines within tolerance. The complete twenty-four outcomes in the table remain attached to this fixed core. In particular the entries labelled 4 are finite diagnostics of the reference-curvature obstruction, independent of its proof. At the best mode-line discrepancy the actual projected mode-2 and mode-5 slopes still differ by about .06285 and .0202. Full finite-amplitude curvature, Gram, explicit physical modes and independent normalizations are retained in native artifact 16385666249, 1626388 B, SHA256 d6043f5bb4e8cefde41514d925e1d45824a5e67773d3f710d6645da35c158dc2. Run 48510057529/job 149025732471, actual pull 2026-12-10T09:00:24.282775064Z at 09611e023a599e1bec694642aa3dd982219cc212, read all three unchanged governing files. The numerical budgets used the original input before the smaller-curvature obstruction was added. The complete fitted arrays are present in that artifact.
