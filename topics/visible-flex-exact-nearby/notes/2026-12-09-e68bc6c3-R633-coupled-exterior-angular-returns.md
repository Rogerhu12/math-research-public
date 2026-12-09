# The coupled exterior angular form on two material cells

For the original R628 phase-bordered response on cells 3035 and 3080, let \(L\) and \(H\) denote the space-time \(L^2(d\tau\,d\theta/(2\pi))\) norms of the two-component gradient in modes \(0,\ldots,226\) and \(227,\ldots,354\). The exterior return in the first compensated material test is bounded by \(b_0L^2+b_1LH+b_2H^2\) on each indicated cell. The estimate holds for either sign of the return and every high-band energy permitted by the original response. A radial cutoff of absolute value at most one may be included under the integral.

| Cell | Original test | \(b_0\) | \(b_1\) | \(b_2\) | Previous \(b_2\) |
| --- | --- | ---: | ---: | ---: | ---: |
| 3035 | \(q_1\) | 14.641710 | 3326.860847 | 1022.495728 | 44446.903219 |
| 3035 | \(q_3\) | 10.745016 | 3072.720533 | 983.059572 | 36638.613876 |
| 3080 | \(q_1\) | 4.289956 | 2955.746135 | 799.197805 | 43066.024487 |
| 3080 | \(q_3\) | 4.120906 | 3046.178396 | 907.114541 | 39623.985472 |

Here the physical angular variable has frequency \(3j\). The R607 coefficients, original tests with all five internal shape functions, and the control interval are those of the [full original material tests](2026-12-09-e68bc6c3-R633-bands-of-the-actual-response-and-its-two-material-tests.md). The separate projected strong source, its jump repair, the difference between the smooth test coefficient and the physical coefficient, the return with derivatives of \(q\), and the other nonlinear terms retain their respective charges.

## Weighted angular form

At a fixed meridian let \(P\) be the ordinary \(L^2\) projection through order 354, \(Q=I-P\), and \(C_a\) the least-squares projection onto the same space in positive weight \(a=-C_AJ_A\). Put \(g=(h_\tau,h_\theta)\). For the source \(r=r_h(g)\) in the [two-band identity](2026-12-09-e68bc6c3-R633-bands-of-the-actual-response-and-its-two-material-tests.md) and \(w=(\alpha\widetilde U\nabla q)\cdot g\), the actual return before the radial cutoff is
\[
 \langle a(I-C_a)r,w\rangle
 =\langle Qr,S_a Qw\rangle,\qquad
 S_a=QaQ-QaP(PaP)^{-1}PaQ .
\]
In particular \(0\le S_a\le a_{\max}I\) on the ordinary exterior. This identity preserves the feedback of the angular mean and all 354 nonconstant retained orders.

Use real orthonormal cosines on the scalar output and real orthonormal cosines and sines on the two gradient inputs. A degree-64 angular trial for the source has exterior rows 355 through 418. For the low input its exterior part vanishes since \(226+64<355\). A degree-32 trial for each entry of \(\widetilde U\) multiplies the original order-354 gradients of \(q\), so the test coefficient has degree at most 386. Its product with \(g\) therefore has exterior rows 355 through 740. Let \(R,W_H,W_L\) be the signed matrices of these source and test trials on the respective input bands. The signs on the two halves of the sine product and the different normalization at \(j=0\) are included in the multiplication matrices.

Choose a degree-32 positive weight trial \(a_0\) from the original \(C_b,J_b\). The calculation encloses the true \(\|a-a_0\|_\infty\le e_a<a_{\min}\) on the entire time piece. It uses the actual physical grid boxes, their original \(C_bJ_b\) variation to \(C_AJ_A\), and an angular derivative enclosure between samples. To compute \(S_{a_0}\) from its first 64 rows, one retains the whole \(355\)-dimensional \(Pa_0P\). Only the first 32 exterior columns of \(Pa_0Q\) are nonzero. The computed solution \(Y\) of this linear system is checked by its residual divided by \(a_{\min}-e_a\), including the input and product roundoff.

For each exterior datum \(x\) put \(E_a x=(I-C_a)x\). Using \(aE_a x\perp P\) and \(a_0 E_{a_0}x\perp P\) gives
\[
 \langle x,(S_a-S_{a_0})y\rangle
 =\langle E_{a_0}x,(a-a_0)E_a y\rangle .
\]
The minimizing property bounds this operator error by
\[
 e_a\sqrt{\frac{a_{\max}}{a_{\min}}
            \frac{a_{\max}+e_a}{a_{\min}-e_a}}.
\]
This comparison applies on the whole exterior, including frequencies above 740 produced by the physical coefficients. The original force-dependent coefficient, actual metric and scalar uncertainty, time sleeves, and angular interpolation error remain in \(\varepsilon_{R,H},\varepsilon_{R,L},\varepsilon_W\). The test uncertainty also includes the physical factor \(\alpha\), all seven time Bernstein coefficients, and the rounding in converting the original Legendre field.

Write \(A_0\) for the computed rectangular Schur block and \(\eta\) for its total operator error. For each test and each Bernstein control the central high-high bound is
\[
 \big\|\operatorname{sym}(R^\top A_0 W_H)\big\|_2 .
\]
The same high-band gradient occurs on both sides. The numerical eigenbasis is verified by its orthogonality and eigen-equation residuals, with an independent matrix norm upper bound also available. The mixed central bound is \(\|R^\top A_0 W_L\|_2\). The products receive their matrix multiplication errors. With \(r=\|R\|,\ w_i=\|W_i\|\), the physical high-high error is bounded by
\[
 a_{\max}\big[\varepsilon_{R,H}(w_H+\varepsilon_W)+r\varepsilon_W\big]
       +\eta r w_H .
\]
The mixed term has the same allowance with \(w_L\) in the first and last products, plus \(a_{\max}\varepsilon_{R,L}(w_H+\varepsilon_W)\). The low-low term costs at most \(a_{\max}\varepsilon_{R,L}(w_L+\varepsilon_W)\). Maximizing over all Bernstein controls bounds every physical time in the piece by convexity. The maxima over the physical pieces and the previously available termwise bounds give the three table entries. No lower bound on the size of any physical quadratic term follows.

Run 48412490762, job 148691571778, made its actual pull on 9 December 2026 at 21:44:24.494123 UTC at commit `a3796a8d23f5e7823e75436a2db52b2e7ad66256`. It read the root and topic rule blobs `b9484a599d60e395cafa7258690df32bca330fc2` and `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`. Artifact 16338526758 has ZIP SHA-256 `1e0e36474d89dd5e457d6aa4d0158d06f142d3b2abc0913ef3e2f7a9f5a793cb`. The member `coupled-material-returns.jsonl` has SHA-256 `18c2183afecfdf6e81bffcee77caec524c3d08aca4df7ceb402da1f5b4ac045e` and contains the complete 22 and 11 physical pieces. [Signed angular calculation](r508_physical_material_integral/r633_symmetric_material_band_return.py) · [Measured artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/48412490762)


## The full 18-element integral

The 16 previously unmeasured elements and the two original elements now give the coupled angular return throughout both compact supports. The run verified the archive and JSON hashes of the original two-cell measurement and copied the two completed rows byte for byte. The disjoint sets of indices cover exactly 3031–3039 and 3076–3084. The cutoff on each support is at most one.

For each row, let \(x,y\) denote the combined radial and angular gradient norms on angular orders 0–226 and 227–354, respectively. With the original physical angular masses the two bands are orthogonal. A triple \((a,b,c)\) bounds the absolute pointwise form by \(a x^2+bxy+c y^2\). The last column bounds the largest eigenvalue of the symmetric matrix with diagonal \(a,c\) and off-diagonal \(b/2\), separately for each test. Its integral on both patches is therefore bounded using a single squared gradient norm of this actual response.

| Element | \(q_1\), low/low, mixed, high/high | \(q_3\), low/low, mixed, high/high | Eigenvalue bounds \(q_1,q_3\) |
|---:|---:|---:|---:|
| 3031 | 11.432, 4555.471, 2281.167 | 9.034, 4337.645, 2227.931 | 3691.098, 3554.599 |
| 3032 | 11.746, 4734.135, 2439.791 | 9.036, 4512.733, 2422.721 | 3886.005, 3774.718 |
| 3033 | 11.936, 4897.153, 2597.261 | 8.989, 4698.228, 2615.419 | 4073.444, 3998.597 |
| 3034 | 14.643, 3297.292, 1004.127 | 10.746, 3013.535, 948.575 | 2230.665, 2057.706 |
| 3035 | 14.642, 3326.861, 1022.496 | 10.746, 3072.721, 983.060 | 2256.655, 2108.347 |
| 3036 | 2.491, 3463.689, 1162.409 | 1.987, 3242.273, 1141.414 | 2408.823, 2290.030 |
| 3037 | 3.735, 3669.276, 1371.924 | 3.133, 3493.476, 1372.855 | 2645.860, 2564.194 |
| 3038 | 2.674, 3124.368, 829.014 | 2.292, 2935.460, 789.608 | 2031.742, 1915.554 |
| 3039 | 2.423, 3117.846, 804.884 | 2.253, 2979.826, 767.502 | 2013.382, 1923.137 |
| 3076 | 4.250, 3044.068, 783.721 | 4.408, 3056.082, 905.754 | 1965.126, 2048.196 |
| 3077 | 4.239, 3008.584, 788.384 | 4.193, 3062.198, 903.483 | 1950.858, 2049.596 |
| 3078 | 4.196, 2985.402, 791.418 | 4.191, 3062.709, 904.144 | 1941.531, 2050.264 |
| 3079 | 4.177, 2967.163, 793.647 | 4.133, 3059.691, 904.955 | 1934.109, 2049.315 |
| 3080 | 4.290, 2955.747, 799.198 | 4.121, 3046.179, 907.115 | 1932.129, 2044.218 |
| 3081 | 4.406, 2953.265, 801.325 | 4.386, 3023.951, 907.711 | 1932.314, 2034.043 |
| 3082 | 8.947, 2962.301, 806.633 | 9.330, 2994.184, 913.436 | 1941.701, 2025.236 |
| 3083 | 8.947, 2975.573, 811.696 | 9.330, 2959.942, 921.352 | 1951.298, 2013.972 |
| 3084 | 18.805, 2929.614, 757.053 | 21.249, 2864.114, 870.990 | 1898.529, 1939.874 |

The eigenvalue column uses the underlying binary64 numbers in the JSON. Read their exact binary fractions and round each coefficient up to a multiple of \(10^{-9}\). At the printed upper bound \(u\), both \(u\ge\max(a,c)\) and \(4(u-a)(u-c)\ge b^2\) hold by integer comparison. The displayed coefficients have an additional rounding up to \(10^{-3}\).

The common unweighted eigenvalue bounds on the full first patch are 4073.444 and 3998.597. On the second they are 1965.126 and 2050.264. The actual complete material response has flat \(H^1\) norm below \(7.158933\,10^{-10}\), so the absolute unsplit angular-return integrals on the union are below \(2.088\,10^{-15}\) and \(2.050\,10^{-15}\). These prices concern the angular return from the first compensated test. Its source, coefficient comparison, cutoff, jumps, and the second compensated test retain their own prices. No extra energy estimate on the high band enters these numbers.

At the previously isolated central elements the high/high comparison still has substantial contributions from both the signed center and its enclosure. On the controlling physical subpieces at 3035 the separate maxima of the center and radius are below (486.961,535.535) and (407.119,576.117). At 3080 they are below (385.574,413.929) and (534.998,372.125). The sums in the actual price use the two terms from the **same** time control. The low/high centers on those same two elements are already of order 2500–2800 in the reported operator-norm upper bounds.

Run 48417714668, job 148710244608, pulled `c1858fc2aa9ceccca490738faa07ca50f6746913` at 22:13:11.596930 UTC on 9 December. It read the two original README blobs `b9484a599d60e395cafa7258690df32bca330fc2` and `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`. Artifact 16340108456 has ZIP SHA-256 `676b31b5abca376c9bcab3f9532f44e6474e26c84ea3b6f4e887245cb66cb643`. The complete `coupled-material-returns.jsonl` has SHA-256 `cc8450f85c7f2ab62a5d10cdec47f53fffafc6a7cdc561ffe27f9a82c7ff467a`. [Complete measurement workflow](https://github.com/Rogerhu12/math-research-public/actions/runs/48417714668)
