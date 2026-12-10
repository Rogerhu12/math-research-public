# Unequal incoming sectors and joint control of the interaction

These are numerical experiments at fixed physical scale, related to [R1677](../results/R1677-unequal-sectors-at-one-aperture-and-the-cost-of-radial-drift.md). As in [the preceding experiment](2026-12-10-r1674-steered-fans-and-unit-speed.md), integrate both ordinary and characteristic coordinates, then develop the position and full frame and compare the two paths around the mesh. The trial value of the tube radius is $.2505$. Use [the selector](../scripts/r1677-select.py) with the unchanged [base program](../scripts/r1674-continue.cpp) in the same folder. From the topic directory the two choices are 1 and 2.

```bash
python3 scripts/r1677-select.py 1 > four.cpp
g++ -std=c++17 -O3 -o four four.cpp
./four | tee four.txt
sha256sum four.cpp four.txt
```

| trial | native run | random seed | SHA-256 of four.txt |
|---|---|---|---|
| 1 | 48665859327 | 711877913 | `5729c0d7328a733563fa58f822d6b0bb18ff62ce1483717f8042e38c075339e2` |
| 2 | 48673525701 | 16237231 | `b04061d0da8a3b4b9367d05612ebe46836f70dc685aacc5c99d3832079da9c0a` |

The inputs are fixed by the selected source. The final three meshes in each run keep the chosen parameters unchanged after the search. Numbers below are sampled values. The radial and angular paths still disagree. No claim about the exact existence, reach or convergence of these inputs is made.

## Joint variation with a straight separator

The first trial keeps the zero control. It varies the cubic Hermite entrance profile, the switch angle and the subsequent curvature function together, including the fixed matching derivative at that angle. The objective penalizes inadequate height, late entry, inadequate final radial speed, curvature and loss of clearance of the interior ball from the backing. The final characteristic extension has length $.39$ in $X$.

On the $2688$ mesh the measurement is at $v=.4016385449$, $r=.7844900035$, $p=.5900788496$. The low point has depth $.2510070235$ and $N_z=.1496257073$. This time the accumulated maximum principal curvature at $v=.4455945$, $p=1.023302212$ is $3.988005703$, below $1/.2505$. It remains at that value on the reported row $v=.4692144952$, $p=1.259744352$.

| $N$ | terminal depth | maximum absolute curvature to the end | path difference in position | path difference in frame |
|---|---|---|---|---|
| 672 | .33228436 | 3.99417 | .000759 | .001453 |
| 1344 | .33228495 | 3.99671 | .000378 | .000720 |
| 2688 | .33228510 | 4.02685 | .000199 | .000382 |

At the last row $v=.4831582785$, $p=1.395794682$, the curvature test has failed. On the finest mesh the maximum occurs near $v=.47896$ away from the median. The sparse chord comparisons do not detect this failure. Even a successful initial crossing of unit radial speed would leave the global straight-ray obstructions in force.

## Two different mirror sectors

The second trial starts at the selected parameters of trial 1 and changes the glancing control and metric together. It treats the interval between the two mirrors as the fundamental domain, with the $7$ steering coefficients at the same interior knots as in R1674. The two characteristic problems after first contact now have distinct incoming data. For each of them apply its own mirror. Four sectors are recovered by reflection, including rotation by $\pi$ without changing height. The former quarter-turn with height reversal is no longer imposed. The new objective uses the actual two-mirror stroke, the vertical component of the meridian at the central material angle, and the two radial coordinates. Only the marker, clearance, curvature, path and sampled chord fields have the indicated geometric meaning here. The legacy linear extrapolation in the control row has lost its symmetry interpretation.

The measurement at $v=.4072061094$ on the $2688$ mesh gives $A=.7302738001$, $B=.7207598914$, $z_+=.2527482999$, $z_-=-.2490979681$. At angle zero the meridian has moved to $(.59294629,.00030104,.01049858)$ with $E_z=.02930443$. The former straight separator is gone.

| $N$ | $W$ at the measurement | maximum absolute curvature to the end | path difference in position | path difference in frame |
|---|---|---|---|---|
| 672 | .50193727 | 3.97812 | .000881 | .001163 |
| 1344 | .50193661 | 3.97819 | .000506 | .000822 |
| 2688 | .50193644 | 3.97837 | .000236 | .000419 |

On the finest grid $p=1.00708$ at $v=.44521657$. At the terminal latitude $v=.45858693$, $p=1.14154$ and $r=.82761736$. With the same four distance cutoffs the sampled active chord radii were at least $.25187$ and the exterior comparisons at least $.25055$. These samples use circular bends without the small endpoint smoothing. The interior-ball clearance diagnostic checks a cylindrical or circular wall, and the angle-zero extrapolation does not check the whole angular range.

At this final latitude the two median heights are $.30406571$ and $-.30030132$, with vertical meridian components $.99572074$ and $-.99989216$. At angle zero the position and normal are approximately
$$
 P=(.54158935,.00040195,.01206042),\qquad N=(.01960704,.84594967,.53290216).
$$
The discrepancy in relative angular edge length still reaches $.000538$. The measured annulus has no attached cap. In particular the success of the sampled curvature and chord inequalities through this crossing leaves a separate global continuation problem.
