# R3429. Locate the peak of the ninth piece against the fixed initial metric

On the R3389 movie, the actual R2698 price restricted to piece 9 is greater than $.87928050386469$ ppb and below $.910908$ ppb. The first inequality uses just one material direction. Combined with R3413, this reduces the upper bound on the 25 pieces outside the central one to $.910908$ ppb.

[Exact label](https://github.com/Rogerhu12/math-research-public/actions/runs/49233788561). On the shoulder of piece 9 take time $.431742494497889$, angle $.6806784082777886$ and local coordinate $.9982656101847159$ on cell 40 of R3349, zero based, with local coordinates from $-1$ to $1$. These constants are binary64. The time lies strictly between $.4166666666666667$ and $.5$, off all attachment supports. Include the R3179 correction on 9 with the degree-eight displacement from R3362, and use the current metric and the exact reference as in R3421. The 640-bit balls at this point imply
$$
 .43098150421373983<a<.43098150421373984,\qquad
 .44829899965095627<d<.44829899965095628.
$$
Thus $.87928050386469<a+d<.87928050386470$. As in R3421 ignore the $10^{-10}$ subtraction in the ranking key and use the balls. Report SHA-256

    899a59613d11425d7bbac9f4ca7b11588ddca04bb1f4b8a34e99e37b435cef4c

[Upper bounds](https://github.com/Rogerhu12/math-research-public/actions/runs/49233788383). On the shoulder keep each direct R3349 value below $.89$ ppb and otherwise refine to 768 time intervals, 192 radial cosine intervals and 792 angular intervals per quadrant. With $e_1,e_2$ from R3227, $e_1+e_2+e_1e_2<.006$. Thus in R3317 use $.994$ in place of $.948$ and $1.009>\sec(64\pi/1536)$ in place of $1.083$. With 28 columns the native, spectral, correction and frame bounds are $1.790,.008,.000543,4.667$ and the clock sum is below $7.442$. The test with a $.014$ ppb arithmetic reserve gives below $.923318$ ppb over all 1125 cells.

**Arithmetic on this shoulder.** The following also applies with up to 45 correcting columns of mass $.00070$, absolute clock sum below $11$, and bounds $1.79,.008,4.67$ on native, single and combined spectral, and preconditioner masses. Suppose the measured initial defect and difference are below $.014,10^{-8}$ as here. With $u=2^{-53}$, the entry error, adding the budgets of R3111 and R3405, is below
$$
 (343(1.79)+18960(.008)+11[3(45+6+132)(.00070)+7(.251)10])u+3\cdot10^{-15}<1.12\cdot10^{-13}.
$$
The allowance includes clock and spatial exports and final additions. The raw Frobenius bound is $\sqrt6(1.79+.008+11(.00070))<4.43$. Thus the transformed tangent error is below
$$
 4.67\sqrt6(1.12\cdot10^{-13})+4.43(2\cdot10^{-14})+6u(4.43)(4.67)<1.4\cdot10^{-12}
$$
including R3111's preconditioner contraction, the two products per column and final addition. Both transformed tangent operators are bounded by $1.01$ from the measured Grams. The two Gram perturbations together cost at most $4(1.01)(1.4\cdot10^{-12})$. Allow a further $10^{-13}$ for short arithmetic. Each dot product has length three, absolute sum below $1.03$ and error below $10^{-15}$. The subtraction, the two R3227 filters of absolute sum at most $5/3$ each and the norm formula fit this allowance, charging at the filtered outputs.

In R3203 replace $.03$ by $.008$. The spectral entry tails decrease to $8\cdot10^{-17},6.4\cdot10^{-16}$ respectively by linear and quadratic scaling. For the two Grams the cost is bounded by
$$
 2(4.67)^2[2(4.43)\sqrt6(8\cdot10^{-17})+2(6.4\cdot10^{-16})]<1.5\cdot10^{-13}.
$$
Use $.006$ ppb on the grid including truncation, and $.00015$ to return from truncation. Thus the two spatial estimates decrease by $1.32(.008)$ and $1.563(.008)/.994$, and another $.00185$ is saved on the return. The denominator and time factor preserve at least the smaller total gain, while skipped cells remain below $.89$.

On the disk evaluate all 749 cells at 256 time intervals, 112 radial intervals and 432 angular intervals per quadrant. Use the two R3227 disk estimates, including the factor $b$ at most $1.266$ for the cleared disk cells and the $.055$ reserve. The clock sum, native, spectral, correction and frame bounds are $7.442,7.191,.02190,.01229,1.559$, inside R3179. The upper bound is $.625715$ ppb, including the polar limit. Both estimates include $10^{-7}$ ppb after final arithmetic.

Every other exterior disk costs below $1.00004(.565)+.073+.032<.671$ by R3203, R3227 and R3317. Use R3413's $.905932$ on the fifteen retained shoulders, and R3349 on the remaining exterior shoulders. The live supports of R3249 and the R3345 attachment obey the same final bound by R3317. R3126 covers the terminal portion.

Shoulder and disk reports SHA-256

    9daa91ee67f9a5132deab0209dfcda31faa10d658136703554ec0f3050e54f8e
    e75f2e77dc72c1a9471ce88e55c780b656b8c94dba16ef499ba7b134782b9f0a

**Whole movie.** Apply the same arithmetic to the refined shoulder cells of R3381. Its native, spectral, correction and preconditioner masses and reference and difference bounds satisfy the hypotheses above. The two spatial estimates using $.023$ ppb decrease by $1.131(.017)$ and $1.563(.017)/.988$, respectively, and the return from truncation saves another $.00185$. Thus in the last display of R3381 use $.021077$ in place of $.01131$. Explicitly the new upper bound is
$$
 1.0106\max\{.699(1.372),(1.033508-.000201)/1.014-.021077\}+.000201<1.008744.
$$
The skipped cells still cost below $.92$. The remaining estimates of R3389, including the exterior bounds here, are smaller. This proves the full R3389 upper bound $1.008744$ ppb. In its simultaneous comparison with R3353 replace $1.039705$ by this value. Since $P_0>1.33384813115$, the actual peak decreases by more than $.32510413s$ ppb for every $0<s\le1$.
