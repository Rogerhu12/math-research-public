# R2259. A whole-surface parts-per-billion metric bound on the fixed fine sphere

**Computer-assisted theorem.** For the R2151 fine physical movie with its actual initial metric $g_0$ and its entire original interval $0\leq t\leq1$, every relative eigenvalue of $g_t-g_0$ has absolute value below 7.400849 ppb. The separate shoulder and disk bounds in the three time slabs are:

| Physical time | Shoulder (ppb) | Disk (ppb) |
|---|---:|---:|
| $[0,1/4]$ | 7.400849 | 3.267596 |
| $[1/4,3/4]$ | 4.484277 | 4.285651 |
| $[3/4,1]$ | 3.682560 | 3.943056 |

**Native frame.** On each R2150 radial test subcell let $G(q)$ be the initial Gram at its midpoint. Fit the entries of $G(q)^{-1/2}$ on the longitude grid, using the harmonics $0,2,\ldots,16$ of cosine for the diagonal and $2,4,\ldots,16$ of sine for the off-diagonal. Round the coefficients to multiples of $2^{-34}$; this defines a symmetric matrix $W(q)$ independently of fit accuracy. One family of node evaluations bounds
$$H=W^T(g_t-g_0)W,\qquad K=W^T g_0 W-I.$$
When $\|K\|\le k<1$, $W$ is invertible and the relative error is at most $\|H\|/(1-k)$. All norms here are operator norms. The largest certified $k$ is .075767. Parity of the entries preserves the norm across both longitude mirrors. The pole uses R2150's regular limiting polar tangent.

**Continuous extension.** Each longitude degree is at most $114+32=146$. With 192 intervals per quadrant the norming factor is $\sec(146\pi/768)$. With 96 radial cosine intervals, truncate at degree 52 and pay $\sec(52\pi/192)$. Their product is below 1.85. On R2150's local ellipse of parameter 10 its entry bound $10^{34}$ also bounds the initial Gram up to the same conservative constant obtained from the two tangent column bounds. Left and right multiplication by $W$ costs at most twice the square of the certified coefficient-mass bound 32 per entry. The resulting Chebyshev tail starting at degree 53 contributes under $10^{-14}$ after norming. For later disk cells apply the radial continuation to $(r/r_{\max})^2 H$ and $(r/r_{\max})^2 K$, then divide back at cost at most $(9/8)^2$. For $H$ clear and flatten the time denominator as in R2150; the 768 cosine intervals cost $1.021\sec(322\pi/1536)<1.30$. $K$ has no time factor. The scalar norming inequalities apply along a maximizing real quadratic test.

**Evaluation error.** The 320-bit Arb conversions and three binary64 contractions are those of R2150, with at most $7\cdot10^{-12}$ per Cartesian tangent entry including the exact six-jet shoulder repair. For $b$ the Frobenius norm of the three entrywise Fourier coefficient masses of $W$ (twice the squared off-diagonal in its square), the transformed tangent error is bounded by $e=1.72\cdot10^{-11}b+2\cdot10^{-13}(1+b)$. The second term covers the rounded evaluations of at most nine harmonics using R2150's absolute table errors and short products. The sampled initial defects have norm below one, so the approximate initial transformed norm is below $\sqrt2$ up to the short Gram arithmetic. R2150's relative envelope $.38$ ppm then also bounds the true current transformed tangent norm below 1.5. Two Gram products therefore cost at most $6.1e$. An additional $2\cdot10^{-13}(1+b^2)$ covers three-term Gram products, conjugation, subtraction and the symmetric $2\times2$ norm formula, using the original column bound 3.084. These allowances are added before all grid norming. All 1,788 slab–subcell pairs pass the relative test; the older chart fallback is unused. This strengthens the continuum envelope for the fixed R2151 fine movie. A same-input sequence reaching $.01$ ppb remains open.

[Immutable program](https://github.com/Rogerhu12/math-research-public/blob/c6fbb1d10c42767a591a2c7fbc4dd119f920c3f0/.github/workflows/larger-6b811939-whitened-native-gram.yml) · [Run 48908561029](https://github.com/Rogerhu12/math-research-public/actions/runs/48908561029) · [R2150 coefficient conversion and ellipse proof](R2150-uniform-gram-control-on-the-fine-physical-sphere.md). SHA-256 of the uncompressed white JSONs in section order:

```
9a891c42ee360c43aff74563f695f834cb0504fd52da444cb0cda7e9a6a70c3f
31f8c5e8e7953bf4be5ae7bc00efbe3c859224386a0842249e09191292fed13f
d07505498793cf15b659eca27ae1d5296ef176058c2ae828a5963ca1b050b414
d08ec576a4b781870115f7ac47b2f111b57ad3ab51c52032bd3de101608bb96a
a37839d1007c9644969a301b3031af413c62df7c4eb5829b7727a7670cd3162e
3f2dc9601b21cbf55c8ba339edd6fe5943983d3429178f20e3bdba2edb7cb388
2a5addb7423a7c3c76aac2f36f226a0565fa7446fb812a1e463090dcfe7b0d52
43e89d8d9daaaf68e13715466455d8dd82452f6e3d3b9094acc3c732976fc3e6
d5416e1c21ae00d2a6f09d1746dae164447fa1e8c1e02b9bece5ea24dbe31d79
8293391f42c9f692cfc9ccffc70b94ba0fdb4afa1403fa13999402fb48ec23f0
cec18a57a87bc50e2b0338b092c842416642a71c116e88af3d85b6be71c70f83
6a7fd1e1d8fa2b089dac68d1cdf2fbb279f5050bd797a8fffa770c4b74895933
```
