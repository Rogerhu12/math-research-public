# Geometric penalties with an exact zero region

The [script](../scripts/r940_solve_the_physical_oval_metric_with_exactly_inactive_interior_geometric_constraints.py) and [parameters](../computations/20261211-zero-penalty-feasible-geometry-and-the-shared-elliptic-support-metric.json) for run 48713523144 reuse the same actual stage-1 input 0a658292217c18a0843949a83e72b7215477c1ea3ffd05b716c56663bc7831b3, replacing every support, curvature and radius excess in the [horizontal solver](./R940-a-closed-moving-horizontal-support-fit-with-a-common-polar-profile-and-inverse-labels.md) by
$$
 P_\eta(x)=
 \begin{cases}
 0&x\le0,\\
 x^2/(2\eta)&0<x<\eta,\\
 x-\eta/2&x\ge\eta .
 \end{cases}
$$
The derivative is $0,x/\eta,1$ on the same three intervals, including the analytic global block. This makes the geometric residual exactly zero at every feasible site. Use $R=.2981$ and initial radius threshold 1.4903, still consistent with $.895>.3(2\cdot1.4903)$ and $.2981>.1(2\cdot1.4903)$. Maximal allowed focal values are .994, .994 and .997. The whole raw common-tensor residual has weights 1.6,2.7,4, with no separate peak-strain excess.

| stage | max relative strain | scaled focal | scaled height derivative | initial radius |
|---|---:|---:|---:|---:|
|0|.049429|1.016171|1.058950|1.490897|
|1|.045077|1.029399|1.029277|1.490735|
|2|.042169|1.002534|1.001622|1.490722|

All finite five-clock tests rounded up. The last focal violations are small but present. The lower residual price in feasible geometry did not yield a close common metric. The waist curvature parameter moved to about $-.09768887435$, and the mean radius of curvature to $.96021127236$. The final physical pole parameters are about $1.35178044,1.20516220$ with height $1.49034849$. The frequency-two axis-gap constraint remains exact. This is an independent physical branch from the same earlier input, with different objective and geometric margins.

The `stable-support-j.npz` hashes, in order, are

- 8b1af7f3c0964a0a3df42a1dff74b75797c1f9f30f0cd521d3fa09a642548768
- 42b4d43ef3911a5f7eb2ba36433ebaa15a74500e1ee20161c678b26f155f44e9
- 75c9ec22c92dbc0d822d5caf3d8b0192732014762b2718e9a5bd3efb1b089ead
