# R2854. Both end slabs have the full metric and thickness bounds on the changed input

The **same** new reference and motion can attain the R2830 pair of bounds
$$
 E_{g'}<.184\ {\rm ppm},\qquad \operatorname{reach}>.3307>.1D'_0
$$
on $[0,7/512]\cup[.972,1]$ at all material points. The motion passes through the two precise late spheres of R2846. Keep the R2830 initial cutoff and apply its jet cutoff at each of $.972,1$ centered there. Also multiply each of the last two weights by $(1-|t-t_i|/.01)_+$, so their supports are disjoint. All R2818 metric estimates persist. The embedding and both displacement bounds are those of R2798.

Use the R2818 difference calculation on parts 0–1 of its interface run 48977239463 with the same SHA-256 values. For the full regular Hessian take the sum of the last two bounds in each row. The first counts the pure radial term, the second bounds twice the mixed plus the angular term by adding absolute coefficients in R2710's formulas before taking the vector norm. This gives $p=.000011,\ q=.0044$ for R2830 on either chart at both times.

On the disk use the R2850 piece 25 test throughout. In scaled variables the tangent and Hessian changes are below $.000012,.0051$. The singular value stays above .817, while the old scaled jet norms are below 41 and 301. Hence the signed margin decreases by at most
$$
 3.02378(82.001)(.000012)+.0051+301(.000012)/.817 <.0126<.01514.
$$
This applies even with a nonzero weight, directly at the moving time.

On the shoulder verify both changed endpoints by R2710. At $1,.972$ respectively, all 1234 cells pass with singular lower bounds $.22691,.22387$ and remaining signed margins $4.61\cdot10^{-9},6.25\cdot10^{-6}$. At time 1 the disk test independently gives $.81784,.00174$ on 815 cells. With $b=.20,h=302$ from piece 25, R2830's segment loss on the shoulder is below $5\cdot10^{-7}$. The additional jet cutoff error costs below $2\cdot10^{-8}$ by the same calculation with tangent and Hessian bounds 41 and 302. Raising $k$ by $.00010$ more than covers this at singular value .199. Off the supports use R2850.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/13ad09e1a6e695cc22d1f8110c056bc0b7c01982/.github/workflows/larger-6b811939-curvature-through-the-two-poles-on-the-actual-thirteen-refitted-spheres-with-one-changed-reference.yml) · [Public run 48976692832](https://github.com/Rogerhu12/math-research-public/actions/runs/48976692832) parts 2–4, with exact inputs as R2846. SHA-256 of coupled-report.json in part order follows.

```
f99ce021dd9df962f39355dbd48b8d303bf8c31c64524baa8a33dd9d6d82c934
f12c9bd67d144b264d65e944ea0f71ea96714d4af779afc392b1d2d3f503f367
f0aa28eb99bac17eef7b8c3e5b5c960e080a736ce573a251bc88378aad428c47
```
