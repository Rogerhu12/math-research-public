# Sixteen physical bridges with prescribed mode-two endpoint data

The [four earlier physical joins](2026-12-10-r1566-four-physical-two-five-joins.md) motivated paying the amplitude as well as the line of a primary field. The present inputs keep that same unscaled middle with both real modes but replace the actual terminal profiles and the actual intervening radial graph. They are independent of the four original log-interpolated tails excluded in [R1569](../results/R1569-curvature-and-the-initial-diameter-exclude-four-installed-terminal-metrics.md).

The physical inputs are the four tuples in [physical_primary_phase.py](../scripts/r1511-explicit-outer/physical_primary_phase.py). With $y=\log r$, $m=j^2$, and $\omega=\sqrt{m(m-1)}$, introduce the nonzero Cauchy vector $(f,(f_y-mf)/\omega)=A(\cos\theta,\sin\theta)$. On a descending phase interval put $u=\theta_0-\theta$. For a scalar function $g$ constrained by $1+g\sin\theta\cos\theta>0$, the actual radial clock, slope and amplitude obey
$$
 y_u=(1+g\sin\theta\cos\theta)/\omega,\quad
 (\log w)_u=(1-2m)y_u-g,\quad
 (\log A)_u=m y_u+g\sin^2\theta .
$$
Thus the target radial width $L$, slope ratio $w_1/w_0$ and primary amplitude ratio $A_1/A_0$ are three linear moment conditions on $g$. The mode-2 phase was specified at each end modulo a half-turn, with two half-turn choices per word. Terminal transitions use the smooth selector on $\nu=w/\sqrt{1+w^2}$; they carry a different physical curvature field from log interpolation. Two actual modes $j=2,5$ were used for the terminal line at depth/stations-per-leg $24/36,48/72,64/96$. The normalized mode-2 terminal jet allowances were $4$ and $14$, with mode-5 allowance $8$. Each seed used thirty degree-four gated splines and retained the actual open endpoint germs; the linear programs enforced the literal three moments, the sampled log-slope bound $90$, $0.008\le y_u\le32$, the slope interval $[.001,2]$ and coefficient bounds in the source.

| Terminal word | Allowance 4, zero extra half-turn | Allowance 4, one extra half-turn | Allowance 14, zero extra half-turn | Allowance 14, one extra half-turn |
|---|---|---|---|---|
| 0 | status 2 | status 2 | status 2 | status 2 |
| 1 | status 2 | status 2 | status 2 | status 2 |
| 2 | status 2 | status 2 | status 2 | status 2 |
| 3 | status 2 | status 2 | status 2 | status 2 |

All sixteen original linear programs ended with HiGHS infeasibility in their fixed, finite representation. All sixteen have null domain exceptions. The conditional mode-5 fits, independent fine chart, finite bridge and first-cell checks received zero feasible seeds; consequently there are no realized shapes from those stages. Infeasibility of these particular constrained linear programs gives no uniform exclusion for other angular clocks or radial geometries.

Original native run 48504112614, job 149005486533, completed the entire conditional budget, with the three governing files read after the actual pull of 2026-12-10T08:23:26.183610841Z at 53e872cf2ddfa17b861ae552b4a61df40bcebc28. All three diffs were empty. Workflow trigger 90cccf524f5a8825ef2ba029e75a39cee138bc00 consumed the exact 13837-byte literal 95c8ddfc01d4e790760f06c6f4b50ab752fdf494 from source commit 77f5cb0ac0e22497faa0aeeff316008a5c3f1f58. The workflow checks the three existing main-program parent blobs a7f68a922f2f48c17cabc6bfd361a9cfbfd1bc7c, 7a2f723189fb57c4bde31957d7a3fdb306a22611 and 0a70e12a293c8ae62aef4a8cd343c671a1e160f9 before running. Artifact 16381063670, 1250 B, SHA256 c3b856d0098436a94b3fc0fdfba6d8698e786fb12df6372a1970d1b5e21062b6, retains the sixteen complete original records with the cuts, jet norms, moments and phases. The prior four tail experiments and their independently retained arrays remain recorded at R1563.
