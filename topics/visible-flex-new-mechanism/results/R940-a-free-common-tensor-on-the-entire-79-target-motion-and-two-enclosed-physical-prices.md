# The target-79 motion and two enclosed physical prices

**Proved by interval arithmetic.** On this new physical movie the infimum over single comparison metrics of the maximum relative spectral error is strictly between 84.24559582 and 85 ppm. One smooth metric realizes the stated strict upper bound. The family is continuous in spatial $C^2$, consists of embeddings with $D_0<2.986650$ and has $\operatorname{reach}(Y_t)\ge .2986651>.1D_0$ at every time. At a common time $\delta_{\rm mat}>.30008D_0$ and $\delta_{\rm E}>0$. The target of one ppm and convergence to solver precision at fixed metric remain open.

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

## Joint verification on the full motion

Let $W$ denote the original background middle Gram matrix in the unscaled material frame. We seek one $h$ giving
$$
                  (1-\epsilon)h\prec G_t\prec(1+\epsilon)h             \tag{1}
$$
throughout the full family, where $G_t$ is the Gram matrix of the new position and $h$ is independent of $t$. The global physical scale multiplies all these matrices by its square when restored.

### A product calculation in three Bernstein coordinates

Use the [joint derivative controls](../scripts/r940_direct_tensor_bernstein_products_of_material_derivatives_with_the_full_common_center.py) and [complete driver](../scripts/r940_common_tensor_and_principal_curvature_certificates_for_the_79_target_moving_trajectory.py) at 497321121581fc3a44c1e5bf89e1f0025adf2d00. The latter compiles the material and geometric routines together. Use the same pinned analytical readers as for the preceding motion, with the new coefficient array specified here. Pair every angular panel $j=0,\ldots,119$ with $239-j$. The time and material exchange negates the local angular argument and the angular column of the differential. The orthogonal Cartesian exchange drops out of every Gram matrix. Read both halves at the first label in the pair. Exchanging the labels gives the other one, with the same admissible errors by pullback.

The position controls in time are the two new endpoints on the affine links. For a cubic link, add $(1-i/3)B_k+(i/3)B_{k+1}$ to its original degree-three position control numbered $i$, where $B_k$ is the full displacement at the $k$th vertex. This includes the exact polar rule and the compact terms where applicable. We enclose the two differential columns, using $\partial_\phi/(C\rho)$ on the terminal radial span in place of $\partial_\phi/C$. Cancel the known pole factor before testing the limit.

There are $1+2\cdot44+2\cdot28\cdot4=313$ input differential arrays including the old reference differential for $W$. Elevate each column to degree five in radius. In the local angular argument $x\in[-1,1]$ take the powers zero through three, convert them to cubic Bernstein form and add the interval enclosure of all higher powers to every coefficient. The interval models and derivative enclosures use the same Arb procedure as in the preceding motion. In particular the remainder need not be a polynomial of degree three. For each actual angular value its residual can be used in all four coefficients, and is contained in the interval added to each. The binary64 exports strictly enclose the Arb endpoints. The compiled interval arithmetic and padding are those of the [previous whole-position test](./R940-one-material-tensor-for-the-72-control-sphere-motion-with-a-sharp-two-pose-test.md).

Take the degree triple $(d,5,3)$ in time, radius, angle, with $d=1$ or $3$. For two vector-valued Bernstein arrays $P,Q$ of this degree, control $k$ of their dot product equals
$$
  \sum_{i+j=k} \left(\prod_{\ell=1}^3
    \frac{\binom{d_\ell}{i_\ell}\binom{d_\ell}{j_\ell}}
         {\binom{2d_\ell}{k_\ell}}\right) P_i\cdot Q_j .
$$
This follows directly by multiplying the Bernstein basis factors. Apply the spatial part to the reference Gram $W$ as well. The kernel subtracts the corresponding reference coefficient from each time coefficient, leaving $E=G_t-W$ with $86\cdot3+56\cdot7$ controls in time at each spatial index.

On each angular Bernstein coefficient try all eleven radial coefficients. At every such spatial coefficient choose a constant symmetric $T$ by trial projections. Check the three strict matrix tests
$$
 W+T\succ0,\qquad \epsilon(W+T)\pm(E-T)\succ0 .                        \tag{2}
$$
Here $W$ and $E$ denote the corresponding coefficient enclosures. For the two sign tests include **every** time control of every link, permitting de Casteljau time subdivision up to depth nine while holding $T$ fixed. Acceptance requires strict positive leading entry and determinant through the entire family. The approximate projection steps choose trial matrices only. One angular coefficient may need a different radial subdivision from another. On angular failure bisect by de Casteljau or restart with an angular subinterval and new Taylor remainder enclosures.

For fixed material coordinates, first combine successful radial tests with the appropriate radial Bernstein weights, then combine the seven angular coefficients. Interval widths allow the actual coefficients for these coordinates. The resulting metric, the corresponding weighted sum of $W+T$ terms, is feasible at this point for all links. It also works for all time controls at uniform depth nine by further subdivision of coarser successful time tests. The limiting polar frame can be fixed along a tested approach. Thus by the [finite control theorem](./R940-a-coordinate-independent-common-metric-from-finitely-many-time-Bernstein-inequalities.md), (1) holds for a single smooth metric, and the specified unique log determinant center at depth nine gives a particular $C^1$ metric for the whole material sphere. This is a new choice of comparison tensor, independent of time and independent of the local box partition.


### Physical curvature and movement

The same driver applies the [curvature and displacement routine](../scripts/r940_preserve_the_principal_curvatures_of_the_moving_joint_trajectory_with_an_affine_lower_bound.py) on **both** panels of each pair. Its signs, affine Gram lower bound, normal projection estimate and polar cancellations are as in the [preceding full geometry proof](./R940-one-material-tensor-for-the-72-control-sphere-motion-with-a-sharp-two-pose-test.md). In particular the displacements are measured against the original motion before any of the compact terms. Their entire angular hull and all radial coefficients are tested at every first-half vertex. Their affine time interpolation and the exchange cover the entire film. The principal curvatures are tested on the actual affine and cubic links with both signs at radius $.2986652$.

[Run 49246189394](https://github.com/Rogerhu12/math-research-public/actions/runs/49246189394) splits the first angular indices $0\le j<120$ by their residue modulo four. Each pair has $0\le k<102$. The count of paired cells is 12240, giving 24480 separate spatial cells in the octant.

| Residue | Job | Paired cells | Counts by bound in ppm | Focal leaves | Output JSON SHA-256 |
|---|---:|---:|---|---:|---|
| 0 | 151504615599 | 3060 | 3059 at 85, 1 at 86 | 886290 | 9375a693a6ead9cd4390b2cb08f3d190b81bc16da0b0f9841b478997a6d9ad57 |
| 1 | 151504615987 | 3060 | 3060 at 85 | 881024 | 94241826d9fe2f37d012cd6a8762039155ff02593bc529f367a882d9d93b42e7 |
| 2 | 151504615941 | 3060 | 3060 at 85 | 887320 | d8fe11efe72b35486d374ae0a3e8ff00dc56a71cba01ebfa54c1aa19acb117bd |
| 3 | 151504616165 | 3060 | 3060 at 85 | 885183 | 042c2c0e6018c735b0ad7898c5ba326773f4e988c285b2dacaaef693c3e6e020 |

In the tabulated run 12381 successful angular boxes contribute 90414 accepted radial blocks in the material test. The focal calculation accepted 3539817 leaves. Every spatial cell passed both its displacement and curvature tests. The [107-millionths transfer theorem](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md) therefore proves the embedding, reach, diameter and simultaneous displacement conclusions.

The sole paired cell requiring 86 ppm in that run was $j=48,k=32$. The [refined test](../scripts/r940_refine_the_steep_material_cell_and_check_the_full_two_time_price_on_the_lifted_control.py) at 218a87a4cee5663b713166d84e36a9884f349194 increases the iteration cap for choosing a trial matrix from 19 to 130, takes the last projection radius at .99993 times the nominal tolerance and allows radial subdivision to depth eleven. The strict acceptance inequalities and the physical inputs are unchanged. At **85 ppm** this cell passes on eight angular boxes with 148 accepted radial blocks. The maximum depths used are three angular restarts, four radial subdivisions and nine time subdivisions. This calculation is [run 49249730829](https://github.com/Rogerhu12/math-research-public/actions/runs/49249730829), job 151516471535.

Thus use $\epsilon=85\cdot10^{-6}$ in (1) and (2), using the refined strict test on the one exceptional cell. The same reference trajectory, tolerance and time subdivision depth nine specify the comparison tensor for any subsequent fixed-metric tests.