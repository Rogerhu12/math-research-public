# R3144. Connecting independent vector corrections by the actual two-end Gram

Take the R3116 unscaled $P$, with its exact thirteen Gram coefficients on every interval and the original $g_*=F_0^*e$. Use a finite library of spatial vector fields passing the R3124 and R3140 tube budgets on the first time quarter, together with zero. A state is any convex combination of the library. States are actual displacements in ambient coordinates, independent of time. Write $B$ for a common differential bound in the $g_*$ norm. The cited budgets allow $B=5\cdot10^{-7}$. Where other time slabs are used the same tests must hold there.

## The edge cost

On one closed clock interval use normalized time $u$ and displacements $aU,bV$ at its ends, $0\le a,b\le1$. On it the movie is
$$
 P+(1-u)aU+ubV.
$$
Use regular $g_*$-orthonormal frames with derivative columns, including the regular polar frames. Denote $dU,dV$ by $X,Y$, the degree-eleven elevation of $dP$ by $T_j$, the original degree-twelve relative Gram residual by $G_j$ and $L(H,K)=H^TK+K^TH$. The new coefficient at $j$ is
$$
 G_j+a(1-j/12)L(T_j,X)+b(j/12)L(T_{j-1},Y)
 +\frac{a^2(12-j)(11-j)X^TX+b^2j(j-1)Y^TY+abj(12-j)L(X,Y)}{132}. \tag{1}
$$
Terms with zero multiplier are omitted, in particular at the endpoints. This is the Bernstein product rule of R3104 applied to the position increment. The edge price can be the maximum spectral norm over all thirteen coefficients and the entire sphere, or any certified upper bound. One can replace the coefficients by their exact subdivisions before taking maxima.

For a quick elimination on a box, coefficient and range $[0,1]^2$, evaluate the affine part at the four corners. Add the sum of the three quadratic coefficient norm bounds, without the factors $a^2,b^2,ab$. Call the result $c$. The box contributes at most $c$ to every edge price on this square by convexity of the norm and the triangle inequality. A discarded box contributes its entire bound to every edge. The same argument works on samples when computing only grid prices.

## Connecting finite states with no loss proportional to the length of the clock

Give each knot $k$ a finite set of permitted states, including the zero state. Prescribe zero at both ends of the support. For edge prices $c_k(i,j)$ from knot $k$ to knot $k+1$ set
$$
 D_{k+1}(j)=\min_i\max\{D_k(i),c_k(i,j)\}
$$
starting at zero for the initial prescribed state and infinity otherwise. Then the final $D$ is precisely the least maximum edge price among all allowed choices. This follows by conditioning any path on the penultimate state. For the least sum at this maximum remove every edge exceeding the optimal maximum and use additive minimization on the remainder. Breaking ties earlier can lose the least sum, since a later bottleneck can remove an earlier strict advantage.

Here is also a convergence result for optimizing over the **full convex hull** of a fixed library. Take successively finer time partitions retaining the original knots and support boundary, finite $C^1$ nets in that convex hull with errors tending to zero, and material enclosures with uniformly vanishing excess for (1). Then the optimal prices converge to the infimum for all continuous state paths with that support. The infimum uses the true maximum over space, directions and time. Indeed every selected path is admissible, giving the lower comparison. For the reverse, fix any continuous trial path within $\epsilon$ of the infimum. At the knots approximate its states by the net, retaining the prescribed endpoints. Suppose the errors of the differentials are at most $h$, and let $w$ bound the variation of the trial differential on each interval. The interpolant differs in differential norm by at most $h+w$. The corresponding relative Gram discrepancy in ordinary units is at most
$$
 2(\sqrt{1+2.035\cdot10^{-9}}+B)(h+w).
$$
This bound is independent of the number of intervals. Finally all thirteen controls of (1) approach their respective left endpoint values uniformly on shrinking intervals. This follows by restriction of the fixed polynomials $G,dP$ and the bound $2h+w$ for the difference of successive chosen states in differential norm. The excess of the controls therefore tends to zero. Send $\epsilon$ to zero. No convergence to a prescribed numerical tolerance outside the chosen convex hull follows.

Independent static fits also have a direct consequence. Suppose at each time one state gives true directional error strictly below $c$ and the prescribed states do so on their prescribed closed sets. Use finitely many neighborhoods and a time partition of unity as in R3088, with only the prescribed states active where required. This gives one continuous state path with error strictly below $c+B^2$ in ordinary units. Indeed for a $g_*$-unit vector its squared speed is the average of the static squared speeds minus the variance of the state derivatives. The variance is at most $B^2$, costing at most $.00025$ ppb. More generally one may subtract any common center before taking this second moment. Thus a strict static solution below $.00975$ ppb in this hull suffices for a finite whole-time choice below $.01$ ppb, provided the bounds cover the full time range. Equivalently one may use the static threshold $.01$ ppb on the expansion side and $.00975$ on the contraction side. A continuous feasible choice with strict slack on both sides at $.01$ already suffices by convergence.

## Physical computation

On knots 13 through 26 the program solves separately for a displacement in the finest R3140 tensor space. For each it computes the regularized sparse normal matrix of the static linear Gram response with the Frobenius weights $1,2,1$. The fit iterates eigenvalue clipping with accumulated residuals. Quadratic terms are updated from the actual derivative and included when selecting the saved coefficient vector. Apply the global R3140 dyadic attenuation to each of the fourteen chosen vectors.

The finite sets in the computation are the nine multiples $0,1/8,\ldots,1$ of the corresponding attenuated vector at each of these knots. Both 12 and 27 use zero. All other knots of the original 393 use zero. For each of the fifteen full intervals compute (1) on a new material grid, using the four-corner enclosure above below $.66$ times the original grid price of that edge. The minimax and restricted sum passes fix a single path. Two further grids test it independently, including all thirteen controls, direct physical two-jets at seven clock values per interval, and a comparison between the direct and coefficient Grams. The tube and coarse metric budget use the whole-sphere enclosures. The smaller metric prices are floating point observations on these material grids.

## Results

[Run 49076058217](https://github.com/Rogerhu12/math-research-public/actions/runs/49076058217/job/150960255099) produces fourteen nonzero full-chart fields. The R3140 admissible multipliers are all between $.07532$ and $.11508$. The selected path uses the full admissible multiple at knots 13 through 25 and $6/8$ of it at 26. Its globally certified geometry gives reach $>.330655>D_0/10$, the same displacement witnesses, and whole-time relative error below $999.99$ ppb. The coarse bound applies to every choice in the attenuated library.

The following rows give whole-interval coefficient prices and physical samples, in ppb, over all fifteen closed intervals. The second held grid uses the level 2 knots and three shifted points in each span.

Grid | Input | New coefficient price | New physical sample price
---|---:|---:|---:
Choice grid | 1.492808 | 1.436121 | —
$(567,264,.331)$ | 1.492808 | 1.436121 | 1.436121
Shift $.271$ | 1.492808 | 1.436123 | 1.436123

The observed largest absolute principal curvatures on the two held grids are below $3.00611$. The largest entry discrepancy between the coefficient and directly evaluated Gram residuals is below $.00000172$ ppb there. These figures do not provide the missing global ppb comparison. Before attenuation the training price at the central knot 19 was $1.025056$ ppb, so allowing larger geometric steps is of interest.

Artifact 16662224863 includes the following SHA-256 digests.

File | Digest
---|---
`actual-band.npz` | `7a3d2abfa7c9d700462ab1ca69edb538780c2ebaed57d6fdbd1e2d6afa56a55a`
`actual-band.json` | `ed6d60ce0dd6e680948f4ef166a5b33fd71cade4ff59145a29a8b5a7d12a495e`
`actual-band-chosen.json` | `a6198cd661c68a75e3afba33a1049e97eeff7f455bae14f40e7e0f6b45214048`
`actual-band-held-0.json` | `b04e3211ea68df2b49fb077627e51c0bda51f1b9c40987f1d24d7ed33dac97b8`
`actual-band-held-1.json` | `53d445de4b4cb5cbb72bec49fe2d229c51e379a2bb8cf344efd7e97ed22bce01`
