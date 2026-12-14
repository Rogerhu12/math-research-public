# R4083. A simultaneous choice of two comparison points on R3783

Fix the full R3783 sequence anew on its original labelled initial surface, metric and time domain. For the last motion use R3522's finite selection with **both** the R3783 witness and the additional clock below receiving their own fields at full weight. The two clocks are distinct and interior. Take disjoint small time neighborhoods of them inside the full cutoff region, then use a subordinate partition with just the selected field near the respective center. The remaining times use the original finite-cover argument. This changes no field bounds, the original witness retains its lower bound and all seventeen strict comparisons remain valid. For this choice the true whole-motion maximum satisfies $M>.41687$ ppb. This assertion does not concern every previously admissible choice of smoothing and time selection.

### Smaller heights

In R3530's framed test on 36 suppose $|h|<.062$, absolute control sum below $.14$ per radial control, and carrier and correcting coefficient mass bounds as in R3783. Use 97 nodes for the triple product. Allow denser test grids with interpolation row sum below five and at least $288$ cosine time intervals. The interpolation norm into continuous time is below $5\sec(\pi/6)<5.78$ by R2558.

The two $.00012$ normal-product allowances of R3530 can both be replaced by $.000035$. At the 97 nodes the jet arithmetic and conversion bounds $10^{-8}$ and the error $10^{-7}$ on the scaled normal apply as there. For the framed product use
$$
 5.78\cdot2\cdot .062\cdot4.81^2
 \big(6\cdot10^{-7}+1.02\cdot10^{-8}\big)<.000011 .
$$
The evaluation of the height and short contractions fit in $.000001$ using absolute time-angular control mass $.14$ and $10^5$ unit roundoffs. Use
$$
 10^5\,2^{-53}\cdot 5.78\cdot 4.81^2\cdot 2\cdot .14\cdot 20<.000001
$$
for these terms including the rounded scalar multiplier. R3530's restoration costs fit by the same argument. Keep its degree-20 spatial proxy and temporal remainders. The degree of the unmultiplied time triple is at most 96. The cap $6\sec(32\pi/192)$ for second jets suffices after time extension.

In R3530 the first $.00012$ is inside $\delta$ and the second in the $.000150$ return, together with R3498's $.000025$ cost. Here keep $.000026$ inside $\delta$ in addition to the first $.000035$. For the combined return charge $.000070$, consisting of the second $.000035$ plus another $.000035$ covering even R3783's $.000284-.00025$ surplus.

### The additional comparison point

Use the second report of [49234519320](https://github.com/Rogerhu12/math-research-public/actions/runs/49234519320) with $260,2304,480$ intervals in local radial cosine phase, quarter angle and time cosine phase, with every fifth time node for the triple. Use R3783's uniform spline on 193 intervals. On strip 698 at raw time, radial and angular indices 284, 108, 541 the computed generalized norm exceeds $.41729472$ ppb. For raw framed metric $T$ and framed residual $E$ after both corrections put $b=T_{12}/T_{11}$ and $u=E_{12}-b E_{11}$. Use
$$
 \left\|\begin{pmatrix}
 E_{11}/T_{11} & u/\sqrt{\det T}\\
 u/\sqrt{\det T} & (E_{22}-b(E_{12}+u))T_{11}/\det T
 \end{pmatrix}\right\|_{\rm op}.
$$
This is congruence by inverse Cholesky, so only the error allowance needs division by $1-\kappa$. With $k_0,d_0,d$ as in R3783 and $\kappa=1.36(k_0+2\cdot10^{-7})<.1$, subtract
$$
 (d_0+.000026+.000035+.000068+2.7(d+2\cdot10^{-7}))/(1-\kappa)+.000001
$$
and obtain above $.4170009$ before realization. The inputs are below $.00144120,.000159137,.000001309$ respectively. To use the enlarged $.000070$ return, subtract a further $.000002/(1-\kappa)<.0000021$. The raw $T$ differs from the true framed matrix by less than $2\cdot10^{-7}$ as in R3498. At this witness the calculated norm is below one ppb and both matrices have least eigenvalue above $.89$. Thus $.000001$ pays the denominator perturbation and the fewer than 100 extra binary64 roundings on entries below two in the displayed formula, with determinant above $.79$. Finally include R3783's realization allowance $.00012$.

SHA-256 of the second report

    eac60369310bb527cd9e673b01e2560d7a0e9bf5027a3091369b477b8362c716
