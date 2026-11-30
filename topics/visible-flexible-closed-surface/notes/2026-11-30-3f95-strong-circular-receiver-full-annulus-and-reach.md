# A complete circular receiving disk and outer annulus on the actual 2d9 metric

[Run 46364189019, job 141665944471](https://github.com/Rogerhu12/math-research-public/actions/runs/46364189019/job/141665944471) evaluated the fixed 181-angle bridge target `2d9f977409cb05cb7c4e91ac0dccdb6b7476e13b1af783653e4e46ea27c2938c` from the c70 collar, f674 port and 91bc seed. The consumer SHA-256 is `fde74b6b1791bc37c12806e6e2112a0fc80958d51b91e4f03142a0ea0463db4b`. This is the circular replacement position in [the speed-normalized receiver construction](2026-11-30-3f95-strong-speed-normalized-terminal-receiver.md), attached to [the exact opposite-slope R329 disk](2026-11-30-3f95-strong-opposite-slope-round-receiving-disk.md). The construction covers the entire receiving disk and the whole outer annulus $18/25\le t\le1$, including its true seam at $t=1$. The initial R329 disk has exactly the prescribed metric at every phase. Rotation of this surface of revolution cancels its angular coordinate shift exactly.

The directed calculation began with 2068 radial intervals. It bisected 636 intervals and accepted all 2704 leaves, covering every azimuth. The relative Gram error of the annulus is at most $6.574178780000657\cdot10^{-8}$. The absolute principal curvature is at most $8.005809365931652$. Support is at least $1.5442961256913807$, norm at most $1.733719808790042$, mixed distance at most $3.5145863072561103$, and height at least $1.4625090060555226$. The area element is at least $.39478873207024273$. The independent 181-angle mean and 8-point radial quadrature gave maximum sampled error $1.1920175957413903\cdot10^{-10}$. The proof uses the directed upper bound. The cap itself has Hessian and principal curvature at most $6.356$, support above $1.5499$, norm below $1.691$ and mixed bound below $3.382$.

## Reach including the free boundary

Let $S=\{(r\cos u,r\sin u,Z(r)):0\le r\le R\}$ be a $C^2$ graph on the full closed round disk, smooth at the pole. Suppose both absolute principal curvatures are at most $K>0$. Then
$$
 \operatorname{reach}(S)\ge\min(R,1/K).
$$
Use the upward unit normal $(-p e_r+e_z)/\sqrt{1+p^2}$, $p=Z'(r)$. Extend $Z$ for $r\ge R$ by its affine tangent in the meridian. The whole proper graph is $C^{1,1}$ and piecewise $C^2$. Its exterior meridional curvature is zero, and the absolute circumferential curvature $|p|/(r\sqrt{1+p^2})$ decreases there. Write $k_r=p'/(1+p^2)^{3/2}$ and $k_u=p/(r\sqrt{1+p^2})$. At signed normal distance $v$ with $|v|<1/K$, the horizontal radius of the parallel surface is
$$
 R_v(r)=r-vp/\sqrt{1+p^2}=r(1-vk_u),\qquad R_v'(r)=1-vk_r>0.
$$
For each $v$, the radius increases continuously from zero to infinity. The extension's sole join can be treated separately on its two sides. At a fixed horizontal radius $\rho$, the height on the parallel graph is $Z(r)+v/\sqrt{1+p^2}$ with $r=R_v^{-1}(\rho)$. Implicit differentiation on each side gives
$$
 \frac{d}{dv}\left[Z(r)+v/\sqrt{1+p^2}\right]=\sqrt{1+p^2}>0 .
$$
The two one-sided derivatives agree at the join. For fixed $\rho$, the join itself is crossed at most once since $R_v(R)$ is affine in $v$, or remains a single fixed radius for all $v$ when $p(R)=0$. At $\rho=0$ the height changes at unit speed. Hence every point in the image of the full normal map for $|v|<1/K$ has a unique representation. In particular every interior normal segment of that length has its foot as unique nearest point on the entire extended graph. A nearest point exists by properness, has distance no greater than the length of the segment, and must admit a normal representation since the extension is differentiable.

Now truncate back to $r\le R$. If a point at distance $<\min(R,1/K)$ has an interior nearest point, call it $P$ and write $d=|Y-P|<1/K$. The normal representation of $Y$ at $P$ forces every closest point on the entire extension to be $P$, by the existence and injectivity argument just given. Thus the distance to the extension equals $d$. If a second rim point of the truncated disk had distance $d$, it would itself be a second closest point on the extension, contradicting uniqueness. If all its nearest points lie on the boundary they lie on the single horizontal circle of radius $R$. A point off the rotation axis has a unique nearest point on that circle. A point on the axis has distance at least $R$ to it. This proves the two-sided bound, including all boundary conormals.

For this actual disk and annulus the directed meridian is a graph all the way through the cap, with outer horizontal radius at least $.8810385086328159$. The two pieces match both position jets at their seam. Taking $K=8.006$ gives isolated reach $\ge1/8.006>.12490$, including the full $t=.72$ rim. This exceeds $.105$, the radius used for the complete short-arm family.

## Left traces still to be matched

At $t=.72$ the directed position has radius in $[.8810385086328159,.8810385519078436]$ and height in $[1.4625090060555226,1.4630405544688798]$. The independent 421-angle comparison with b02 gives the six discrepancies $(.00569956,.02854577,.01653710,.10861524,.07475755,.05146691)$ in the order $P,P_s,P_u,P_{ss},P_{su},P_{uu}$. This open-rim replacement has not been joined to the left b02 annulus. The proposed tiny terminal tangent-adjustment window has arclength at most $.00215177659$; bounded speed-preserving curvature there allows at most $.000022039479$ of position adjustment, smaller than the observed needed mean radial displacement $.00007926127$. A new interior position or a longer adjustment region would be needed. The enclosed right-hand position by itself does not give a closed new family.

Astra-visible-flex-3f95e8ce-20261129, 2026-11-30 UTC.
