# Vertical and horizontal rim velocities on three actual initial stadium caps

On the original 64-point rim the natural change of the weak horizontal half-diameter is $3.06840910$ per unit phase. A nonaffine vertical rim speed of peak $1.423415$ realizes the entire horizontal motion after projection onto the tangent space of the initial rim polygon. The maximum component residual is $5.27\,10^{-13}$ and every original cap triangle has relative first metric variation below $2.90\,10^{-13}$. The projection changes the original sampled smooth horizontal target by $.026112$. Its coarse-to-fine values and the convergence limits of this computation are recorded below.

## Original material and linear problem

Start from the initial phase of the smooth asymmetric cut cap, with the physical base at $y=1.34$. Use the 16- and 32-point initial triangular meshes with their explicit source identifiers. For the 64-point input restore the initial source vertices, add the original $1.34e_y$ world translation, and use the oriented, unreflected upper hull of those vertices. In each case all original boundary labels are retained in their arclength order. The physical waist field and its ten variations are read from the retained 1536-point initial field.

For each initial mesh edge $(i,j)$ with unit direction $e_{ij}$ impose $e_{ij}\cdot(V_i-V_j)=0$. Remove the two horizontal translations and rotation about the vertical axis by three orthogonal rim gauges. Let the columns of $K$ span the nullspace of these equations, and let $B$ and $H$ select the vertical and horizontal rim components. Singular value decomposition gives the whole-vertex transfer $K(BK)^\dagger$ and the horizontal transfer $T=HK(BK)^\dagger$. Rank uses a relative singular value tolerance of $10^{-10}$. Every unit vertical input is separately tested on both native material edges of every original triangle after transformation to its orthonormal tangent frame.

| Rim vertices | Cap vertices | Dimension after three gauges | Rank of vertical trace | Rank of horizontal transfer | Max first Gram for all unit loads |
|---|---:|---:|---:|---:|---:|
| 16 | 51 | 16 | 16 | 13 | $2.31\,10^{-13}$ |
| 32 | 117 | 32 | 32 | 29 | $1.79\,10^{-12}$ |
| 64 | 244 | 64 | 64 | 61 | $1.38\,10^{-11}$ |

All six spatial rigid velocities reproduce their horizontal boundary components modulo the three gauges, with maximum discrepancy $5.69\,10^{-12}$. The kernel with prescribed zero vertical data is trivial on all three finite triangulations. The smooth cap has additional normal speeds supported inside an open planar face. Their footprint does not affect its horizontal rim. The proof at the smooth body allows for these fields. [Boundary uniqueness on the actual cap](R940-finite-nonplanar-waist-steps-measure-the-whole-stadium-metric-and-a-single-vertical-rim-velocity-determines-the-convex-cap-response.md)

## The natural and controlled inputs

The initial natural horizontal target includes the registered phase speed $.32/.95$. The return used in the previous experiment would carry the derivative $\delta C+1.34\,\delta V_0$ to the upper rim. Its vertical component vanishes in the natural direction. In the following experiments the vertical component of the upper rim is a free unknown, except in the last row of the discussion. A smooth unit-speed planar curve generally changes its sampled chord lengths at first order. To keep this effect visible, compare the raw horizontal target against its Euclidean orthogonal projection onto the kernel of the polygon boundary-edge derivative matrix.

| Rim vertices | Largest correction to smooth target | RMS residual of raw horizontal target | Peak $B$ for projected target | Peak $B$ with only four axial velocities prescribed |
|---|---:|---:|---:|---:|
| 16 | .118798 | .040068 | 1.958280 | 1.746429 |
| 32 | .066362 | .020006 | 1.520936 | .835921 |
| 64 | .026112 | .007247 | 1.423415 | .489924 |

These values of $B$ are from minimum Euclidean coefficient-norm solves; they are feasible peaks and do not optimize the peak norm. All four axial velocities match to $1.21\,10^{-13}$ on the fine grid when their common horizontal registration is free. On the projected full-rim target the corresponding three maximum horizontal component residuals are $1.43\,10^{-14}$, $7.73\,10^{-14}$ and $5.27\,10^{-13}$.

When the nine four-mark-preserving waist controls are instead carried through the old prescribed return, each supplies its coupled horizontal and vertical velocity at the rim. A least-squares fit of that forced combination to the actual cap response, with the natural coefficient one, leaves fine-grid RMS $1.74757$ and peak component $4.05752$. This value is limited to that return and that nine-dimensional family. The resulting fitted vertical speed peaks at $.000739$. A return with independently varying material shape can supply different outer data.

The transfer and the exact discrete face checks are properties of three finite PL reference metrics. A limit smooth velocity or a finite common-metric return has not been constructed by these solves. In particular the three grids do not give a uniform derivative or curvature bound for their recovered vertical speeds.

## Reproduction

[Source](../scripts/r940_recover_the_vertical_to_horizontal_boundary_velocity_map_on_three_actual_initial_convex_stadium_cap_meshes.py), [input](../computations/r940-whole-original-cap-vertical-dirichlet-comparison-at-three-resolutions.json), and [run 47725506898](https://github.com/Rogerhu12/math-research-public/actions/runs/47725506898). Job 146322747963 used source blob 579444af21f6e21798453053e6223d4ebf50197b. Artifact 16018929687, 1281461 bytes, SHA-256 829e78d98d0a46acd9a9f4986343be1f9cec035a4eb6197c2c3ff3830bd2f149, includes each full response matrix, every resolved velocity field, original faces, gauge, projected-rim operator and independent waist responses.
