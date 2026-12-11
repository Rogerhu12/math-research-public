# Three physical analytic ovals and two unused times fitted to one meridional tensor

The [script](../scripts/r940_jointly_bend_the_twentieth_power_oval_at_fixed_perimeter_and_with_one_shared_meridional_metric.py) and [parameters](../computations/20261211-the-moving-twentieth-power-oval-and-its-mirrored-polar-graph.json) for run 48704292430 use the north free coefficients from the [spatial oval](./2026-12-11-the-actual-horizontal-curvature-of-the-swept-oval-and-the-signed-caps.md) as a starting vector only. Input SHA-256 7312298929cdb2647b5c3280ec3e0fa6ec823ce52e48b3c926302f5c5242049d. Here the [moving analytic ovals](../results/R940-an-analytic-moving-oval-with-fixed-perimeter-has-a-uniform-hyperbolic-belt-and-actual-reach-including-the-edges.md) have the same prescribed axes at all times, and all seam heights are zero. Replace the entire position, frame, second jet and clock. With $\rho(a)=\sum_j c_j e^{ija}$ the complex coordinate of the centered new curve is
$$
 \sum_j\frac{c_j}{j+1}e^{i(j+1)a}.
$$
Invert the integrated arclength at every sampled angular label. The full regular disk has the required position and first and second transverse derivatives at the opening. This trial uses those derivatives alone. It does not retain the fixed-width hyperbolic continuation. The opposite lid is reflected across height zero. Composing with the prescribed angular shift does not affect the spectral supremum against a radial target.

Stage 0 uses only the initial phase. The following stages have one copy of **both** meridional metric functions, including all free spline coefficients. The pole variables and free Cartesian corrections have three copies, at times $0,.5,1$. At the intermediate times evaluate the actual moving lift and use quadratic interpolation of the free fields. The 44 metric coefficients are held unchanged. Fit two-sided spectral errors and both principal curvatures, direct upper-disk opposing centers and the scalar mirror inequalities. Only the initial position has the additional center and diameter costs.

## Independent checks

The independent spectral and focal columns are maxima on the disk check grid. The mirror column is $\max R|N_z|/F_z$ on the separate positive-height check. The radius column is the maximum distance from the origin on that latter grid. $R=.296$. Each stage has its own common metric, so successive stages do not constitute refinement at fixed parameters.

|stage|time|spectral peak|focal|mirror|sample radius|
|---:|---:|---:|---:|---:|---:|
|0|0|0.0776808|1.2469676|0.9154987|1.4813477|
|1|0|0.0587138|1.1443754|0.9390680|1.4782277|
|1|0.25|0.0600132|1.1215091|0.9388014|1.4865207|
|1|0.5|0.0626804|1.1346290|0.9386408|1.4920917|
|1|0.75|0.0638799|1.1390570|0.9385862|1.4940851|
|1|1|0.0626756|1.1348033|0.9386375|1.4920909|
|2|0|0.0528017|1.0355391|0.9450710|1.4783984|
|2|0.25|0.0498301|1.0474732|0.9444261|1.4868710|
|2|0.5|0.0494061|1.1015935|0.9440390|1.4926312|
|2|0.75|0.0499769|1.1167230|0.9439102|1.4946680|
|2|1|0.0493871|1.0987931|0.9440397|1.4926330|

The last solved meridian length is $2.30559485$ at all five evaluations. The pole heights are $1.46782997,1.46436363,1.46434349$ in training order. The initial sampled radius plus its margins is important, since only the initial diameter enters the problem. The final stage initial tested inward-center radius plus $R$ is $1.47844643$. Neither that nor the raw radius estimate is a global bound. The largest sampled focal ratio in this stage is at an unused time, at radial variable $.96613$ and normalized angle $.83203125$ near the pole. For the maximum common metric error the worst sampled point instead occurs at time zero, radial variable $.285309$ and normalized angle $.142578125$. No fit certifies the closed surface. The three relative residual derivative checks are below $1.85\cdot 10^{-6}$ and are diagnostics of the linearization only.

Output SHA-256 for common-oval-0.npz through common-oval-2.npz

- 62dd9f035926066feaed7361198980ec94eadf68370fd63dd4ddd42d03178fa2
- 746483f53371886497753b72817a2ce469b382cf216e03627c1d91c7c175894f
- a0287ecbdafd527f058e9b8014a4cbf7064dd35e573c2285a501971dca29b91d
