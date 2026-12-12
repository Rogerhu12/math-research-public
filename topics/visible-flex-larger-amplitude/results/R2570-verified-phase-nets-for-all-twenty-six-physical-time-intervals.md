# R2570. Verified short and long phase grids on all 26 physical time intervals

**Verified common time nodes.** Use the 26 intervals of R2566's first mesh and the two phase tests of R2558. Each of the three public jobs gives the actual binary64 physical times in increasing order within each interval. All 26 short grids and all 26 long grids satisfy the stated implications, with phase error less than $.000011$ radians. The time factors are bounded by $\sec(\pi/4+.000011)$. Thus the short-grid threshold $.69$ ppm and the long-grid threshold $.00707$ ppb still suffice. There are 7,957 and 15,081 distinct time nodes respectively after identifying common ends. This certifies the sampling **rule**, with the whole-surface errors at the nodes still to be proved.

**Real phase computation.** On each interval write the full positive time denominator as the product of the degree-25 native weight polynomial $W$ and the two barycentric denominators normalized at zero. For a positive real polynomial $D(\cos\theta)$ denote by $H\log D$ the sine series with the nonconstant cosine coefficients of $\log D$. The real outer factor $q$ in R2558 has an analytic logarithm on a neighborhood of the closed disk with real Taylor coefficients. Taking real and imaginary parts of $2\log q$ proves $2\arg q=H\log D$. Products therefore add phases, and the direct metric test doubles the denominator contribution.

Check each barycentric denominator at $2d+1$ global cosine extrema for $d=16,96$, evaluating the exact dyadic time polynomial with 510-bit balls. Every normalized deviation from one is below $5\cdot10^{-9}$ there. The cosine norm factor $\sqrt2$ bounds each deviation uniformly by $10^{-8}$. If a real cosine polynomial $f$ has degree $m$ then $\|H f\|_\infty\le\sqrt{2m}\|f\|_\infty$ by Parseval and Cauchy–Schwarz. Apply this to each power in the logarithm series, also on every smaller interval after affine rescaling. The two ignored conjugate logarithms together cost less than $2\cdot10^{-7}$.

The original Bernstein weights lie in $(.8,4)$, so $|W/2.4-1|\le2/3$. Through order 60 its logarithm series is a polynomial of degree at most 1500, resolved exactly by the cosine transform with 1536 intervals. The discarded logarithm tail costs less than $10^{-12}$ in uniform norm and its exact conjugate costs at most
$$
 \sum_{j>60}\sqrt{50j}(2/3)^j/j<6\cdot10^{-11}.
$$
The sampled tail changes the sum of absolute cosine coefficient errors by at most $3072\cdot10^{-12}$. The actual ball transform of the logarithm has summed absolute coefficients past mode 122 below $10^{-7}$. Retain those first 122 nonconstant coefficients. The true phase error from the three factors even after doubling is below $7\cdot10^{-7}$.

Newton iteration only proposes the physical times. Reinsert each stored dyadic time into the affine interval, take the actual inverse cosine, and verify by balls that the truncated phase misses its target $j\pi/2$ by less than $10^{-5}$. All intervals passed, with exact endpoints and strict ordering. Together these estimates give the claimed phase bound. Neither the convergence of Newton's method nor the accuracy of a library FFT is assumed.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/f6e8e946db7cee79e913bc2821e95b37a0813157/.github/workflows/larger-6b811939-verified-common-phase-grids-for-the-physical-position-movie.yml) · [Public run 48953875178](https://github.com/Rogerhu12/math-research-public/actions/runs/48953875178). Each row gives slab, NPZ SHA-256, artifact and ZIP SHA-256. Arrays are named `indices`, `short`, `long`, `knots`.
~~~text
0 309e2f90017be19b67fab4373ccb8f4cea19f4ce33d47c83a882181788673119 16608627040 0000f80fbe3e9ae395dd454d85f7eaf1e3f7fcf3ecd1500b059bfd9f70558269
1 3a24763df849ea249fa9d95a3f292e6bc8bc01c5fe41a5bb7e705f197b7877df 16608597628 97323dffb19fe77479f1e3d993789c6cb5d2c865019b6a07868eb12e0a85f0c1
2 f12721cc9f76dff24a06718b6c0adb77c6978ec78132695e08ae582fc3ea05db 16608946150 4a477611c1800f06612ebb6171562c3e38f9814a1a392f2672712c93b1aacc07
~~~
