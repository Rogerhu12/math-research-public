# Two finite return loads move the original cap mesh and give a smooth registered collar

We used the two independently computed vertical rim velocities $B(s)$ from the moving stadium return. For each load and each time, the cap calculation preserved the original lengths of all 665 edges of the initial 244-vertex upper mesh. A second calculation constructed a closed spatial curve through its 64 moving boundary vertices, preserving the original arclength of every interval between consecutive material labels. This curve carries a smooth flat collar with an explicit metric. At $t=.0001$ both loads preserved the sampled collar Jacobian and curvature through depth $.10$. At $t=.0005$ the same depth exhibited a fold for each load. The shared data between the smooth collar and the polyhedral cap consist of the 64 labeled positions. A smooth cap matching its complete boundary derivatives remains open. [The two actual return fields](R940-a-fully-moving-stadium-return-can-hit-both-physical-rims-with-a-nonaffine-cap-height-but-retains-large-first-strain-and-focal-variation.md).

## Original mesh and smooth boundary

Let $v_i(t)$ be the 244 spatial vertices. We solved for their full coordinates using the 665 initial edge lengths, 64 vertical values $v_i^y(0)+t B_i$ and three horizontal Euclidean gauge equations. The square system has 732 unknowns and 732 equations. Its 422 actual triangular metrics, orientations, and all face–vertex supporting inequalities were evaluated after the solve.

For the smooth receiver, interpolate the genuine 384-site velocity by a periodic Fourier series. Add the periodic interpolant of the 64 remaining vertex discrepancies. This gives exact values at the material stations. On each initial smooth arc $I_i$ of length $L/64$ add $\alpha_i\chi(v)n_i$ with $\chi(v)=4096v^6(1-v)^6$, $0\le v\le1$, and $n_i$ the original midpoint principal normal. The added field and its first five derivatives vanish at both ends. The derivative of arc length with respect to $\alpha_i$ at the reference is
$$
-\int_{I_i}\chi(v)\kappa(s)\,N(s)\cdot n_i\,ds<0 .
$$
Indeed, the original planar curvature is in $[1/23,1]$, and the normal angle from the midpoint is at most $L/128<.157$. Thus nearby supplied vertex values have exact smooth arc corrections by the implicit function theorem. The computations used a 48-point Gauss rule per arc for the corrections, followed by an independent 80-point rule. Reparametrization by the actual smooth arclength gives a periodic material coordinate $a$. All 64 prescribed stations then retain their reference labels.

For the corrected curve $\gamma(a)$ let $T,N$ be its unit tangent and principal normal, $V=N\times T$, $k=|\gamma''|$, and $q=-\tau/k$ with the Frenet torsion $\tau$. Define
$$
Y(d,a)=\gamma(a)+d(V+qT),\qquad x=a+dq .
$$
The identity $(V+qT)'=q'T$ gives the exact metric $dx^2+dd^2$ wherever $1+dq'>0$. In the material coordinates $(d,x)$ the first derivatives are $V,T$, with second derivatives $(q^2,-q,1)kN/(1+dq')$. The only nonzero principal curvature in magnitude is $k(1+q^2)/|1+dq'|$. This calculation distinguishes motion of the ruled surface from motion of its material angular coordinate.

## Measured ranges

| Return load | Time | Largest triangular metric error | Largest support violation | Minimum $1+.10q'$ | Curvature at the rim | Curvature at depth $.10$ |
|---|---:|---:|---:|---:|---:|---:|
| 0-0 | .0001 | $4.04\cdot10^{-13}$ | $1.78\cdot10^{-15}$ | .86920 | 1.000675 | 1.000672 |
| 2-1 | .0001 | $2.55\cdot10^{-14}$ | $1.78\cdot10^{-15}$ | .97644 | 1.000719 | 1.000739 |
| 0-0 | .0005 | $2.92\cdot10^{-14}$ | $1.78\cdot10^{-15}$ | −942.42 | 83.720 | folded |
| 2-1 | .0005 | $1.89\cdot10^{-12}$ | $1.78\cdot10^{-15}$ | −.66272 | 1.008318 | folded |

Each measured minimum uses 49 parameter stations on each of the 64 arcs. For load 2-1 at $.0005$ a narrower collar of depth $.025$ had a positive sampled Jacobian of at least $.58431$ and sampled curvature at most $1.00832$. For load 2-1 at $.001$ the arc equations still closed, although the rim curvature reached $1.2853\cdot10^7$. In the successful rows the largest independent arc-length discrepancy was $5.22\cdot10^{-15}$ and the largest coordinate discrepancy at any marked station was $8.89\cdot10^{-16}$. These are floating-point evaluations. The local exact arc-correction theorem supplies no certified numerical continuation radius.

Both discrete cap branches solved through $t=.1$ even after the chosen smooth arc ansatz failed. At $.1$ the two triangular metric errors were $5.06\cdot10^{-14}$ and $2.30\cdot10^{-14}$, whereas the support violations were $.86736$ and $.01656$. All-edge isometry on this mesh permits a change in its convex branch. These tests concern the stated two cap loads and local collar construction. The complete closed surface, its common metric, the nonlocal tube, and refinement in time and material resolution require further work.

## Reproduction

[Finite solver](../scripts/r940_move_every_vertex_of_the_original_convex_cap_with_a_true_return_height_trace_and_bend_a_flat_cylinder_through_its_moving_rim.py), [input](../computations/r940-nonlinear-original-cap-and-flat-collars-driven-by-the-measured-moving-return.json), [workflow](https://github.com/Rogerhu12/math-research-public/actions/runs/47727294197).
Source blob c196e75f3d742b924bdffdb6a207a199903ff457, trigger 82898f00a6414b6b9f8c21d6a46974da7c0b9865, job 146328386444. Artifact 16020231553 contains 18372782 bytes with SHA-256 1678439d5e6b8b3733ea246bd1f9e81a45b1824b3a9e0aed7e9a244eb8dbcb38. The JSON includes all twenty attempted combinations and each failed arc search. The individual successful spatial fields store the material positions, the cap triangles, the corrected arc data, and physical collar derivatives at five depths.