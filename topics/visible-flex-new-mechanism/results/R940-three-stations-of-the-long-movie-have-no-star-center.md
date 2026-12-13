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
