# Directed refinement of the initial focal determinant

The corrected initial spindle still has a lower shoulder belt where the determinant of $G+r\,II$ was undecided at the sufficient radius $r=0.356055$. The other signed matrix entries and the previously closed cells keep their established bounds. Two separate computations describe the residual. One covers areas of the parameter domain. The other tests specified individual points with the underlying Cartesian controls.

## Exact partition

Run 47619078155, job 145985818276, started with 263,742 unresolved rectangles. It retained the 229 parents previously tested in all four children but whose individual child signs had not been archived. Each other parent was split into two physical-height intervals and two normal-angle intervals. The true support bounds, the actual compact fields, and both signed determinant enclosures were evaluated on all 1,054,052 new rectangles. The new bounds closed 662,214. The exact residual consists of 391,838 rectangles on the finer grid and the 229 retained coarser parents. The process records rational height endpoints and the angular grid integer on each row. Its original and residual parameter areas, with angle measured in turns, are respectively
\[
 \frac{470863682752084647482737346604514173}{170141183460469231731687303715884105728},\qquad
 \frac{1381060844279954582661300483195610365}{1361129467683753853853498429727072845824}.
\]
The certified fraction of the previous unresolved parameter area is 0.6333703110717769. No newly tested rectangle had a strictly negative upper bound at either the sufficient radius or the smaller necessary test radius 0.3558. Some lower bounds still cross zero. The 1,083.476812 seconds reported after setup covered the new rectangles. The full computation, including initialization, took 1,246.441192 seconds. Artifact 15975049568 is 76,503 bytes, SHA-256 a72b99400df4a4cadb30f1d9e04aaf293891d9b186c595aa1f31229b94c60246.

## Original material inverse at the eighteen ambiguous point tests

The representative-point run had left 18 midpoint intervals crossing zero. For every native donor query needed at those eighteen points we returned to the original dyadic tensor-quintic Cartesian controls. All original material cells meeting the requested height and outward horizontal normal direction were retained by directed interval exclusion. For each remaining pair of source cell and target query, write $m=X_u\times X_s$. Use the two residuals
\[
 X_z-Z,\qquad v_x m_y-v_y m_x,
\]
where $X_z$ here denotes the Cartesian height and $v$ the required horizontal direction. The two-by-two centered mean-value enclosure is intersected seven times with the current normalized material box, with values reevaluated from the tensor controls at each new midpoint. The positive horizontal dot product selects the prescribed normal branch. Each candidate jet is enclosed from its center and the derivative hull over its original cell. The final surface support bounds are intersected with the independently certified native atlas. This procedure only rejects a material cell when interval arithmetic excludes the required root. Completeness of the geometric chart was established in the earlier donor enclosure.

Run 47620629748, job 145990700995, evaluated 52 distinct donor queries, reused 244 repeated queries, and examined 121 candidate source-cell pairs after the initial exclusion. Two previously undecided midpoint signs became strictly positive. Both are on original row 27, in normal-angle sectors 1713 and 5809. Their new determinant enclosures are contained in $[0.0007100605,\,0.003257724]$. The other 16 midpoint signs remain undecided. No actual point received a negative upper bound. The eighteen point results do not remove any of the 391,838 fine rectangles or 229 coarse parents. The direct inverse phase after setup took 1.932771 seconds; the full run took 120.596212 seconds. Artifact 15976010092 is 2,748 bytes, SHA-256 ee705632e0cf346eaa3223bf9ae53398bb4fa71e19207155d4d80edcc9c76822.

The complete lower-belt thickness certificate remains open. The numerical samples of large absolute curvature of later shapes address a different object and time.
