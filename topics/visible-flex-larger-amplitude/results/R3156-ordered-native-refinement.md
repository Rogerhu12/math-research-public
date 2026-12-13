# R3156. A first strict native refinement at all positive steps with the full R2151 clock

Use the notation and original $g_*$ of R3128. Specifically $F$ is the R2151 motion and $A=F+C_{197}$ uses the two native layers and full anchors of the even clock. Both use the identical background at **every real time**. In ppb the bounds over all labels, directions and times are
$$
 1.5262737387 < E(A)<2.530153,\qquad
 E(F)-E((1-s)F+sA)>.027989s+.062s^2,\qquad 0<s\le1 .
$$
The lower bound is the R3128 even-knot witness. In particular $E(F)-E(A)>.089989$ ppb. For these same positions the full R3128 hull gives reach $>.33066>D_0/10$ and displacements $\delta_{\rm mat}>.6636544$, $\delta_{\rm E}>.0653544$.

## Upper bound for the physical position

For $A$ form the coframe of the complete two-layer correction on the even clocks only and evaluate the exact affine interpolant at every odd clock. On each resulting half use $Q_6 F+C_{197}$ to get the same degrees as R2300. The additional resolution in this calculation changes no coefficients of $A$. It is for estimating the native $F$ by the R3104 remainder. The $Q_6 F$ and $F$ tangents differ by at most $8.289\cdot10^{-14}$ on $g_*$-unit vectors, uniformly in space and time. The program checks that all polynomial prices are below 1000 ppb before adding $.000167$ ppb for this difference.

Specifically, take the R2300 angular coordinates for time, radius and doubled longitude. Use the same polar congruence, Chebyshev tail and dyadic symmetric frame $W$. With $d$ the radial degree of the Gram polynomial, the three grids have
$$
 (N_t,N_r,N_q)=(20,n(1.86),312),\quad(36,n(2.8),520),\quad(56,n(4),704),
 \qquad n(a)=\max(26,2\lceil ad/2\rceil).
$$
Each time and radial pair retains the best of all estimates actually performed. Only pairs at or above $2.53$ ppb need the next grid. For every Rayleigh direction use the product of the three R2300 secants at degrees $12,d,144$, or first use linear interpolation in the first two angles. In the latter bound subtract the central radius before estimating the radial derivative and the central time before estimating the time derivative. The corresponding sampled oscillations are enlarged by both secants, multiplied respectively by $(d\pi/N_r)^2/8,(12\pi/N_t)^2/8$ and added to the node price. Indeed the subtracted functions have the same degrees and the two derivative bounds follow from the trigonometric Bernstein inequality. Linear interpolation has norm one, so the two costs add. Finally use the longitude secant. Divide by $1-k$ with $\|Wg_*W-I\|\le k$ over the same strip. The two coframe allowances are $4\cdot10^{-13},1.71\cdot10^{-12}$, with the latter including another $10^{-14}$ for the affine prolongation of correction terms of coefficient mass below $.05$.

## Ordered steps

For $Z_s=(1-s)F+sA$ use $J=.062$ and $D=10^9$. By R3128,
$D\|d(F-A)\|_{g_*}^2<J$. On each fixed unit direction the signed residual at $Z_s$ is its affine interpolation at the two ends plus or minus $s(1-s)D|d(F-A)|^2$. Hence
$$
 (1-s)E(F)-sE(A)-s(1-s)J
 \le E(Z_s)
 \le (1-s)E(F)+sE(A)+s(1-s)J.
$$
For the lower inequality use any maximizing signed test at $F$. The upper inequality with $E(F)>2.6201420158$ from R3096 proves the claimed gain.

There is a uniform interval of strict ordering **between** partial steps. In fact for $0\le x<y\le1$, write $Z_y$ as the step $(y-x)/(1-x)$ between $Z_x$ and $A$. This time the variance uses at most $(1-x)^2J$. Thus
$$
 \frac{E(Z_y)-E(Z_x)}{y-x}
 \le \frac{E(A)-E(Z_x)}{1-x}+(1-y)J
 \le -E(F)+E(A)+J+\frac{2x E(A)}{1-x}.
$$
For every $x\le .005$ the right side is below $-.0025$. Consequently **every** larger step through one improves on this initial portion of the path. This does not imply monotonicity between all pairs near one.

For a continuous time-dependent $s(t)\in[0,1]$, instantaneously use the same global upper bounds. With $s_{\min}=\min_t s(t)$ the gain from $F$ is at least $.027989s_{\min}+.062s_{\min}^2$. This pointwise argument uses no time derivative.

## Reproduction

[Source](https://github.com/Rogerhu12/math-research-public/commit/80b095f9cdc7a67798f9cdc130cb68ee9b79eb66) for [run 49073264300](https://github.com/Rogerhu12/math-research-public/actions/runs/49073264300) includes all 392 closed intervals over every radial strip in the following table. Row parity refers to the original zero-based strip number on that chart. The prices include the allowance for returning to the exact background.

Chart and parity | Number of strips | Upper price in ppb | Artifact
---|---:|---:|---:
Shoulder, even | 264 | 2.529901823 | 16664580150
Shoulder, odd | 264 | 2.530152417 | 16664592777
Disk, even | 227 | 2.395407040 | 16662081394
Disk, odd | 227 | 2.087529109 | 16666906921

The four JSON digests in the same order are

* `physical-197-0-0.json` — `96b59011d4b4f52c64486871a2360749dfe744b7070478300348c26eda78703b`
* `physical-197-0-1.json` — `6a866937581363e5679deb4943a3a048ecaf2842e539454e3064502ca00ed57b`
* `physical-197-1-0.json` — `a291dfb7bb76db5827cd6f4934ff6d9ee8f538f5ed4bb47d0115880ed50fed4b`
* `physical-197-1-1.json` — `2d9f19721f83a24d804efb1c5e923f29e58b5db116d73b606e87a2fe4e1ba297`

