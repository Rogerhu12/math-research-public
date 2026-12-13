# Two terminal log determinant tests on the B metric

**Negative numerical evidence for these updates only.** Keep the physical $g_B$ input and the index-4 solutions of R2707 at the original $.972$ and $1$ as in R2723. In units of $10^{-11}$, the best recorded training peak still exceeds 1 and the audits are worse. This rules out using these particular candidates as evidence of meeting the target.

For the symmetric Gram residual $R$ in those units and an upper variable $t$, minimize the sampled barrier
$$
 \beta t-\operatorname{mean}\log\det(t^2 I-R^2).
$$
Use the exact derivative of the residual, positive barrier Hessian on residual space and a scalar Schur complement to free $t$. Use the actual quadratic change for line searches. Both runs keep the native radial spaces with sizes 1229 and 768 and add one independent spatial update. The first uses 64 angular slots, training parameter 6, audit parameter 9 and 30 iterations. The second uses 76 slots, 409 angular training subdivisions, training parameter 8, audit parameter 11 and 52 iterations. Train with shift .493 and test with .317 and .863. Use the default two sections in order $1,.972$ and the schedules specified in each source. Values below are rounded, with the two audit values in shift order. The held-out columns compare rows 0 and 5.

Slots | Clock | Final best training | Input audits | Best training iterate on audits
---:|---:|---:|---:|---:
64 | 1 | 1.10307 | 1.19181, 1.19630 | 1.26749, 1.28901
64 | .972 | 1.35740 | 1.45450, 1.46598 | 1.52818, 1.55253
76 | 1 | 1.08122 | 1.18528, 1.20868 | 1.26600, 1.26611
76 | .972 | 1.33319 | 1.46751, 1.47329 | 1.54644, 1.53363

The training rows use polynomial evaluation of the proposed change, while the audits reconstruct the physical tangents on the shifted grids. The gap is too large to infer a reliable full-sphere improvement. Neither the numbers above nor the sampled curvatures are continuous bounds.

[Run 49078806574 source](https://github.com/Rogerhu12/math-research-public/commit/66f9d2f19621090c0a5a01f5315b6714b080d9df). Report and state SHA-256 for each section.

```
826aecf8242f594c6900a24fd28a1bdd5a442b875d787955983524fe70d5e420 7d3fffead34307dffd5f4924835ea312818bffd0b71bee58e6b6487ff3bedcc8
c895500ea3948061f23041d3db98d2657302fca3b71aea93c8fe783b65c0a516 caf19a87092cf2ab81895188bb01bdc7939eed84b216d8026dd9d376fa61d249
```

[Run 49086972251 source](https://github.com/Rogerhu12/math-research-public/commit/d5cb5dcebd6feaf443d7ee662cc6b791c26167ee). Report and state SHA-256 for each section.

```
f73f527524f6c3ea514e8a9dfa8907bbd513c24e8246bd089b1de0a989fc7136 59706d7d9111d75c3e50116b234e688f9f051cef18271cb19a7a68acf0610e81
6de4719f01f489b1d622f3030027a26c1f34d082c5ff53ef146a64eab412da95 da4d576cb878f1a45e1857c6b5a25754196f003775403e4d3cb1381b35aa954a
```
