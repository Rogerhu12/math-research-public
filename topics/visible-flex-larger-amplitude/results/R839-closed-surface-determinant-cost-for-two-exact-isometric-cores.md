# R839. A closed-surface determinant cost for the two exactly isometric ruled cores

Let \(M\) be a compact connected oriented surface without boundary, and let \(F_0,F_1:M\to\mathbb R^3\) be two \(C^2\) immersions with exactly the same induced metric \(g\). Choose consistent unit normals, and write \(S_0,S_1\) for their shape operators. Put
\[
 B=S_1-S_0,\qquad \tau=\operatorname{tr}_g B,\qquad
 d=\|\det_g B\|_\infty^{1/2},\qquad
 A=\operatorname{area}_g M.
\]
Assume, in addition to continuity, that \(\tau\in W^{1,1}(M)\), and let
\(V=\int_M|\nabla_g\tau|\,dA_g\).
This assumption holds for finite \(C^3\) pieces joined with continuous second fundamental form and piecewise bounded first derivatives, including \(C^2\) but non-\(C^3\) seams. It is not automatic for every arbitrary \(C^2\) field.

For any fixed \(c\in\mathbb R^3\), put \(R=\sup_M|F_0-c|\). Then, for every \(\epsilon>d>0\),
\[
 \boxed{\quad
 \int_M|\tau|\,dA_g
 \le A\epsilon+RA d^2+
 \frac{2RV}{\log(\epsilon/d)} .
 \quad}                                                     \tag{1}
\]
If \(d=0\), then \(B=0\) everywhere. In that case the two immersions differ by one ambient Euclidean motion. This is a condition on a genuine **closed** pair. It neither assumes a radial metric nor requires that the difference be clamped at a selected seam.

For the proposed closed double of the R834 annulus, both exact core differences have determinant zero, but their absolute trace has a strictly positive integral. Thus the joining lips must develop a genuinely nonzero determinant of their shape difference. The opposite orientations of the two core copies do not cancel this cost. The result directs the nonlinear lip construction; it does not rule out its full two-component second form.

## 1. A global identity that uses the actual initial immersion

Both shape operators are Codazzi for the same connection. In dimension two
\(\operatorname{cof}B=\tau I-B\), so
\[
 \operatorname{div}_g(\operatorname{cof}B)=0 .
 \tag{2}
\]
The two Gauss equations and the two-dimensional determinant polarization give
\[
 0=\det(S_0+B)-\det S_0
   =\operatorname{cof}(S_0):B+\det B
   =S_0:\operatorname{cof}B+\det B .
 \tag{3}
\]
Here the colon is the \(g\)-orthonormal matrix contraction. These identities hold in distributions at the stated regularity. For example, take a \(C^1\) orthonormal frame obtained from \(dF_i\). Its connection and second-form coefficients are continuous, and the compatibility equations of the frame, interpreted weakly, give Gauss and Codazzi. The intrinsic connection is the same for the two immersions. No derivative bound on a numerical Gram defect is being used.

The single globally defined function
\[
 f=\tfrac12|F_0-c|^2,\qquad h=\langle F_0-c,\nu_0\rangle
\]
satisfies
\[
 \nabla_g^2 f=I+hS_0,\qquad |\nabla_g f|\le R,\qquad |h|\le R .
\]
It need not be convex. Its contraction with the cofactor is nevertheless exactly
\[
 \operatorname{cof}B:\nabla_g^2f=\tau-h\det B,             \tag{4}
\]
by (3). Combining (2) and (4) and integrating on the closed material surface gives
\(\int_M\tau=\int_M h\det B\). That signed identity alone would allow two reflected core contributions to cancel. The sign-weighted identity below avoids that cancellation.

For a bounded Lipschitz scalar function \(\chi\), weak integration by parts gives
\[
 \int_M\chi(\tau)\tau
 =
 \int_M h\chi(\tau)\det B
 -\int_M\chi'(\tau)
 \langle\nabla_g\tau,(\operatorname{cof}B)\nabla_g f\rangle .       \tag{5}
\]
All integrands are integrable: the cofactor and \(\nabla f\) are bounded, and \(\nabla\tau\in L^1\). One can first approximate the \(W^{1,1}\) test function \(\chi(\tau)\) in charts and then use (2); the volume and connection coefficients are continuous with the regularity supplied by the induced \(C^1\) metric. There is no physical boundary contribution. Across a joined seam the continuous second form creates no measure-valued jump term.

## 2. Logarithmic sign and finite determinant payment

A real symmetric two-by-two matrix satisfies
\[
 \|\operatorname{cof}B\|_{\rm op}\le|\tau|+d.               \tag{6}
\]
If its two eigenvalues have the same sign, their maximum absolute value is at most \(|\tau|\). If they have opposite signs, it is at most
\((|\tau|+\sqrt{\tau^2+4d^2})/2\le|\tau|+d\).
This also covers zero eigenvalues.

For \(0<d<\epsilon\), use the odd Lipschitz function
\[
 \chi(s)=
 \begin{cases}
 0,& |s|\le d,\\
 \operatorname{sign}(s)\dfrac{\log(|s|/d)}{\log(\epsilon/d)},
       &d<|s|<\epsilon,\\
 \operatorname{sign}(s),&|s|\ge\epsilon .
 \end{cases}
\]
It obeys \(|\chi|\le1\), \(\chi(s)s\ge|s|-\epsilon\), and
\[
 |\chi'(s)|=\frac1{|s|\log(\epsilon/d)}
 \quad\hbox{on }d<|s|<\epsilon ,
\]
with derivative zero elsewhere, almost everywhere. On that support (6) implies
\[
 |\chi'(\tau)|\,\|\operatorname{cof}B\|_{\rm op}
 \le\frac2{\log(\epsilon/d)}.
\]
Applying these bounds to (5), using \(|\det B|\le d^2\), proves (1). Every parameter in (1) belongs to the same two actual immersions.

For \(d=0\), use instead \(\chi_\epsilon(s)=\max(-1,\min(1,s/\epsilon))\).
Now \(\|\operatorname{cof}B\|_{\rm op}=|\tau|\), and the determinant term in (5) vanishes. The absolute value of the remaining term is at most
\[
 R\int_{\{0<|\tau|<\epsilon\}}|\nabla_g\tau|\,dA_g.
\]
It tends to zero by dominated convergence. At a point with \(\tau=0\), the simultaneous rank-one and symmetry assumptions imply \(B=0\), so that point contributes zero as well. The left side tends to \(\int|\tau|\). Therefore \(\tau=0\), and symmetry with \(\det B=0\) forces \(B=0\). Continuity gives the equality everywhere. Equal first and second forms on connected \(M\) make the Euclidean moving-frame transformation constant in each chart and then on their overlaps; integrating positions gives the single rigid motion. This last statement permits the ambient orthogonal transformation appropriate to the chosen normals.

## 3. The exact noncancelling core term for R834

On the fixed material annulus \(S\le s\le2S\), R832 and R834 use
\[
 g=ds^2+2h\,ds\,d\psi+(h^2+d_0^2+\lambda^2s^2)d\psi^2,\qquad
 W=(d_0^2+\lambda^2s^2)^{1/2}.
\]
Here \(d_0=10^{-7}S\) is the fixed ruled-design parameter, distinct from the determinant size \(d\) in (1). The second form has
\[
 b_{ss}=0,\quad b_{s\psi}=-d_0\lambda/W,\quad
 b_{\psi\psi}=Wq_\alpha-d_0h\lambda/W .
\]
The constants \(h,d_0,\lambda\) do not vary with physical phase \(\alpha\). For the phase pair \(0,\alpha\), their covariant second-form difference has only the entry
\(\Delta b_{\psi\psi}=W(q_\alpha-q_0)\). Consequently
\[
 \det B=0,\qquad
 \tau=\frac{q_\alpha-q_0}{W},\qquad
 dA_g=W\,ds\,d\psi .
\]
There is therefore an exact, nonsampled identity
\[
 \int_{\text{one core}}|\tau|\,dA_g
 =S\int_0^{2\pi}|q_\alpha(\psi)-q_0(\psi)|\,d\psi
 =:S\,J_\alpha .                                        \tag{7}
\]
For a distinct phase the marked angular-curvature patterns in R834 differ; equivalently the old peak becomes a background material direction at the endpoint of the prescribed displacement. Thus \(J_1>0\). For any other pair for which the marked patterns are distinct, the same positive conclusion follows. No numerical value for this integral is needed to assert strict positivity.

A fixed spatial reflection or translation of a core preserves (7). Reversing the normal reverses the trace but preserves its absolute value. Hence a closed double whose two cores retain the specified exact fields has
\[
 2S J_\alpha\le
 A\epsilon+RA d^2+
 \frac{2RV}{\log(\epsilon/d)}                              \tag{8}
\]
whenever \(d>0\). If the lips also kept \(\det B=0\), the zero-determinant case would contradict (7). All nonzero determinant in (8) must therefore occur outside the two protected cores, in the actual joining regions. In particular one cannot close these two finite flexible cores by continuing only their rank-one shape difference and hoping that reflection cancels a signed moment.

This differs from R827's two clamped radial boundary problem. Here the reference immersion supplies a global quadratic function, its nonconvex Hessian is exactly compensated by the common Gauss equation, and the surface has no boundary. The absolute trace treatment handles both sides of the proposed closed double in one calculation.

## 4. Scope of the necessary condition

The two joining regions remain free to vary all components of their second forms. Formula (8) preserves their real trace-variation budget \(V\). A reach bound controls the magnitude of the two shape operators, but by itself supplies no bound for \(V\). Thus (8) is not an impossibility theorem for full nonlinear lips, nor a reason to reduce their unknowns. It explains the precise determinant term that a rank-one-only extension would miss.

If a sequence of exact closed pairs retained the same two cores, with \(A,R,V\) bounded, its \(d\) could not tend to zero: choose \(\epsilon\to0\) slower than \(d\), so that \(\log(\epsilon/d)\to\infty\), in (8). Without the trace-variation hypothesis or its uniform bound, that assertion is not available.

The completion target also permits a positive relative metric tolerance followed by genuine refinement. Distinct approximate induced metrics do not give (2)--(5) for one common connection without additional error terms and their derivatives. No such errors are silently discarded here. The result applies to the exact closed limit with the stated regularity, and to any genuinely exact finite construction; it does not declare the current approximate solver or a merely continuous second form impossible.
