# Broadening the physical free cap removes the detected oblique material shortcuts

For $q=43/40$ and $11/10$, a change to the initial closing cap removes every short-path witness found in an independent search through phase $0.62$. Both complete finite initial surfaces have positive rolling-radius margins, and the analytic lower bounds on marked displacement exceed $0.3D_0$. At $q=11/10$, extending the time interval to $0.70$ exposes additional short paths. This computation supplies two complete initial geometries and fixed material charts. A motion of the closing caps with a common metric remains open.

| Donor radius | New inward centers | Total centers | Diameter bound | Finite all-cell radius | Radius minus $D/10$ | Marked excess at $0.62$ |
|---|---:|---:|---:|---:|---:|---:|
| $1.075$ | 2,695 | 34,000 | 4.28375533 | .47597569 | .04760016 | .05779091 |
| $1.10$ | 2,391 | 40,019 | 4.42517787 | .47014401 | .02762622 | .07855173 |

The diameter and radius columns refer to the complete floating-point finite source cloud at working radius $R=1/2$. The displacement bounds come from the analytic Enneper disk with eight material labels. The exact contact condition for the entire analytic disk requires a separate passage from the discrete sources to their continuum. [Eight-label bound and exact all-time chord formula](R940-two-orthogonal-alignment-branches-and-an-exact-all-time-chord-formula-shorten-the-required-Enneper-motion.md)

## Change to the initial shape

The previous two-sign barriers controlled both weak axial distances. Oblique shortest paths could bypass their ends through a free region of the lower cap. The new construction moves the physical surface in that region. For a retained old surface point $Y=(x,y,z)$ with outward normal $N$ and distance $d$ from the hard patch, set
$$
\phi=\exp\!\left[-\left(\frac{|x|-.91}{.64}\right)^4-
\left(\frac{z+q^2+.16}{.62}\right)^4-\left(\frac{y}{1.04}\right)^8\right]
S\!\left(\frac{d-.035}{.24}\right),
$$
where $S(t)=3t^2-2t^3$ on $[0,1]$, extended by its endpoint values. Centers of the form $Y-(R-.14t\phi)N$ at five depths, with the two coordinate reflections, enlarge the initial body. Each selected center satisfies the hard exterior test, the reflected obstacle clearance and the diameter filter. All original inward-center constraints remain present. The hard donor is $R_z(-t)F(e^{it}z)$ and the closing cap is free. [Earlier barriers and oblique path witnesses](R940-two-smaller-free-Enneper-caps-have-complete-thick-initial-reference-spheres-and-explicit-oblique-material-shortcuts.md)

## Independent whole-surface search

The new source was applied in two different computations. The first moved the earlier stations onto the new level surface. The second independently remeshed the whole surface from its physical field on a $.043$ Cartesian grid. The new meshes have $32,210$ and $34,368$ vertices. Each search included the donor center and 540 additional labels on seven circles, including 192 boundary labels. For every pair, the largest hard chord over the *whole* time interval was computed analytically.

For each initial graph edge of chord length $d$, the path budget uses $2r\arcsin(d/(2r))$, with $r$ below the computed global finite radius. The retained physical paths are upper bounds on intrinsic distances, subject to the reported projection and numerical radius estimates. They detect an obstruction when a path is shorter than the mandatory final chord. An unsuccessful path search alone gives no lower bound on the shortest path. The implementation also takes 54 projected stations along candidate routes and runs 70 relaxation steps on the actual new implicit surface. It includes the previously obstructing material labels.

| Donor and time | Largest remote graph excess | Largest refined excess | Refined paths with positive excess |
|---|---:|---:|---:|
| $1.075$, $0.62$ | $-.00190087$ | $-.00015565$ | 0 |
| $1.075$, $0.70$ | $-.00156878$ | $-.00015565$ | 0 |
| $1.10$, $0.62$ | $-.00165920$ | $-.00014367$ | 0 |
| $1.10$, $0.65$ | $-.00165920$ | $-.00014367$ | 0 |
| $1.10$, $0.70$ | $.00513668$ | $.01203146$ | 14 |

The excess is $\sqrt{(1-10^{-6})/(1+10^{-6})}$ times the largest hard chord minus the measured initial path length. At $q=1.10$ and time $0.70$, the leading refined route joins labels 410 and 482, has initial length $2.90209835$, and faces chord $2.91413272$. At $q=1.075$, time $0.60$ already leaves $.01990331$ marked excess.

## Reusable complete fields

Each archive contains a source file `complete-positive-geometry-sites.npz`, the whole surface and actual path stations in `whole-physical-world-and-short-route-refinements.npz`, and a material disk file `whole-free-material-disk-small1075.npz` or `whole-free-material-disk-small1100.npz`. The last file contains every free triangle and world normal, one Cartesian coordinate chart for the whole material disk, and the independent analytic donor rim two-jets. Signed arithmetic at 43 dyadic bits gives a positive oriented area on every chart triangle. The two caps contain $50,785$ and $53,980$ free triangles with $871$ and $932$ rim vertices. The seam-intersection vertices differ from their exact hard targets by up to $.000982$ and $.001078$ respectively. The files preserve both coordinate arrays for subsequent matching.

The physical correction source is `aba5043a5cf8ba6dc6d46ad839747c96b796972b`. Its computation is [47770670085](https://github.com/Rogerhu12/math-research-public/actions/runs/47770670085). The independent evaluation source is `feab23693385c36a85f7f2b1368892b2e9deab46`, with computation [47773361376](https://github.com/Rogerhu12/math-research-public/actions/runs/47773361376).

| Donor | Job | Artifact | Bytes | SHA-256 |
|---|---:|---:|---:|---|
| $1.075$ | 146474748167 | 16040236707 | 8910896 | `864600c51227e472d0f7bf029a13e1b81fc369685f7621538fd1290a9ea63d21` |
| $1.10$ | 146474747770 | 16040002477 | 9397270 | `ff386f3340647e917a628d976ed83577e0097b3e93751d3f0693c812664a97d5` |
