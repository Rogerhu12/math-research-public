# R4155. An independent initial corrugation with no compensating field at the exit

For this new initial metric there is a full-sphere entrance of price below **$.008605$ ppb** ending at a slow normal graph with the same averaging rule. Its principal curvatures are less than $3.0238$ in absolute value. There is also a continuation giving two strict whole-motion decreases, the last price below $3.972$ ppb. Only the entrance is certified to the smaller tolerance.

Use the [input](https://github.com/Rogerhu12/math-research-public/actions/runs/49239855413/artifacts/16730533211), with unzipped SHA-256

    1c1eba5190e4b119e6bae571eefaeb17d8ad67c402ae903352c6d9b91631915e

Use its initial phase and five amplitude columns as in R4087 with $n_0=23000$, taking the exact binary64 spline controls in [the extraction](https://github.com/Rogerhu12/math-research-public/actions/runs/49252922979/artifacts/16735155869). For $h_s$ use its common column on the input radial knots, with the R3844 rules. Set $V_b=h_b=0$ identically. Thus at $a=0$ there is only $h_s$ on the R3524 initial embedding $Y$. Use R4087's fixed difference averaging on the entire list.

### Verification through the switch

Use R4143 with [seven equal subintervals](https://github.com/Rogerhu12/math-research-public/actions/runs/49252922979) for each of the same $1851$ radial and $523$ angular intervals. For cubic interpolation, besides R4143's $(1.64,1)$ for the absolute row sum and error factor, allow the pairs
$$
 (1.5,2),\qquad (1.25,3.75).
$$
In the first subinterval take indices $(0,1,2,4)$ and $(0,1,3,5)$ respectively, reflecting at the opposite end. For interior subintervals retain the adjacent symmetric stencil with bounds $(1.25,1)$. Indeed for $s\in[0,1]$ the only negative weight in the two new boundary stencils has absolute value $s(1-s)(4-s)/4$ or $s(1-s)(5-s)/12$, respectively. The error products are bounded by $2$ and $15/4$ by using $s(1-s)\le1/4$. On interior subintervals the sum of the absolute negative weights is $s(1-s)/2$.

For the two chosen pairs $(a,e),(b,f)$ use $ab$ on the nodal part, and
$$
 \min(e e_x+a f e_q,\ f e_q+b e e_x)
$$
for the error by telescoping in the two orders. Use five times the diagonal step in the stretch comparisons. Each of the nine bounds applies on the full rectangle, so take their minimum. Keep the linear interpolation and the two signed tests for curvature as in R4143.

The R4143 fast amplitude and derivative bounds still suffice, by the same ungated and gated logs. For the common term use $1.031$ on the controls in nanounits, $186$ and $91000$ for first and second derivatives. Thus $10^{-8}$ still covers its computed first derivative error at a node, including the $10^{-14}$ node shift. The same small cross charges apply since $|dh_1|<3235$ in these units, and $h_b,V_b$ vanish. The largest nodal price stays below $.003431$ and the squared transport factor below $1.311$. Thus the coordinate allowance $4\cdot10^{-6}$ still fits $.000020$ after multiplying by $1.64^2\cdot1.311$, including the R4143 norm calculation. For the total fields use
$$
 (|h|,|dh|,|D^2h|)<(5.559\cdot10^{-10},3.421\cdot10^{-6},.11748),
\quad
 (|V|,|DV|,|D^2V|)<(2.118\cdot10^{-14},5.957\cdot10^{-10},.00001870).
$$
The least remaining signed surplus exceeds $.00040018$ after local reserve. The largest price including realization is below $.00860490$ ppb. The exit state is exact for this smoothing rule.

### Continuing all three levels

Use the clock construction of R3844 with the R4155 switch in the first half of its inserted initial segment. In the second half decrease $h_s$ linearly to zero at fixed $Y$. This ends exactly at $Y$. At full strength the slow bounds are $4.624\cdot10^{-10},1.859\cdot10^{-7},.00009009$ through order two. The smaller R4087 reserve applies down to zero, since
$$
 .00012098-.00009009-6(3.0238)(10)(4.624\cdot10^{-10})>.000020 .
$$
Here we dropped the positive square and used normality of the height derivative. The metric comparison for any two slow fractions in $g_Y$ costs below
$$
 10^9(2k|h_s|+k^2|h_s|^2+|dh_s|^2/.219^2)<2.798
$$
ppb, with $k=3.0238$. By R4087 including $.00028$ and division by $1-2.798\cdot10^{-9}$, their realized comparison is below $2.799$ ppb. Together with the first part the entire inserted price against the corrugated initial metric is below $.008605+2.799(1+.008605\cdot10^{-9})<2.808$ ppb.

Apply R3844's three ensuing pressure motions with R3740's price on the last. The insertion changes positions by less than $10^{-9}$ and shoulder differentials by less than $.000004$ on $Y$. The support, global geometry and endpoint inequalities follow as in R4163. Each former price $M$ therefore gives a whole-motion price between $(1-2.808\cdot10^{-9})M-2.808$ and $(1+2.808\cdot10^{-9})M+2.808$. This proves the comparison from $M>564$, $319<M<523$ and $M<1.16218$ on the respective old levels. It gives no comparison between the distinct references in R4143 and this calculation.

SHA-256 of the new control state and report

    243245483ad1438702cbeb2c601e6a3f90e1f2f4ec92c048a08e69e76f7e00dd
    951a332118f85a57d089f193ced966601d02c5386b27ed753de0472b50f6a566
