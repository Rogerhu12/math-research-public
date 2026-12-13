# R3276. Inserting meridian knots and repricing the two leading parts of the signed motion

Use the selected R3268 fields on the full clock with the same $P$ and $g_*$ as before. Keep all intervals except those with indices 171 through 179 and 223 through 228 unchanged. The leading control and direct comparisons on both spatial grids of R3268 belong to the first list. The residual control on intervals 225 and 226 already exceeds $.91612$ ppb on the second grid, so this part needs simultaneous consideration.

## Nested spatial spaces

In the level-two meridian partition insert the midpoints of all spans whose midpoint is in
$$
 [0,.080)\ \cup\ (.275,.365)\ \cup\ (1.63,1.89)\ \cup\ (6.43,6.71).
$$
Use the same longitude partition. Retain both pole supplements and every old knot including the seam. The old fields are in this space by the restriction of a cubic to the two subintervals of its own span. Inserting a simple knot preserves two continuous derivatives and changes neither trace on the edge nor a polar two-jet. An exact old word remains an admissible function, regardless of its new coefficient description.

For the numerical proposal write a compressed meridian column as $c_0,\ldots,c_{n-1}$ at fixed compressed longitude index. In the even case prepend $c_0$. In the odd case prepend $0,l_1c_0/(2l_1+l_2)$ for the first two meridian lengths $l_1,l_2$. Append three zeros. This gives the full clamped cubic control column from R3212. Knot insertion in that full spline followed by deletion of the constrained entries gives a new compressed column. Carry the polar coefficients over separately. The code checks the uncompressed spline values at every new breakpoint before deleting the constrained entries and reports the change in the projected field response, height and first derivatives on the training grid. The resulting floating vector is a proposal. The actual old option always remains the exact R3268 choice.

## Corrected vectors and geometry

Use the interior knots 172 through 179 and 224 through 228. The ends of these two lists of intervals retain their original R3268 fields, which can be nonzero. For each interior knot use two shifted samples per refined span with phase $.419$, the original contact list and up to nine further distinct contacts. Take these from the two incident intervals on both grids, including the R3228 full-strength record and the R3268 full and three-quarter trials where available. Use the R3260 quadratic polarization at the actual physical knot and its first two updates with the same geometric reductions and searches on the segments between iterates.

Recompute the R3264 combined size bounds on the enlarged partition. Both the first inserted interval at the waist and the disk change in the comparison. The seam is located by its retained material breakpoint. The R3212 cell-to-root intersections, neighbor lists and marked time layers are recomputed as in R3228 with the same radial derivative and connection bounds. Every accepted binary vector at the new knots must pass the whole geometric test. For a blend with the old R3268 field one may take the convex combination of their separate bounds. In particular one need not assume that the smaller of two different size tests is itself convex. For a fixed time layer the same local and neighbor inequalities apply to both, and summing them with nonnegative weights gives the required estimates on the actual blend. Time interpolation is handled in the same way.

## Common comparison on all intervals

Let $F_0,F_1$ now denote the complete arrays of signed polynomial matrix controls on one interval at the old and proposed endpoints of the **update**, including the two derivative squares. With the R3268 quadratic contribution $Q$ evaluated on the field difference $\Delta$ at both ends of that physical interval, the complete array at fraction $z$ is
$$
                (1-z)F_0+zF_1-z(1-z)Q(\Delta).
$$
This follows by expanding the quadratic part. The identity holds before taking the operator norm. Use the old and new grids only for representing the spline functions. Evaluate both at the same two original sets of R3204 spatial labels for the comparison. Recompute the direct Gram prices of the blended graph and label fields at the same five physical samples. On each of the two lists use a common fraction in $\{0,1/4,1/2,3/4,1\}$ and the four-price acceptance rule of R3268. The fraction can differ between the two lists because the two end fields of each list are fixed throughout.

For the unchanged portion restore all 97 original records of R3228, replacing the 39 records selected by R3268, and check the resulting whole-clock maxima against both R3268 reports before accepting any further updates. The other 295 intervals use the same R3204 exterior price as before. The whole construction retains the reach and endpoint witness transfer of R3228. As before, its lower Gram prices are comparisons on finite spatial grids until independently enclosed on all spatial cells.

## Results of the insertion

The [source](https://github.com/Rogerhu12/math-research-public/commit/b631e830356f5af7ce2d1a015c58c2762c455694) and [job 151104942381](https://github.com/Rogerhu12/math-research-public/actions/runs/49121922364/job/151104942381) give the following prices in ppb, rounded up. The four entries on each row are computed with one common geometric choice.

Intervals | Fraction | Shifted controls | Shifted direct | Partition controls | Partition direct
---|---:|---:|---:|---:|---:
171–179 | 0 | .952412 | .952412 | .963484 | .952634
171–179 | .25 | .952036 | .937658 | .965482 | .945830
171–179 | 1 | .975905 | .955896 | .985283 | .964773
223–228 | 0 | .914784 | .914784 | .916124 | .916124
223–228 | .25 | .785595 | .785595 | .788750 | .788700
223–228 | .5 | .671853 | .671853 | .672808 | .672808
223–228 | .75 | .585859 | .585859 | .632569 | .632569
223–228 | 1 | .585859 | .585859 | .632569 | .632569

The selected first fraction is zero. The quarter step there improves three of the four entries, with the partition control price rising above $.96548$. All other positive tested steps fail at least that test as well. At knots 174 and 175 the second updates have training prices below $.772815$ and $.783766$ respectively. Their static gains do not ensure a sufficient interval gain. For the second list the algorithm chooses the three-quarter step, tied with full strength in all four entries. The higher maxima on the first list leave the all-clock prices unchanged from R3268. Thus one may use this six-interval improvement independently of any update supported on the first list.

Artifact 16680207375 contains the two-grid comparison and hashes of the thirteen knot archives in `insertion-393-summary.json`, SHA-256 `69f133577517f20dda710362350e65507fd120460167c12cddd127f77efe222f`.
