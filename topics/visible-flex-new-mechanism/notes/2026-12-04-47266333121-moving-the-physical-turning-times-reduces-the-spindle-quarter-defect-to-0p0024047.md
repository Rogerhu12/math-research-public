# The moving physical turning times leave one strict quarter-latitude frame obstruction

[Run 47266333121, job 144817739228](https://github.com/Rogerhu12/math-research-public/actions/runs/47266333121/job/144817739228) completed successfully on 2026-12-04 at 04:25 UTC. The selected $P=.55$ physical mirror curves and common radius still exclude an exact thick completion. The definite-curvature coupled frame-and-position test has a positive lower bound of **0.00240469692017861**. The preceding fixed-time attempt had a lower bound of 0.02435680817 on another physical profile. The signed and ordinary rotation-only tests gave a strict point exclusion in that earlier attempt. Neither produced a strict point exclusion for this new profile, and their full-cell lower margins remain unresolved.

## Geometry and work

The stored input was the four-step geometry from [run 47261584049](https://github.com/Rogerhu12/math-research-public/actions/runs/47261584049), including its actual 103-node rational radius and both registered unit-speed mirrors. The optimizer changed the 52 strictly ordered coarse turning times, with the two ends held fixed, through one spline deformation shared by the two material mirrors and the actual radius. Each intermediate knot bisects its coarse physical interval. All previous endpoint corrections, shoulder and spindle developments, and complete-surface trials were reused without another solve. Four new linear programs proposed simultaneous clock, shape, radius, length and height changes. Each admitted all four nonlinear trials on the eight physical endpoint constraints. The selected fractions were $0.60,0.60,0.33,0.33$. The saved summary contains their control vectors, restoration histories and working-family readouts.

The final $L=0.8956701894353966$ and $H=1.219983998933501$. The maximum normalized knot displacement was $0.008451457517030136$. In physical arclength the four interior zeros of the two turn carriers moved as follows.

| Full knot | Mirror index | New minus former physical arclength |
|---:|---:|---:|
| 4 | 0 | -0.003047172226451445 |
| 32 | 1 | 0.0007502223766187006 |
| 60 | 0 | 0.006109880504074044 |
| 82 | 0 | 0.000458259694132956 |

The common sign junction at index 4 retained exact coefficient zero. The terminal radius and slope equal the prescribed dyadics after exact two-moment correction at coefficient pivots 97 and 9. Each of the two independently integrated terminal headings and four terminal position coordinates differs from its registered finite target by at most $1.602\times10^{-13}$ under directed bounds. This is a terminal enclosure. It does not identify the numerical endpoints with the prescribed exact end curves. The two independent evaluation grids gave maximum ordinary hard errors $5.56\times10^{-16}$ and $1.00\times10^{-15}$ and maximum measured physical excesses $0.00231378113$ and $0.00237594665$.

## Directed exclusion

The common profile has 102 polynomial spans. Each was split into 24 equal subintervals; spans 96 and 99 each contain one additional rational root of the linear factor in $p''$. Splitting those two subintervals at their exact roots gave 2450 cells. No positive-curvature region was dropped for bearing a small coefficient. The two retained poles give $D\ge 2H=5494319482994883/2251799813685248$ and hence the permissible absolute principal-curvature bound $B=22517998136852480/5494319482994883$. The whole mirror axes lie inside radius $1.147039$; both exact Bernstein axis-shape budgets have positive margins at this $B$.

At the midpoint of span 33, subcell 21, the true physical station is
$$
s=4423439159794234469280757639060307/15576890575604482885591488987660288 .
$$
Here $p=0.8315786183942513$, $p'=0.04105061940386455$, $p''=-2.019584042424287$ and $K=2.428614682667084$ to the digits shown. The common normal sign on the positive-curvature latitude is $-1$. Its two mirror points give the spatial displacement
$$
Q_1-Q_0\simeq(-1.0080433155483,\,0.5879634478917,\,-0.07833571117483).
$$
Their registered relative quaternion is approximately $(0.4975135210,0.5024741749,0.6836221374,-0.1807229185)$. Full directed position, normal and tangent intervals are stored with the witness. The coupled operator exceeds its required allowance by at least $0.00240469692017861$. This excludes an exact registered completion obeying the target thickness for these curves and this exact radius, even before choosing the surface between the mirrors. It gives no specified finite lower bound on a metric approximation error.

The 512 corresponding meridians of the two hard rims gave no further independent exclusion. The negative global lift is excluded at one label, and the positive global lift remains available to this necessary test. The meridian hard-rim witness data and the whole-latitude exclusion concern different comparisons. The strict exclusion prevented a new complete-surface trial on the selected input.

## Reproducibility

Main trigger `4819206f9ad640cd705a4cea1e9d890ba6fab971`; coordinate operator `368f0e86c50ca4d163b7b83850cbfd223d953f8f`; constrained solver `f0965b5f5f217681325143a2799e84bbed3ba441`; enclosure entry `f34850358d58f331eca1898d41f96b20038023c6`; configuration `be4841b8b13e54b43fc2b3ff7173a7a82f03ae93`; workflow `b369fe85bd31345598cb4d80f4fdf37a95835f31`. The source operating on the dyadic hard-rim data used the lower height $1.205$ in this run. The scientific process took 16530456068 ns; the surrounding invocation took 17305948103 ns including that process.

[Artifact 15809705890](https://github.com/Rogerhu12/math-research-public/actions/runs/47266333121/artifacts/15809705890) has 353947 bytes. ZIP SHA-256 is `f5e381e06e5d5d158c5091729aa09d1c9b3b6d4a37115da06898146dd52d88aa`.

| Retained output | Bytes | SHA-256 |
|---|---:|---|
| `current-joint-controls.npz` | 1387 | `3c78af8648b0ca7d3686104d3553c8485ec71a9da26fe91b412cdcc3d567a5e2` |
| `new-closed-bridge-axes-and-radius.npz` | 17808 | `c57bd6da17d55e48347b1fb805b85378b003ecc4896e9d140299295e6990624f` |
| `new-exact-radius.json` | 13394 | `16723e360ed1796cfa591cc4182c9f23257af03ad55cdc041977dfe01b5a544e` |
| `new-two-changed-meridians-at-their-selected-length.npz` | 7413 | `1dd66d03833d0f917aa59c74885f4b021bd81b9ea5d2ee60a7be91f8a1e8fbf9` |
| `resolved-coupled-meridians-12.npz` | 90695 | `3a5058d52411e23ef8bb453c2e3489bbe771501080ecd644cdba2263f5cc6213` |
| `resolved-coupled-meridians-20.npz` | 149354 | `6a52eda843ab5ca93863a8f9cbe987c3eaf06d80a9b2b91e7c32f6d620c30522` |
| `summary.json` | 355304 | `b3a29bb0c72b7cb2eccb89816a5c4fa11c2f1165a96202b4ac0ca107d0fb5f76` |

The full NPZ stores the expanded rational physical knots, both piecewise-linear multipliers and the exact profile. The raw NPZ retains the moved coarse clock, the geometry coefficients and the template needed for exact expansion. The rational-radius JSON records the canonical shared reference, including the two exact endpoint restorations. These files distinguish the new object from the inherited fixed-time curves.
