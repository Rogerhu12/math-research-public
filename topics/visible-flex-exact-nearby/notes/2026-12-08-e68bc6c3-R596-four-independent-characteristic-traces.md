# Four independent physical traces on the two characteristic directions

At the [R596 Cauchy-matched field](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md), two radial profiles on **each** characteristic direction suffice to prescribe the complete material height and signed forward conormal at **both** turns. In the coordinates below the angular inversion has norm at most one on every translation-invariant Sobolev or Fourier strip norm, including the constant mode. In the material energy norm of the negative band the extension for smooth data is bounded by (4). This includes the true complete polar boundary conditions by substitution of their conormals. The remaining interior equation still has to be solved.

Put \(X=3\theta,\ T=\tau_N-\tau_S,\ t=(\tau-\tau_S)/T,\ \gamma=\pi\alpha\). The true labels \(y_\sigma=H_N(g_\sigma)\) have period \(2\pi\) and satisfy \(y_\sigma(N)=H_N(X)\), \(y_\sigma(S)=H_S(X)+\sigma\gamma\); index the legs by this last displacement. The \(g_\sigma\) are the bare physical terminal feet. Use \(A=-C/W^{3/2}, B=M/W^{3/2}\) and forward flux \(p=A Y_\tau+B Y_\theta\) at both ends. For a fixed end graph written with its *outward* sign first convert its output to this common orientation. The two prescribed heights in physical material angle will be denoted \(Y_e\).

For four periodic angular functions \(a^\sigma_e\) extend into the band by
\[
 Y=\sum_{\sigma=\pm1}\big\{
 L_S^\sigma(t)a_S^\sigma(y_\sigma-\sigma\gamma)
 +L_N^\sigma(t)a_N^\sigma(y_\sigma)\big\},\qquad
 L_S^\sigma=1-t+\sigma t(1-t)^2,\quad
 L_N^\sigma=t+\sigma t^2(t-1).                                      \tag{1}
\]
Write \(h_e=(a_e^++a_e^-)/\sqrt2,\ d_e=(a_e^+-a_e^-)/\sqrt2\). Then \(h_e=(Y_e\circ H_e^{-1})/\sqrt2\). Put \(b_e=T[(p_e/A_e)\circ H_e^{-1}]/\sqrt2\). Write \(T_\gamma u(y)=u(y+\gamma)\), \(C_\gamma=(T_\gamma+T_{-\gamma})/2,\ S_\gamma=(T_\gamma-T_{-\gamma})/2\). The two exact remaining equations are
\[
 \begin{pmatrix}I&S_\gamma\\S_\gamma&I\end{pmatrix}
 \binom{d_S}{d_N}
 =\binom{b_S+h_S-C_\gamma h_N}{b_N-h_N+C_\gamma h_S}.               \tag{2}
\]
Indeed the velocity of each label along the common material drift \(B/A\) vanishes at both critical circles. Only the time derivatives of \(L_e^\sigma\) remain in \(p_e\). At the south end their normalized derivatives are \((-1+\sigma,1)\); at the north end they are \((-1,1+\sigma)\). These yield both signs in (2). Since \(S_\gamma^*=-S_\gamma\), the matrix in (2) is \(I+\mathcal S\) with \(\mathcal S\) skew-adjoint; the inverse on its full angular domain or any selected Fourier orders has norm at most one. Equivalently the eigenvalues of its \(j\)-th symbol are \(1\pm i\sin(j\gamma)\). Thus for each angular order \(s\),
\[
 \|(a^\sigma_e)\|_{H^s(\ell^2)}
 \le \sqrt5\|(h_e)\|_{H^s(\ell^2)}+\|(b_e)\|_{H^s(\ell^2)}.          \tag{3}
\]
For the reflection-even problem project the reconstructed \(Y\) onto its even part. The true end coefficients \(A_e\) are even, \(B_e\) odd and the requested physical traces even; both traces and their signs survive the projection.

**An actual energy price.** Write \(J=y_{\sigma,X}=(y_\sigma/3)_\theta=Qr_\sigma\). The [complete density estimates](2026-12-08-e68bc6c3-R596-signed-optical-variational-moments.md) give \(J>.1211,\ J<19.982\). They use \(1/r_\sigma\in(.820988,1.358273)\), \(1/w<1.112,\ w<1.726,\ .385<-C<7.526,\ .627<W<4.426\). For \(z=\sqrt{-k}\), the signed potential moment \(D_0\), \(|F|<.00061\) and \(1.559<T<1.560\) imply
\[
 \int z^2d\tau\le{4.426^{3/2}\over2}
 \left(.521334+1.560\,3(1.726)^2(.00061)/.627^{5/2}\right)<2.555.
\]
In particular this is an integral at the same physical clock; \(z\) is scalar in angle. The transport speed obeys \(|c_\sigma|\le |M/C|+z\sqrt W/(w(-C))\), \(|M|<1.142\). Hence
\[
 \int\sup_X Jc_\sigma^2\,d\tau
 \le {2\over .820988}\left\{
 {1.56(1.726)(1.142)^2\over .385\sqrt{.627}}+
 {2.555\sqrt{4.426}(1.112)\over .385}\right\}<65.89 .
\]
Both radial shapes have \(0\le L_e^\sigma\le1,\ |(L_e^\sigma)'|\le2\), as follows directly from their endpoint values and monotonicity. Change variables \(X\mapsto y_\sigma\) in the angular integrals, and use \(y_{\sigma,\theta}=3J,\ y_{\sigma,\tau}=-3c_\sigma J\). In the actual material norm with energy density \(w^2|Y|^2+|Y_\tau|^2+|Y_\theta|^2\) and normalized angular measure, (1) then gives
\[
 \|Y\|_{H^1_g(\mathrm{negative})}
 \le 15.45\|(a_e^\sigma)\|_{L^2(\ell^2)}
       +59.13\|(\partial_y a_e^\sigma)\|_{L^2(\ell^2)}.              \tag{4}
\]
For one profile the two factors before summing are bounded by \(\sqrt{(1.726^2\,1.56+4/1.559)/.1211}\) and \(3\sqrt{65.89+1.56(19.982)}\). The four-profile sum costs two by Cauchy--Schwarz. Equation (4) uses the angular derivative of the specified normalized conormals. Evaluating it on a cap output requires that derivative of the complete output, with all its Fourier coefficients.

**First-order same-direction block after changing the radial shapes.** Translate the south input for the given leg into its unshifted characteristic ordinate \(\chi=y_\sigma/3\). Write \(v=t(1-t)\). The radial Wronskian is exactly
\[
 L_S^\sigma(L_N^\sigma)'-(L_S^\sigma)'L_N^\sigma
 =1-v^2-2\sigma v(1-2t)>.7450499 ,
\]
since \(\max v|1-2t|=1/(6\sqrt3)\). If \(B_*=\int z/(T wW)\,d\tau\) along this characteristic, the new full first-order coefficient \(B_L\) is the same positive integral with Wronskian weight. Divide both angular profiles by \(\sqrt{B_L}\). The coefficient of the resulting derivative is the constant skew matrix, up to the leg orientation. To see the zeroth order explicitly, put \(K_{ij}=\pm\int [z/(TwW)]L_i L_j'\,d\tau\). Integrating once in \(\chi\) gives \((K_{ij}-K_{ji})\partial_\chi-K_{ji}'\); division on both sides by \(\sqrt{B_L}\) leaves zeroth coefficient \(-(K_{ij}'+K_{ji}')/(2B_L)\). The [same fully priced integrands](2026-12-08-e68bc6c3-R596-characteristic-dirac-blocks.md) bound each total multiplication entry by
\[
 [4(2.6473121644)+5.5788879395+2(2.9752159119)]/.7450499.
\]
The first numerator is the squared radial derivative cost, the second the absolute complete potential, and the last controls the angular derivative of the signed characteristic flux. Each bound follows before integrating absolute values, hence applies to the new bounded profiles. The multiplication matrix has norm below \(59.375\). On each Fourier selection \(|j|\ge J\ge20\) the complete normalized same-leg inverse is bounded by \((3J-59.375)^{-1}\); at 355 it is below .000994407. The conjugation and endpoint trace inversions act in their stated coordinates. The two reciprocal characteristic interactions and the residual outside this extension are needed when using the two same-leg blocks in the full matching equation.

[Actual characteristic coordinates](../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md) · [Both real bare physical feet](2026-12-08-e68bc6c3-R596-two-physical-characteristic-charts.md) · [Cauchy-matched field and cap data](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md).
