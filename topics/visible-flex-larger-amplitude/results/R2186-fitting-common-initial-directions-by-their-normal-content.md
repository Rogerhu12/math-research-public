# R2186. Fit common initial displacements by their normal content

**Numerical designs.** Starting from R2151 use the [R2166](R2166-joint-initial-designs-with-the-full-rim-product.md) positive Schur solve, now selecting common shape directions by their normal content. The exact transverse scalar description in [R2174](R2174-one-scalar-initial-field-for-every-thick-surface-in-the-fine-sphere-window.md) motivates this search. The finite eigenspaces below need not span all those graphs.

For each initial Chebyshev–Jacobi space $(D,M,K)$, let $U$ evaluate its positions on the cosine grid with $2D+5$ shoulder, $2K+M+6$ disk, and $M+6$ angular nodes. Measure squared displacement and squared normal displacement with uniform weights separately in each rectangle, giving the disk .52 times the weight of the shoulder. Use the R2151 unit normal. Restrict both forms to the initial marker kernel and keep the generalized eigenvectors with normal fraction above .69. Normalize their coefficient vectors in Euclidean norm and use them as the columns of $T$. Replace the shared Gram derivative $V$ by $VT$ and update the initial immersion by $UTv$. The full marker-constrained fields of each other clock are unchanged in their parameterization.

Six nonlinear steps use the moving diagonal factors $(10^{-11},5\cdot10^{-13},4\cdot10^{-14},2\cdot10^{-14},2\cdot10^{-14},6\cdot10^{-14})$ and the initial factors $(5\cdot10^{-10},10^{-11},10^{-13},10^{-14},10^{-14},10^{-14})$. Use powers $p=2,2,2,2.8,3.5,4.5$, weighting each vector $r$ by $\min(200,(1+\|r\|^2/(s+10^{-26}))^{p/4-1/2})$, with $s$ the mean squared norm over all positive times and training points. Use the same weight on its two Jacobians. Recheck after a line search using the actual nonlinear residuals. Positive clocks, independent grids and the frozen-matrix repair follow R2166.

|Section|Moving|Initial|Retained / original|Positive times|Last training peak, ppb|Held peak, ppb|Held max curvature modulus|
|---:|---|---|---:|---:|---:|---:|---:|
|0|112,72,44|21,19,11|289 / 860|8|.570244|.597825|3.014534|
|1|140,95,52|24,23,14|419 / 1248|10|.184333|.490998|3.012971|
|2|171,115,61|22,19,12|309 / 920|10|.226707|.425866|3.014754|
|3|125,84,48|23,23,14|407 / 1212|18|.395333|.430981|3.029769|
|4|151,99,54|27,25,15|506 / 1508|14|.411040|.411073|3.012640|
|5|173,115,63|26,23,14|443 / 1320|12|.154345|.434625|3.011124|

Every held maximum is at $t=1$. Training entries refer to differences in the original whitening frame. Held values always use the actual new initial metric. In section 2 the last maximum is on the physical disk at normalized radius .99844593, longitude $\pi/2$. The independent reading of section 5 is over 2.8 times its training value. Section 3 has the most clocks, but its last curvature also exceeds the old sufficient ceiling 3.0229. These are six distinct reference choices and none inherits the R2151 certificate.

[normal.py](../scripts/r2186/normal.py) prints the program. Use SECTION 0 through 5 in the R2162 environment. [Run 48891035837](https://github.com/Rogerhu12/math-research-public/actions/runs/48891035837) output ZIPs and SHA-256.

```
Norm 0 16578576871 c83a944c76b15c367a92554a7048cbde44cdf614c783160d46a9ed3419b64a00
Norm 1 16578082942 8559471cd317653dff8ff2210e06b27f6b8921fa95552b2eaf45fb4a15e4b0c5
Norm 2 16578658741 a6edd3a1d4adb3bb30380a8710c725a0a812563e809351245cbf5a880c00aab1
Norm 3 16580035587 4a5885cd1c4ffbf14ef61893a79b88bf76b97bf5ae20ef669970f36d6fd98d5f
Norm 4 16580810138 435e24e33e85b61b0942687fb69c5919179eabb64e85de5d5bdd4b11ea0dc9e3
Norm 5 16577864714 3ec0a7c7184f928758018a39ec80b92943c224a2801f6b6bccac29b01b35ed88
```
