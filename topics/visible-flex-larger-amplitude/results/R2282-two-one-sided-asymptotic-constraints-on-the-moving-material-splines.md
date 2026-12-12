# R2282. Two one-sided asymptotic constraints on the moving material splines

**Numerical test on the actual R2151 input.** On the strict saddle subset diagonalize the moving second form $B$ in the *initial* orthonormal material frame. Keep points with eigenvalues $-a,b$ and $a,b>c$. Write $R$ for the difference between actual and initial metric in that frame. To cancel it using normal motion and positive characteristic waves at leading order one needs
$$
 R(v_+,v_+), R(v_-,v_-)\le0,\qquad
 v_\pm=(\sqrt b,\pm\sqrt a)/\sqrt{a+b}.
$$
Indeed the normal term vanishes on both and the wave increments there are nonnegative. Conversely these two conditions suffice pointwise by solving for the mixed component in this null basis, as in R2250.

Use the full R2162 position basis. On this saddle subset fit the positive parts of the two indicated entries with margin $m$ and a penalty on the full residual whose squared weight falls from $.02$ to $10^{-7}$. Off that subset fit the full Frobenius residual. Each of 14 weighted solves freezes the second form for the trial selection and uses quadratic retractions. Recompute the actual second form after each step. Check the resulting positions with seven radial probes per cell shifted by .219 and $4L+9$ interior longitudes plus axes.

|Section|Time|Outside peak before → after|Positive part before → after|Actual full peak after|
|---|---:|---:|---:|---:|
|0|5/256|1.87521 → .33166|2.32028 → 27.53593|116.33854|
|1|.31640625|.85888 → 2.08872|.80447 → 1.24888|95.03570|
|2|.703125|.60023 → .50069|.51751 → 2.42653|72.44705|
|3|5/256|1.85546 → .42253|2.32497 → .68235|50.16629|
|4|.31640625|.85979 → 1.14169|.80459 → 9.79512|80.36445|
|5|.703125|.60031 → 1.33400|.51575 → .17630|50.73756|

Units are ppb. The outside peak and the full peak use the spectral norm. The middle column takes the larger positive value on the two unit null directions with the training margin removed. Sections 0–2 use $(112,74,45),c=.09,m=0$; sections 3–5 use $(143,95,53),c=.07,m=2\cdot10^{-11}$. The exterior and both inequalities improve together only in section 3. Its actual metric cost before adding any waves is still 50.16629 ppb. The direction tests alone remove no error from a physical position. This motivates the independent entire-band experiment using R2299.

[one-sided.py](../scripts/r2282/one-sided.py) prints the R2162 calculation. [Run 48915627302](https://github.com/Rogerhu12/math-research-public/actions/runs/48915627302), ZIP identifiers and SHA-256:

```
Freedom 0 16591448412 22e15c7f92c69a269c194a97d30e0c9a4fb47df81cde780ba85991efb15fbd58
Freedom 1 16591416803 867037c63b3b23c3d28ad32195aa7e1c2856b1fbf2d5c8746e8a271d2abe1701
Freedom 2 16591710015 2b6ce9b7bc000ae2008cc26ea41b0d7211ef4491faaf15132717cf74c9d70b10
Freedom 3 16592105463 63ce208b9ae17a51ff8369849ff4168b4620b58458fc6133b218691759e71ed5
Freedom 4 16590144634 95ee78cf225b2ae07f38b174c6ac8d8dfb070477c43820760bf28dc642359711
Freedom 5 16591826017 812e0743a61ec6584e0181dcfb496952e9d740b664e9f01e7bb6151fa7c360b1
```
