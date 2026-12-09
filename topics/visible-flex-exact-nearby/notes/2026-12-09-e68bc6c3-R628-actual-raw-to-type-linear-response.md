# The raw and type-fixed first variations on the actual closed response

At the R607 rotation lock use the full physical R618 direction of [R628](../results/R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md), before any subsequent constant retraction. Let \(h\) include the held scalar pulse and let \(\gamma=\delta\eta\,g+\delta\xi\,d_1\) be its radial log-metric direction. The Cauchy lift is supported in the two extreme annular elements and both full polar rows agree in the raw and type-fixed operators. Thus the same comparison holds after the [full boundary reconstruction](2026-12-09-e68bc6c3-R628-closed-cauchy-response.md). The frozen column and the two affine gauges contribute zero to this difference.

The full angular \(H^1\)-dual price is **less than \(1.243669\,10^{-16}\)**. On the original material space of 355 angular orders with arbitrary continuous radial tests, it is **less than \(3.160742\,10^{-17}\)**.

| Actual test or projection | Upper bound on the type difference |
|---|---:|
| Complete unnormalized \(q_1\) | \(6.811738\,10^{-18}\) |
| Complete unnormalized \(q_3\) | \(6.640195\,10^{-18}\) |
| The same tests divided by their respective \(H^1\) norms | \(8.474224\,10^{-19},\ 8.488304\,10^{-19}\) |
| Constant \(1\), unnormalized | \(2.859306\,10^{-22}\) |
| Original material density \(W_A^{3/2}\), unnormalized | \(1.188856\,10^{-16}\) |
| Original exterior ports at orders \(j\ge98304\), south and north | \(7.570928\,10^{-19},\ 2.027456\,10^{-18}\) |
| Original exterior ports at orders \(j\ge114688\), south and north | \(7.041644\,10^{-25},\ 2.195961\,10^{-24}\) |

The exterior rows use the two previously measured complete shoot operators, including the opposite positive wing, intervening negative interval, and final observation graph. Multiply their true material columns by \(E\) and their metric columns by the actual bound on \(\max(|\gamma|,|\gamma'|/w)\). Those optical projections are separate from the all-material dual bound. The two physical tests have respective \(H^1\) norm lower bounds 8.03818554 and 7.82275949. These first-variation figures accompany the [independent quadratic and polar terms](2026-12-09-e68bc6c3-R628-directional-polar-response.md).

## Reusing the full raw residual as a weak measurement

Write \(N=w^2FJ\), \(J=W^{-3/2}\), \(R=1/C\), \(d=p/w^2\), where \(p=(v_A)_\tau\) and all coefficients are at the original, unshifted R607 field. The [two weak slots](2026-12-08-e68bc6c3-R607-complete-raw-type-source.md) are \(\chi FJ R h_\theta\) on \(\phi_\theta\) and \(\chi N[2\gamma(1+R)-\gamma'dR]\) on \(\phi\), in the orientation of the positive density. The same signed raw density occurs in both slots. With \(z=h_\theta/w^2\), set
\[
 a=\chi Rz,\qquad b=\chi[2\gamma(1+R)-\gamma'dR],\qquad
 {\cal Z}\phi=a\phi_\theta+b\phi.
\]
Up to the common orientation of the difference, the action is \(N({\cal Z}\phi)\). The transformed test vanishes near both physical cuts. All of its angular orders are permitted by the [unaugmented R607 material residual](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), \(\|N\|_{H^1{}'}<1.220\,10^{-15}\). The identity fixes the relative signs of the slots; the numerical evaluation permits their absolute values to add. The earlier [mixed \(T-S\) measurement](2026-12-08-e68bc6c3-R618-mixed-cartan-and-refined-force-response.md) concerned the construction of the base field itself.

On the support of \(\chi\), \(-\Re C>.242\), \(w>.898\) and \(|w^2FJ|<.79\) throughout \(|\Im\theta|\le .005\). The scalar response only uses orders \(0,\ldots,354\) there. Cauchy's formula on the real line gives \(|R_\theta|\le1/(.005\cdot.242)\). For the time derivative, the material Hessian formulas and \(u'=-Kw^2\) give
\[
 C_\tau=M_\theta+u(X-C)-Kp,\quad
 d_\tau=X+1-ud,\quad
 d_\theta=M+u(v_A)_\theta/w^2.
\]
Here \(X,M,C\) are the entries of the orthonormal Hessian of \(v_A\) minus the identity. Since \(|M|<1.476\) on that complex circle, \(|M_\theta|\le1.476/.005\) on the real line. The identity gives the required weak time derivative across the actual Cauchy collars, using only angular analyticity and the existing two material derivatives. The [physical parameter estimates](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) supply \(\gamma,\gamma',\gamma''\) on the support of the original metric changes. In particular the computation retains the northern scale beyond the support of the derivative of \(g\).

The remaining test derivatives use \(z_\tau=H_{s\theta}(h)-uz\) and \(z_\theta=H_{\theta\theta}(h)-u h_\tau/w^2\). Use the current cell's real eight slots and compare its \(h_\theta\) bound with \(615E\), where \(E=1.080154\,10^{-8}\) is the material \(H^1\) norm bound. Indeed the squared trace norm at frequency \(n=3j\) is bounded by \(\coth(L\sqrt{1+n^2})/\sqrt{1+n^2}\), \(L>1.56\). With mass \(1/2\) for \(j>0\) the squared observer norm is at most \(1.001\sum_{j=1}^{354}2(3j)<615^2\). Take ordinary product derivatives of \(a,b\), including the two true cutoff ramps \(|\chi'|\le8.1\).

For a test with maximum physical frequency \(n\), write \((v,t,s)\) for its local \(L^2\) norms of value, radial derivative and angular derivative. The corresponding three norms of \({\cal Z}\phi\) are bounded componentwise by the product of \((v,t,s)\) with the matrix
\[
 \begin{pmatrix}
 |b|&0&|a|\\
 |b_\tau|& n|a|+|b|&|a_\tau|\\
 |b_\theta|&0& n|a|+|a_\theta|+|b|
 \end{pmatrix}.
\]
Each entry denotes an upper bound on the entire time cell and circle. The maximum cell Frobenius norm bounds the induced \(H^1\) norm for arbitrary radial functions. For each of the two actual complete tests, use its three separate local norms, multiply by this matrix and sum squares over cells and slots. The direct measurement independently uses \((\sup |F|\int\sup |F|)^{1/2}\) on each original clock, its height and energy constraints, and takes the lower of the two certified prices. For the constant test only \(b\) and its two derivatives survive. For the area test \(\phi=W_A^{3/2}\), use \(W_\theta=-2(pM+(v_A)_\theta C)\), \(W_\tau=-2(pX+(v_A)_\theta M)\) on the complex circle and pay one angular Cauchy derivative for \(\phi_{\tau\theta}\) and \(\phi_{\theta\theta}\).

For an angular division at \(m\ge354\), apply the transformed test estimate below that division. Above it translate the densities on the two opposite contours \(|\Im\theta|=.005\). The angular slot tail has norm at most
\[
 \sqrt2\,\frac{.79}{.898^2(.242)}\,e^{-3(m+1-354).005}E .
\]
Here the finite \(h_\theta\) is translated in \(L^2\) before multiplying by the bounded complete coefficient. The metric value density is bounded on the same two contours by \(.79[2|\gamma|(1+1/.242)+|\gamma'|(1.54/.898)/.242]\). Multiply its time norm by \(\sqrt2 e^{-3(m+1).005}/[3(m+1)]\) for the high \(H^1\) dual. The Fourier projections are orthogonal in the material test space. The calculator scans certified integer divisions and combines the two resulting positive prices in quadrature. Both polar contributions and the term supported by the final two collars vanish in this comparison because \(\chi\) is zero there.

The direct coefficientwise measurement on all angular orders gives \(5.062886\,10^{-12}\) for the angular density and \(3.361661\,10^{-14}\) for the metric value density. The transformed-test calculation at \(m=1802\) costs \(1.223153\,10^{-16}\) through that order and \(2.249628\,10^{-17}\) above it. The full result uses these two components in quadrature.

The checked reader used the complete R628 real jets (SHA256 `1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c`), the 4,119 material coefficient intervals (`fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec`), and the original complete two-wave energy member (`68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868`). It checked every adjacent physical node for identity. The local test matrices and all frequency divisions are in `raw-type-test-pullbacks.npz` in artifact 16259074892 (ZIP SHA256 `13d1aeb8f60a6c837d2f9bd9595244157560a895a9a55e8af58df1c0426c30d8`). Run 48255760560, job 148136946363, pulled commit `1a4cb4ca1f99990f192f9e57f12fb0efc08c00de` at 2026-12-09 07:52:54.031096331 UTC and checked both instruction blobs. [Source](r508_physical_material_integral/r628_actual_raw_type_difference.py) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48255760560).
