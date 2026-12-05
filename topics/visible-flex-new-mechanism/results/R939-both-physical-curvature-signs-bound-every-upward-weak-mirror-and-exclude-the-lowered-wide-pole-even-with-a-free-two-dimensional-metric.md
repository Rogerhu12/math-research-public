# Both physical curvature signs bound every upward weak mirror and exclude the lowered wide pole even with a free two-dimensional metric

**已证明。** Retain the registered ring 23 and the two physical end cuts of the [previous true shoulder computation](R939-the-registered-weak-mirror-bounds-the-final-pole-height-of-every-slab-confined-center-bridge-with-the-original-wide-shoulder.md). Initially take $S=1.10$, $h=0.69$, $H_0=1.30$, and confine the actual surface to $|y|\le0.740$. Its positive weak mirror between the cuts is any increasing-height regular graph with outward horizontal normal component. The whole closed surface has the two vertical mirror symmetries. At final time the same material mark on ring 23 lies on the strong axis, and the marked pole is $(0,0,H_1)$. Assume reach at least one tenth of the actual initial diameter. Then relative metric tolerance $10^{-6}$ requires **$H_1<1.186966$**. In particular the recent actual pose $H_1=1.36$ requires relative tolerance above $0.0615644$ for *every* common material metric and every admissible connecting mirror. The one-sided center-acceleration restriction can be dispensed with entirely.

## Differential and width restrictions in world coordinates

Let $Z$ denote physical height and $Y>0$ radial position on the weak mirror. Set
$$q=Y_Z/\sqrt{1+Y_Z^2},\qquad c=\sqrt{1-q^2}.$$
The outward normal is $(c,-q)$ in the horizontal-radius and vertical-height plane. Symmetry makes this mirror a geodesic. The true curvature bound $1/r$ gives $|q_Z|\le1/r$. On any component of $q\ne0$ the radius is monotone and $dc/dY=-q_Z$. At each point with $q=0$, the ordered ball inequality with its reflected point gives $Y\ge r$. These facts include any number of alternating turns.

The registered ends satisfy $q_0>0>q_1$ and $Y_i\ge r(2-c_i)$. Each positive interval terminates at a zero, so its future maximum obeys $W-Y\ge r(1-c)$. Following the interval backwards to its initial zero gives $Y\ge r+r(1-c)$. If the interval starts at the first registered end, $Y\ge Y_0+r(c_0-c)\ge r(2-c)$. For a negative interval the past zero gives the upper restriction and the future zero or true terminal point gives the lower one. Hence throughout the whole mirror
$$r(2-c)\le Y\le W-r(1-c),\qquad c\ge(3r-W)/(2r)>0.$$
All hypotheses here refer to the original outer surface. For the stated opening data, its end positions and slopes come from the verified rigid hard cuts as $Y_i=h_i+r_0c_i$ and $Z_i=z_i-r_0q_i$, with $r_0=0.2997$ used only to register those endpoints.

## Directed length recurrence

Partition the true height interval into $N$ equal panels. Store the integer bins of $q$ and $Y$ at both ends of each panel. Given compatible endpoint bins, $|q_Z|\le1/r$ gives a lower and an upper bound on $q$ throughout each of four subdivisions by taking the intersection of the two cones from the panel ends. Since $q/c$ is increasing, interval integration encloses the full horizontal displacement. For a fixed $0\le\lambda<1$ the adjusted length integrand is $(1-\lambda q)/\sqrt{1-q^2}$. Its derivative is $(q-\lambda)/(1-q^2)^{3/2}$, so its maximum on each enclosed interval occurs at an endpoint. Integrating its upper bound, then rounding upwards to a multiple of $10^{-6}$, gives each edge weight.

A dynamic program maximizes the adjusted sum over all reachable successive bins. For a step with horizontal displacement in $[a,b]$ and horizontal resolution $M$, the change of the floor bin is in $[\lfloor Ma\rfloor,\lceil Mb\rceil]$. The recurrence allows every such integer, even if an intervening true path fails some additional geometric condition. Every real admissible mirror therefore supplies a path in this enlarged finite graph. Only the directed true end bins are accepted. Adding $\lambda(Y_1-Y_0)$ recovers an upper bound on the true free length. The independent choices $\lambda=0,0.35,0.65$ give three upper bounds; their minimum remains valid. Then add the verified short native shoulder and the rigid cap arc.

Each finite graph uses Arb for its geometric interval endpoints and costs, and integer maximum propagation. The stronger reported pass has $N=48$, angular-component bins of width $1/384$, and radius bins of width $1/1536$. For $H_0=1.30$ this gives 32,132 possible angular-bin transitions per panel before restricting their reachable horizontal intervals. The attained upper bound on the free length is $0.830549$, and the complete ring-to-pole path is shorter than $1.754274$. The terminal material chord $\sqrt{R_{23}^2+(H_1-Z_{23})^2}$ must not exceed this upper bound times $\sqrt{(1+\varepsilon)/(1-\varepsilon)}$. This proves the exclusion stated above.

## Four translated initial disks

Translate the whole initial hard disk and its cut together, preserving its shape, end tangent and cap-arc length. The actual physical height span of the free mirror changes by $H_0-1.30$. For each row below, the necessary rolling radius was taken as the larger of the directed lower bound $R_{23}/5$ and $H_0/5$, the latter coming from the two reflected poles.

| Actual initial pole $H_0$ | Upper bound on complete initial path | Necessary upper bound on $H_1$ at $10^{-6}$ |
|---:|---:|---:|
| 1.30 | 1.754274 | 1.186966 |
| 1.335 | 1.790725 | 1.245203 |
| 1.36 | 1.814838 | 1.282763 |
| 1.39 | 1.846166 | 1.330551 |
| 1.42 | 1.876350 | 1.375624 |

The new $H_0=1.39$ and $H_1=1.27$ pass this necessary comparison with room. Whether they realize an admissible closed family depends on their actual intermediate surfaces and common material tensor.

Run 47506240591, job 145631057842, used 51.870084214 science seconds. The verified input consists of the earlier 6,269-byte exact-cut summary. The new 17,053-byte directed result has SHA-256 `0dd0b1591d2d508188e2677cae54b323ee44fca81c6f807122f92f56e04c01e4`. Artifact 15926736698, 6,901 bytes, has ZIP SHA-256 `f07118baaf0c2b7ddaf507fa771dd6d24e68155937466b9c4d253a540caa1317`.

[Official computation](https://github.com/Rogerhu12/math-research-public/actions/runs/47506240591)
