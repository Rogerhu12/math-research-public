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
