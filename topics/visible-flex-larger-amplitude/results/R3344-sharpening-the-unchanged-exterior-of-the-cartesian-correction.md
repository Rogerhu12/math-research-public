# R3344. Sharpening the unchanged exterior of the Cartesian correction

Restore the 392 signed pairs of R3184 from the component proofs, including its four refinements. The resulting table must agree entry by entry with the saved file. On the 377 intervals outside R3236 select strip and interval pairs with either sign above $1.367$ ppb. All selected strips are on the shoulder. Apply the final tensor test of R3184 to both signs with reference and stopping comparison $1.360$ ppb before rounding. Take the smaller old and new estimate separately for each sign and verify every assigned strip. The unchanged comparisons include the disk continuation terms.

Replace the remaining fifteen interval pairs with R3236. Take the maximum of both signs over all intervals for the unscaled position and apply R3328 for the scaled choice. All geometric and initial data are unchanged in the first test. In the second, both end scales remain one.

[Run 49133562262](https://github.com/Rogerhu12/math-research-public/actions/runs/49133562262) covered all 247 selected pairs. Only one remained above $1.367$ ppb, shoulder strip 356 on interval 27 with bounds $(1.314841,1.368742)$ rounded up. Thus the whole exterior lies below $1.368742$. The fifteen changed intervals now limit the complete comparison.

Position | Unscaled | Balanced
---|---:|---:
$P+U$ | 1.380495 | 1.380489366
$Q+U$ for arbitrary $Q$ in R3252 | 1.380661 | 1.380655366

These are **whole-motion bounds** in ppb. For both rows the only nonzero squared-scale increments are $-200/2^{55}$ at knots 23 and 24. Keep all other increments zero, including those at 31 and 32. The lattice gap in the revised table is below $7\cdot10^{-10}$ ppb. The advantage over R3328 concerns upper bounds on the same unscaled motion and its two alternative rescalings.

For the balanced second row use $Z_s$ from R3328. Its actual supremum falls from that of $Q$ by more than $.100384s$ ppb and from that of $H$ by more than $.088404s$ on the corresponding segments for $0<s\le1$. Without scaling the R3236 drop $>.10054536s$ from $P$ now applies to the entire motion since the unchanged exterior lies below the regional upper bound.

[Reduction 151144678900](https://github.com/Rogerhu12/math-research-public/actions/runs/49133562262/job/151144678900), [artifact 16684219188](https://github.com/Rogerhu12/math-research-public/actions/runs/49133562262/artifacts/16684219188), `balanced-393.json` SHA-256 `a88591fdeea943232f17ff8412f1cadbb2e2715b4c3c897975d0696216ee8475`.
