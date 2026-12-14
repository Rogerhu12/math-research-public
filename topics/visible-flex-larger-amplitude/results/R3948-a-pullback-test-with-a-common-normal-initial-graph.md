# R3948. A single pullback test with a nonzero common normal graph

Use R3892 on the R3732 carriers, with R4043, R3852 and R3860 on the support. Let $G=g_X$ and $H$ be the R4131 fixed initial height (or zero). Keep its sign convention for $N$. Use the graph $Y+hN$ followed by $T^{-1}$ as in R3892, with $h(0)=H,V(0)=0$. Under the same support and continuity conditions suppose
$$
 |V|\le b=1.2\cdot10^{-9},\quad |DV|\le a=4\cdot10^{-8},
 \qquad (|h|,|dh|,|D^2h|)\le(10^{-8},10^{-6},.001).
$$
No bound on $D^2V$ beyond continuity is required. For
$$
 C=-2H\,\mathrm{II}_X+dH\,dH^t,\quad
 Q=g_Y-G-\mathcal L_VG-2h\,\mathrm{II}_Y+dh\,dh^t-C
$$
suppose $m=10^9\sup\|Q\|_G\le1$. The true price differs from $m$ by less than **.002 ppb**, including the change of initial metric. This bound uses the square of the initial height differential with a minus sign. Curvature on the graph before composition needs a uniform reserve only $.0000011$ in R3840's signed test with zero tangent shift.

Indeed $\|C\|\le6.41\cdot10^{-9}$ in chart coordinates. Its Lipschitz bound is below $.0000105$, by
$$
 16|dH|+2|H|(10000+80)+2|dH||D^2H|
$$
with respective height, gradient and Hessian bounds $4\cdot10^{-10},1.491\cdot10^{-7},.0000732$. Thus pulling $C$ back by $T$ changes it by at most
$$
 .0000105 b(1+a)^2+6.41\cdot10^{-9}(2a+a^2).
$$
Add R3892's error
$$
 9a^2+48b(2a+a^2)+30064 b^2(1+a)^2
$$
and the omitted normal squares $100(10^{-16}+(4\cdot10^{-10})^2(1+a)^2)$. The sum is below $8.56\cdot10^{-14}$. The pulled initial metric deviates from $G$ relatively by less than $.000018$, by R3892 with added absolute charge $6.42\cdot10^{-9}(1+a)^2$. Hence the price change is below
$$
 (8.56\cdot10^{-5}/.21^2+.000018)/.999982<.002.
$$

For curvature apply R3840's normal and projection identities directly with zero tangent shift and the current height bound. They give $|A-I|<4.77\cdot10^{-7}$, $|c-dh|<4.8\cdot10^{-13}$, $1-\alpha<1.14\cdot10^{-11}$ and $|n-N|<4.77\cdot10^{-6}$. The projection error is below $1.2\cdot10^{-10}$. The remaining error is at most
$$
 2\cdot10^{-6}\cdot10\cdot4.77\cdot10^{-6}
 +10^{-8}(100+4.77\cdot10^{-6}\cdot10160/.21).
$$
Use R3840's difference averaging with a single small radius, before composition, chosen from the start for the whole finite list. The two strict bounds persist and the shared initial map is preserved across the list. All field bounds, global geometry and the estimate for $m$ still require verification for each proposed motion.

At a join use the same smoothed-graph-and-pullback convention on both sides. Equal nonzero fields in a direct displacement convention do not by themselves give equal maps.
