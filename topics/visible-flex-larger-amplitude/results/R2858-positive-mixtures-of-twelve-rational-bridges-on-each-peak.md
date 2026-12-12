# R2858. Positive mixtures of twelve rational position bridges at each peak

On each of intervals 12 and 21 of the 38-piece B motion use the three R2834-type sets of interior controls below, each with four weight vectors. **Any nonzero nonnegative continuous combination of the twelve numerator-denominator pairs**, normalized by its resulting denominator, is allowed independently on each of the two intervals. Coefficients may depend on time but are constant on the material surface. Keep the endpoint secants and all other pieces of R2794. Every resulting motion has the R2742 embedding, strong spatial $C^2$ continuity, amplitude and reduction of reach to the focal radius. This includes a continuous search over denominators as well as over positions. It does not give a uniform small Gram error for that search.

Use parts $(0,2,4)$ for 12 and $(1,3,5)$ for 21, of degrees $(16,16,32)$. With Lobatto cardinals $L_j$ use
$$
 N=\sum_j w_jL_j C_j,\qquad D=\sum_j w_jL_j .
$$
On each consecutive Lobatto subinterval convert the vector $(w_jL_j)_j$ to Bernstein coefficients of that degree with 448-bit balls. Bisect until every row has positive sum and bounded ratio of absolute sum to sum. The reported rows all have sum above $.000145$ and ratio below $8192$. Normalize each by its sum. By partition of unity with positive Bernstein weights times the sums, $N/D$ is in the convex hull of these rows applied to the physical controls. The same argument applies to mixtures with different denominators.

Apply R2694 to this hull, combining signed controls first, separately for position, radial derivative and angular derivative (with Greville division on the disk). Bounds in millionths for all 24 choices are

Chart|Position|Radial|Regular angular
---|---:|---:|---:
Shoulder|29|115|710
Disk|1.62|8.10|2.30

The control matrix has maximum entry below $.01001$ before combining. Both input arrays have export errors below $2^{-52}$ relative plus $2^{-121}$ absolute. With at most 31 terms the absolute dot product error is below $2\cdot10^{-12}$, using $3(31)2^{-53}(8192)(.01001)$ for operations. This and the positive sums over 69 modes in each of three components fit the added $2\cdot10^{-8}$. All entries fit the three R2742 interior allowances, so also the geometry proof of R2798 when using its changed initial and knot positions. The vanishing interior corrections at the two ends ensure continuity under these choices.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/1690d1bc216a5f3700dbe8a452d4635949baa22d/.github/workflows/larger-6b811939-nested-positive-time-adjustments-deeparches.yml) · [Public run 48968270000](https://github.com/Rogerhu12/math-research-public/actions/runs/48968270000) parts 0–5 with pinned data. Input archive and internal NPZ hashes are embedded in [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/63d017ee192f8141c088d848e8b97237547be771/.github/workflows/larger-6b811939-separate-the-rational-weight-tests-and-control-cancellation-on-both-second-mesh-poses.yml) · [Public run 48981570038](https://github.com/Rogerhu12/math-research-public/actions/runs/48981570038) parts 0–2 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/eea63105a6b4c84a195b7b924540d7271afe88f6/.github/workflows/larger-6b811939-control-the-whole-degree-thirty-two-rational-position-on-the-second-physical-sphere.yml) · [Public run 48978022413](https://github.com/Rogerhu12/math-research-public/actions/runs/48978022413) parts 1–3. Output rows below give source part and SHA-256 of coupled-report.json in that order.

```
0 32d32a306f70db44d58d369a83a6a71671be51a2c679489f23fe6ccacda5675d
4 c9b48a324c9a9b8875e32364dfccac8df1357c5ed8c54422726e7f4ca49fe781
5 9225bcf9c7aaa05ad86c3547fca33f54ebf5368735483439db98d2b71031e3d7
1 1f16ce6c3ac0f3c7b0ddabeadda2a0dd3be830a8104aa20d63ff30689dc51581
2 f5b8a1192a542bf387f78f16ff8133b0343a9aa1c969707b8f7207e66c7e69f3
3 ea91cbdf07bf1a64a146fd7a617c3b915153e167e1b9861f5313fe0ceecb06cb
```
