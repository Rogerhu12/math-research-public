# R3099. Reopening the B peak between its old rational anchors

**Numerical evidence.** Keep $Y_R$, its B reference and its clocks from R3006. On pieces 8, 9 and 13 one can improve the measured **position** errors simultaneously, keeping every old interpolation anchor in these pieces. This includes the piece responsible for the rigorous obstruction in R3107. The following are maxima in ppb on two shifted spatial grids, taken over the listed time tests. In each pair the two numbers refer to the two grids. The same first update is used for all three interpolants.

Piece | Old | Global polynomial | Polynomial divided by $D$ | Piecewise cubic
---:|---:|---:|---:|---:
8 | 1.19782 / 1.19753 | 1.58561 / 1.53113 | 30.45827 / 30.09867 | .44773 / .44178
9 | 1.20296 / 1.18987 | 1.90598 / 1.91237 | same as polynomial | .86798 / .87144
13 | 3.10370 / 3.09624 | 2.00986 / 2.01299 | 2.29462 / 2.28370 | .99391 / .99512

**Construction.** Write $u$ for the affine time coordinate in a piece. Put $h=16,8,16$ respectively and $u_i=(1-\cos(i\pi/(2h)))/2$. Use the original denominator $D$ of fit 3 on pieces 8 and 13 and $D=1$ on 9. Insert a Cartesian field $V_i$ at every odd clock and put $V_i=0$ at every even clock. The field space is the R2546 quintic band, with the first and last eight cells of **each** old radial mesh bisected, giving $180,123$ cells and 66 angular slots per component. Use the R2546 regularity and sewing rules. Denote the polynomial interpolant by $I$ and the not-a-knot cubic interpolant by $S$. The columns after “Old” are
$$
 Y_R+I[V],\qquad Y_R+I[DV]/D,\qquad Y_R+S[V].
$$
For an exact definition use the ideal cosine times and the archived dyadic control vectors with exact spatial sewing. The last column joined to $Y_R$ elsewhere is continuous into spatial $C^2$. Its first and last positions are unchanged. In particular the two displacement tests are unaffected.

**Selecting $V$.** Use the residual $r$ of the Gram matrix in an orthonormal B frame, with the off-diagonal entry multiplied by $\sqrt 2$. At a training clock compute its differential $J$ on the new band. Weight the three rows at each material point together by
$$
 \beta=\min\{25,(1+|r|^2/(\operatorname{mean}|r|^2+10^{-27}))^{.17}\}.
$$
For $T(f)$ minimize
$$
 \|\beta(Jw+f)\|_2^2+5\cdot10^{-10}\sum_j\max(10^{-6},\|\beta J_j\|_2^2)w_j^2
$$
with the increment of the waist mark constrained to zero. Compute $w=T(r)$ and $v=T(Q(w))$, where $Q$ is the quadratic Gram term. Choose $V_i=sw+s^2v$ by the smallest training spectral maximum plus 1.5 times Frobenius RMS at $s=0,.125,.25,.5,.75,.9,1$. On 8 and 9 skip an update if the starting peak is below $.14$ ppb. Training uses four midpoint radii per cell and 201 interior midpoint angles, plus endpoints. The archives also contain a second step with exponent $.48$ and damping $5\cdot10^{-12}$. Its cubic interpolant was worse on all three pieces. For example it gave $2.67682/2.68310$ ppb on piece 13. Fitting the nodes alone does not select a good trajectory.

**Checks.** Reconstruct the old Cartesian position from its native R2151 background, the secant of its total endpoint corrections, and the interior cardinal correction with its own denominator. Add the trial field and take the spectral radius of the actual relative Gram difference. Include both charts and the endpoints of both radial and angular grids. The two grids take $(5,.317)$ and $(4,.821)$ for the number of samples per radial cell and their fractional shift in units of one sample spacing. Use the same shifts in a quadrant with 233 and 219 interior angles on 8 and 9, or 247 and 225 on 13. Test the degree-$4h$ cosine grid, shifted times $(i+.561)/n$, $0\le i<n$, with $n=23$ on 8 and 9 and $n=37$ on 13, and also $t=.63012809$ on 13. Both new maxima for 13 occur near $u=.000602272$, well away from its old observed maximizer $u=.182803358$. This suggests resolving the end cells further.

These are floating point checks. No interpolation reserve, continuum decrease or reach bound for these changed arcs is asserted. In particular the new sampled peaks still exceed the final target $.01$ ppb.

[Run 49052922441](https://github.com/Rogerhu12/math-research-public/actions/runs/49052922441) and [source](https://github.com/Rogerhu12/math-research-public/commit/0ce1af29e4925450e4e582c0a7d1a0046e0179fa), piece 13, artifact 16653247474. SHA-256 of archive, state and final report

```
f0a57ef71459e3a75274b2bba63d448ed8ea21baba9f37a12b4e78bfb05dd1bd
3d199e668d4aa079d8da94cf42d559a8b4a337a86f73a78a452a5f20021dbbb9
b7b4e830332c7fe2c1d2951fb701c51267b8546f57db18825f310f88d9a3a1b5
```

[Run 49052941210](https://github.com/Rogerhu12/math-research-public/actions/runs/49052941210), [source](https://github.com/Rogerhu12/math-research-public/commit/88b1935a08d2a7bde8d06d5076c711404f9f8293), part 1, pieces 8 and 9, artifact 16653328131. SHA-256 in the same order

```
986020993231646ffc61f1a50f753211e9cd79bfa9b8cf6d7889292c0015c074
2f50fefd5ebfe6b207b65cf6885f89840dae2dd1e3effb8d25c733cfd1eddd40
b8070ea754c52b3400ddbbba0375366c353732d5cddc03b6c5a06d6cdab32844
```
