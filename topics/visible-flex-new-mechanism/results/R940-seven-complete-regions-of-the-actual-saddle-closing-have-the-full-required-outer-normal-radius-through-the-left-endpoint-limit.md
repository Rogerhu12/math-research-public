# Seven complete regions of the actual saddle closing satisfy the full normal-radius test

The reference saddle core $\Omega$ and the new closing $C_s=\{d_{\Gamma_s}\ge s\}$, where $\Gamma_s=\{d_\Omega\ge .49+s\}$, are the objects of [the opening criterion](R940-the-actual-double-offset-saddle-has-the-requested-tube-exactly-when-its-entire-inner-ball-opening-recovers-the-body.md). The [left-limit argument](R940-only-the-stored-exceptional-core-feet-can-obstruct-the-left-limit-tube-of-the-actual-saddle-closing.md) restricts every multiple-foot set of a level point $y$ with $.97199\le .49+s<.972$ to the same 47,141 closed source cubes of side $.0005$. This report gives a whole-space directed reduction for these exact source cubes. The required radius is $.482$ and the initial diameter is exactly $4.82$.

## The physical cones and the outer levels

For each source cube the calculation recovers every allowed true material-edge constraint and the enclosing-ball constraint when present. It retains 290 integer directions $w$. If $w\cdot n_j\ge m>0$ for all generator unit normals $n_j$, then every unit proximal normal $v$ in their positive cone also satisfies $w\cdot v\ge m$. Indeed, if $v=\sum\lambda_j n_j$ with $\lambda_j\ge0$, then $\sum\lambda_j\ge1$. This produces 159 strict cuts on the two cubes in source octant 2 and 4,593,814 on the 47,139 in source octant 3. The source cubes and the cuts retain their original closed endpoints.

For each possible outer level cube, the solver combines the distance to certified core points, the original outer cover of the whole core, the interval of the true level, the cuts, and the nearest-point inequality against a genuine core site. All surviving source cubes enclose the true foot set. If they lie in a ball of squared radius $b$, then each point of the convex hull of the true feet has distance at least $\sqrt{(.97199)^2-b}$ from $y$. This follows by expanding the weighted squared distances around the barycenter. A second certificate bounds this distance by projecting every retained cube onto a common actual direction. A value at least $.964$ pays the full exterior ball of radius $2s$ at that level for every $s$ in the interval.

| Outer octant (positive coordinate bits in order $x,y,z$ from the low bit) | Visited cubes | Closed cubes still requiring a test |
|---:|---:|---:|
|0|1|0|
|1|1|0|
|2|3,937|0|
|3|18,601|2,838|
|4|1|0|
|5|1|0|
|6|17|0|
|7|89|0|

The remaining 2,838 cubes have side $.012$. The smallest certified convex-hull distance there is $.86075$. Their largest enclosing radius for possible core feet is $.45152$. These are bounds for sets of possible feet in a complete cube. A cube may contain no actual multiple-foot station. This leaves the whole new initial tube open.

## The whole zero level and the direct opening

A separate $301^3$ integer squared-distance transform enclosed both $C_{.482}$ and its set of possible inner-ball centers $T=\{d_{\Gamma_{.482}}\ge.964\}$. The counts of certainly present and possibly present lattice stations are 4,550,363 and 4,996,884 for $C$ and 1,297,196 and 1,578,056 for $T$. Testing the 174,125 possible body stations near the 24,477 earlier weak exterior cubes gave no certificate that a true body point misses all inner centers. The best lower bound on $d(x,T)-.482$ at a certified body point was approximately $-.03933$. These data retain both signs of the enclosure, which are necessary to reject a genuine body point.

A sharper sufficient test also follows without a bound on the diameter of all the feet. Write $A_y$ for the true nearest core sites at a level point and let $v$ be any unit proximal direction of $\Gamma_s$ into its complement. If
$$2s v\in\operatorname{conv}(\{0\}\cup(A_y-y)),$$
then for each $z\in\Gamma_s$ the true inequalities $2(a-y)\cdot(z-y)\le|z-y|^2$ give $4s v\cdot(z-y)\le|z-y|^2$. Thus the whole open ball of radius $2s$ centered at $y+2sv$ misses $\Gamma_s$. This test can use the angular spread of actual intervening feet. The computation above only uses the enclosing and projection certificates.

The independent whole-lattice run was [47954824210](https://github.com/Rogerhu12/math-research-public/actions/runs/47954824210), artifact 16121022029, SHA-256 `b5ca461c6bc3e0686b536830574691969aecf6face08ecd07e77964614d038af`. The new ten-job run was [47956054909](https://github.com/Rogerhu12/math-research-public/actions/runs/47956054909), trigger `6814599a45d3387a7a7a8e01421d6c16f3ee921d`. The surviving octant-3 catalog is artifact 16120358632, SHA-256 `1ab45e5eb1c9955c1ea0d56b5863fd998eb4fb8a3b1ef7244ebc26fbcc4c8604`. The two complete cone banks are 16121386492 and 16121551713, SHA-256 `9b5612085a72d66b3c25c3ee421c558dfe025bbc0fd4c943d824323ae9ae8c40` and `4c73ee29357fdccc06c14e70658a6bea699fa5452ef90e0bfebdae500a21b607`. The exact earlier obstruction for the different single-offset body is recorded [separately](R940-an-actual-fillet-contact-and-the-full-spherical-arc-force-the-maximal-saddle-body-below-the-required-exterior-reach.md).
