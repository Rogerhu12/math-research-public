# R3828. Two exact witnesses on the pressure descent

For R3732 use the parameterized motion itself, with all 23 updates at fraction $s$, not its separate modified level. Then
$$
 E(1)>.42342,\qquad E(s)>E(t)\quad(0\le s\le.515,\ s<t\le1).
$$

Use [49239855184](https://github.com/Rogerhu12/math-research-public/actions/runs/49239855184), variant zero. Apply the R3704 ball test at the indicated binary64 angles and at the radial arguments increased by $2^{-44}$ as there. Retain the same derivative control error separately for each raw interior field before adding it with the true cubic weights. For $t$ in quarter units with values $y_0=y_4=0$ and forward differences $d_j=\Delta^j y_0$, take
$$
 t d_1+\binom t2 d_2+\binom t3(d_3-A)+A(t-2)_+^3,\qquad A=d_4/4.
$$
This gives all five data and precisely the required third derivative matches, hence R3552's spline.

On 33 at fraction $.625$, radius zero before the increase, angle $.7980227116535406$, the price at $s=1$ is in $.4235\pm.0000707$. At R3704's 38 witness (fraction $.5$, radius $.004$ before the increase, angle $1.0670943046693329$) let $m(s)$ be the local price. We get $m(0)<2.09593$ and $m(1/8)>1.87893$. For $s\ge1/8$, interpolate at this point from zero to $s$, giving
$$
 m(1/8)\le (1-1/(8s))m(0)+E(s)/(8s)+.088(s-1/8)/8
$$
by R3732. Consequently
$$
 E(s)-.088(1-s)^2>2.00793-1.549s-.176s^2.
$$
Through $.515$ this exceeds $1.16218$, so R3740 and R3732 give the strict decreases. For smaller $s$ below $1/8$ use R3732 directly.

SHA-256

    3a8c442d7d4f56cc0e433bf59096ac52580eec9210ef324023a13bdf54db6f28
