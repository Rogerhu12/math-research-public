# R2199. Three compact cubic position corrections on the fixed material sphere

The R2195 continuous movie admits a further spatially $C^2$ correction with the same initial metric, whole-domain relative Gram error below $.980$ ppm, reach above $.330796$, $\delta_{\rm mat}>.6633335$ and $\delta_E>.0650335$. On 38 physical times the independent material-grid maximum decreases at each of three levels, from $1.635641229$ to $1.592314257$, $1.567075938$ and $1.539617288$ ppb. At each level the maximum occurs at $t=5/256$. Among the 38 times, 35 improve individually, two regress ($13/32,15/32$), and the initial time is exact. The independent grid is exactly the one in R2195. The last peak remains above $.01$ ppb. No all-time ppb upper bound is established here.

## Proof of the inherited bounds

Add three ambient tensor products of the centered cardinal cubic B-spline, on meshes $h=.32,.19,.12$, to the R2195 Fourier update. Every field is evaluated on the underlying R2167 image. The sum is one physical displacement, so its differential on that image includes every preceding update. Use independent octant coefficients for each output axis, extending oddly across that axis, evenly across the others, and by zero beyond the finite box. If $c_\nu$ are the resulting three-vectors on the entire lattice, the following bounds hold everywhere:
$$
 b_0=\max_\nu|c_\nu|,\quad
 b_1^2=h^{-2}\sum_j \max_\nu|\Delta_j c_\nu|^2,\quad
 b_2^2=h^{-4}\sum_{jk}\max_\nu|\Delta_j\Delta_k c_\nu|^2.
$$
The translated splines are nonnegative and sum to one. Each derivative of the cardinal cubic equals a difference of translated quadratics and the second derivative repeats the identity. Thus these bounds control respectively displacement, operator norm of its derivative and operator norm of its bilinear Hessian. All maxima include differences across the edge of the supporting box.

On a fixed fitting grid solve the weighted linearized Gram problem twice per level, with ridge diagonal $.002+3\cdot10^{-5}\operatorname{diag}(J^TWJ)$. Use 70 preconditioned conjugate-gradient steps with positive regularized denominators. All operations are continuous, including at zero residual. Suppressing identically zero columns at a given time gives precisely their zero iterates in the full fixed box. Cubic first derivatives are continuous when a knot enters the support. Fit the entire packed Gram tensor of the current movie. For the two proposed fields and lengths $1/4,1/2,1$, clip against $1024t$, one, and $.4,.6,1$ respectively of the remaining budgets at the three levels. Take a convex combination including the zero update, with nonzero-field weights proportional to the fourth power of positive improvement and a positive weight for zero as in the source. The resulting all-time coefficients are continuous and vanish at $t=0$. The absolute accumulated budgets (in units of $10^{-9}$) for position, first and second derivative, including the R2195 field, are $(1000,55,20000)$. Convexity and the triangle inequality preserve them. Applying the exact geometric and full-metric estimates of R2195 to this one combined field gives the asserted bounds.

## Reproduction

The pinned workflow is [cubic world fields at b2426d6](https://github.com/Rogerhu12/math-research-public/blob/b2426d60c870d65419c8aa3a48b858fc502202d8/.github/workflows/larger-6b811939-continuous-cubic-world-fields.yml). [Run 48893149387](https://github.com/Rogerhu12/math-research-public/actions/runs/48893149387) succeeded in all eight jobs. Fit grid $(123,91,109,.353)$, independent grid $(241,171,173,.683)$. The times are $j/32$ for $0\le j\le32$ plus the five explicitly fixed in the workflow. Hashes of the uncompressed output JSON, by job partition:

```
0 37c67fec68525f574fe1811f2bf2f21826e65a41780f38eec19d646ea0387c08
1 7fac5801cfb0686c18c0584481d107b3c53a3c796705e2ec80d6a6c32219dff9
2 da3fe3af2b25cd927ba25c8cc57346412e87c6cc33cb1a57797c54ea6b137b72
3 7b75d3ffb0f7b80e6c3e8e66590108d845c6eda48ae4a15c4b3299c4170d7a6f
4 4da6ba8e67722ad6aae0ba267b2432517bc1f09481d69247a835861ee33a362f
5 cefbdc6199008fb30ebc54be0aa1a2b28d31ffe4602bd83fdaf6f634b5cf2ce9
6 626749b71d3c2d889994b02cbd1622758e68028309dc390db1ee9e333c1a8656
7 18d02a355d8a6099661ea4d72e49c862712c80d3a85e1a5a42ec72de1578ba7a
```
