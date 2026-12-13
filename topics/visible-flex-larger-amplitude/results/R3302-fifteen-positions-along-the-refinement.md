# R3302. Preserve fifteen positions throughout a strictly improving step between the last two B levels

**One step preserving all fifteen maps.** On the physical B input one can choose the last pair of levels in R3294 as $A_0,A_1$ so that for **every** continuous $\lambda:[0,1]\to[0,1]$,
$$
 A_\lambda=(1-\lambda)A_0+\lambda A_1
$$
is continuous into spatial $C^2$, embedded with reach $>.3307$ at all times, and has the same fifteen prescribed positive positions as R3294. Thirteen are below $.01$ ppb, with relative open neighborhoods, while the last two have the R2723 bounds. The initial map and $g_B$ are fixed, $D_0<3.306938$ and the displacements exceed $.66289,.06459$. For constant $0<\lambda\le1$ the actual whole-movie price $M$ in ppb satisfies
$$
 \begin{aligned}
 3.10349449 &< M(A_0)<12.19,\qquad 1.20<M(A_1)<1.406,\\
 M(A_0)-M(A_\lambda)&>\lambda(1.64049+.057001\lambda).
 \end{aligned}
$$
The full step is the simultaneous material and time refinement on eleven pieces with common insertions. Keep the first five levels of R3294 to retain all six strict global decreases. This statement does not order all pairs of intermediate steps.

## Common cuts

Before inserting anything let $Y_0=Y_R,Y_1=Y_*$ and $Y_\lambda=(1-\lambda)Y_0+\lambda Y_1$. Around each prescribed time $e$ let $m(t)$ be the maximum of the R3230 jet differences from $e$ for **both** parents and the R2151 background, including positions. Put
$$
 s(t)=(1-10^4|t-e|)_+(1-10^{16}m(t))_+ .
$$
Use the same disjoint neighborhoods and prescribed maps $Z$ as R3294. Set $C=3$ at $.622$, $C=2.016$ at $5/8$, and $C=0$ otherwise. On the support use
$$
 A_i(t)=\frac{Y_i(t)+s(t)(Z-Y_i(e))}{\sqrt{1-10^{-9}Cs(t)(1-s(t))}},\quad i=0,1 .
$$
Outside the supports use $Y_i$. The expression commutes with pointwise affine mixing, using the value $\lambda(t)$ also for the two frozen parents at $e$.

## Endpoint prices and variance of the step

Use the R3234 chord price, with the new endpoint term $.04$ or, at $5/8$, $.008$ as in R3246. The following checks bound $B_i=10^9\sup_{g_B(v,v)=1}|d(Z-Y_i(e))v|^2$.

* At $5/8$ the R3246 shoulder bound for $B_0$ is $10/3$. Use the sharper piece 13 bound $.0331$ of R3275 for the squared shoulder change from $Y_0$ to $Y_1$ in ppb. Thus $B_1$ on the shoulder is below $(\sqrt{10/3}+\sqrt{.0331})^2<4.032$. The disk starts below $.007$ by R3246 and allows $.057$ for the change by R3179. Consequently both $B_i$ are below $2C$. With the old bound $12.19$ the chord formula is below $12.19$ for $s>0$ since $.008+C+12.19\cdot10^{-9}C<12.19$. For the other parent use R3275, giving
$$
 \frac{1.348765+(2.016+.008-1.348765)^2/(4\cdot2.016)}{.999999999}<1.406 .
$$
* At $.697,.703125$ the R3090 signed test $g_B-M_0 d(Z-Y_R(e))^T d(Z-Y_R(e))>0$ passes with $M_0\ge10^{10}$ over all 848 shoulder cells for **both** times. Use [run 49071283111](https://github.com/Rogerhu12/math-research-public/commit/539e341619749a9a9e0c241a3c1fe91f23916220), parts 0 and 1, as in R3234. In millionths on material unit directions the shoulder change to the prescribed map costs at most $10+7.53$ from either parent. On the disk use $(10.32+1.69)/.79$ by R3134 and R3179. Thus $B_i<.31$ and no similarity is needed. Combined report SHA-256 by clock

      e8aa96aa62b3aeb74fc4a41e76efe188fe5f876bb31be9f4aa8bbe6cc3efe4aa
      01f4ec2580d16c36d63ca9c80c5162f33cbc9c23440bcd70d799e842b3788646

* At $.622$ the shared parent position costs below $.49$ by R3299 on piece 12, so the old live cost is below $.51$. Use $B_i<6$ by R3234. The chord bound is at most $(.51+(3+.04-.51)^2/12)/.999999999<1.05$. At every remaining insertion $B_i\le .41$ by R3234, R3278 and R3294. The unscaled chord formula with $B_i\le .41$ never increases an upper bound of at least $.46$ for the old live cost.

The lower R3107 witness at $.63012809$ is untouched. The R3179 lower witness above $1.204$ lies on 13, where the $.622$ cutoff cannot contain it by the old live bound. If needed move it to the boundary of the $5/8$ insertion as in R3246, at cost below $.000004$ ppb.

For $V=Y_1-Y_0$, the new difference before division is $V(t)-sV(e)$. At unchanged knots this is $V(t)$. On every support it equals $(1-s)V(t)+s(V(t)-V(e))$, with the second difference bounded in first jets by $2\cdot10^{-16}$ in regular coordinates. By R3179 and R2159 with the R2506 change, even after division
$$
 10^9\sup_{t,g_B(v,v)=1}|d(A_1-A_0)v|^2<.057001 .
$$
The claimed drop now follows from the signed Gram identity as in R3227.

## Full reach for the triangle of positions

Off the supports use R3179. On a support, freeze at its center and first interpolate between the two parent positions. The signed loss at $k=3.02378$ is below $3\cdot10^{-8}$ by the R3179 interpolation formula with $p=1.69\cdot10^{-6}$, $q=.004$, $H=400$, $\sigma=.199$. This includes the case of a zero difference. Next interpolate from this mixed position to $Z$.

At $5/8$ all the R3246 bounds for the difference hold for the mixture by convexity of the jet and intrinsic differential norms. Its frozen old stretch relative to $g_B$ is at least $\sqrt{1-13\cdot10^{-9}}$ by the R3179 price inequality. Use the same $r=.000066$ and the same signed loss below $.000001$ including the live allowance. At the two changed knots $.697,.703125$ use $p=.000026,q=.0122,b=.199,h=400$ of R3234. Its loss including the live change is below $.0000031$. At the other knots the parents coincide and R3234, R3278 and R3294 apply directly. Even with the first interpolation loss the increase $.00010$ of $k$ suffices at stretch above $.198$.

The R2694 global reduction on each support uses only the convex bounds on position and regular differentials for the frozen endpoints, plus the common live allowance. Use R3246 at $5/8$, R3278 at $29/48$, R3294 at the two late times and R3234 elsewhere. These bounds therefore hold on the entire triangle. The common similarity never decreases reach. Both ends of the movie are fixed under mixing, with the terminal comparison of R3294.
