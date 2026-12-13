# R3260. Polarizing both derivative squares on the physical graphs at four knots

Use the $P$ and $g_*$ of R3116. The R3204 fit at full amplitude agrees poorly between the two grids near knot 191. The fit near knot 19 also leaves a sizable residual. We test changes of the actual spline coefficients at 19, 188, 190 and 191. The tests on neighboring knots are separate, with each neighbor kept at its R3228 multiplier capped at one.

## Exact polarization at a physical knot

Use rows for derivative directions orthonormal under $g_*$ and nanounits $N=10^9$ for the field amplitudes. Write $n$ for the initial unit normal, $E=dX$, $X=F_0$, $P$ for the actual knot position and $m$ for the normal to $P$. For a vector of coefficients $x$ write its fields as $h,W,V=\Pi_X W$ and let
$$
 S=dm\,dm^T,\qquad
 Q(x)=\big(dh\,dh^T+h^2 S-dV\,dV^T\big)/N.
$$
Here $dh$ is a column of directional derivatives. The direct Gram difference before averaging and projection, normalized by $g_*$ and expressed in ppb, is
$$
 R(x)=R(0)+J_0 x+Q(x),\qquad
 J_0 x=-2h b_P-E\,dV^T-dV\,E^T .
$$
Use the **unit** normal for the second form $b_P$. The formula includes the $h^2$ term. For a coefficient increment $y$ the complete derivative is
$$
 J_x y=J_0 y+\frac{dh\,dh_y^T+dh_y\,dh^T+2hh_y S-
 dV\,dV_y^T-dV_y\,dV^T}{N}.
$$
Consequently
$$
 R(x+t y)=R(x)+tJ_xy+t^2Q(y) .                                  \tag{1}
$$
Assemble each sparse derivative anew at the current iterate. If $D=dV$ and $a_i=D_i\cdot n$, then
$$
 D_i\cdot(dV_y)_j=(D_i-a_i n)\cdot(dW_y)_j-
 \big((D_i\cdot n_j)n+a_i n_j\big)\cdot W_y ,
$$
by differentiating the projection. This gives all three Cartesian columns without forming a projection matrix for each basis coefficient. The calculation checks (1) on a second direction made from $x$ by reversing and shrinking every fifth entry. It evaluates retained candidates directly by the full quadratic expression.

## Proposal and geometry

Take the R3204 training partition with two shifts at phase $.537$. Include both coordinates of the highest contacts reported in each of the direct full-step comparisons from both incident intervals on both previous grids. Start with the saved R3204 word. Recheck the tube using R3228 and reduce its size as required. Choose a further factor in sixteenths from zero to one by minimizing the actual maximum in (1) on this mesh.

For each of three updates apply the R3188 residual splitting idea to $R(x)+J_xy$ in the increment $y$. Scale the original penalties by $.2,.045,.015$ respectively, for the three successive updates. Use 64 iterations with prescribed clipping thresholds $.32,.50,.66,.76,.84$ times the starting price, beginning at iterations $0,15,31,50,60$, respectively. Use relaxation $1.46$. At every third iteration starting at zero and at the last one use (1) with fractions $1,7/8,3/4,5/8,1/2,3/8,1/4,1/8,1/16$. Keep the best actual value including the zero increment.

For the resulting proposal $x+y$ use the certified factor up to one obtained by the whole R3228 comparison on all layers touching its hat. Check also radii $1/2$ and $1/8$ on $y$ if the preceding proposal is reduced. On the segment from the old accepted point to each of these scaled proposals test the seventeen fractions with denominator 16 by (1). Keep the lowest price and run the geometry test anew on the binary vector. A final geometric reduction, if needed, is followed by a fresh test on the actual rounded entries. Never replace an iterate with a higher training cost.

Restore the original spatial coordinate lists before replaying on $(407,177,.367)$ and on the phase $.379$ three-shift mesh of R3204. Differentiate both maps and use the new label Gram as denominator. Test both incident intervals by all twenty degree-nineteen coefficients and the five direct price comparisons of R3204. The direct values use actual graphs before the regularity transfer. The geometry assertions come from R3228 and cover space and physical time. The smaller Gram comparisons are finite spatial tests.

## Two spatial grids and both incident intervals

The [calculation](https://github.com/Rogerhu12/math-research-public/commit/7101aaedbff3f26f10c646acaf1732f86cdaac45) in [job 151084598729](https://github.com/Rogerhu12/math-research-public/actions/runs/49115454971/job/151084598729) gives the following direct knot prices. Each entry is in ppb, rounded up. The start includes the geometric reduction and initial scalar selection. The unrestricted R3204 column is supplied to distinguish these changes from the later updates.

Knot | Grid | Unrestricted R3204 | Start | Final
---:|---|---:|---:|---:
19 | Shifted | .702038 | .698671 | .632182
19 | Partition | .701395 | .707738 | .640634
188 | Shifted | .975686 | .808326 | .808326
188 | Partition | 1.052866 | .809201 | .809201
190 | Shifted | .724394 | 1.012103 | 1.012103
190 | Partition | .780848 | 1.012135 | 1.012135
191 | Shifted | .979363 | 1.005112 | 1.000762
191 | Partition | 1.232116 | 1.005112 | 1.000762

At 19 the training values go from $.692136$ to $.599730$ and then $.590034$, rounded upward. All three polarization checks on the 66925 coefficients there have maximum discrepancy below $5\cdot10^{-12}$ ppb. The partition replay gives a larger price than the training estimate. In the two later cases with no update, unconstrained proposals lowered the training comparison below $.616$ ppb but the geometric selection did not retain the gain.

Here are the twenty-control prices in ppb for the two knots at which the updates changed the point. Each arrow compares start to final. The last column uses the five direct tests on those same intervals at the final selection.

Knot | Grid | Left controls | Right controls | Final direct, left and right
---:|---|---:|---:|---:
19 | Shifted | .698673 → .685284 | .698673 → .693236 | .685284, .693236
19 | Partition | .707739 → .685719 | .724416 → .724416 | .685719, .724416
191 | Shifted | 1.012102 → 1.012102 | 1.005112 → 1.000762 | 1.012102, 1.000762
191 | Partition | 1.012135 → 1.012135 | 1.005112 → 1.000762 | 1.012135, 1.000762

The right interval of 19 on the partition grid and the left interval of 191 on both grids retain their former maxima. Thus a strict gain at a knot can leave the larger two-interval price unchanged. The comparisons at different knots here do not describe a common choice of all the new words.

Artifact 16678082982 includes four coefficient archives and four reports. Their SHA-256 values, coefficients first for each knot, are listed below.

* 191 — `eb52b27eb00fc54b33fa39803bbf2afced4d57ec929c09a41fc49101ff5cee75` and `6c85fc2e248c984c9287cc4e4f2209dd7388544731c5af60186125aaf496a23d`
* 19 — `a58555b662b7c6eb5d73855b261d148f31c8604b32da9392a0582232406a2de8` and `eaecf4b99b6fc836fe43f2b0ffbe063ee8d3c0f7af9203e726a0ea1aaf3130a1`
* 188 — `82c3f6eaa9808d5fa353f0de34374b3ff86758a2670277febac58c8c132ba4b6` and `78d587ca83fc9c0f97d6d948c66066944c49945a863c09fafce54f352ea18996`
* 190 — `54ce452bf44689302079bade253de3856c09d7c6fd00369a3ea73098f062ed57` and `90d43a78d6f348753462941c28f7108862375a22309ecf3b66a0ea096211804e`
