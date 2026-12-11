# R1942. A common two-jet space for the whole balanced sphere through both poles

**Numerical failure with solved matching conditions.** Use the same R1808 numerical metric, the physical chord constraint and the Cartesian mirror of [R1938](R1938-cartesian-positions-with-a-prescribed-dirichlet-rim-and-inversion.md). Allow both complete caps to change with the shoulder. In particular a boundary condition on a sampled development of the polar height no longer limits the match. This is a search over spatial fields on the whole closed material sphere.

## Two charts with affine displacement constraints

Take the linear position interpolation of the aligned endpoints as base and expand the three Cartesian corrections in mirror harmonics. For angular frequency $m$, the shoulder correction is a polynomial $p$ of degree at most $D$ in $2x/X-1$, $X=3.2$. In the disk of radius $R=r(X)$ put $y=r/R$. Use
$$
         f(r)=y^m\sum_{j=0}^{k-1}a_j P_j^{(0,m)}(2y^2-1).
$$
With the matching sine or cosine, these are polynomials in the flat Cartesian disk coordinates and therefore regular through the pole. Impose $p(0)=p''(0)=0$ for even $m$ and $p'(0)=0$ for odd $m$, writing derivatives in $x$. At the rim take
$$
 p(X)=f(R),\qquad p'(X)=r'f'(R),\qquad
 p''(X)=(r')^2 f''(R)+r'' f'(R).
$$
Here $r',r''$ are evaluated at $X$. Angular differentiation of the same identities gives the remaining second jets. Use the null space of the combined rows on both sets of coefficients and condition its columns in a discrete weighted norm. The analytic base uses the same endpoint functions in both charts, with the indicated floating representatives of the boost from R1938 in numerical evaluation. Across the waist use ambient inversion and $q\mapsto q+\pi$. This enforces continuity of both spatial derivatives at every interface analytically, for every choice of controls in the exact representation.

For position $P$ use the five fields
$$
 P_r,\quad P_q/r,\quad P_{rr},\quad P_{rq}/r-P_q/r^2,\quad
 P_{qq}/r^2+P_r/r
$$
on the polar side. Evaluate the combined polynomial expressions before specialization to $r=0$. Compare the induced Gram with the actual endpoint Gram in that frame. Use the two second forms in their corresponding coordinate frames, reversing the cross product orientation on the polar chart when computing support. The six seam comparisons use the same chain rule, in particular $P_{qq}=R^2(P_{qq}/R^2+P_r/R)-RP_r$ at the boundary.

## Four physical developments

Run 48768247723, WORD=0, PART=waist, SECTION 0–3. Use `python scripts/r1942/source.py > coupled.py` from the topic with [the edit](../scripts/r1942/source.py), [the previous solver](../scripts/r1938/coupled.py) and the R1938 dependencies. Each section loads its own last accepted R1938 Cartesian field. Project its actual shoulder and a constant disk translation into the combined basis, using 48 shoulder and 24 polar radii and 54 half-circle samples. No parent updates are repeated. Retain R1938 Gram, curvature and chord weights. Sections 0–2 use $(D,M,k)=(22,18,7)$ with 47 shoulder and 24 polar radii, 61 angles and 48 steps. Section 3 uses $(29,25,10)$ with 61 shoulder and 32 polar radii, 82 angles and 55 steps. Here $M$ is the maximum angular frequency. All updates were accepted. Both differential errors at step $10^{-8}$ were below $2\cdot10^{-9}$.

Independent initial checks use $(93,52,228)$ and final checks $(155,85,384)$ for the two radial counts and full-circle angular count. Waist and full two-jet seam errors were below $1.5\cdot10^{-12}$ at the final checks. The maximum position spread at the pole was zero. The following are sampled absolute maxima.

| Section | Phase | Half chord | Shoulder radial | Mixed | Angular | Shoulder curvature | Worst disk Gram | Disk curvature |
|---|---|---|---|---|---|---|---|---|
| 0 | 1/2 | .99999974 | .00152160 | .00154423 | .00146733 | 2.97197 | .00050971 | 2.20262 |
| 1 | 1/8 | 1.24925077 | .00395682 | .00396145 | .00309336 | 3.15496 | .00161159 | 2.32538 |
| 2 | 1/24 | 1.30443396 | .00176472 | .00160602 | .00149160 | 3.11210 | .00077096 | 2.36255 |
| 3 | 1/2 | 1.00001041 | .00121306 | .00134818 | .00111821 | 3.11737 | .00039717 | 2.85241 |

The high-order half-phase fit has its mixed error peak at $(x,q)\simeq(1.14923,5.59596)$, well away from either join. It has also lost the desired curvature bound near the waist. Releasing the traces improves the largest metric discrepancy in each section relative to R1938, but even the smallest of these maxima exceeds .001. Independent time nodes of a fixed metric have not supplied an isometric path. The complete fields can also initialize a different problem in which one varies the common initial metric while keeping the same spatial joining constraints.

Uncommitted output archives by section with SHA256

- 16512658943  ce7984a2b3c99f7e80507f3d4353e43fafe32d5ba2b680818f497836461358ed
- 16514915185  efde8228b4e16ef25d0a6e4b0ba93e0661fb7f55d67398a62d9e35a24b41dadc
- 16512793973  cff96db660ad4c9cd02e1d09710fe0782e4dd785ba25c19ab161b86c7a447ba5
- 16514741827  db22df7de12652d15244b1f8be5c3a8bcec700897de0b7d3d1206e6ab71b9df6
