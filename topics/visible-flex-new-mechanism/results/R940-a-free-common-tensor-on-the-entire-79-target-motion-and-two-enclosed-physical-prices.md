# The target-79 motion and two enclosed physical prices

## Definition

Keep the material labels, background links, 123 compact position terms, affine interpolation of the 72 additional position arrays and exact quintic polar interpolation of [the preceding trajectory](./R940-one-material-tensor-for-the-72-control-sphere-motion-with-a-sharp-two-pose-test.md). Replace its entire 72-row array by the cumulative target-79 coefficients. There is no additional copy of the previous array. The file safeguarded-pressure.npz is from [run 49239122463](https://github.com/Rogerhu12/math-research-public/actions/runs/49239122463), job 151481080951. The [reproduction notes](../notes/R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md#continuing-the-matched-rays-with-true-position-and-curvature-inequalities) give the generating procedure. The number 79 designates an optimization parameter.

| Object | SHA-256 |
|---|---|
| Archive 16730305272 | 291c825a9ff61b848234f739981f8273c70d0c8c1535f026d14af3c117ac4f31 |
| File | 196e62a219f9730cb91b35d514b02f180e3e1a15e845e9465a8dc6dcb754a306 |
| $72\times1629$ binary64 position controls, little-endian row order | 2c5d4dddb7fa902c6e9ff529696229a7b73a8557c0e379f69ba441450ca4d5c7 |

The same exact control checks give symmetry at the middle and the same endpoint, waist and polar compatibility. The family is continuous in spatial $C^2$.

## Two-pose obstruction and an entire-time comparison at one label

**Proved by interval arithmetic.** At the material label
$$
 v=.057578363636363636,\qquad 480\phi/\pi=48+2/3
$$
the infimum of the maximum relative error over a single positive comparison form for the full motion lies strictly between $84.24559582$ and $85$ ppm. In particular the lower bound applies to **every** global common metric on this motion.

Use the material frame $(\partial_v/L,\partial_\phi/C)$ from the preceding trajectory and drop the final common spatial scaling. For the direction $(\cos\alpha,\sin\alpha)$, $\alpha=3419\pi/4096$, the [point verifier](../scripts/r940_one_coordinate_invariant_metric_center_from_the_full_time_bernstein_inequalities.py) at 77a5d2d76dc1434fab0e90faf36b8dd4200fd754 gives strict squared-length intervals
$$
\begin{aligned}
 t=44.8:\quad& .7257360548235713132 < A < .7257360548235713134,\\
 t=0:\quad& .7256137849915604790 < B < .7256137849915604792.
\end{aligned}
$$
These are direct evaluations on an interior cubic time and the true new initial pose. A common metric must have relative tolerance at least $(A-B)/(A+B)$, giving the stated lower bound.

For the upper bound take the following three exact hexadecimal binary64 entries of a symmetric matrix in order $11,12,22$.

```
0x1.b2a5a39a2ce8ep-1
0x1.8786a1f908866p-3
0x1.047278aa633aap+0
```

They are suggested by Newton iteration for the [finite log determinant problem](./R940-a-coordinate-independent-common-metric-from-finitely-many-time-Bernstein-inequalities.md) with depth nine and 332800 control matrices. Their exact feasibility at this point is checked independently. For each time Bernstein control $B_j$ of the Gram matrix require both $(1+\epsilon)h-B_j$ and $B_j-(1-\epsilon)h$ to have positive upper left entry and determinant at $\epsilon=85\cdot10^{-6}$. On failure subdivide the time interval by de Casteljau without changing the stated matrix. All 142 links pass with 152 leaves, maximum depth five. The computation uses the same Arb models as the earlier trajectory and exact rational conversion of the three returned entries. Neither convergence of Newton iteration nor an optimality assumption on either witness is needed. The check is [run 49247109277](https://github.com/Rogerhu12/math-research-public/actions/runs/49247109277), job 151507683881.