# R3456. A strict descent through the knot-187 contact

In R3436 change only the knot-187 weight of the R3420 field to $1/4$ before scaling. This remains within the verified middle layer and weight interval. [Run 49183305937](https://github.com/Rogerhu12/math-research-public/actions/runs/49183305937) repeats R3420 through $x_9$ on intervals 186 and 187, with unscaled prices below $.976395,.936923$ ppb. Keep the old prices off this support, retaining crossing strips there. Repeat the R3436 signed refinement at 340 conflicts, then [78 targeted comparisons](https://github.com/Rogerhu12/math-research-public/actions/runs/49188548272) with 129-term harmonic dots accumulated in blocks of eight. The new exterior increments give $<1.019783394$.

Keep the half reduction on interval 31. [Run 49184362600](https://github.com/Rogerhu12/math-research-public/actions/runs/49184362600) rechecks 294 strips and [run 49188548333](https://github.com/Rogerhu12/math-research-public/actions/runs/49188548333) rechecks 33, always retaining the lesser valid price for each sign. In the R3368 comparison use sixteen time-angle cells, then 32 grouped in pairs. Use one time cell per active brick with at most four radial and six angular cells, so the same second derivative charge applies. For the 33 strips take reference $1.019$ and orders $32,\min(2d+12,80),48$ reproducing $12,2d,28$. For the two short-sum runs, an eight-term dot costs below $9\cdot10^{-16}$ times absolute coefficient mass. Rounding the trigonometric entries, adding 17 blocks in extended precision and converting back still fit $1.9\cdot10^{-15}$.

Use the first sixteen numerators from the last run over $2^{55}$ at $u_j=(1-\cos(j\pi/16))/2$, $0\le j<16$. Their largest charge is below $1.022117899$. Replace its final zero at knot 32 by the exterior numerator $-198210$. The final upper pair $(1.013679,1.024995)$ then costs below $1.0195$ there. Affine interpolation of squared-scale increments in $u$ suffices by the separate sign bounds. Use R3436 on intervals 9–30 with the new first numerator of interval 31. On interval 30 the fully reduced comparison costs below $1.3$ since the increment costs below $.025$ ppb. Put $d=1-u$ and $w=u^{2^{20}}$. By Markov the fully reduced directional slope is at most $288(1.3)<380$. With the R3436 variance and scale costs the ramp excess over $1.022117900$ is at most
$$
380dw-(1-w)(1.022117900-.970001-.0125w).
$$
For $d\le .00003$ this is nonpositive by $1-w\ge\min(2^{20}d,1)/2$. Thereafter the first term is below $10^{-10}$.

Thus the global maximum is below $1.022117901$. It exceeds $1.0140584$ at knot 32, shoulder strip 8, radial node 15 of order 42, angle $55\pi/768$ by the R3412 node test in the second run.

Reach and endpoint witnesses persist. Interpolate from R3436 as there. Before scaling the sole differential change costs at most $178/4$ in nanounits. The coefficient of $s(1-s)$ in the R3368 comparison is below $(1+6\cdot10^{-9})(178/4)^2/10^9+12\cdot10^{-9}\cdot16<.0000022$ ppb. By R3436's witness the actual maximum falls by more than $.0000811s$ ppb for $0<s\le1$.

SHA-256 in run order for `closed-contact.json`, `revised-outer.json` twice, `sixteen-prices.json` and `reduced-join.json`

* `43845b4138a32c2c48db311b11c3acea111a4331cadf58d00b41e56d17120d06`
* `60b123775d7134e45d3e2147e3fcedf90cb7c3d0695229c2f5bffc008208d1a9`
* `6aab2919b1bac827d3e50c4b62dcabc9d3fef1da2730da8a17ee54d80f4c2a4e`
* `773e35439a7154a5511483352ed2ef8bc8774897a808c6feb833ac0102f6d3c6`
* `b324085273f4fe375801b35d20540fb911f363ce102369b78c0bbfaf3211e09a`
