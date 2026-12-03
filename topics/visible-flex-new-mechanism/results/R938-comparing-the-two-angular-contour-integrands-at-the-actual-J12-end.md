# Comparing the two contour integrands for the actual J12 endpoint

Use the true and frozen terminal mass fields, the physical coordinate \(u=U(x)\), and the strip of width \(\lambda=0.092\) from [the analytic mass-strip estimate](R938-an-analytic-mass-strip-and-all-original-arclength-derivatives-at-the-genuine-J12-outlet.md). Let \(P\) be the [same released physical polynomial](R938-the-local-original-material-certificate-for-the-released-J12-rim.md). The following estimates concern any of its three components. Write \(Q_H(y)\ge\sup_x|\bar H(x-iy)|\), \(H=C,Z\), using absolute finite coefficients, and \(E_H(y)=V\exp(a_Hy)\), \(a_H=\log[(61+Q_H(\lambda))/V]/\lambda\). The latter follows by three lines and works on both sides of the real axis. With \(d\ge|\log(J/\bar J)|\), a vertical segment gives
\[
 I(s)=\frac{e^d\int_0^s E_C(y)\,dy+(e^d-1)sQ_C(s)}{\bar J},
 \qquad |U(x-is)-\bar U(x-is)|\le d_u+I(s).
\]
Here \(d_u\) is the existing real-axis uniform bound at the same \(x\). For the imaginary height, only \(I(s)\) is required since both real-axis maps are real. Let \(\bar b(s)\) be the previously directed lower height, and \(b=\bar b(s)-I(s)>0\). Write \(c=Q_C(s), z=Q_Z(s), e_c=E_C(s), e_z=E_Z(s)\). For the Jacobian-weighted integrand \(\bar G=(1/p,q\bar Z,p''(\bar Z^2-\bar C^2))/\bar J\) the component absolute bounds \(M\) and the difference bounds \(E_G\) are
\[
 M=\bar J^{-1}(1/p,qz,p''(z^2+c^2)),\qquad
 E_G=(e^d-1)M+
 \frac{e^d}{\bar J}(0,qe_z,p''[e_z(2z+e_z)+e_c(2c+e_c)]).
\]
In each physical Fourier integral deform to the same mass contour. Both phases have height at least \(b\); the straight segment between their values retains this height. The fundamental theorem of calculus for the exponential thus gives for each positive or negative index \(j\)
\[
 |\widehat{f-\bar f}_j|\le e^{-2|j|b}\,[E_G+2|j|M(d_u+I)] .
\]
This argument uses no inverse chart at a complex point. For \(0<r<b\), summing on a physical strip of half-width \(r\) bounds the analytic difference by
\[
 E_G\frac{1+a}{1-a}+4M(d_u+I)\frac{a}{(1-a)^2},\qquad
 a=e^{-2(b-r)}.
\]
If \(e_P\) bounds the sum of the reported low coefficient/rounding and alias errors through index \(K\), then the nominal-to-released bound on the same strip is at most
\[
 e_P e^{2Kr}+\frac{2M e^{-2(K+1)(\bar b-r)}}{1-e^{-2(\bar b-r)}} .
\]
The physical nominal contour \((\bar b,M)\) in this last estimate may be selected independently from the saved contours. The low-band coefficient sum is valid for the bilateral series because the release explicitly doubles each nonzero non-Nyquist positive coefficient, and \(K\) is strictly below the Nyquist index. Adding the two estimates gives a boundary bound \(A\) for \(f-P\). Its actual real supremum is at most the directed \(\epsilon\) of the 2048-cell estimate. For each positive derivative order \(h\), each \(0<y<r\) yields the uniform Cauchy bound \(h!y^{-h}\epsilon\exp[(y/r)\log(A/\epsilon)]\).

A real-variable alternative is available from the same data. Let \(H_j(N)\) bound the bilateral norm of the \(j\)-th derivative of the modes of \(f-P\) above the splitting index \(N\ge1\). The previous coefficient difference bound gives the true-to-nominal part. For \(N<K\), add \((2K)^j e_P\) and the nominal contour sum above \(K\). For \(N\ge K\), add only the nominal contour sum above \(N\). The angular variable has period \(\pi\); Bernstein's real trigonometric inequality at degree \(2N\) gives
\[
 \|\partial_u^h(f-P)\|_\infty
 \le (2N)^h[\epsilon+H_0(N)]+H_h(N).
\]
Truncating the *difference*, and bounding its low polynomial by \(\epsilon+H_0\), is essential for this step. Every individual candidate is a full-circle bound for the identical frozen physical field. Taking the minimum preserves the conclusion. None of these estimates requires repeating the original evolution, computing another transform, or constructing a cap.
