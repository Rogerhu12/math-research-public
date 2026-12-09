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


## Signed combination of both exterior angular terms

On the union \(\mathcal P\) of cells 3031–3039 and 3076–3084, define \(e_v=a(I-C_a)(R(v)/a)\) with the full weighted projection onto all 355 angular orders. For the original R628 response and original tests, the complete contribution from the two exterior angular terms of the Hessian identity satisfies
\[
 \left|2\langle e_h,\,\chi\alpha\widetilde U\nabla q\cdot\nabla h\rangle
       -\langle e_q,\,\chi\alpha\widetilde U\nabla h\cdot\nabla h\rangle\right|
 \le C_q\int_{\mathcal P}|\nabla h|^2,\qquad
 (C_{q_1},C_{q_3})=(10170.382,10003.224).
\]
The radial cutoff obeys \(|\chi|\le1\). Both terms include their displayed signs and factors. The compact held displacement vanishes on these patches, where the total bare gradient norm is below \(7.104796\,10^{-10}\). The two absolute contributions are consequently below \(5.133819\,10^{-15}\) and \(5.049441\,10^{-15}\). The other projected and replacement sources, the other cells and the outer Taylor coefficient retain their own factors and charges. [Original complete gap and response](2026-12-09-e68bc6c3-R633-a-larger-gap-for-the-original-complete-meridian-operator.md)

Write \(P=P_{354}\), \(Q=I-P\). On each true time interval, multiply each degree-64 ratio approximant by the degree-32 weight \(a_0\), truncate the resulting **material numerator** to degree 32 in \(3\theta\), and contract the four resulting polynomials with the signed derivatives of the original \(q\) to form \(R_0\). Choose \(u\) by solving \(Pa_0Pu=PR_0\) in all 355 modes. The finite residual of this numerical choice is included. Then \(e_0=Q(R_0-a_0u)\) has support in 355–386. Multiplication by a degree-32 entry of \(\widetilde U_0\) gives support in 323–418. Two gradient modes in 227–354 have difference at most 127 and sum at least 454. Thus the second high/high center is exactly zero for both parities.

Let \(p\) contract the unmultiplied four degree-64 ratio trials with the original derivatives of \(q\). The full error obeys \(e_q-e_0=\xi-a(PaP)^{-1}P\xi\), where
\[
 \xi=a(R(q)/a-p)+(a-a_0)(p-u)+(a_0p-R_0)+P(R_0-a_0u).
\]
For the last two finite known terms \(k\), write \(\|\xi-k\|_\infty\le b\). The true normalized angular norm gives
\[
 \|e_q-e_0\|_\infty\le
 \sum_{j>354}|k_j|+5.86 b+
 5.86\,\frac{a_+-a_-}{2}\frac{\sqrt{709}}{a_-}(\|Pk\|_2+b).
\]
Indeed \(P(e_q-e_0)=0\), \(\|Q\|_{\infty\to\infty}<5.86\), and \(Q(ay)=Q((a-(a_++a_-)/2)y)\) for the finite \(y=(PaP)^{-1}P\xi\). The unknown ratio and weight errors use the actual uniform norm. Coefficient absolute sums apply to explicitly known finite trigonometric polynomials. The computation also takes the smaller direct uniform estimate, retains the original true force and \(\alpha\), and includes coefficient tails, time radii, the finite equation residual and arithmetic. [Original weighted test](2026-12-09-e68bc6c3-R633-the-weighted-angular-returns-of-the-two-material-tests.md)

The 709-coordinate physical cosine/sine gradient matrix has signed blocks \(-S_{LL}\), \(A_{HL}-S_{HL}\), and \(A_{HH}+A_{HH}^{\mathsf T}\). Here \(A\) is the first center and \(S\) the second. The norm of this symmetric center, its matrix residual and separate model radii are evaluated at each common time control. The program also evaluates a two-block quadratic upper bound and takes the smaller of the complete new and previously certified separate prices on each interval. The maximum of these local prices on each cell, rounded outward to three decimals, follows.

| Cell | \(q_1\) | \(q_3\) | Cell | \(q_1\) | \(q_3\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3031 | 9275.390 | 8090.954 | 3076 | 6695.059 | 6115.795 |
| 3032 | 9378.498 | 9080.600 | 3077 | 6706.779 | 6089.046 |
| 3033 | 10170.382 | 10003.224 | 3078 | 6615.843 | 6044.734 |
| 3034 | 6730.261 | 6477.754 | 3079 | 6469.181 | 5995.752 |
| 3035 | 6753.525 | 6751.594 | 3080 | 6332.672 | 5967.812 |
| 3036 | 6591.134 | 6926.735 | 3081 | 6231.402 | 5940.502 |
| 3037 | 6920.195 | 7499.143 | 3082 | 6360.299 | 5995.263 |
| 3038 | 5322.593 | 5928.890 | 3083 | 6286.196 | 5904.450 |
| 3039 | 5107.034 | 5612.343 | 3084 | 6385.793 | 5987.458 |

The comparison improves the separate bound on 142 of 251 intervals for \(q_1\) and 144 for \(q_3\). Both worst complete prices occur in 3033 on the interval from 6.120384615384616 to 6.1207692307692305. Across all intervals the full signed center norms are below 2959.503 and 2884.913. The largest second-term model charges in the new trial are bounded above by 68242.289 and 66519.183, before the comparison with the separate complete bound. The separate full maxima are below 10170.802 and 10003.640. This measurement leaves the nonlinear contraction question open.

The successful run 48432630153 covers 251 original time intervals and seven common Bernstein controls per test on each interval. Artifact 16348530753 has ZIP SHA-256 **3fafeb3c180a5e953ef5e4c82d56dd86d83dfc3bf735945b329a7065d50eb293**. Its sorted 18-line member joint-exterior-material-returns.jsonl has SHA-256 **0be9871862cc10b26e3ba404c1313220d143eaf83309f149cfc0d1607f1f819e**. All seven jobs below read the original README blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12 after their actual pulls on 2026-12-09. [Source](r508_physical_material_integral/r633_joint_exterior_material_returns.py) · [Measured run](https://github.com/Rogerhu12/math-research-public/actions/runs/48432630153)

| Part | Job | Actual pull UTC | HEAD | JSONL member SHA-256 |
| --- | ---: | --- | --- | --- |
| 0 | 148763027900 | 23:40:14.061558 | 9f291ba6aeab57796ece930d5bae0c27f23e87cd | 6a29493329c9d891abc95fd7937631b6a8041497794d09f0b1ca87b1ce7e177c |
| 1 | 148763028054 | 23:40:14.192662 | 9f291ba6aeab57796ece930d5bae0c27f23e87cd | 656402f5d10c96a98eba154482cb28191b13956c078d3ea736ac3207e8706035 |
| 2 | 148763028046 | 23:40:14.027720 | 9f291ba6aeab57796ece930d5bae0c27f23e87cd | efa43d38d69a44cc154a15aa2e0b90ecceba086881a8eaf3bd797d8338439a31 |
| 3 | 148763028050 | 23:41:10.461184 | 8d1080ddf1327b9f572004bd04e18b8579b6b4cb | 7368dddd022523b095d40583090856c3d5a10d5b7a47a496d558193cbefe7fb9 |
| 4 | 148763027880 | 23:41:39.765628 | 9500da2f3e1c4f9f21e7d64ffecf4f45f838ef50 | 12edbc164cd332ea7d59f7dc342b27c7028d771d28311e6cd860ee5f2a54dc07 |
| 5 | 148763027547 | 23:42:28.959812 | 2256d727a6ed5704e82411f81e87c380e545bb79 | d2a8ad587000c6cf605b76a3447a4bdfc6e6192a1e951bd94fc85bc37e67eb86 |
| join | 148765294377 | 23:44:24.242898 | 280d4f4eeffea9eb9f943f18b7d6c22eedbed0c4 | 0be9871862cc10b26e3ba404c1313220d143eaf83309f149cfc0d1607f1f819e |
