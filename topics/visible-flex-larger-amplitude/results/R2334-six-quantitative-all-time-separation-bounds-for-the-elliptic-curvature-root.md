# R2334. Six quantitative all-time separation bounds for the elliptic curvature root

**Computer-assisted theorem.** On the actual R2151 sphere the following inequalities hold on the complete clock interval. Use the physical-radius frame on the disk and the ordinary $(x,q)$ frame on the shoulder, and the same binary64 point convention as R2314. For the upper root $\zeta$ put
$$
 U=|\zeta|^2=L/N,\quad V=\operatorname{Re}\zeta=-M/N,\quad
 J=(\operatorname{Im}\zeta)^2=(LN-M^2)/N^2 .
$$
All six rows have positive $J$ and strict separation in a scalar coordinate. Derivatives refer to physical time $t$, including both one-sided derivatives at the two interior slab boundaries.

|Chart and radius|Longitude|Lower bound for $J$|Strictly increasing scalar|Derivative lower bound|
|---|---:|---:|---|---:|
|Disk $.522R$|.45|4.9777|$U$|7.3502|
|Disk $.515R$|.44|4.5104|$U$|6.9407|
|Disk $.530R$|.465|5.7601|$U$|7.1017|
|Shoulder .154|1.49|.0010623|$V$|.0020315|
|Shoulder .151|1.473|.0010913|$V$|.0018095|
|Shoulder .157|1.50|.0010413|$V$|.0020236|

For every $s<t$ the difference in that scalar is strictly greater than the last column times $t-s$. By compactness these rounded bounds also hold on some open neighborhood of each label, without an effective bound on neighborhood size. This gives rigorous tests associated with the two small sampled windows of R2323. The six points alone do not certify their full rectangular hulls or coverage of all elliptic components.

Use the [R2314](R2314-eighteen-elliptic-neighborhoods-with-injective-curvature-pencils-throughout-time.md) Chebyshev construction with 352-bit Arb enclosures and 4096 cosine-angle bins per time slab. With the same cleared polynomials $a,b,c$ and coordinate $s$ there, test $ac-b^2>0$, and enclose
$$
 J=(ac-b^2)/c^2,\qquad
 U'=(a_s c-a c_s)/(c^2 t_s),\qquad
 V'=(b c_s-b_s c)/(c^2 t_s).
$$
Here $t_s=1/8,1/4,1/8$ respectively. Each range endpoint is checked against the full Arb ball before recording integer multiples of $10^{-13}$. The extrema in the table are further rounded down. The lower bounds on increments follow by integrating on successive pieces of the trajectory.

[anchors.py](../scripts/r2334/anchors.py) prints the R2314-environment calculation for SECTION 0 and 1. [Run 48921386213](https://github.com/Rogerhu12/math-research-public/actions/runs/48921386213), ZIP identifiers and SHA-256:

~~~text
Anchor 0 16595961754 1860466c822228d358eecb80c728c83551034f04934dac58891eb9c28e8a0f0a
Anchor 1 16595961611 045f849faac5ab5f3cc9bb41cbfeee5243a87ed00b3dbaad41770f97fc1d368f
~~~
