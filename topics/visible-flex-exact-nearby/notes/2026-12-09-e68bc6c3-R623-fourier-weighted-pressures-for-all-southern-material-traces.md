# The complete southern model residual with Fourier-weighted pressures

For the 355 prescribed southern material turning traces at the R607 lock, the full signed reference model and the short physical segment from its face to the true root now have residual norm below **17.431964** in both updated R623 ray kernels. The earlier bound was 159.400427. Both computations use the original 208-element P4 fields, the full 24 signed 709-mode coefficient banks and arbitrary zero-turn positive-energy tests. The physical coefficient change and polar terms are obtained from the separate [southern coefficient and observable-mean proof](2026-12-09-e68bc6c3-R623-southern-material-coefficient-grams-and-the-observable-polar-means.md).

| Trace kernel | Signed model and moving-root pad | Including the actual fixed-wing and polar errors with the measured polar mean retained separately |
|---|---:|---:|
| \(\rho=4.79154174\,10^{-10},w_4\) | 17.175049 | 17.469815 |
| Same \(\rho,w_9\) | 17.175049 | 17.469192 |
| \(\rho=2.43\,10^{-10},w_4\) | 17.431964 | 17.729979 |
| Same \(\rho,w_9\) | 17.431964 | 17.729344 |
| Radial zero complement | .000265224495 | .000268136572 |
| Full \(H^1\) zero complement | .000265224628 | .000268136706 |

The last column adds “South remaining” in the linked table with the same \(K\). The separate signed term is \(\mu_S b(L)b(z)\) for a zero-turn residual test \(z\), or \(\mu_S b(L)b(U_H)\) after combining the direct and high-error terms of the complete dual-weighted identity. The high residuals, signed mixed evaluations and other blocks of the Schur problem retain their own prices.

## The continuous pressure and its exact dual cost

Let \(x=\tau\) increase from the original southern outer cut to the turn. The reference pressure starts at the complete model polar conormal at the cut and integrates the signed angular divergence plus value source. Write \(G\) for the trial's radial stress minus that integrated pressure. Add an arbitrary continuous piecewise-quadratic physical Fourier polynomial \(p_1\) to the pressure, with \(p_1=0\) at the cut and zero angular mean for every \(x\). Put \(g=G-p_1\). Integration by parts in \(x\) and in angle represents the residual by \(g\) in the advective radial ground slot, by the primitive of \(p'_1\) and the drift multiple of \(g\) in the angular slot, and by \(\zeta g\) in the value slot. Continuity of \(p_1\) removes all interior endpoint terms. Its terminal value is included in the true pad. The full mean of \(g\) is retained.

At every ordinary subinterval write \(d,\ell\) for its positive certified lower bounds on the radial and angular Schur coefficients, and \(c_m\) for the drift modulus bound. The comparison slope \(\zeta\) is radial and \(|\zeta|\le1.276\). The independent height reserve is \(vd\) where \(v=.00275\). Assign \(\eta=.20\) of the angular energy to the value test. Cauchy–Schwarz and Parseval give the squared ordinary dual bound as the integral of
\[
 \sum_{m\ge0}\left[\frac1d+\frac{2c_m^2}{(1-\eta)\ell}
       +\frac{1.276^2}{vd+\eta\ell(3m)^2}\right]|g_m|^2
 +\sum_{m\ge1}\frac{2|(p'_1)_m|^2}{(1-\eta)\ell(3m)^2}.
\]
The true three energy slots are \(d|z_x+c z_\theta-\zeta z|^2,\ell|z_\theta|^2,vd|z|^2\). The \((1-\eta)\ell\) part pays both angular terms by Young's inequality. The remaining \(\eta\ell\) and \(vd\) jointly pay the value slot; the angular independence of \(\zeta\) justifies the componentwise denominator. The zero Fourier order uses the full \(vd\) denominator. The launch convention is \(e_0=1,\ e_m=\sqrt2\cos(3m\theta)\). [Actual ground comparison](../results/R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md)

On the last \(h=10^{-6}\) of the fixed wing, pay the radial \(d^{-1}\|g\|_2^2\) slot, integrate the drift term once in angle and retain \(p'_1\) as a value source. The actual zero-turn test satisfies \(\|z\|_2\le1.2\sqrt{(t+4\,10^{-13})/.05}\|z\|_E\), where \(t\) is the distance from the fixed face. With \(m_*=\max({\rm trial\ orders})+708\), the remaining squared bound on this strip is the integral of
\[
 2 h\,1.2^2(t_{\max}+4\,10^{-13})/.05
 \left[(2\,10^4+3m_*c_m+1.276)^2\|g\|_2^2+\|p'_1\|_2^2\right].
\]
Here \(2\,10^4\) bounds \(|c_\theta|\), and \(h\) is the time Cauchy factor for the whole strip. The reader checks its true summed length and uses an outward distance on each interval. Over the extra physical root pad the prescribed height and selected endpoint pressure are extended constantly. The pressure at the last face, its angular Bernstein bound and the prescribed full height are inserted in the original genuine-pad formula. [Original signed model and moving pad](r508_physical_material_integral/r623_north_material_model_residual.py)

## How the pressures and complete norm were verified

On each element \(p_1\) uses \(1-u,u,4u(1-u)\) in its affine physical coordinate. Adjacent end values coincide. For each nonconstant Fourier order, simultaneous least squares for all launch columns chooses these traces and the per-element bubbles. Eliminate the local bubbles, then solve a tridiagonal system for the shared traces. The resulting binary64 pressure is an explicit choice. Its defect is recomputed directly, with no subtraction of large energy matrices or assumption about the quality of this numerical solve.

The original signed model integrals, all angular orders through \(m_*\) and the native radial breakpoints are retained. A numerical Fourier analysis selects coefficients for \(G\), rounded to binary32. They are synthesized again by the original verified trigonometric evaluator on a grid of length strictly greater than \(2m_*\). The exact angular squared norm agrees with its grid mean by discrete Fourier orthogonality. The complete grid discrepancy, the synthesis bound, the original directed evaluation radius and the propagated integral error are added. Tiny polynomial pieces skipped by the original triangle criterion have their entire remaining stress and increment charged. Over each complete subinterval ten positive Gauss nodes integrate the squared time polynomials, whose degree is at most 16. The selected pressure and its derivative are evaluated anew, with their own interpolation error. Measured center Gram matrices retain all within-block signed cross entries. Absolute errors act on the vector of absolute launch coefficients. The original outward row-sum bound in numerically chosen and independently checked eigenvector coordinates is applied to each scaled Gram. [New energy and pressure evaluator](r508_physical_material_integral/r623_south_spectral_pressure.py)

The initial four blocks \(0,19,21,22\) have updated retained prices below .485447, 5.274587, 7.654715 and 7.820419. The remaining 19 blocks were then measured. For each kernel \(K\), let \(a_b\) be the smaller of the original and new verified prices on the same angular launch block. For a general launch, sum \(a_b\|v_b\|_2\) over the disjoint input blocks and apply Cauchy–Schwarz. This gives \((\sum_ba_b^2)^{1/2}\) as the full bound; no orthogonality between residual outputs is needed. The angular tests and true regular polar graph keep all their modes.

## Receipt

All 23 prescribed fields are taken from run 48284810513, receipt 16274530488, and all model banks from artifact 16244027785. Source 37657fde48f7b9fdc369e49a3d8990587c67d38f and workflow 13ede70ea39d5e77e15f4cb75dc46a1658b58a22 supplied four starting blocks in run 48290102895. Continuation workflow 870ca45e5d3c193b58b092e099db854b1db6b9c4 verified their four member hashes and the remaining nineteen, with all launch orders \(0,\ldots,354\), and compared them with original artifact 16273723336, ZIP SHA256 c237897e0055adfdddb8b9ab74e5160ee1d02a67f4dc0e5260426fc3dd187acb. The final JSON preserves the original and new candidate values, the chosen masks and the separately scaled six budgets for all 23 launch blocks.

Final run 48290676432, job 148257942572, artifact 16275959308 has ZIP SHA256 87d659008c1731ef61d8079c21e1cb1e7c21c1a2850719fa6b22c46e69db4288. The 24 genuine pull records are included. The assembly pulled at 2026-12-09 11:24:04.621643428 UTC to 51ade2206b158e6eeaec6a235f163ae6378c6936 with root and topic rule blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. [Four starting blocks](https://github.com/Rogerhu12/math-research-public/actions/runs/48290102895) · [Complete southern certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48290676432)
