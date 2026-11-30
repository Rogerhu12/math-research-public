# The first ordinary positive panel with both common parameters retained

This new test concerns only the original 128-column regular positive cell \(I=[r_+,e]\) singled out in R218, \(r_+=2383968743003/10^{13}\), \(e=1192029371497/(5\,10^{12})\). It evaluates the *same* degree-seven trial and the *same* two-sided root correction as R210. The archived signed vertices are read directly from the complete donor streams. The R200 mixed problem and the R210 science are never run. The adjacent partial bridge, all other regular panels and the negative endpoints retain their established identities.

## Common position of the genuine root

Write \(h=e-r_+\), \(x=(r-r_+)/h\), \(z=(r_+-a)/h\) with \(a=r_*\) and \(0\le z\le Z=(r_+-r_-)/h<1.01\,10^{-7}\). Write the unmodified archived \(P(r)=Y_0+\sum_{\ell=1}^7 T_\ell x^\ell\). All \(T_\ell\) are computed from the correctly signed differences of the seven genuine vertex matrices to \(Y_0=P(r_+)\); the rational Lagrange-to-power matrix is computed before forming any parameter ranges. On the even rows, independent mean and first 96 odd rows the exact root has the archived dyadic value. On each odd high quarter-index \(97\le j\le192\) its value is \((v_j-t_j)/(4j)^{1/3}\) with the original given stable data, including \(t_{129:192}=0\). The original lower/upper cube bounds are checked again. Compute \(E_*=h_*-Y_0\) entrywise in Arb *before* conversion to outward binary64 boxes. Each input uses its same algebraic trace on the negative side.

The R210 correction is \(P^*=P+(e-r)S(z)\), with
\[
 S(z)=\frac{E_*+\sum_{\ell=1}^7(-1)^{\ell+1}T_\ell z^\ell}{h(1+z)}.
\]
In each entry, subtract \(E_*/h+z(T_1-E_*)/h\). The numerator in the remaining expression is \(z^2(E_*-T_1-T_2)+\sum_{\ell=3}^7(-1)^{\ell+1}T_\ell z^\ell\), with denominator \(h(1+z)\). Therefore the exact \(S(z)\) differs from its chord between the two true parameter endpoints by at most
\[
 B_z=(2 Z^2/h)(|E_*|+|T_1|+|T_2|+\sum_{\ell=3}^7 |T_\ell| Z^{\ell-2})
\]
entrywise. Indeed the same linear part interpolates exactly, while both the interior remainder and the interpolated endpoint remainder have half the indicated upper. For each true \(z\), the matrix \(S(z)\) lies in the convex combination with weights \(1-z/Z,z/Z\) of the two endpoint boxes enlarged by \(\pm B_z\). This is a single common \(z\) in every radial term, physical mode, component and input column. The slope and the endpoint interpolation of the correction use the same \(S(z)\). The exact \(P^*\) agrees with \(h_*\) at \(a\) and with the archived endpoint at \(e\).

## Common displacement of the selected family

Let \(d\) be the complete original TC.2 selected absolute bound, \(\lambda=\delta_*/d\in[-1,1]\). The compact intrinsic bump is completely outside \(I\); \(\beta,K,\gamma,s\) are fixed here. The full physical background is \(u=u_0+\lambda U,\ v=v_0+s+\lambda V\) with the signed repaired fields \(U=d Z_{\rm odd},V=d Z_{\rm even}\). The exact generator is a quadratic polynomial \(A(\lambda)=A_0+\lambda A_1+\lambda^2 A_2\) as a real linear operator on trial fields \((b_1,b_2)\). This follows directly from its moving equation; the drift and local rows are quadratic, the speed and mean rows are linear, and the ordered nonlocal row contains a product of two affine factors. Its exact interpolation identity is
\[
 A(\lambda)=\tfrac{1-\lambda}{2}A(-1)+\tfrac{1+\lambda}{2}A(1)
             +(\lambda^2-1)A_2 .
\]

Both endpoint operators receive the *whole signed* background on the original physical cell and the same restored intrinsic jets. For \(A_2\), put \(b=-\beta\). Its drift is \(bI(U^2+KV^2)\), its four multiplication entries are \(b(3U^2+KV^2),2bKUV,2bUV,\beta(-U^2-3KV^2)\). Its two nonlocal factors are \(2bU_\theta,2bV_\theta\) multiplying the same ordered primitive \(I(U b_1+KVb_2)\). Both speeds and both independent-mean entries of \(A_2\) are zero; the full endpoint operators include their true speeds and means. This construction avoids taking a difference of three wide operator bounds to estimate the small quadratic coefficient.

At each of the two enlarged \(z\)-corners, compute the signed full residual \(P^{*\prime}-A(\pm1)P^*\) and the complete \(A_2P^*\), using ordinary physical \(dr\) before any receiver. All original 128 columns, ordered primitive through physical quarter-index 288, output through 384 and independently evolving even mean are retained. Apply the same reflected Fourier and radial Legendre/Parseval norms and outward complement charges as R210. For a fixed cell, band and original column take the larger two signed endpoint residual-norm bounds plus the \(A_2P^*\) bound. Then take the larger of these totals over the two \(z\)-corners. The two displayed convex representations, \(|1-\lambda^2|\le1\), and the triangle inequality prove this result for the one actual pair \(a,\delta_*\). No independence of source bands or post-propagation outputs is used. All old intrinsic midpoint, third-jet and nonpolynomial remainders retain their original width.

Every band vector is saved in the runner stream before forming the existing R210 positive collar dual \(J,D\), \(7.83(3.877496J+D)/.73524916\), and the original 96/32 group norms. Separate corner and quadratic-only charges permit direct diagnosis. The final record concerns one positive ordinary cell. After any improvement, the R218 partial bracket and bulk, the full negative response, remaining positive domain, finite center and infinite feedback still have their own fees. In particular all older sufficient thresholds are compared to a full effective operator only after its other contributions are received.
