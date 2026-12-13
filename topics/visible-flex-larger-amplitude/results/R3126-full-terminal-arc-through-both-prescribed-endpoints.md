# R3126. The entire fine terminal arc with both specified positions restored

**One motion on the R2698 sphere.** In the last level of R3082 retain everything through $.972$. On $[.972,1]$ insert the R3066 fine path $V$ with the endpoint corrections below. The terminal spectral error is still below $.409$ ppb. All thirteen accurate positions, the R3082 inequalities on the whole movie and on its extended central arc, the R2798 displacements, embedding and reach $>.3307$ persist. The rest of the movie still has to refine.

**Interior geometry.** Use R2778 with R2850 conversion at $k=3.02378$, this time with the actual sixteen-degree correction and 46 retained background rows. On the shoulder and regular disk respectively all $1234,812$ cells pass, with stretch above $.22715,.81764$ and margins above $.0001215,.00300$. Retained conversion mass is below 6.844, discarded mass below $4\cdot10^{-51}$. In R2778 the field contraction now has length 17 and total input mass at most 3200 per component. Including the absolute $2^{-52}$ time weight errors on $17^2$ entries of spatial mass at most 100 each, its error is below $3\cdot10^{-11}$ per component. The three evaluation lengths are at most $33,46,184$. With the other R2778 bounds, even allowing $10^{-9}$ and $10^{-7}$ on the tangent and Hessian, respectively, the $6\cdot10^{-6}$ cell reserve suffices since the pre-perturbation singular bound exceeds $.10$ and the Hessian bound is 300.

For the change from R2151 take the sum of absolute coefficients over radial powers, cosine time and spatial angle, then the Euclidean norm in the three target coordinates. For the disk derivative undo the cell scaling by at most $c/(c-d)$ at center $c$ and half-width $d$, except in the pole cell where the regular columns are direct. Upper bounds for position and the two columns are $(.000063,.000333,.000560)$ and $(.000104,.000965,.002530)$. This fits R2694 with room for the additional changes below.

**Joins.** At $e=.972,1$ put $D_e=X_4(e)-V(e)$ using R3082. Subtract the actual FixedLate row 2 endpoint increment from the sum of the third and fourth R2846 increments, canceling the common background. Apply R2818 to the resulting quintic field and the R3010 signed convolution to $g'-150\cdot10^9\,dD_e^T dD_e$. Both tests use $892+592$ cells at each end. The latter passes everywhere. On both charts the former gives
$$
 |D_e|<4\cdot10^{-8},\quad p=\|dD_e\|<.0000105,\quad q=\|\nabla^2D_e\|<.0045
$$
in R2830 frames, using quadrature of the first columns and addition of the two Hessian bounds.

Set $m$ equal to the maximum of the uniform first and second jet differences of $V(t),V(e)$ in those frames. Use the position
$$
 V(t)+sD_e,\qquad s=(1-10^6|t-e|)_+(1-10^{12}m)_+
$$
near each endpoint. This is continuous into spatial $C^2$, agrees exactly at the two joins, and preserves the R2694 reduction by the preceding bounds. On positive support $m\le 10^{-12}(1-s)$. There $V(t)+D_e$ has price below $.022$ ppb since $X_4(e)$ costs below $.01$ and a unit direction of $g'$ costs less than 5 in the regular frames by R2159 and R2798. By the exact squared chord identity the price of the corrected motion is bounded strictly by
$$
 (1-s).409+s(.022)+s(1-s)/150\ \le\ .409.
$$
At frozen time $e$ both segment endpoints satisfy the two curvature inequalities at $k$ by the interior test and R2854. With $b=.20,h=400$ the R2830 loss is below $.0000006$. Moving the first two jets by at most $10^{-12}$ costs below $3\cdot10^{-8}$ as in R3082. Raising $k$ by $.00010$ pays both charges since stretch exceeds $.199$. This proves the tube assertion. R3089's lower witnesses lie outside the new piece.

[Run 49061220550 source](https://github.com/Rogerhu12/math-research-public/commit/f3f59eed256c79a4f1829433b8010ac64fa81cc4), parts 0–1 and [Run 49055022135 source](https://github.com/Rogerhu12/math-research-public/commit/2d75e7b732dac67d541236934f5fc4adf0728669), parts 0–3. Use FixedLate part 2 and the above two R2846 endpoints. Report SHA-256 values in part order

```
517a53b1ea41039e15de00b2f30291b7c55130b33ff8c763dac707ce9d04c694
6be0044e77c74b3611b330dffbf4028e026faa5706591844274bb3a8e71ffe54
c84802000310b17c388733a2672c03b277acd959627d768acacaf664268052b8
6b137fca4939f9b64a1e2b3fa29613df74e4bbc55b3d6b3b9055a2e577cfb4b1
410497d4b1584210b007784d6d6451dd726a26d87fd85141919e6541adc5d838
74cb580bff6ff82975f2791831395d74cf7b721ef33adabda35f4a7ff70ce366
```
