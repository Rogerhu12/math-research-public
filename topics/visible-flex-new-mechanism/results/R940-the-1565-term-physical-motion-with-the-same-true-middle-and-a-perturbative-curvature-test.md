# The 1565-term physical motion with the same true middle and a perturbative curvature test

**Proved by interval arithmetic.** Keep the true middle metric $g$ on the same full closed material sphere as in [the 123-term motion](./R940-a-free-initial-vertex-and-123-compact-terms-lower-the-whole-sphere-motion-below-95-ppm.md). For the following new family $Y_t$,
$$
 92.032 < 10^6\sup_{p,t}\left\|
 g^{-1/2}(Y_t^*e-g)g^{-1/2}\right\|_{\rm op} < 92.05.
$$
These are $C^2$ embeddings, continuous in spatial $C^2$. They satisfy $D_0<2.986650$ and $\operatorname{reach}(Y_t)\ge .2986651>.1D_0$ at every time. At a common time $\delta_{\rm mat}>.30008D_0$ and $\delta_{\rm E}>0$. The old supremum exceeded 94.371 ppm. The one ppm target and continued precision refinement remain open.

## Physical increments

Concatenate the three files defining the 123-term motion and then the two below. All terms are actual Cartesian position increments in the same labels and units. The [construction and numerical search](../notes/R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md) gives the generating programs and parameters.

| File | Run | Additional terms | SHA-256 |
|---|---:|---:|---|
| curvature-5.json | 49233692082 | 643 | 21fee5bfc4bce94e7e909c903df7b29ea88258717da7b6d7881276414909772a |
| unequal-7.json | 49234942275 | 799 | a5e5967132834a30ea54a2eb0bbc48effe2fc6f7e89caf1e99902d9981058e63 |

Both files are cumulative within their own run. Use the exact decimal amplitudes times $10^{-9}$, with the same compact splines, material reflections and continuous time weights as before. Thus all 56 cubic pieces retain the strict 91 ppm bound proved for them in the preceding result. The time exchange preserves the common metric. The support and parity checks are unchanged, including the flat and odd profiles across the waist and zero terms near either pole.

## A local bound for the change of shape operator

Let $X$ be the [uncorrected background](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md) before any of the 1565 increments. In a regular cell use the same affine rescaling of the two material coordinates for first and second derivatives. Set $J=dY$, $D=d(Y-X)$. Let $m^2$ be a positive lower bound for the least eigenvalue of $J^TJ$ and set $\delta=\|D\|_F/m$. If $\delta<1$, for every unit normal $n$ of $X$ the tangential projection onto $Y$ has norm at most $\delta$, since $J^Tn=D^Tn$. The whole differential segment from $J$ to $J-D$ stays regular. With corresponding orientations its endpoint normals therefore satisfy $|n_Y-n|\le\sqrt2\,\delta$. Also $|(J-D)w|\le(1+\delta)|Jw|$ for every material vector $w$.

Subtract the two normal second derivatives in the direction $w$, writing the difference as
$$
 (n_Y-n)\cdot d^2Y(w,w) + n\cdot d^2(Y-X)(w,w).
$$
Since the original absolute principal curvatures are at most $1/.298773$, the new ones are bounded by
$$
 \frac{(1+\delta)^2}{.298773}
 +\frac{\|d^2(Y-X)\|_F+\sqrt2\,\delta\|d^2Y\|_F}{m^2}.
$$
The second-derivative norms here count mixed entries twice under the square root. This comparison does not require a bound on derivatives of the shape operator.

For the numerical test, hull both time endpoints and all six radial Bernstein controls of each jet component over the angular interval. The minimum of the two Gram diagonal lower bounds minus the absolute off-diagonal upper bound supplies $m^2$. Try this bound first at threshold $1/.2986652$. On any failure of the hypotheses or comparison, apply the full direct interval test of both signs of the second fundamental form at radius .2986652 from the [first 13-term proof](./R940-thirteen-compact-position-changes-strictly-lower-the-whole-closed-motion-below-100-ppm.md), with radial and time depth limits 14 and 12. The additional comparison uses the same outward padded interval operators.

## Exhaustive material and time coverage

Use the [computations in run 49237169626](https://github.com/Rogerhu12/math-research-public/actions/runs/49237169626), its [workflow](https://github.com/Rogerhu12/math-research-public/blob/bf73cb88ae81011f5a0c141081429d55df82e8d7/.github/workflows/angular-projection-at-seventeen-spheres.yml) and its [interval script](../scripts/r940_accumulated_affine_ceilings_at_each_contact_with_a_direct_curvature_fallback.py). Start from the verified 13-term ceiling table. Include every cell touched by any of the additional terms, plus each cell with an old ceiling above 92. If the old ceiling exceeds 92, retest all 43 links of that cell. Otherwise retest every link touched by any of the 1565 terms, using the old estimate for every other link. The packed Gram difference array contains these retested links followed by zero differences, which place no restriction on the actual tests. Use angular refinement parameter 6 and levels 92 through 96 ppm. In every retested cell check curvature for all links affected by any term, independently of the Gram result.

| Angular residue modulo 4 | Job | Cells retested | Gram links | Focal blocks | By comparison | Direct leaves | SHA-256 of sector |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 151474718166 | 2745 | 107470 | 7616 | 6430 | 11094439 | a93da962d6a72e6ceae5759561a48c0d4a7082679cdc4808784c44f9512776c0 |
| 1 | 151474717841 | 2815 | 109764 | 7582 | 6535 | 5522920 | 4593a7c67bd09a43d79c4a4d06c2b8442888879bea811dd3d1f73bc1d3d53c3b |
| 2 | 151474718070 | 2763 | 107298 | 7404 | 6245 | 9768920 | cf4a0df373c5902fe8f2d8fae6050df33443d15acf99a04a9b8a289b725a979f |
| 3 | 151474718097 | 2729 | 107075 | 7327 | 6075 | 14299438 | 17b2a7efaa4be52bd46ee8d290018e5533b08fe574238de5ab98760beb744985 |

The 11052 retested cells needed 431607 Gram links. All 29929 changed focal blocks passed, 25285 by comparison and 4644 by direct verification. The resulting 24480 material cells divide into 13428 at 90, 11049 at 92 and three at 93 ppm. The three largest ceilings occur at $(j,k)=(110,74),(110,76),(111,74)$. No boxes remain unverified.

Run the [three-cell refinement](https://github.com/Rogerhu12/math-research-public/blob/473ea686fcd2eb86158b8a347447f6a0673a04cc/topics/visible-flex-new-mechanism/scripts/r940_the_last_joint_strain_cell_and_initial_witness_in_the_1565_term_motion.py) on the same five files in [run 49239779035](https://github.com/Rogerhu12/math-research-public/actions/runs/49239779035), job 151483234985. Here all 43 links enter in each cell. The angular refinement parameter is 11 and maximum additional depth 14. All three passed at the first level 92.05 ppm. The accepted leaf counts in that order were 160, 450 and 1624. The respective maximum extra depths in angle, radius and time were $(7,5,7),(6,7,5),(10,9,9)$.

At $t=0$ in the last cell, take $480\phi/\pi=111+1/5$ and radial fraction $4/17$ on span 74. Evaluate the enclosed Gram difference $E$ in the unscaled frame of the computation with middle Gram $W$. At this point
$$
                 \det(.000092032 W+E)<-8.2864\cdot10^{-15},
$$
while both sign matrices at 92.033 ppm are strictly positive definite. This proves the lower bound on the true supremum.

The total spatial support contains 3754 cells and the sum of the absolute individual displacement bounds is below .000012815 in physical units. Thus the entire motion meets the [107-millionths test](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md), with the same three reflections. This supplies the stated geometric conclusions.
