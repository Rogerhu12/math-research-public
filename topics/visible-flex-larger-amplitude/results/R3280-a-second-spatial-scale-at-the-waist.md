# R3280. A second spatial scale for the actual signed fields near the waist

The common R3268 solution on $[t_{169},t_{181}]$ uses three quarters of its new signed combination. This leaves an independent quarter of the geometric allowance for a different field space. Retain the entire original R3268 motion as the first component. On $[t_{171},t_{180}]$ add eight new pairs of fields $D_k$ at knots 172 through 179 with affine physical interpolation and both exterior knots fixed. The addition is zero off the shoulder strip $0\le x\le .16$. The chart, orientation, initial metric, timing and all terminal maps stay fixed.

## Geometry with different spatial scales

If $C_k$ denotes the full combination before the R3268 final selection, then at any step $0\le z\le1$ the added fields and original fields together are
$$
                  \tfrac34 C_k+\tfrac z4(4D_k)+\tfrac{1-z}{4}0 .
$$
Here the combination acts separately on the height and the unprojected label field. Apply the R3228 curvature and derivative tests to $4D_k$ on every layer meeting the interior of its time hat. The fields $C_k$ have valid certificates from their own donor inequalities, separately in the two budgets. Every term is now admissible in the same convex inequalities for geometry on any such layer. Thus the full range of $z$ passes at all interior knots. At each intervening physical time the convex combination again applies, including the edges that join fixed exterior fields. The geometric proof needs no common tensor partition. This gives the R3228 transfer with the same numerator reserve and denominator, including the reach bound.

On the strip take every R2151 native radial breakpoint below $.16$, including zero, and append $.16$ as a binary64 endpoint. While there are fewer than 90 breakpoints, bisect a longest weighted span, using weight $2.5$ for midpoints in $(.007,.046)$ and one elsewhere. Take 144 equal angular spans in a quadrant. Use the R3212 reflection parities on all axes, with even height, and set the last three clamped meridian controls in each component to zero. This permits extension by zero across the outer edge in spatial $C^2$. The new space has no polar supplement.

To verify $4D_k$, differentiate the clamped tensor controls using 256-bit ball arithmetic and take the upper bounds over each cell. For the three Cartesian components bound the combined size and full first derivative by the Euclidean norms of the individual upper bounds. For the height include the two first derivatives and three second derivatives, counting the mixed term twice in the squared Hessian norm. Enlarge the resulting bounds as in R3212. Each R3228 shoulder root includes every intersecting cell. The disk and unmodified shoulder roots carry zero new field, and the neighborhood calculation still includes adjacent roots. Use the same layer caps and strict tests as R3228.

## The nonlinear residual about a nonzero field

In the R3260 notation set $x_0$ equal to the actual old field and $v$ equal to the new local field. Express all three arrays $dV,dh,h$ in the same initial orthonormal frame. With $Q$ the complete R3260 quadratic and $B$ its symmetric polarization,
$$
 R(x_0+v)=R(x_0)+J_0v+2B(x_0,v)+Q(v).
$$
The code forms the mixed term before the first linear solve using the old derivatives evaluated on the new mesh. At each current iterate the derivative in a further increment $w$ is
$$
 J_0w+2B(x_0,w)+2B(v,w).
$$
Only the coefficients on the new strip are variables. The old field is differentiated on its own partition. Both polarized contributions use the same formulas as R3260, including the square from the differentiated normal.

Use the refined mesh edges and two shifted samples per span at phase $.419$, plus the R3276 contact rule restricted to the strip. Start from zero local increment. Use the first two R3260 updates and add
$$
 2\cdot10^{-12}\sum_{\rm grid}
 (|h_{xx}|^2+2|h_{xq}|^2+|h_{qq}|^2)
$$
to the increment penalty before applying its stage factor. This term acts only in the proposal. Retain the full field in every check of the quadratic model. Run the geometry test on four times the **binary** local vector finally proposed at each knot.

## Whole-clock decision

Use the same interval interpolation identity and direct graph comparisons as R3276, with one fraction on all nine intervals. Test zero and $1/32,1/16,1/8,1/4,1/2,3/4,1$. Keep the R3268 unmodified exterior. Both the signed controls and the direct samples must pass the R3268 nonincrease tests on each of the original two grids. Compare the largest of these four prices and then their sum, breaking further ties with the smaller control maximum on the strip. Record the separate maxima on and off the strip and the label and temporal control attaining each interval maximum. The geometry tests apply on the entire surface. These grid comparisons require additional spatial control for a theorem on the true Gram supremum.

## Full acceptance and location of the remaining price

The [calculation](https://github.com/Rogerhu12/math-research-public/commit/f176992b24a5e89e258b78c653d8cb08fa82f198) in [job 151106546221](https://github.com/Rogerhu12/math-research-public/actions/runs/49122432213/job/151106546221) selects the **full step**. The strip column is the largest control price inside the strip for the nine intervals. The two other columns include all 392 interval records. All entries are rounded up in ppb.

Grid | Fraction | Strip | Controls | Direct
---|---:|---:|---:|---:
Shifted | 0 | .952412 | .952412 | .952412
Shifted | .5 | .928704 | .951283 | .933343
Shifted | 1 | .905291 | .951283 | .933343
Partition | 0 | .952634 | .963484 | .952634
Partition | .5 | .928831 | .963484 | .947105
Partition | 1 | .905366 | .963484 | .947105

At full strength the largest control and direct prices on both grids now occur on interval 174 outside the strip. Interval 178 also has control prices above $.94118$ on both grids. The partition control on 174 agrees with the original one up to the last displayed floating digits. Thus the large reduction at the waist and the strict decreases in the direct columns leave the worst of the two control entries essentially fixed.

The R3276 selected three-quarter step on intervals 223 through 228 can be taken at the same time. Its endpoints are fixed and it has disjoint time support from the new addition, so the same piecewise motion takes both sets of improved interval prices. Its four numbers on that list are below $.632569$ and leave the last two columns above unchanged. The native transfer and the spatial qualification are the same as in R3276.

Artifact 16679639358 contains the eight local field archives, their geometry checks and the comparison `waist-393-summary.json`, SHA-256 `e5c630853562561c33bcd48f87862c3312023a0eab6117f1ded69daf3552302a`.
