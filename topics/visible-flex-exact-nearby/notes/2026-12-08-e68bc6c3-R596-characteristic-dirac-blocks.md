# A complete angular Dirac block on each pair of characteristic trial profiles

At the [matched R596 solution](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) let \(\chi=x+\sigma s\), \(\sigma=\pm1\), be an actual characteristic ordinate, in radians of period \(2\pi/3\). The two independent radial trial profiles below retain arbitrary angular functions. Upon their indicated normalization, the full central weak form on **either one direction** has inverse at most
\[
                  (3J-8.267165162)^{-1}
\]
on every Fourier selection with \(|j|\ge J\ge3\), including the infinite selection. At \(J=355\) the bound is \(0.0009463130\). This is the \(L^2\) inverse for the stated trial/test coordinates. The opposite characteristic, both true caps, the two physical parameters, the phase row, and propagation outside the trial space still contribute to the complete Schur complement.

Write \(T=\tau_N-\tau_S\), \(t=(\tau-(\tau_N+\tau_S)/2)/T\), \(A=-C/W^{3/2}\), \(H=z/(wW)\), and \(V=(2k+3w^2F/W)/W^{3/2}\). Let \(\vartheta(\tau,\chi)\) be the material angle on the true characteristic. All integrands below are evaluated there, and \(\chi_\theta=Q r_\sigma>0\). Set
\[
 I_k=\int {-Vt^k\over\chi_\theta}\,d\tau,\quad
 A_*=\int {A\over T^2\chi_\theta}\,d\tau,\quad
 B=\int H/T\,d\tau,\quad B_1=\int Ht/T\,d\tau .
\]
Choose the sign of the ordinate so the radial part of the material principal matrix applied to \(d\chi\) is \(\sigma H\chi_\theta\); interchanging the two names interchanges the signs below. The covector \(d\chi\) is null. Testing \(u_0(\chi)+t u_1(\chi)\) against the same two profiles therefore eliminates the second angular derivatives pointwise. The cross-derivative terms in the weak integral are exactly
\[
 \sigma\int \{ B(u'_0\bar v_1+u_1\bar v'_0)
                 +B_1(u_1\bar v_1)'\}\,d\chi .
\]
Integration by parts gives the matrix
\[
 \begin{pmatrix}0&-\sigma(B\partial_\chi+B'/2)\\
 \sigma(B\partial_\chi+B'/2)&0\end{pmatrix}+
 \begin{pmatrix}I_0&I_1-\sigma B'/2\\
 I_1-\sigma B'/2&I_2+A_*-\sigma B_1'\end{pmatrix}.
\]
Division of both trial and test profiles by \(\sqrt B\) makes each principal entry exactly \(\pm\partial_\chi\). Multiply the second profile by \(k_*=19/16\) and divide the complete angular row by \(k_*\). The resulting symmetric multiplication matrix has absolute entries bounded by
\[
 \begin{pmatrix}5.5788879395/k_*&3.5742835999\\
 3.5742835999&k_*\,3.9475746155\end{pmatrix}.
\]
Its larger eigenvalue is below 8.267165162. The free skew derivative times the skew two-by-two matrix is self-adjoint with smallest absolute value \(3J\) on the specified angular set. The resolvent series gives the claimed inverse, retaining every multiplication entry between retained frequencies. The corresponding derivative estimate is \(\|u'\|\le[1-8.267165162/(3J)]^{-1}\|f\|\).

For the numerical bounds use \(W_\theta=-2(pM+aC)\), an exact identity for \(p=v_\tau,\ a=v_\theta\). In particular \(B'\) is the integral of \(-z W_\theta/(T wW^2\chi_\theta)\); inserting \(t\) also gives \(B_1'\). The positive weight \(d\tau/(wW)\) is common to all estimates. On each closed latitude subtract a candidate price times \(z/T\) from the upper integrand for the numerator, and use the upper or lower weight according to the sign. A nonpositive upper integral proves the quotient bound along every actual foot. The [same four original input arrays](2026-12-08-e68bc6c3-R596-signed-optical-variational-moments.md), with the R592 \(W,-C,|M/C|\) enclosures, give
\[
 .0829544891<B<.3598874715,\quad |B'|/B<2.9752159119,\qquad A_*/B<2.6473121644.
\]
Both aligned root layers are integrated at full possible width; \(t\) is centered at the true midpoint. All three density estimates contain the physical \(F\) term.

For normalized coefficients the trial height at an end is \((u_0+k_*t_e u_1)/\sqrt{B}\), \(t_e=\mp1/2\), and its forward material conormal is \(A_e k_* u_1/(T\sqrt{B})\). Indeed the material derivative along the common root drift of either \(\chi\) tends to zero. Thus both Cauchy components at one root are independent. The same trial transports them to the other root; its full field residual and both boundary equations remain to be tested.

[Directed coefficient source](r508_physical_material_integral/matched_null_dirac_prices.py) · [run 48022141390, job 147325598477](https://github.com/Rogerhu12/math-research-public/actions/runs/48022141390). Short output SHA256 `d0dac64f3abe40b61fc828d816954a9dac71b7e605859ce6194b7802b61c781f`.
