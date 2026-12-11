# Frozen physical pairs, angular closure and independent whole-sphere returns

The fixed pair uses R1808 word zero with the first R1736 nonzero-waist mother. The analytical proof covers its unique real root. The discrete computations evaluate the signed-mean-curvature root $d=2.9430145053315812\cdot10^{-6}$ at $b=.004$. The other refined inputs use the actual previously fitted R1816 mothers and their own balanced endpoint matrices.

## Directed horizontal projection

The original partition has 512 elementary boxes per unit meridian length and an analytical infinite polar tail. The lower bounds below divide both determinants by the positive square of the original radius. Each pair covers both complete physical endpoint poses for $1.76\cdot10^{-6}\le d\le6.68\cdot10^{-6}$.

| Material absolute latitude | Projected star lower bound | Projected turn lower bound |
|---|---:|---:|
| $[0,1]$ | .58246 | −.001733 |
| $[1,4]$ | .63126 | .09738 |
| $[4,16]$ | .98020 | .94250 |
| $[16,\infty)$ | .99998 | .99998 |

The tail encloses $G'/G$ in its Riccati barriers and bounds $h/r^2$ with an exponential error factor, keeping the scaled projection strictly positive at the limit. For the simpler full-interval turn inequality, 120 shoulder boxes with indices 70 through 189 remained unresolved. On just these boxes a second native input used $y=|\cos q|$, the old $P$-member lower $1-3eh+6ehy^2$, and $|P_{2q}|/r\le y$ to complete a square against the tilt term. Only box 70 was newly certified, with 119 still undetermined. The full completion uses the already strictly positive radial-graph determinant.

## Finite physical paths

The actual constant-meridian-velocity designs both reached all 37 prescribed interior times including the two sides of the waist. The straight and seven-mode logistic designs used half-widths .032 and .045. Sampled waist normal curvatures stayed above .04782 and .05418; their sampled absolute principal curvatures stayed below 1.95218 and 1.94540. The periodic position-derivative errors in the waist samples stayed below $3.0\cdot10^{-14}$. The two curvature upper bounds are sampled outputs on those interior clocks. The uniform continuous proof uses the true endpoint matrices. The complete Cartesian fits on the intervening annuli still returned maximal Gram defects .1627634 and .1252090, with largest sampled absolute curvatures 4.65721 and 6.77411. Their full nine-step budgets accepted nine and five steps.

On the two independent R1816 fitted endpoint pairs, spline subdivision preserved all old position and first and second spatial jets to $9.93\cdot10^{-16}$ for word zero and $2.78\cdot10^{-15}$ for word two. The exact previous-objective differential and the full new controls changed the validated maximal defects .00595524 to .00488967 and .00567939 to .00519160. The final peak curvatures were 3.00358 and 2.99211, with minimum sampled supports .67011 and .66938. The two original budgets accepted five of eight and four of ten.

## Full-sphere Codazzi endpoint basis

Write $S_0,S_1$ for the two true endpoint shape endomorphisms of one fixed metric. For $S=aS_0+bS_1+cI$, its two Codazzi rows vanish precisely when $dc+(\operatorname{cof}S_0)^*da+(\operatorname{cof}S_1)^*db=0$. This follows by applying the two-dimensional cofactor map and taking the divergence. The Gauss equation is $K(a^2+b^2)+abQ+c(a\operatorname{tr}S_0+b\operatorname{tr}S_1)+c^2=K$, where $Q=\operatorname{tr}S_0\operatorname{tr}S_1-\operatorname{tr}(S_0S_1)$. For the affine interpolation $a+b=1,c=0$ its defect is $-ab\det(S_0-S_1)$. The three tensors need not be independent at every material point.

For fixed latitude coordinate $z=\tanh(.5704 x)$, the auxiliary sphere metric is $dz^2/(1-z^2)+(1-z^2)dq^2$. The negative gradient part of the one-form on the left determines the nonconstant potential $c$ on the sphere. In the native computation $a,b$ use real spherical harmonics and $c$ uses the projected potential. The remaining two physical one-form components were both retained in the objective and evaluated using the actual first form. The shape correction is projected orthogonally off the endpoint difference as a field to fix its scalar phase. The smooth time coefficients vanish exactly at both ends. The independent grid reuses the training potential coefficients, phase coefficients and time controls. The determinant defect and the full Codazzi defect are shape-system diagnostics. A global Gauss–Weingarten development and checks on actual embeddings would still be needed for any successful shape solution.

| True physical pair | Scalar / potential degrees | Initial peak Gauss | Final peak Gauss | Final peak Codazzi | Final peak shape norm |
|---|---|---:|---:|---:|---:|
| R1808 fixed tilt | 4 / 11 | 1.295261 | 0.557186 | 0.462055 | 2.670257 |
| R1808 fixed tilt | 7 / 17 | 1.299021 | 0.571335 | 0.168053 | 2.665362 |
| R1816 fitted word zero | 4 / 11 | 1.379592 | 0.532646 | 0.434399 | 2.824714 |
| R1816 fitted word zero | 7 / 17 | 1.378781 | 0.637367 | 0.168748 | 2.822614 |

Each of the four budgets completed all 14 steps. The degree 4/11 inputs used 32×52 fit and 47×73 independent nodes. Their 7/17 counterparts used 48×76 and 63×97. The two-jet endpoint metric and Gaussian curvatures agreed on the independent grids to $2.7\cdot10^{-15}$. All four intermediate shape budgets leave a macroscopic residual.

## Reproduction identities

Three producers below are stored as their exact UTF-8 JSON source packages in `scripts/r1820`. Two more are reconstructed byte for byte by [restore_shared_producers.py](../scripts/r1820/restore_shared_producers.py) from the R1816 restored physical-waist capsule, the full-interval endpoint projection capsule and the new literal lines in [producer-line-edits.json](../scripts/r1820/producer-line-edits.json). Run the restorer with an output directory. It verifies each predecessor, the original byte length and the complete Git blob identity. The original workflow path is `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at the indicated branch commit. It restores pinned source dependencies and validates all frozen artifact inputs before running. The input parameters, grids, diagnostics and original NPZ fields are literal in those sources. The output ZIP identities below refer to the full original outputs, including control arrays where produced.

**metric objective.** Commit `3c153452f5d43fe01412f1f6faaf44a80259f533`, workflow object `95eab34d9976f8c85057d48fe82989e3c87fe952`, run 48730095959, source [true-objective-source.json](../scripts/r1820/true-objective-source.json) at `38542036411099c8748fb5b75af1b095b4394124`.

- Input 2, job 149797054987, full ZIP 16495375662 (2116039 bytes), `sha256:2640bb5725a61de6ec74fa2383a28debf58873c262ec5457257f1ed75a1f9488`.
- Input 0, job 149797055013, full ZIP 16494419252 (910314 bytes), `sha256:8b3b76d32d6a7ec61493e7ca2bc67f9d3d26d8fa774652c1f4eef6f82aedd383`.

**constant physical meridian velocity.** Commit `2d7cbdd53a92c259a40227ff231571f2397f994c`, workflow object `aea5b57b2e603e221ffadd7098f1a0bc911f61e0`, run 48731613088, source [restored constant-waist producer](../scripts/r1820/restore_shared_producers.py) at `0d01b1302df34e1784c533ed0ae111d4ec3e67da`.

- Input 1, job 149802035074, full ZIP 16495266583 (543447 bytes), `sha256:337846ae081f1308c8a54955d55be8e19d4f02cd2628bd3d900060fe204cc575`.
- Input 0, job 149802035365, full ZIP 16494559435 (542959 bytes), `sha256:289f6c7814a3e55d68ab840496a88de7ae3d13beea086322f9e9999d657315a5`.

**full endpoint projected determinants.** Commit `52811dd74f35d64cd0288260ae0873101b8932e7`, workflow object `376ac1dd4e0c5a602ca80275685c8f3974b33c35`, run 48731893478, source [projected-determinants-source.json](../scripts/r1820/projected-determinants-source.json) at `33295be59c695d6cba01d4fb6d3e054cd713d5da`.

- Input 1, job 149802962282, full ZIP 16494559600 (326 bytes), `sha256:84cdf34ff820b2c27a3ec41d01a358e8c827762180d2f66e3aa54eeda2246f4e`.
- Input 3, job 149802962594, full ZIP 16494851706 (329 bytes), `sha256:7c9529c16819f28fc1c7ceb597ae21dfb33bf9560fd5d66f7583346143e18eb1`.
- Input 0, job 149802962701, full ZIP 16493919440 (334 bytes), `sha256:84234012c3e10db028f37816e9e2fa45fa4fa249b0dc0b02bf7bb672b856001c`.
- Input 2, job 149802962763, full ZIP 16494708779 (325 bytes), `sha256:5bf32b9e41b866c6b682b7390c73411954db1c232a629b7e950a32439ea8bda5`.

**localized shoulder turning inequality.** Commit `1141805a8936801b7914deecf92ac53f8c5f597f`, workflow object `1f3db71f2bd6555c19b70628ece7548b551082d8`, run 48732727424, source [restored local-turn producer](../scripts/r1820/restore_shared_producers.py) at `b73e901929d90384f9491a4e730a25ee76a357e9`.

- Input 0, job 149805700268, full ZIP 16496056255 (527 bytes), `sha256:0bdf917e98d95d3b10fa0535000f8f9ca0ead6c6b2ba6381f90439d596fe3485`.

**endpoint-basis spherical Hodge field.** Commit `2f173a05b626c516cddee3572752409ccc526dcb`, workflow object `6684d4f019930c601c161317a00cbe03101a2c2b`, run 48732989412, source [spherical-hodge-source.json](../scripts/r1820/spherical-hodge-source.json) at `931b844722a5339047445f6aee59462339882cfd`.

- Input 0/1, job 149806523917, full ZIP 16494698336 (297658 bytes), `sha256:19ebf7bd36a9c8485e3d9c20f08986a02f403f5679e7c85e8610abd9560eb4a9`.
- Input 1/1, job 149806524238, full ZIP 16494698320 (283909 bytes), `sha256:62b780dd080f8eca8450ce8c203ff3e72b99478c36e2bf48f7f1bdf8a5ad6123`.
- Input 1/0, job 149806524277, full ZIP 16495791231 (60664 bytes), `sha256:bd4db6436f28ea9d521e6b90afa5080f7619ff38357fbc2b334900cc9b2c5c4c`.
- Input 0/0, job 149806524653, full ZIP 16495117413 (61066 bytes), `sha256:f7bacb242aca5c7d419b3a2a8b1af75b4ea59f897dcdf2aa2e76252f6cb3fab9`.
