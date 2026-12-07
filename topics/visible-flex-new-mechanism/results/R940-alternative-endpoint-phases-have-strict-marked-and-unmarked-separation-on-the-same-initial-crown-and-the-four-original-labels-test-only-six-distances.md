# Shorter terminal phases pass the original four-label screen on the same crown

For the fixed initial crown at $\lambda_*=261125/262144$, the old terminal phase $\lambda=.02$ is impossible. The same initial metric has different material-distance tests at $\lambda=.4$ and $.5$. The true terminal far chord at these phases is between $11.472761$ and $11.472764$, and between $10.807406$ and $10.807409$, respectively. The far pair alone forces marked displacement exceeding $3.521380$ and $3.188702$ after arbitrary rigid alignment. Both exceed $.3D_0$ for the known $D_0<9.978000001$. A potential closed completion at those phases also has an unmarked rigid Hausdorff distance greater than $.747380$ and $.414702$, respectively. The six distances of the four old marks do not test the other hard labels.

## Exact mark formulas

Write $A,Z$ for the horizontal and vertical primitives at $E=2.35$, $C,W$ for the corresponding values at $\mathrm{CUT}=2.42$, and set
$$
h=\lambda\tanh(.99E),\qquad c=\sqrt{1-h^2},\qquad
\eta=cC+hW+1.55,\qquad x=\eta-hZ,\quad a=cA,\quad b=hA .
$$
The far and near material pairs have terminal spans $2(x+a)$ and $2(x-a)$, with the other distances equal to either $2\sqrt{x^2+b^2}$ or $2\sqrt{a^2+b^2}$. The far pair has initial span about $4.42999949$. For any Euclidean isometry $Q$, two labeled points whose distance changes from $S_0$ to $S_t$ have maximum pointwise mismatch at least $|S_t-S_0|/2$. Similarly, any pair with final span $S_t$ gives the image distance bound $(S_t-D_0)/2$ under any rigid alignment, by the diameter inequality for Hausdorff distance.

| $\lambda$ | Far span lower | Far span upper | Marked lower | Unmarked lower |
|---:|---:|---:|---:|---:|
| .30 | 11.985636 | 11.985640 | 3.777817 | 1.003817 |
| .40 | 11.472761 | 11.472764 | 3.521380 | .747380 |
| .50 | 10.807406 | 10.807409 | 3.188702 | .414702 |
| .54 | 10.497260 | 10.497263 | 3.033629 | .259629 |

All $128$ parameter cells covering $.24\le\lambda\le.54$ give a uniform marked bound $>3.029339$ and a uniform image bound $>.255339$. The new terminal span stays below $12.225678$ on this whole interval. On $.02\le\lambda\le.22$, a separate $128$-cell cover puts that same span above $12.286428$, so the [verified initial crossing](R940-a-verified-71-chord-crossing-of-the-new-initial-crown-is-too-short-for-the-original-terminal-marked-pair.md) excludes every phase of that latter interval, even with the shared one-part-per-million tolerance. The horizontal primitive decreases and the vertical primitive increases in $\lambda$ under their defining integrals. This permits directed range evaluation from the two endpoints of each short parameter cell. The north–south near-pair distance is also at most $3.24$ over the full family because its excess over $3.10$ is twice the projection of a unit-speed $\mathrm{CUT}-E=.07$ arc onto a fixed unit vector.

At $.40$ and $.50$, the six chord upper bounds in label order $(01,02,03,12,13,23)$ are respectively $(4.475423,11.472764,7.563145,7.563145,3.240002,4.475423)$ and $(4.342054,10.807409,7.339580,7.339580,3.240002,4.342054)$. Each is below the previously reported corresponding upper path estimate of the original four-label graph. This comparison states exactly what that screen detects. Stronger tests with more labels on the same closed body can exclude these phases independently.

## A lower distance from the two exits of the original wall

There is also a lower bound on the intrinsic distance between the two original far marks. Before the relative smoothing, the surface between heights $-b(l)$ and $b(l)$ is the genuine cylindrical wall with intrinsic metric $dl^2+dy^2$. A route that stays on the wall has length at least its circular material arclength difference. Otherwise consider its first and last contacts with the wall's two boundary circles. For any corresponding arclengths $l_1,l_2$, a lower bound for this route is
$$
\sqrt{\delta(l_P,l_1)^2+b(l_1)^2}
+\big|(C(l_1),b(l_1))-(C(l_2),b(l_2))\big|
+\sqrt{\delta(l_Q,l_2)^2+b(l_2)^2}.
$$
Here $\delta$ is the shortest material distance on the arclength circle. Opposite signs of the two exit heights can only increase the middle Euclidean distance. The formula remains valid for repeated contacts and cap crossings. It uses no globally shortest-path solver.

The finest directed enclosure checked $2224^2=4946176$ ordered material cell pairs, including intersections with all original meridian junctions. Lower and upper Cartesian vertex boxes are rounded to integer millionths; the square-root lower bounds are checked by exact integer square comparisons. Every route on the raw surface has length at least $9.794818$. The normal projection of the new smoothed surface to the raw surface changes lengths by at most the factor $1/(1-\delta_0/.997)$, where $\delta_0\le2\cdot10^{-18}$ is the established surface distance and the raw surface reach exceeds $.997$. Both marks remain fixed. Hence every true initial smoothed route has length $>9.794817$. This does not decide the intrinsic distance at the more demanding spans in the table. For the much shorter far chord around $\lambda=.80$ there is ample room in this particular two-point test.

## Reproduction

[Interval and wall-exit source](../scripts/r940_enclose_the_alternative_terminal_marked_chord_and_test_all_first_and_last_wall_exits_of_the_original_crown.py), [input](../computations/r940-certified-marked-amplitude-at-three-shorter-terminal-phases-of-the-same-crown.json), [run 47732887989](https://github.com/Rogerhu12/math-research-public/actions/runs/47732887989). Source blob cb746cacf504356d1b3fc1d495cafc441d792ce9, job 146346092288. Artifact 16022327011 has 41741 bytes and SHA-256 1702f342b06485213fec59bff32995ff84012ef617beb9152e6d765f8531a338. It retains the individual fixed-phase enclosure, all parameter-cell marked prices and the three levels of the two-exit bound.