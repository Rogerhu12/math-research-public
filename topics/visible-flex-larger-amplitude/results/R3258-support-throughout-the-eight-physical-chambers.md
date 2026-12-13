# R3258. Supporting points for the eight chambers of the physical movies

**A uniform neighborhood.** Use $P$ for the R2118 surface at any time, with outward unit normal $n_P$. Let $X$ be a closed regular spatial $C^2$ sphere equivariant for the three reflections of R3190. Suppose every image point has distance at most $.00130$ from $P$, and both absolute principal curvatures of $X$ are at most $3.026$. For the outward normal on $X$ there is a point $o_C$ for each closed material chamber such that
$$
 (X-o_C)\cdot n_X>.83
$$
throughout that chamber, including all mirror points. The point is allowed to depend on the time slab. In particular it works without knowing the near-maximum set, and remains available on limits in this neighborhood.

This verifies the support hypothesis of R3190 for R2151, the R3116 motions and the R3179 family on B, including the rational motion and the two new R3246 levels. Thus the support test on the double contacts in the corrected R3202 alternative is automatic for these frames. This supplies neither support with the **opposite** sign at repeated eigenvalues nor exclusion of the straight or curved alternatives.

## Transfer by nearest projection

By R2151 with $R=.3308$, $d=.00130$ and $L=3.026+1/(R-d)$,
$$
 2Ld<1,\qquad |n_X-n_P\circ\pi|\le\sqrt{2-2\sqrt{1-2Ld}}<.126
$$
for the compatible choice of normal, where $\pi$ is nearest projection to $P$. The projection of the immersion to $P$ is a local diffeomorphism since the normals are never perpendicular and $d<R$. It is a covering by compactness and hence a diffeomorphism since $P$ is a sphere. The normal graph thus obtained is embedded and its compatible normal is outward, by continuation along the straight normal fibers. Projection is equivariant. Its inverse is equivariant as well, so fixed circles map onto fixed circles and the closed chambers are permuted.

It remains to test $P$ itself, with the entire cone of unit normals at chord distance $.126$ from $n_P$ and a positional enlargement $.00130001$. In the quadrant $0\le\theta\le\pi/2$ of the given half of the material surface use the following centers, with the displayed numbers read as binary64. Reflect for the other chambers.

Slab | Center
---|---
$[0,1/4]$ | $(-.14286365542186039,-2,.20308008901686142)$
$[1/4,3/4]$ | $(-2,-1.8932846769635563,-.13624459414511292)$
$[3/4,1]$ | $(-2,-.11070219956872461,.1855318084131985)$

The preliminary finite linear programs in the source only choose the points. The bounds use all vertices of the positive rational control hulls of R2118.

## Cone enclosure

On a joint net write $A$ for the matrix of its two regular tangent columns, $B$ for the trial constant pair in the source and $n_0$ for the normalized computed direction. With
$$
 J=B^TA+A^TB-B^TB,\qquad u=A^T n_0
$$
check $J>0$ and bound $u^TJ^{-1}u$ above by $T$ at the vertices. The same bound holds on the hull since the block matrix with diagonal blocks $J,T$ and column $u$ is positive semidefinite there. Since $A^TA\ge J$, the squared tangent projection of $n_0$ is at most $T$. For one of the two choices of sign of $n_P$ this gives a chord bound $\sqrt{2-2\sqrt{1-T}}$. For that sign and its enlarged cone use
$$
 b=\sqrt{2-2\sqrt{1-T}}+.126
$$
with the upward allowances in the source.

Write $Z=P-o_C$, choosing the center for that slab. For $n=n_0+e$ a unit vector in the enlarged cone, $e\cdot n_0=-|e|^2/2$. For any constant $\gamma$ this gives
$$
 n\cdot Z\ \ge\
 \min_{\rm vertices} n_0\cdot Z
 -b\max_{\rm vertices}|Z-\gamma n_0|
 -b^2\max(0,\gamma/2).
$$
Use the computed scalar from the mean of the eight corner positions as $\gamma$. Subtract $.00130001$. The vertex arithmetic is exactly the R2118 position and tangent construction, with no second derivatives required in this test. The 26-term sums with factors below $2$ and radial coefficients below $200$ use its $5\cdot10^{-8}$ coordinate reserve. The stored direction has squared norm within $10^{-13}$ of one before normalization up to the short dot-product rounding. The $3\cdot10^{-13}$ component allowance encloses its normalization. One need not bound its angle to the computed cross product separately. The scalar balls, determinant test and additional $10^{-8}$ in the chord allowance are as in R2151 with zero offset radius.

All $20\,736$ joint nets pass without subdivision. In groups of 5184 ordered by radial index modulo four, the determinant lower bounds exceed $.04238$, the maxima of $T$ are below $.11496$, and the remaining support lower bounds after both enlargements are respectively
$
 .83937,\quad .83932,\quad .83925,\quad .83926 .
$
The absolute support for the actual reference normal is now bounded away from zero on a connected chamber, so its sign is constant there. At the polar label reflection forces both position and normal onto the vertical axis. R2151 gives
$$
 .12\, n_P\cdot P>.1323+.12(.3308).
$$
Every vertical component of the three centers has absolute value below $.204$. Thus the positive choice certified on each net is the outward choice. This argument fixes the sign even at the mirrors.

## Application to the fixed inputs

R2151 departs from R2118 by less than $.000670495$ in position. For R3116 the extra distance is below $.000003$, with curvature bounded by the reach result there. For R3179 add $.00038$ from R2742 and the sharper position bound $4.36\cdot10^{-7}$ for the new term from the actual jet table in R3179. The same estimates cover its entire mixture. On the insertion supports the bounds of R3234 and R3246 before similarity are at most $.00039$ relative to R2151. The similarity factors differ from one by less than $2\cdot10^{-9}$ on maps of norm below $2$. The R3230 and R3246 end insertions are included in the support estimates. These movies have reach above $.33065$ or curvature bounded directly by the signed tests. All the indicated perturbations therefore fit the common neighborhood. Their mirror conditions are the original horizontal odd and vertical even frequencies with the seam reflection, preserved by the scalar coefficients and time laws.

## Reproduction

[Run 49079766890 source](https://github.com/Rogerhu12/math-research-public/commit/183e589d90c6d1bd393032514d5d9496fb0a16a6), parts 0–3. Use the R2118 state of artifact 16543322183 and the three slabs of its native time law. The inputs in the script include the seam repair of R2118. SHA-256 of the four reports in order

    e2b7e0aa9c2d673b08cc63e9d41784a9653925859993b268979c48cfbf984884
    01d8e8a0ea696a1be8196830940e5169a8a573a17c1d8c372360d044f89096e0
    4aee7ab961384db7ca7214fdeca1bb207d29506af1def9b8d4ee7e67475822c7
    7e8dcd4ccdbda52f29b682001980ae6529332dbde992dad7124592dabf5a40a7
