# R3018. Strict whole-sphere refinement at the interior pressure time

Let $a,b,u,t$ denote the stored binary64 values of $5/8,31/48,.61845,.6378843750000001$. At this interior time the true full-sphere all-direction spectral peaks on one fixed input satisfy, in ppb,
$$
 E_3>1/35,\qquad 1/100<E_4<1/80.
$$
This gives a strict reduction and a specific material direction where more reduction is required.

Use the five-clock joint state from [Run 48998641632 source](https://github.com/Rogerhu12/math-research-public/commit/d3cd83ce165dd43ecbbba89e95d2e4ea9c525f32) part 0. Its initial sphere is the B position plus the $.76$-graded $(46,33,27)$ field w and the $(434,284,83)$ field W on its stored grid. Use its own initial metric throughout. With $P$ the exact R2151 position, take at level three
$$
 P(t)+(1-u)(B(a)-P(a))+u(B(b)-P(b))+Z(t),
$$
where $B$ denotes the three R2530 layers including $P$, and $Z$ is the specified joint row in the W space. Add only the $(1229,768,92)$ position field from [Run 49022512715 source](https://github.com/Rogerhu12/math-research-public/commit/124416a7c9cf309e864703d3287154fa4fd60ebd) part 0 at level four. Both archives agree exactly on w, W and the chosen row. This input differs from R3002.

Apply R2958 to the two signed forms for level four with multiplier $80\cdot10^9$. On the 1278 shoulder and 834 disk cells the respective remaining margins exceed $.0000502,.008887$. The lower bounds use the minus form on shoulder cells 1 and 447 with the R2958 coordinates. At level three use local radius 1 and angle $.8774370106705868$ at multiplier $35\cdot10^9$. At level four use $.25,.1718058482431918$ at multiplier $100\cdot10^9$. The minimum eigenvalues are below $-2.1824,-.04040$ including the $2\cdot10^{-5}$ reserve. In both cases the eigenvector selects a failing material direction. This pressure test is within the interval, independent of any extension through the surrounding poses.

[Run 49035863661 source](https://github.com/Rogerhu12/math-research-public/commit/53710f9ad92e9e5fca4491aa8a87349b27838628) parts 0–1. SHA-256 of both states and both chart reports in order

```
8a5b00461d0f2e423d510e6d2f24674d13f80c9f00b19d5950a6bfed7b9888e1
6a035617ef43b8e6f2fd6326aa9124ab125b4d5587deeb1f48d68b29ed41c8d3
dee1857058759f3cbbe430300165a78564ffe2e9fdf52b25207dded1b9b85b86
e626a69a364a2a3d415107a12e2f562ef78ea4cd1417f67d10435cd26dd11415
```
