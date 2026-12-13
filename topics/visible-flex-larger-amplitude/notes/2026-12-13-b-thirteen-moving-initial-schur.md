# A common low-band update of the thirteen B positions

**Numerical test, unsuccessful at the requested tolerance.** Start at all R2718 fourth fits and their actual B initial map. Allow an additive position field in the graded $(192,122,55)$ space with parameter $.76$ on each map including the initial one. Subtract the same new initial Gram in every moving residual. This changes the input, so no descent for fixed B follows.

[Run 49061074272 source](https://github.com/Rogerhu12/math-research-public/commit/d7cb2e9c3e7e144e7a7948f1bfea4f4d2364d378), parts 0–0 uses the pinned arrays in `inp`, ten stages in `run`, training with $(6,.5)$, elimination of the thirteen moving normal equations and Schur iteration for the common field. After selection by the largest training spectral error, form the physical initial Gram anew. In units of $10^{-11}$ the two independent grids $(7,.317)$ and $(7,.863)$ give

Time | First | Second
---|---:|---:
.015225383132953851 | 1.09124 | 1.09108
.776 | 1.15007 | 1.15118
.856 | 1.00956 | .99025
.916 | 1.32920 | 1.32071
.951 | 1.31750 | 1.25297
.972 | 1.30179 | 1.30208
1 | 1.34252 | 1.31534

The six other positive times are below .960 on both grids. The selection peak on the training grid was 1.30162. The higher number at 1 on the first independent check and at .916 on the second rules out accepting this selection even before controlling space and intervening times. R2698 and R2846, with a recalculation of the high spatial band after changing the initial position, remain the more accurate joint input here.

Report and position SHA-256

```
0ba5c9497ccb2fce1e166264f41b9dbe9221cff48cd87c00617e523890503daf
05fcf8bedc5a19cf24022be7b7d8d5e1084d387a496e10b8632867628a031053
```
