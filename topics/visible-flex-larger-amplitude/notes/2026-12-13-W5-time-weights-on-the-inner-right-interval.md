# R3115. Actual coupled time weights from the W5 center to the right pressure

**Numerical evidence.** On the R3018 initial sphere keep the two fourth-level positions at $a=31/48$ and $b=.650625$ with their stored times. Both are on the **original** five-position input, before the Schur change of R3127. The table reports the largest spectral squared-speed errors in ppb over the tested labels and times, using the one actual induced metric at zero.

Number of physical fields | Shift .173 | Shift .817
---:|---:|---:
0 | 57.29802 | 57.67207
4 | .046515 | .044495
7 | .027361 | .027709
10 | .015970 | .016444
14 | .022861 | .023757

**Motion.** Write $P(t)$ for the fine B position of piece 37 with its R2151 background, the secant of the total 62-clock endpoint corrections, and the seven interior corrections in state 16615491506 interpolated by their octic. Restrict $P$ to $[a,b]$ and put $u=(t-a)/(b-a)$. Let $X_a,X_b$ be the two prescribed positions from states 16644011466 and 16641575731. For each table row $m$ form
$$
 P(t)+(1-u)(X_a-P(a))+u(X_b-P(b))
 +4u(1-u)\sum_{i=1}^m V_i\sum_{k=0}^{10} C^{(m)}_{ik}T_k(2u-1).
$$
Use the first $m$ rows of the archived basis for the $(1229,768,92)$ position fields $V_i$ with exact R2546 constraints, and the stored weights for $C^{(m)}$. Use exact dyadics for all stored data and ideal cosine nodes for the octic. The degree-twelve term makes no change to either end.

**Fitting and checks.** Generate a direction by a damped Gram solve with an additional solve on its quadratic residual at one selected interior time. After each such solve, refit **all** active time coefficients on the 23 interior cosine points of order 24. This fit uses the actual quadratic Gram residual, with two unweighted linearized least-squares steps followed by two more giving extra weight to the largest spectral errors. The last four new directions reduced some individual training prices but raised the held maximum. For the ten-field result both largest sampled errors occur at $u\simeq .222215$ on the shoulder near the waist.

The two checks use six shifted radii per distinct fine knot interval, 263 shifted angles per quadrant and the chart and angle ends. Each tests the order-16 cosine grid together with $(i+\mathrm{shift})/13$ for $0\le i<13$. These are floating point tests of actual positions. Neither grid reaches $.01$ ppb on this entire arc, and neither gives a continuous maximum or a tube bound.

[Run 49055369096](https://github.com/Rogerhu12/math-research-public/actions/runs/49055369096) and [source](https://github.com/Rogerhu12/math-research-public/commit/b37dbd26e840a22d483eae30ff01d7385ed7f1eb), part 2, artifact 16654937582. SHA-256 of archive, state and report

```
bb820a23419d9a7acb27ed95b75b46ee899fded6ca0e3fb3d01d3dd87b4102d2
968882bf4b7b07f0583d4d4d3c16c5edd9df9472d16e254c9e45fa6267669c45
9bb09469853d7349858a09b5af0391a1ac079e5a92835838b62aaa441023f2ce
```

**R3195. Refit on contacts.** Keep the fourteen fields, both ends and the initial metric fixed. Start with the ten-field coefficients extended by zeros. Solve a linear minimax problem on the two signed principal directions at active material and time pairs, in coordinates scaled by a sampled mean Gram matrix of the linear response. Add contacts on the full proposed step and on the accepted step after line search. Refresh the search on the full training grid after each group of six steps. Over nine such grid checks the best measured peak drops from $.016207$ to $.012955$ ppb. The training grid uses five radial offsets per knot interval and 257 angular offsets with shift $.569$, the 31 interior cosine points of order 32 and $(i+.427)/12$ for $0\le i<12$.

Changing only the coefficient matrix to the archived array contact gives the following physical checks. Use seven radial offsets per knot interval, 331 angular offsets, all boundary points as before, the order-48 cosine times and $(i+\mathrm{shift})/27$ for $0\le i<27$.

Shift | Ten | Original fourteen | Refit | $u$ of refit peak
---:|---:|---:|---:|---:
$.247$ | .016079 | .023168 | .013902 | .416556
$.913$ | .015938 | .023050 | .014214 | .434737

Both peaks have moved to a shoulder radius below $.0011$. Both remain above $.01$ ppb. This experiment retains the limitations of the first test.

[Run 49064209887](https://github.com/Rogerhu12/math-research-public/actions/runs/49064209887) and [source](https://github.com/Rogerhu12/math-research-public/commit/67713a2a168b6e340a8d07c19b550d415ef7fc71), part 2, artifact 16658361338. SHA-256 of archive, state and report

```
d05861e17f6db6f4a2ca43b04913e17d4438c9f764856f4e64151a625fb9ba83
59a6c848f00496c2f87efe72c02bd0299b1757ff6e7b28cf9a534c8fcf7292e5
901bc9f48c7c463d0e1dc57bce60e2100246d6da1dace664c0c42b0513b4b7f1
```
