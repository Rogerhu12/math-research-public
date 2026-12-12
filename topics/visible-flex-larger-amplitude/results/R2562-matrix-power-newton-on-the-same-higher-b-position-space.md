# R2562. Matrix power Newton on the unaltered higher B position space

**Finite physical experiment.** Retain exactly the higher B grid and fields in R2530, with $(434,284,83)$, and leave its initial embedding unchanged. Reoptimize only the fourth moving field. On the independent audit the largest peak among the thirteen times falls from .079495 to .038201 ppb. Twelve peaks improve at the end but the last four steps increase the peak at .951. Six of the thirteen last steps round to zero, including the one at .972 where the final RMS exceeds .01598 ppb. Matrix reweighting on this particular spatial space has not reached .01 ppb.

Time|Before|Step 4|Step 8|Step 12|Final RMS
---:|---:|---:|---:|---:|---:
0.015225383132953851|0.010379|0.011285|0.011098|0.010321|0.003256
0.31640625|0.043071|0.022727|0.022727|0.022657|0.003122
0.51953125|0.028496|0.027305|0.027305|0.026967|0.002696
0.622|0.079494|0.034092|0.033820|0.033673|0.004588
0.697|0.051038|0.038346|0.038346|0.038201|0.004764
0.703125|0.038921|0.038719|0.038257|0.038063|0.005694
0.735|0.032145|0.031378|0.031378|0.031378|0.004535
0.776|0.027449|0.027170|0.027065|0.027065|0.005662
0.856|0.030208|0.029783|0.029783|0.029783|0.003527
0.916|0.032398|0.032079|0.031982|0.031982|0.007480
0.951|0.033654|0.033170|0.033170|0.035068|0.003562
0.972|0.034485|0.034497|0.034030|0.034030|0.015989
1|0.035366|0.035339|0.035000|0.035000|0.012059

The four peak columns are the maximum absolute eigenvalue of the full signed metric discrepancy in the initial metric. RMS uses its Frobenius norm. Units are ppb. All steps start from the given input or from the preceding step, with no selection by audit score.

**Newton calculation.** Write $R$ for the whitened Gram discrepancy. Normalize by the larger of $10^{-13}$ and the training peak, giving eigenvalues $a\ge b$ in normalized units. For even power $p$ use the point cost
$$
 \operatorname{tr}(R_{\rm norm}^p)/p+\epsilon\operatorname{tr}(R_{\rm norm}^2)/2 .
$$
Freeze both scale and $\epsilon=10^{-9}+10^{-5}\operatorname{mean}(a^{p-2}+b^{p-2})$ in this step. The Hessian of the first term in the Frobenius-orthonormal eigenframe has entries
$$
 (p-1)a^{p-2},\quad(p-1)b^{p-2},\quad
 \frac{a^{p-1}-b^{p-1}}{a-b}.
$$
Indeed differentiating the gradient power gives the finite sum of products with one increment inserted. The implementation uses the average of the diagonal weights for the third entry when the gap is at most $10^{-8}$. Add $\epsilon$ on the diagonal. Pull this quadratic form and the power gradient back through the physical Gram Jacobian. This is Newton in the residual variables with a linearized position map. Keep the waist constraint and the full rim band. Project the quadratic Gram cost of the resulting step through the same factor to get a second displacement. Price the exact quartic residual of the two displacements at step $h$ and $h^2$. Compare $h=0$ and $2^{j/2}$ for $-8\le j\le6$. Use the exponential weighted mean in the program, then recompute the true position.

Use each power $4,6,10,16,26,42$ twice, with diagonal ridges $10^{-14},4\cdot10^{-14},3\cdot10^{-13}$ on successive four-step groups. The training and audit grids use five and seven radial probes per cell at shifts .5 and .398 respectively with 254 and 341 interior angles plus both axes. The training power cannot control the peak at every off-grid point by itself.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/0a987747ca420e80d484d63004f524df719e42e0/.github/workflows/larger-6b811939-whole-sphere-newton-in-matrix-powers.yml) · [Public run 48948958851](https://github.com/Rogerhu12/math-research-public/actions/runs/48948958851). In section order the entries give the position NPZ SHA-256, artifact ID and ZIP SHA-256.
~~~
0 aa1481310c739c073002d9f708da6d7c237f3a1ff70403358c5732c90af14f1a 16606279815 ff1ea69a52c6297259008ee4c08cfd30053f01a56e49877c412a9bdf296f43d2
1 40b9fc6b5078b873cb531106f71211751133f761e42c6ed6f595572dd93f11a3 16607595166 641d213a9f7fba2ace1d2e1cc3b78fc8fe5d282fe0a7c1852deed67259a397ab
2 fafe93d8dd55b97deb1dea9f4dad6ffb0238965d416a2df1d57662ed20281b1d 16606187955 e657f215103daf012103ffc902be7de19fbf9f764bd8af8861fe3dea56d99a76
3 76465606c81c5bd09860d1c216c334c3ff4fdc15ed4867b6f12d17534c845383 16607227373 7be2d541d7d08f1a8681f532bc5232ed708ea2266a688b0a221b0acbbea92d4a
4 b58d8fe87924ca41df11c297700c5afcd9e6db3ea9fe6486ec37848839d2764d 16606589260 34e1c8039507d8013d0017584ed56c2bc25495dbde969a4b1cfb2be53c45526f
5 f0abf00966962ce3c70cce50b079314cfc88ebdc2ee4737350a24300cd8f906c 16607588794 b53b515714fc53a6c3879b47c0048e64fc0460e34171500ca8bde6b670773372
6 ac3f4802f6419d2fe01de307b66ea3c8e53819cbfd5c4a3527ca665cda394f7a 16608411044 74f4031378744d997869e8f54e9123fd073eaf188f23646e4a96887d4ab47cb1
~~~
