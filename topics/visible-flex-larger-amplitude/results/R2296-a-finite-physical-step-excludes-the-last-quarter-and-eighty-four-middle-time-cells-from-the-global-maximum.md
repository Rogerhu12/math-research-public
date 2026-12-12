# R2296. A finite physical step excludes the last quarter and 84 middle time cells from the whole-movie maximum

Let $M=\sup_{t,p,v\ne0}|(F_t^*e-g_*)(v,v)|/g_*(v,v)$ for the original rational-clock R2151 motion and its physical initial metric. There is an explicit endpoint-fixed scalar position change $Y_t=\sqrt{c(t)}F_t$ whose whole-movie error is at most $M$. On the **entire last quarter** and **84 complete middle-slab time-angle cells**, the new error is at most
$$
                       M-0.00272847\ {\rm ppb}.
$$
Thus a surviving equality with the old global maximum must occur in the first slab or in the remaining 108 middle cells. The entire sphere, every tangent direction and the intervening real times enter this comparison. The reach exceeds .330799999999, and the two endpoint displacements remain the original ones.

**Late step.** Write $T=2.58$ ppb and $\epsilon=3\cdot2^{-40}$. A unit-material signed metric error $\lambda$ becomes $\lambda+(c-1)(1+\lambda)$. No positive error reaches $T$ anywhere on $[.75,1]$. All possible negative crossings of $-T$ lie within the eleven shoulder boxes recorded by R2292, with time contained in $[.7548047752,.7587478471]$. Take $c=1+\epsilon$ on $[.754,.760]$, interpolate linearly to 1 on $[.752,.754]$ and $[.760,.768]$, and use 1 on the rest of this slab. The largest possible cost on an originally subthreshold direction is $T+\epsilon(1+D)<2.582729$ ppb when the terms are expressed in ppb, where $D=4.33733415$ ppb is the uniform R2292 upper bound. A negative error of magnitude at least $T$ loses at least $\epsilon(1-D)>0.00272848$ ppb in absolute value. R2280 gives $M\ge2.58646093$ ppb. Together these estimates give the claimed margin throughout the last quarter.

The eleven labels cover closed boxes. The signed verifier samples 1536 time-angle intervals per native slab and groups eight adjacent intervals, including all nine bounding nodes. Before comparing a box with $T$, it adds the degree-322 temporal second-derivative remainder for the positive-denominator-cleared signed Gram test, its two spatial interpolation remainders, and the native arithmetic allowance. The sector interface samples are assigned to both neighboring sectors. The two late shoulder parities retain respectively five and six negative boxes, zero positive. The two polar parities retain zero boxes of either sign. The union in the late slab is $[17,23]$ in units of $\pi/192$ of the native time angle.

**Middle step.** Each closed time-angle cell of the middle slab has a set of signs still capable of reaching $T$ in magnitude. The 192 cells contain 52 empty sets, 32 singletons and 108 doubletons. The two signed unions contain 128 and 120 cells, with union size 140. Use $c=1+\epsilon\chi$. Set the interior value of $\chi$ to $+1$ on negative singletons, $-1$ on positive singletons and zero on the other cells. Leave the first slab unchanged. The first middle cell is a doubleton and the last is empty, so the slab interfaces keep $c=1$.

At an interior time-cell boundary use the common interior value when the neighboring values agree. If exactly one is nonzero, use that nonzero value at the boundary. For opposite nonzero values use zero. In collars of angular width $\eta=2^{-23}$ to either side, linearly join these boundary values to the indicated interior values. A singleton adjacent to an empty or doubleton cell therefore keeps its full step up to their common boundary. Two opposite singleton cells certify both signed errors below $T$ at their shared boundary.

For each fixed material Rayleigh quotient, write $f(\theta)$ for its original signed error. On each native slab the positive flattened denominator $\beta$ lies in $[.9899,1.0101]$, and both $\beta f$ and $\beta$ have trigonometric degree at most 322. Bernstein's inequality applied to $\beta f$ and to $\beta-1$ gives $|f'|\le400D$ in the slab time angle. A sign bounded by $T$ at an interface thus remains bounded by $T+400D\eta$ throughout its collar. Even after a scale step its cost is below $2.583089$ ppb, which is less than $M-0.00272847$ ppb. Outside such collars each single-sign cell satisfies the late-step estimate with the matching sign of $\chi$. Every empty cell has the required margin including its collars. On a doubleton-side collar the selected sign only decreases its possible large error, and the opposite sign has the preceding boundary bound. Elsewhere doubletons are unchanged. This proves the result on all the claimed closed cells as well as the global nonincrease.

The position law is continuous in the $C^2$ topology and satisfies $1-\epsilon\le c\le1+\epsilon$. Euclidean similarity gives the stated reach from the .3308 original tube bound. The initial and terminal maps are fixed. The early slab and the two-sign portions of the middle slab still require a strict descent or exclusion.

[Full signed-box program](https://github.com/Rogerhu12/math-research-public/blob/fb01e44df06afcce4629745f67ff0d4740027184/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Public run 48965908886](https://github.com/Rogerhu12/math-research-public/actions/runs/48965908886) · [Time-cover reduction, job 150624035265](https://github.com/Rogerhu12/math-research-public/actions/runs/48965908886/job/150624035265)

| Output | SHA-256 |
|---|---|
| Full three-slab signed time cover | `7c5fe8f1305b066c246b85d4c347b66992e7ddfd95d13f1808a49142492bd6ad` |
| Late shoulder parity 0 | `c18ab3f292391caca737706430d6a24062d01dbb4c3cb81711646149f5a6f8ed` |
| Late shoulder parity 1 | `12cb8cf2c70b8f61f777d351a40c4c86c076bb56b39e1b3c8227bb23b2cbe380` |
| Late polar parity 0 | `824cb2b3b2d0b62c38f22b555089a527b6b4d36615e6f39b8f4899ff5d451db3` |
| Late polar parity 1 | `8622a573fdcc13f76841cd14a8e858ff2ed4695750433d70cf7cea8cb6ee0624` |
