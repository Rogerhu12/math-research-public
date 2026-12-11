# R2134. Joint physical refitting with a single initial position at every node

**Proved elimination formula and numerical comparison.** The unknowns below include the first physical position field. At each resolution it gives one reference for every time sample, but the three resolutions use different references. They test the effect of designing the metric. They cannot serve as the fixed-reference sequence of [R2130](R2130-whole-time-polynomial-refinement-at-the-unchanged-initial-metric.md). The finest sampled error is about .01877 ppm. The measured curvatures are too large for this to be an acceptable candidate.

## Common position solve

Use the separated smooth position spaces of R2122 on R2118. Write the initial configuration as $P_0+B_0z_0$ and the others as $P_i+Bz_i$. Constrain each coefficient vector by its own marked waist row. Write $b_i$ for the Gram difference between positions $i$ and 0, with all components whitened in the original R2118 metric and the off-diagonal component weighted by $\sqrt2$. Write $J_i,J_0$ for their separate positive-sign differentials. At a step minimize
$$
 \sum_{i=1}^n\|b_i+J_i y_i-J_0 y_0\|^2+
 \mu\left(n\|y_0\|_{D_0}^2+\sum_{i=1}^n\|y_i\|_{D_i}^2\right)
$$
on the marked-row kernels, with $D_i$ the normal diagonal floored at $10^{-6}$ (these $D_i$ are matrices, unrelated to diameter). Put $C_i=J_i^T J_0$ and $H_i=J_i^TJ_i+\mu D_i$. For $H>0$ and a nonzero marked row $a^T$, let
$$
 I_a(H)=H^{-1}-\frac{H^{-1}aa^TH^{-1}}{a^TH^{-1}a}.
$$
Multiplication gives $a^TI_a=0$ and $H I_a v-v$ parallel to $a$. These are exactly the constrained normal equations. Thus with $R_i=I_{a_i}(H_i)$ and $w_i=-R_iJ_i^Tb_i$, solve
$$
 S=nH_0-\sum_i C_i^TR_iC_i,\qquad y_0=I_{a_0}(S)\left(J_0^T\sum_i b_i+\sum_i C_i^Tw_i\right),
 \qquad y_i=w_i+R_iC_i y_0 .
$$
Substitution into the remaining normal equation proves the formula. Minimization in the other blocks leaves a quadratic form in $y_0$ bounded below by $\mu n D_0$ on the whole common space, so $S$ is positive definite. No inverse on a rank-deficient unregularized system is used.

An inexpensive second solve with these same factors replaces $b_i$ by the difference of the whitened Grams of the increments $By_i$ and $B_0y_0$. This difference is the exact quadratic remainder by polarization. Let its simultaneous solution be $v$. Evaluate the actual objective at steps $hy$ and $hy+h^2v$ for binary fractions beginning at one, using the printed program's damping and acceptance rule. On the first solves the three relative squared linear model residuals were .07577825, .01734074 and .00170245. The maximum absolute error of the quadratic identities was below $1.46\cdot10^{-15}$ on those solves.

## Physical validation

Each run starts at zero. The initial and later triples give shoulder degree, maximum frequency and disk Jacobi count. The grid triple counts shoulder, disk and angular nodes. The time nodes are the $n+1$ cosine nodes on the entire interval.

| Section | Initial | Others | Grid | n | Accepted |
|---:|---|---|---|---:|---:|
|0|18,17,9|35,33,18|78,56,57|11|14|
|1|21,19,11|42,39,21|94,68,68|14|13|
|2|25,23,13|46,45,25|105,74,75|16|11|

Use the independent $(213,137,157)$ grid and recompute the physical metric of the resulting first position. At every point compare the Gram with this actual reference in relative operator norm. The diameter readings are twice the maximal sampled norm, using the opposite-point symmetries. The mark reports the difference of the two half chords. The last column gives the largest norm change among three second-derivative rows. The curvatures use the actual first and second forms.

| Section | n | Peak ppm | Peak time | Initial curvature | Peak curvature | Initial diameter | Final diameter | Mark | Second derivative change |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 11 | 0.18411982 | 0.571157 | 3.170286 | 3.941848 | 3.304955 | 3.573667 | 0.6650000 | 3.776395 |
| 1 | 14 | 0.04287515 | 1.000000 | 3.241945 | 3.882272 | 3.305170 | 3.573541 | 0.6650000 | 2.062399 |
| 2 | 16 | 0.01876987 | 0.009607 | 3.041951 | 3.726632 | 3.305162 | 3.573297 | 0.6650000 | 0.623380 |

Already the initial readings exceed the curvature budgets suggested by $10/D_0$. There is no interval enclosure here. Even the independent samples flag loss of the tube margin. The very first positive time is the worst on the finest design. This makes full time reconstruction and actual curvature constraints necessary before selecting a new first metric.

## Reproduction

Use [joint.py](../scripts/r2134/joint.py) to print coupled.py as in R2130, with NumPy 2.2.6, SciPy 1.15.3 and three OpenBLAS threads. SECTION 0, 1, 2, run 48847953900 at 825ec7cd8861be8d693cf98e875ced14aa226bdd. The inputs are the same R2118 archive and state as R2122. Output ZIPs by section, artifact and SHA-256 follow.

```
Move 0 16555963434 3f73920e02f5e2a459f064da4c007441a48df7abc857ca0991b2606f41df7159
Move 1 16555649315 264cb8b9f69eb63eeff24782e5869cec8a9bb22e81fb02c6a1ad53b48c198827
Move 2 16555844271 0b692aeedb65e723c3417b5e77b058156040f3ea1a96dfb5108ded1881592955
```
