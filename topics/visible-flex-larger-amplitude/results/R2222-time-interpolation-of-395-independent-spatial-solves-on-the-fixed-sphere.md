# R2222. Time interpolation of 395 independent spatial solves on the fixed sphere

**Numerical experiment with the fixed R2151 initial map and its induced metric.** Use the same material, waist marker and three time slabs as the physical input. In layer $k=0,1,2$, insert the Lobatto clocks of degrees $(16,24,16)2^k$ on these slabs, with each joint used once. At zero keep the initial map. At every other node independently solve for a physical R2162 field, starting from zero. Use the band normal matrix with the full rim coupling and six weighted steps $p=2,2,3,4,6,9$, each with its quadratic defect correction. The same separate spatial grid (168,112,64,6,.311) reads the following nodal results.

|Shoulder, disk, angular counts|Clocks|Nodal peak ppb|Time of peak|
|---|---:|---:|---:|
|88,58,34|57|.930290|.02106630|
|124,79,46|113|.851672|.45122742|
|164,106,58|225|1.085746|.41193749|

**Between clocks.** Each choice below determines one continuous family of position corrections with the same initial value. First use barycentric polynomial interpolation on each slab. Second, use a global not-a-knot cubic spline $C(t)$. Third, let $x(t)$ be the continuous piecewise linear time-to-node-index function. Starting at $C$, use the local position directions
$$
 \min(1,x)\big(1-((x-j)/5)^2\big)_+^2(Z_j-C).
$$
Perform four positive-ridge solves on the moving design grid (111,71,40,3,.39) using those directions with the actual quadratic Gram matrix recomputed at each step. Including all columns, even those zero at an index boundary, gives exactly the same map. The positive diagonal term and the vanishing factors ensure continuity, including the initial value.

Check all three prescriptions on the same 745 times (513 equidistant, 224 cosine gap points and eight more test phases) and a second material grid (176,127,66,5,.213), with both chart axes and seam rows. The incoming sphere has measured peak 2.611273 ppb. Results in ppb follow.

|Clocks|Slab polynomial|Global cubic|Moving fit|Time of moving-fit peak|
|---:|---:|---:|---:|---:|
|57|56.965055|79.001257|9.005414|.544921875|
|113|1193.154128|1076.928916|11.931995|.6484375|
|225|920.349080|670.556118|6.526991|.648924826|

In particular, the middle polynomial and cubic fail even the one-ppm numerical test. In all nine audits the largest sampled curvature is below 3.010143. The finest moving fit changes position by at most .00001523 at the probes, yet its linearized Gram term peaks at 125.831209 ppb. These are diagnostics on actual positions, without a certified supremum or evidence of convergence to $.01$ ppb. Solving at the requested time itself avoids the amplified interpolation of the independent fields.

[arc.py](../scripts/r2222/arc.py) and [between.py](../scripts/r2222/between.py) print the two programs for the R2162 environment, SECTION 0–19 and 0–15 respectively. [Nodal run](https://github.com/Rogerhu12/math-research-public/actions/runs/48900199797) · [Full interpolation test](https://github.com/Rogerhu12/math-research-public/actions/runs/48907458757). The input archives and member hashes are in the second program. Its output ZIP identifiers and SHA-256 follow.

```
Circle 0 16587770364 0ffe33cad5fd48c855a448596ee38583678fd84088b357286c14412c6b768d58
Circle 1 16586144966 19088a621ed7ea8306abf3163ae35841e4fe528202d166f2337ff0c1678f4cd9
Circle 2 16588095130 5e6b8cbbec02921a41e88c9bd48a6d6c78fe13a42a3926cab266c4ace0fef3d7
Circle 3 16586389808 c31c186f2533f4932e7f735420cf999739ff361eb440c6457d64aa3289e8c3f2
Circle 4 16586994406 ddb9e28350a4fd121592848d4cbf3eb9f80be00a8109fd888556cc74007241fd
Circle 5 16587726119 740022067a3aee765e56a5f8b36e1ae05cd45dcaf4a81d3d259248858c3f432f
Circle 6 16586674177 bdd02401366879774d39fa6e90f3b4a4e5fa073de6911b2bfaa4667f2e4723a5
Circle 7 16587800269 5d1547bee0ebfa36b9f7a8138aa1d87f5261e32db8e1a728d7154553b4b8252c
Circle 8 16586334959 2cb8aa6c21cccad0333b19799fb3ed969f8a0f473387377c1197e3b543d10dfc
Circle 9 16587601339 e98b6309ab29a57e393ecfaa0a15b7e9bd422aee2c219f210bc17682902cd0b8
Circle 10 16587301309 001551a44c432ab32f3e10ae3d17b17496271809ff2954994262f5a3bf34f345
Circle 11 16588090487 6fe42ae37deff12ca865189252de8267b03cd43cf200955ebfa46a8a423ed7fb
Circle 12 16586414867 a4e0376ff5887e0d9cf44e95cb7d62ff3d54ff0eb62e270a6b237053caf89b6c
Circle 13 16586689680 a65ee0a04c90afeb904c613d2e8fb5fc3eb7634e493d2395f06a37aadb7183c2
Circle 14 16587150681 aae285cda0d4233dc6e47ab0c1dd90de0351f6122e5d6c28a31ebedcda030a82
Circle 15 16587225774 bde652bc32045cfc62cf8adc9a34c9d32ff9ea39d4b1d47b8e784a4a2aea20f8
```
