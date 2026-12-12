# R2559. An all-clock intrinsic core on the actual shoulder sphere

For every real $0\le t\le1$, the same R2471 Cartesian cubic selection at the fixed R2151 material point $x=1.3541385696887518,\ q=.5131268000863328$ gives relative metric spectral error **below .002189 ppb** on a common coordinate square of half-width $2^{-18}$. This square contains the initial-metric ball of radius **.0000012938278** about the label. The maximum added position on the square is below **$9.887\,10^{-11}$** in native length units. The first and second added Cartesian derivative rows have Euclidean norms below .000025912 and 3.070068. The cubic varies continuously in the original clock, vanishes at $t=0$, and uses the original initial induced metric. The assertion concerns its unit core inside the original shoulder chart. R2495 separately certifies a considerably larger core at one clock.

| Original time | Certified half-width | Intrinsic radius lower | Spectral error upper (ppb) | Closed time boxes |
|---|---:|---:|---:|---:|
|0–.125|$2^{-18}$|.0000012938378|.0017370|43|
|.125–.25|$2^{-18}$|.0000012938378|.0014304|23|
|.25–.5|$2^{-18}$|.0000012938278|.0021890|112|
|.5–.75|$2^{-17}$|.0000025867261|.0089960|189|
|.75–.875|$2^{-17}$|.0000025867658|.0056257|128|
|.875–1|$2^{-17}$|.0000025867658|.0058329|128|

Write $M_i$ for the largest native spatial position derivative row of order $i$, and $A,U,V$ for the three center correction row bounds from R2471. The actual native position field is reconstructed from the positive weighted degree-25 time word and its fixed 17- and 97-node barycentric corrections. At 1500-bit precision, differentiate the quintic native radial word and the degree-59 added polynomial on a square of half-width $2^{-12}$. Each barycentric numerator is a polynomial in the clock. The maximum of the sum of its absolute Lagrange numerators equals the maximum over signed sums, so sampling the 257 cosine extrema with inflation $\sec(n\pi/512)$ bounds every signed sum simultaneously. Apply the same inequality to the normalized denominator minus one for its positive lower bound. This yields a whole-time bound on every derivative through order four on the square. At its center, form the exact common time denominator and the numerator first three position jets. Adaptive dyadic Bernstein boxes certify all the R2471 polar, normal cofactor, and rank-eight equations on each time interval. The first correction is also bounded by the actual R2259 metric enclosure via the polar factor. All 623 time boxes are accounted for, with no unresolved interval.

The corrected first three bounds on $L=|\Delta x|+|\Delta q|\le2h$ are $p_1=M_1+A+UL+VL^2/2,\ p_2=M_2+U+VL,\ p_3=M_3+V$. The metric difference and its first two derivatives vanish at the center. Its next directional derivative has each entry bounded by $2(M_1+p_1)M_4+6M_2M_3+6p_2p_3$ for a material direction of unit $\ell^1$ norm. Taylor's formula and the two-dimensional operator norm bound give the relative upper estimate
$$
 \frac{[2(M_1+p_1)M_4+6M_2M_3+6p_2p_3]L^3}
 {3[\lambda_{\min}(g_0(c))-4M_1M_2L]}.
$$
Restricting any of the final three time pieces to half its certified width reduces this price by at least eight, and its displacement bound by at least two. The lower metric bound gives the intrinsic radius by the cost of first exit from the square. These estimates do not price the taper or the joins between multiple local corrections.

[Immutable verifier](https://github.com/Rogerhu12/math-research-public/blob/82b50925b96de97481bf7fb75db511aa363f8301/.github/workflows/larger-6b811939-explicit-all-time-intrinsic-core-of-the-physical-cubic-shoulder-selector.yml) · [Six public signed output archives](https://github.com/Rogerhu12/math-research-public/actions/runs/48950898820). Output JSON SHA-256 in table order is `e4740b2515337fe83c873dbf97f28efb67ea312add03ebf78d3147674b912502`, `4db2e3bda367f7c7d3e15888e18d8d795de4f9b32eebfda2f84ffdabd00f4da7`, `d40f1ff30fa20481e329f4c036911047dedb08d924722cd6a58a2d9dbb257d71`, `b501fe2c4ef2b2ab379cd70b257cb7c75046aa861a453d6aff4698da94ec40cd`, `17b64bd7985397fbe4f9baaf59476a7e150ac39dbb900a06253edb048b191f07`, `253412efd4c65c03be1640b3e13760e0e1508d4c497bd5837c9d0dcd576bd2d1`.
