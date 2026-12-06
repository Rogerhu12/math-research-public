# A directed position test for two-sided rolling balls on the original middle and terminal spindle surfaces

For a regular point $P$ on a closed embedded surface with reach at least $r>0$, its unit normal $n$ obeys
\[
 |n\cdot(X-P)|\le |X-P|^2/(2r)
\]
at every other surface point $X$. Expand the squared distance to the two centers $P\pm s n$ for $s<r$ and pass to the limit as $s$ increases to $r$. The test requires enclosures only for the positions.

Write $P=c_0+e_0$, $X_i=c_i+e_i$, $d_i=c_i-c_0$ with $|e_i|\le s_i$. Put
\[
 b_i=(|d_i|+s_i+s_0)^2/(2r)+s_i .
\]
Then $|n\cdot d_i-n\cdot e_0|\le b_i$. Subtract two such inequalities before bounding the shared source error. The resulting simultaneous necessary conditions are
\[
 |n\cdot d_i|\le b_i+s_0,\qquad |n\cdot(d_i-d_j)|\le b_i+b_j .
\]
The program rounds each required square root upwards and clears denominators in these slabs. Three independent slab rows make the intersection bounded. Its maximum squared norm occurs at a vertex. Every vertex has an incident independent triple of active signed rows. Central symmetry allows one sign to be fixed; all remaining signs are enumerated by exact rational Cramer's rule and every candidate is checked against every row. A maximum strictly smaller than one excludes any admissible unit normal.

The middle time and terminal time use the eleven and five actual original material labels identified by the archived positive-hemisphere material coordinate pairs. Their directed position boxes come from all inherited material inverses and the complete archived physical field chain down to level zero. In the final ten layers all 232 nonzero terms at these labels have their full hard guard. The largest final coordinate errors measured from the saved nominal points, at the terminal and middle times in that order, are $5.703\times 10^{-9}$ and $2.794\times 10^{-7}$, respectively. A reflected witness uses the reflection of its complete three-coordinate box. Source `40cfe18b80a1b2839da02d489a03437d482b0788`, configuration `8d0d175b6cb75e9e2f2daf9696399f2909f9720b`, run 47664207570, job 146128392277. Its artifact 15994445005 has 5,905 bytes, SHA256 `bf8c4d650ead6256a741335c341a46e54eb3eafae81ce13a3f516593add6ebad`.

The radius comparisons and directed normal certificates below refer to that specific physical source and the explicitly checked later fields whose supports miss every indicated point. A further physical field moving one of the witnesses requires another position test.

The final calculation uses the original archive's material array to identify every endpoint by the exact two saved binary coordinates. Each reconstruction also checks the archived positive-hemisphere position. Only the two middle sets and the one terminal set appearing in the original sixteen-point trace enter the calculation. The earlier partial run 47664719785 traversed all archived sets, including a middle set outside that trace, and stopped when its guessed critical-radius bracket failed. The figures below are from the corrected complete run.

| Time and material source | Number of physical points | Upper bracket for the first excluded radius | Maximum squared candidate-normal length at r=.354 | At r=.3542 | At r=.3558 |
|---|---:|---:|---:|---:|---:|
| Terminal, 5119 | 5 | .349744884174 | .9761043703 | .9750023669 | .9662531342 |
| Middle, 4640 | 6 | .354559540749 | 1.0031505929 | 1.0020227447 | .9930682249 |
| Middle, 4779 | 5 | .353593842189 | .9977120257 | .9965882826 | .9876663965 |

The table displays rounded values. The upper critical-radius entries have been rounded upwards. The archive stores all squared norms, the vertex attaining each maximum, the enclosing critical-radius bracket and the underlying point enclosures as exact rationals. For every one of these three sets, all its endpoint boxes lie within the previously proved support clearance of the saved suffix. Its reported later maps are identically inactive at all these points.

The hard initial poles give an initial diameter greater than 3.542. The requested reach for the original family thus exceeds .3542. The terminal set 5119 and the middle set 4779 each exclude that reach. This is a necessary failure for each of these two original images and for any completion sharing the same enclosed positions and initial diameter lower bound. The middle set 4640 independently excludes reach .3558. Later inputs which replace an underlying physical primitive can move the points and require their own test.

Run 47667036358, job 146137277917. Source `8dab13c8d1248a51b35f384c0306980b17d2ae8e`, configuration `968d69fb6d16af8dbb3b4e9a5e923e45102cb9d0`. Artifact 15995401287 has 7,632 bytes and SHA256 `df31b2d994f073262d76e56d5dda1e077ad813f2de29eb4f839300c986789c08`. Its complete certificate is `exact-three-normal-polars-on-final-directed-spindle-material-points.json`.
