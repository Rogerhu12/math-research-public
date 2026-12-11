# R2213. Exact whole-time principal curvatures at the poles and four waist marks

At both poles and all four equatorial axis marks of the pinned R2142 physical motion, both absolute principal curvatures are strictly below 3 on the entire time interval. The upper bounds for the six distinct directions, including their reflected copies, follow. Each number was rounded upward to seven decimal places.

| Time slab | Pole, first direction | Pole, second direction | Positive $x$ waist, meridian | Positive $x$ waist, waist | Positive $y$ waist, meridian | Positive $y$ waist, waist |
|---|---:|---:|---:|---:|---:|---:|
| $[0,1/4]$ | .3441379 | .5501891 | 1.0189503 | 2.5228776 | .6829384 | .5885733 |
| $[1/4,3/4]$ | .5236522 | .4477636 | 2.3009388 | .9401245 | .5862364 | 1.1796436 |
| $[3/4,1]$ | .6376543 | .2942651 | 2.9953391 | .4163455 | .2924821 | 2.9171135 |

The two vertical mirrors and the waist reflection identify the remaining three physical labels. At each named label the two tangent vectors are parallel to distinct coordinate axes, and the normal is the remaining coordinate direction. Reflections force the mixed first and second fundamental coefficients to vanish. Thus for either coordinate direction, with signed tangent component $a$ and normal-coordinate second derivative $c$, the absolute principal curvature equals $|c|/a^2$.

Contract each of the three archived basis arrays and the actual saved position words by exact rational arithmetic on their dyadic entries. At a pole only radial modes zero, one and two contribute. For a disk Jacobi word $y^mP_j^{(0,m)}(2y^2-1)$ with physical radius $r=Ry$, mode one supplies $(-1)^j(j+1)/R$ to the first derivative. The second derivative coefficients are $2(-1)^{j+1}j(j+1)/R^2$ for mode zero and $2(-1)^j\binom{j+2}{j}/R^2$ for mode two. The two axes take the sum and difference of those normal coefficients. At the waist use the exact allowed Chebyshev endpoint jets and angle $0$ or $\pi/2$. The R2151 opposite-end Hermite repair leaves these allowed waist jets and all disk jets intact.

For each binary-node time grid define the polynomials $d(t)=\sum_i b_i\prod_{j\ne i}(t-t_j)$ and $p(t)=\sum_i b_i f_i\prod_{j\ne i}(t-t_j)$, dividing both by $d(0)$. These reproduce the stipulated alternating endpoint-halved barycentric formula exactly. On each original slab multiply the original denominator by both such $d$ to obtain $D$. Write $a=P_a/D$ and $c=P_c/D$. The program verifies denominator positivity by rational Bernstein coefficients after restriction where necessary, and bounds $|P_cD|/P_a^2$ by the largest absolute ratio of equal-degree Bernstein coefficients. The denominator controls of each squared tangent are positive. A positive weighted convex combination of the control ratios gives the continuous rational value. All eighteen curvature comparisons pass on the full native time slabs with no further curvature subdivision.

[Run 48873029161](https://github.com/Rogerhu12/math-research-public/actions/runs/48873029161), job 150294296783, artifact 16569690046, ZIP SHA-256 `e3f65c516c94538a6e01ef65eabbc363cf66e85ca63d3552baf54f27dd0c0e8f`. Restore [the exact evaluator and archived input loader](../notes/r2213-184.json). The full ordered basis digest is `3d4125773d6d8ce92c58809c041351878c0237f6e37af302093acb9c85d4a616`. R2217 treats every intermediate angle on the waist.
