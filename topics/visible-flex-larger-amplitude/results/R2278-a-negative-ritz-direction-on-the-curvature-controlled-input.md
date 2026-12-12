# R2278. A negative Ritz direction on the curvature-controlled input

**Numerical finding.** On the R2230 section 0 metric at $t=.31640625$ a resolved material spline has negative second variation of the *sampled* squared Frobenius strain energy. This occurs after three preliminary Gauss–Newton steps at the second resolution below. In contrast to the continuum argument in [R2274](R2274-certified-characteristic-compressions-and-an-infinite-negative-subspace-on-the-fine-sphere.md), this records the scale, a pinned finite basis, and physical trial updates. It does not assert the selected position is stationary.

Write $r$ for the whitened residual, $J$ for its derivative, $Q(v)$ for the quadratic term and let
$$
 v^T K v=2\langle r,Q(v)\rangle,\qquad
 D=\mu\operatorname{diag}\max(\operatorname{diag}(J^T J),10^{-6}).
$$
The quadratic energy coefficient is $\|Jv\|^2+v^TKv$. Restrict to the fixed-waist subspace. Generate up to 27 generalized Krylov vectors by applying $(J^T J+D)^{-1}K$ there, restarting from random probes and reorthogonalizing twice. Solve the projected symmetric pair. For the lowest Ritz mode in the first sweep of section 4 the measured values are
$$
 \|Jv\|^2=.40383745,\qquad v^T Dv=.59616255,\qquad v^T K v=-1.07673960 .
$$
Thus even the damped quadratic coefficient is negative. In the column below report the first smallest Ritz value with denominator $\|Jv\|^2+v^TDv$. Its being above $-1$ in another trial does not exclude negative directions outside the test space.

Use the R2266 construction with three preliminary unweighted steps. For each of $\mu=2\cdot10^{-13},2\cdot10^{-14},4\cdot10^{-15}$ test up to three promising directions by quartic line proposals including the linear projection of $Q(v)$, nonlinear retractions, and two additional Gauss–Newton attempts. Check the initial and final real positions on the independent seven-probe grid at offset .215. Both metric columns are in ppb, with RMS taken on the full whitened matrix and peak in the spectral norm.

|Section|Time|First Ritz|RMS before → after|Peak before → after|
|---|---:|---:|---:|---:|
|0|.31640625|−.019006|.241758 → .240806|1.691081 → 1.706628|
|1|.703125|−.004215|.236963 → .236963|.665131 → .665130|
|2|.814|−.001901|.130158 → .130158|.412746 → .412746|
|3|.51953125|−.002911|.242251 → .242251|.891661 → .891661|
|4|.31640625|−1.076740|.200569 → .197674|1.291956 → 1.284302|
|5|.703125|−.011198|.227997 → .227997|.664106 → .664185|
|6|.814|−.003641|.124717 → .124717|.420672 → .420672|
|7|.51953125|−.009112|.231633 → .231633|.849750 → .849749|

Sections 0–3 use $(149,99,54)$ and knot fraction $.46$. Sections 4–7 use $(198,131,62)$ and $.61$. Sections 3 and 7 alone use the original R2151 metric, the others the same frozen R2230 section 0. The energy decrease in section 4 survives on the independent probes. At the coarser resolution the RMS improves but the peak increases. These local updates do not reach the lower peaks from the reweighted spectral fits of R2266.

[stress.py](../scripts/r2278/stress.py) prints the calculation for the R2162 environment. [Run 48911076216](https://github.com/Rogerhu12/math-research-public/actions/runs/48911076216), ZIP identifiers and SHA-256:

```
Stress 0 16591397127 34cb06504faeff325a3d2b03df0323408caa706e6f03983a1ca67eebab905833
Stress 1 16590728583 66060f9a19311cf879d100e672a2665de1abe643751cd48f47d9b50297b2da5b
Stress 2 16591282361 a173d139c19a25dd1cf212fcd1d07244ca827dc0bbf8b1accdc5df90bba8077c
Stress 3 16592076083 aaaad39d8abbff7649e5f2b92c49519b1f28eafed9bde544b348739f59c3aed5
Stress 4 16590708744 cdce13cfc598906e7177694b0274d93f8e0b94f5744f8a9733621fb2d901da0b
Stress 5 16592100709 c39dd30f4806fa115a088bbfefabfe0c93b2e1613339be0e8fd76d72001fd26b
Stress 6 16589609111 e9cee79ce36d9c6329345734c42d6d6b3a5701624e92685c5aca16ee5d5234f0
Stress 7 16591003092 006e0f1aa36b1b0567b4b5a84a87ae55df826b6bbec3aa43f7904864a1e667e0
```
