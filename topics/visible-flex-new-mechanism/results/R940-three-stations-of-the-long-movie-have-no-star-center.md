# Why one star center cannot be used for the 142-piece movie

**Proved.** At each of the three stations $36t=2,4,6$ of the [closed 142-piece motion](./R940-a-complete-142-piece-closed-motion-at-148-ppm-with-marked-change-above-0-3000607.md) no point of space is a star center, even allowing nonnegative support. This concerns a hypothesis of the [signed stress estimate](./R940-a-signed-area-test-for-peak-stresses-on-a-strictly-star-shaped-sphere.md). It does not affect the verified reach or embeddedness of that path.

Use [the support evaluation](https://github.com/Rogerhu12/math-research-public/blob/2597fac55c0f653b22406a52396e15f0be740190/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2597fac55c0f653b22406a52396e15f0be740190/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49151014402, archive 16691522148 SHA-256 f47b47f36c8201326011250978c35f14b51beb28c1cb5f36fb51245d06a2a900, support0.json SHA-256 7d62bdc9887b3368be5fdd86a02a295e27c6b90df674a6968a94075e5d3d9bb5. The three stations use the original 24, 40, 80 angular corrections of the later cubic gaps. At label 2 the extra terminal correction of the first gap vanishes. For the **uncorrected base** at label 0 there is an additional value in this run. That base is not the actual linked initial pose and is not used below.

At the following material points take $v$ as listed and $\theta=(2j+1)\pi/960$. The intervals are widened outwards.

|label|$j$|$v$|$X\cdot N$|
|---|---|---|---|
|2|239|.192085|$(-.129643,-.129642)$|
|4|229|.18155|$(-.068583,-.068582)$|
|6|229|.18155|$(-.012200,-.012199)$|

These are angular midpoints and radial Bernstein midpoints in the cited verifier. Set the centered angular variable to zero and take the exact binomially weighted average of the coefficients of each radial polynomial. Use the real coordinate scale multiplying the position, take $W=V\times U$ for the positively rescaled angular and meridian derivatives respectively, and evaluate the ratio of the position dotted into $W$ to $\sqrt{W\cdot W}$. The sign is outward as in the embeddedness proof. The calculation uses the same interval enclosures of the waist primitives and the physical spline fields as the closed-motion test, at 184 bits.

By the three mirror symmetries the antipode has position $-X$ and normal $-N$. For every putative center $q$, the supporting values at these two points sum to $2X\cdot N<0$. At a differentiable boundary a star center must give nonnegative support, by approaching each boundary point on the segment from the center. This proves the assertion. The strict obstruction by a pair of antipodes persists in sufficiently close symmetric $C^1$ approximations. It motivates allowing different centers on opposite sides of the material mirror.

## The actual linked initial position and a necessary separation of the mirror centers

**Proved.** The initial position of the 142-piece path has, at $v=.18855$, $\theta=479\pi/960$,
$$
           -.1691522780<X_0\cdot N_0<-.1691522779 .
$$
This time use [the linked calculation](https://github.com/Rogerhu12/math-research-public/blob/1b04ab721d4cb981d92856b38e83e7b13fbaa582/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1b04ab721d4cb981d92856b38e83e7b13fbaa582/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49151573670, archive 16691898980 SHA-256 254a97e64d8029518180b7c17d95516a0a5c1a3012a46b664d29a1eb263f8637, support0.json SHA-256 dbf419339b58f609c43982d9de840e00e15791a7b2e98066ef8910711d8038eb. The first three correction levels come from the link data. Reconstruct the first vertex of link zero and test that it equals the complete initial block of the level with 120 angular intervals. Add its position and first derivatives to those of the first three levels **before** normalizing the cross product. The evaluation is the same midpoint calculation as above on angular cell 239 of 240 and radial span $[.1861,.191]$ in the 102-span refinement. The selected changes to vertices 32 and 41 have no effect on it.

Consequently the initial pose has no global center either. For the [two-piece support test](./R940-different-support-centers-on-opposite-sides-of-a-material-mirror.md) on *the full upper and lower halves*, let $q_+,q_-$ have uniform support margins $b>0$ on their respective halves. The two horizontal coordinate reflections preserve each half, so average each center with its reflected copies, leaving only its vertical coordinate. At this upper point its product with the vertical component of the outward normal has to be less than $-.1691522779-b$. The reflected lower point gives the opposite sign with the same absolute requirement. Thus $|q_+-q_-|>2(.1691522779+b)$. This quantitative restriction applies to a uniform bound on both whole halves. If one checks just two-sign points the calculation needs the same material points to have both signs.
