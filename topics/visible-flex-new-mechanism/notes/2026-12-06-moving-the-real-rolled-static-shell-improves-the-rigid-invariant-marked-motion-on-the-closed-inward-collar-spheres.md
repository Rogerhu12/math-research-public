# Enlarging the actual eccentric exterior of the clamped-collar spheres

Run 47604080407, job 145938615346, used the four retained moving handles of run 47603724825. It changed the stationary body around their common circular opening. The outer rolling radius stayed 1.035. The five opening-disk radii were 3.58, 3.70, 3.80, 3.87 and 3.92. Each used three eccentricities chosen to leave opening gaps .014, .045 or .085. This gave 60 distinct combinations. All curved edges on the exterior move to their new actual positions in both copies. The fixed inner rim of this exterior stays in place, so the old material paths from that rim continue to apply.

The run evaluated 48 new full marked configurations. In each, the saved warm weights and a new fit over the actual 15,408 hard material points supplied lower estimates via weighted orthogonal Procrustes. The terminal hard-pair diameter and each initial complete-surface directional bound used the new exterior. The three narrowest coarse shortfalls occurred for one moving handle, with vertical length 1.225, horizontal length .7, final yaw 2.38, axial phase 0 and final height change −.96.

| Exterior radius | Eccentricity | Coarse upper diameter | New marked lower estimate | Lower minus .3 of coarse upper | Terminal diameter Hausdorff lower estimate |
|---|---|---|---|---|---|
| 3.8 | 1.12101541706056 | 9.9011934732 | 2.9646062221 | −.0057518199 | .4565513478 |
| 3.87 | 1.1200154170605603 | 9.9559911464 | 2.9795698267 | −.0072275173 | .4587422530 |
| 3.87 | 1.1600154170605603 | 9.9559911464 | 2.9789918147 | −.0078055292 | .4720101836 |

The largest value of terminal hard chord minus the dilated initial path among 48×48×7 choices remained −.0275144510. Its material indices were (3,0,3), initial path 5.2857104106 and terminal chord 5.2582012982. This checks that particular family of paths, and leaves open shorter paths. The static shell shares its moving annulus with the other two survivors. No original polar boundary operator was solved in this run because the coarse diameter comparison had no positive marked margin.

The physical generator is `scripts/r940_grow_the_stationary_eccentric_shell_towards_the_polar_tip_and_solve_the_closed_bending_equations_after_the_full_hard_checks.py`, blob `6db2436dc16f0455a2f714bec25ab237ffc28d12`. The parameter blob is `03d94ef3efaa34664f6b64974e069957ecacf634`. Artifact `changed-rolled-shells-and-polar-mode-fields` 15969305212, 14952003 bytes, SHA-256 `85a03b400bdf70bcecde1ec8b0fee923143b7168a372f70b62ed128cd2c6902e`, retains the real paired points, active weights and all screen outcomes. Run 47605497468 takes the three specific saved configurations into outward meridian and full-direction enclosures, before using any shared two-ended operator.
