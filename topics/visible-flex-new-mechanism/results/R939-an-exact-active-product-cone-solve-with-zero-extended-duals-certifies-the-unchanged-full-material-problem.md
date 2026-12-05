# Exact active product cones certify the unchanged full material problem

**已证明（有限维锥规划命题）。** No new continuum conclusion is asserted.

Let $K_0$ be a nonnegative orthant and $K_i$ independent closed convex cones. Consider
\[
 p_*=\inf\{c^{\mathsf T}z:A_0z+s_0=b_0,\ s_0\in K_0,\
 A_i z+s_i=b_i,\ s_i\in K_i\ (i=1,\ldots,N)\}.
\]
In the application $K_i$ is the entire three-dimensional Lorentz cone. Its three rows are never split into finitely many sampled angular inequalities.

For a subset $J\subset\{1,\ldots,N\}$, retain every row of the zeroth block and only the cone blocks in $J$. Suppose the reduced problem has primal variables $z,s_0,(s_i)_{i\in J}$ and dual variables $y_0,(y_i)_{i\in J}$ such that:

1. The reduced primal equations and cone conditions hold.
2. All reduced dual variables belong to their dual cones.
3. $c+A_0^{\mathsf T}y_0+\sum_{i\in J}A_i^{\mathsf T}y_i=0$.
4. $c^{\mathsf T}z+b_0^{\mathsf T}y_0+\sum_{i\in J}b_i^{\mathsf T}y_i=0$.
5. Every omitted original slack $b_i-A_i z$ belongs to $K_i$.

Then $z$ solves the **original full problem** and its exact optimum is $c^{\mathsf T}z$.

## Proof

For each omitted block define $y_i=0$ and $s_i=b_i-A_i z$. Zero belongs to each dual cone. The full primal equations and cone conditions follow from items 1 and 5. The zero extension leaves stationarity and both objectives unchanged. For any full feasible $z'$ and its slack $s'$,
\[
 c^{\mathsf T}z'=-y^{\mathsf T}Az'
 =-b^{\mathsf T}y+(s')^{\mathsf T}y\ge-b^{\mathsf T}y
 =c^{\mathsf T}z.
\]
This is weak duality with a matching primal point. No Slater hypothesis, nonsingular active system, optimizer uniqueness or verified optimizer status is needed for this exact statement.

Conversely a violated omitted original cone prevents this conclusion even if the reduced solver reports an optimum. It must be added or otherwise enforced. A zero-extended dual alone is insufficient; both original primal feasibility and the full stationarity equation are indispensable.

## Explicit residual price when variables have a known box

The numerical code still checks every original row. A residual tolerance by itself is not a directed exact certificate. One can, however, state an exact finite residual bound.

Assume $y$ is dual-cone feasible and put $r=c+A^{\mathsf T}y$. For every primal feasible $z'$ in a box $|z'_j|\le B_j$,
\[
 c^{\mathsf T}z'\ge-b^{\mathsf T}y-\sum_j B_j|r_j|.
\]
Indeed $c^{\mathsf T}z'=-b^{\mathsf T}y+(s')^{\mathsf T}y+r^{\mathsf T}z'$, and the first slack term is nonnegative. Thus an independently verified feasible $\widehat z$ has certified objective gap at most
\[
 c^{\mathsf T}\widehat z+b^{\mathsf T}y+\sum_jB_j|r_j|.
\]
This bound requires exact or directed cone membership and directed evaluation of the displayed quantities; ordinary floating solver vectors are only numerical evidence.

For the retained material models, normalized controls lie in $[-1,1]$, the coefficient epigraph lies in $[0,1]$, and the spectral epigraph $t$ is nonnegative. A known feasible zero-control point has objective $J_0$. Since the objective is $t+\delta a$ with $\delta,a\ge0$, every improving feasible point has $0\le t\le J_0$. This supplies a finite box for the residual estimate without adding an artificial upper bound to the original problem. It suffices to restrict the optimal-value comparison to the nonempty sublevel $c^{\mathsf T}z'\le J_0$.

## Use in the present fixed-reference material model

The [full two-by-two spectral construction](../notes/2026-12-05-exact-finite-two-by-two-spectral-cones-and-their-complete-physical-and-reference-loads.md) represents each actual affine whitened tensor by two independent Lorentz cones. In [the active implementation](../scripts/r939_solve_exact_active_lorentz_subsets_of_the_retained_material_models_and_check_every_original_primal_and_dual_row.py), all 3075 original linear rows and all 770 original variables remain. Every selected block is a complete three-row original cone. The source saves reduced solver vectors, selected original row indices and all newly violated original cone indices. Omitted duals are exactly zero; omitted slacks are the actual $b_i-A_i z$ rather than clipped margins.

Run **47551275460** returned two models with reduced status Solved and all original numerical gates at $2\,10^{-8}$: 755 and 965 of the 33298 original Lorentz blocks sufficed. Their original complete matrices, full spectral eigenvalues and material-load transport were independently evaluated. These floating results are recorded in the corresponding run note. The theorem does not upgrade them to a continuum isometry or to directed exact arithmetic.

A future continuation restores both the last selected set and its saved pending violated blocks. It therefore solves a genuinely augmented subsystem and does not rerun an old reduced problem. All original rows are checked again after every new solve.
