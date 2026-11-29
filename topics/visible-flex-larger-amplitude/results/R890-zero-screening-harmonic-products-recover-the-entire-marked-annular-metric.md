# R890. Two marked response forms recover the entire metric of an annular connector

We show that the full unscreened energy \(E_0\) of R888 and the first screening derivative \(M=\partial_\mu E_\mu|_{0+}\), on both marked boundary circles, suffice to recover all three Gram entries up to a boundary-fixing material diffeomorphism. The area density is recovered directly from harmonic products on the cylinder. This also supplies a finite quantitative route, with explicit dependence on the input's regularity and on the accuracy of its moments. The operator here acts on the original material annulus with both boundary labels kept.

## 1. Recover both boundary marks on one common cylinder

Assume each positive metric in question admits the classical \(C^2\) marked harmonic diffeomorphism from R886. For example one may work with the stated uniformly elliptic smooth metrics on a smooth closed annulus and use the positive boundary derivative and invertible harmonic cylinder map of that result. All steps below use the actual map and the indicated regularity. An arbitrary \(C^2\) immersion by itself supplies only \(C^1\) metric coefficients. Strong continuity of a family of canonical maps, when needed, must also be controlled.

Write \(y\) for the solution taking values 0 and 1 on the two circles, \(P=E_0(y|_{\partial},y|_{\partial})\), and \(\rho=P/(2\pi)>0\). In coordinates legible to the marked material,
\[
 C=(y,\theta),\qquad g=e^{2\omega}(dy^2+\rho^2d\theta^2).
 \tag{1}
\]
Normalize \(\theta=0\) at the given point of the circle \(y=0\), and increase the angle consistently with the periodic material coordinate \(\psi\) on both circles. In R886, for \(J=A_g Dy\), we have \(\partial_\psi\theta=J_x/\rho\) on either circle, in coordinates increasing from \(x=0\) to \(x=1\). For arbitrary boundary values \((f_0,f_1)\),
\[
 E_0(y|_\partial,(f_0,f_1))
 =\int_0^{2\pi} \big[f_1 J_x(1,\psi)-f_0 J_x(0,\psi)\big]\,d\psi .
 \tag{2}
\]
Thus equality of the full marked \(E_0\) fixes \(P\) and both angular derivatives individually. The two trace angles have a common upper representative \(\vartheta_0(\psi)\) and lower representative \(\vartheta_1(\psi)\) fixed up to a remaining additive constant. Choose \(\vartheta_1=0\) at the distinguished lower mark, and write the actual canonical lower angle as \(\vartheta_1+\tau\).

Take successive cosine and sine loads on the upper circle as functions of \(\vartheta_0\), and on the lower circle as functions of \(\vartheta_1\), setting the other trace to zero in each load. The \(2\times2\) cross matrix, with upper traces as rows, is exactly
\[
 -\frac{\pi}{\sinh(1/\rho)}
 \begin{pmatrix}\cos\tau&-\sin\tau\\ \sin\tau&\cos\tau\end{pmatrix}.
 \tag{3}
\]
Indeed the harmonic extension of a pure canonical lower first mode \(\cos\theta\) is \(\sinh(y/\rho)\cos\theta/\sinh(1/\rho)\). Its outward upper flux has density \(-\cos\theta/\sinh(1/\rho)\) for the flat cylinder area density \(\rho\). The same holds with sine. Use \(\cos(\theta-\tau)\) and \(\sin(\theta-\tau)\) for the two physical lower loads and integrate on the upper rim. The scalar in (3) is nonzero for every finite positive modulus. It may be small and its conditioning must be retained in a numerical reconstruction. Thus \(\tau\) is determined modulo \(2\pi\), precisely the freedom of an angular lift. A Dehn twist by an integer in the interior is invisible to marked boundary angles and is allowed by boundary-fixing material equivalence.

Consequently equal \(E_0\) on all marked loads puts both physical metrics on **the same cylinder with both boundary labels matched**. Their material comparison map is the composition of the inverse of one \(C\) with the other \(C\). On genuine common open collars the two physical metrics agree. Equality of the two Cauchy traces of \(y\) there and boundary continuation as in R886 give the same \(y,\theta\) throughout a smaller collar on each side. One may also deduce collar identity after the full isometry below from geodesic boundary coordinates for metrics with the required uniqueness of normal geodesics. The canonical construction fixes each boundary without a separate choice of angular ray.

## 2. The zero-screening derivative determines the area density

Let \(u_h\) and \(u_k\) be the actual unscreened harmonic solutions for the marked traces. Differentiating the energy minimization at \(\mu=0+\), or subtracting the weak equations for the two Dirichlet solutions, gives
\[
 M(h,k)=\int_A u_h u_k\,dA_g .
 \tag{4}
\]
The constant common trace is retained here. The harmonic functions on the common flat cylinder in (1) are independent of \(\omega\). Thus the difference of the two forms \(M\) integrates their products against
\(a(y,\theta)=\rho(e^{2\omega_t}-e^{2\omega_0})\), with measure \(dy\,d\theta\).
Pass from real to complex boundary data by bilinear extension. Both real and imaginary measurements are real linear combinations of the original real measured matrix entries.

Let \(k\ge0,\ m\ge0\). The two harmonic functions
\[
 e^{(m+k)y/\rho-i(m+k)\theta},\qquad e^{my/\rho+im\theta}
\]
are defined on the whole cylinder and use their actual values on **both** marked rims. Their product has angular Fourier index \(-k\). If \(a_k(y)=(2\pi)^{-1}\int a(y,\theta)e^{-ik\theta}\,d\theta\), equality of (4) supplies all the moments
\[
 \int_0^1 a_k(y)e^{ky/\rho}\big(e^{2y/\rho}\big)^m\,dy=0 .
 \tag{5}
\]
For \(k=0,m=0\) these are the two common constant loads. For \(k<0\) take the conjugate of the pair for \(|k|\); alternatively use \(a_{-k}=\overline{a_k}\) since \(a\) is real. Thus no zero or negative angular frequency has been discarded. The map \(y\mapsto e^{2y/\rho}\) is a homeomorphism onto a compact positive interval. Polynomials in this variable are uniformly dense in continuous radial functions. Equation (5) annihilates every continuous radial test, so \(a_k\) vanishes as a measure. Continuity gives its pointwise vanishing. Uniqueness of Fourier coefficients, or uniform convergence of the Fejér means of continuous periodic functions, gives \(a=0\) everywhere. Equation (1) now gives exact equality of the metrics in both marked coordinates.

The converse holds by change of variables in both energy forms. This proves a two-way characterization for a single connector. Applying it independently to both true lips and gluing the collar identities to the two unchanged material maps on the cores supplies a global marked equality of **all three Gram entries** at the phase in question. If the input is a strongly continuous \(C^2\) family and the canonical charts and inverses vary continuously in spatial \(C^2\), the gluing gives such a family of global registrations. With stronger smooth jointly parameterized metrics this follows, for instance, by parameter-dependent Dirichlet estimates with a uniform ellipticity constant followed by the marked conjugate integration and inversion, assuming the usual bounded chart norms and positive Jacobian bound. Per-phase existence alone does not imply this time regularity. Since the maps are actual diffeomorphisms, they preserve each physical image, hence diameter, reach and full-image Hausdorff quantities. The original physical shells still have to satisfy those geometric targets.

## 3. An explicit finite reconstruction estimate

Suppose the modulus and boundary angles in §1 have already been matched and that estimates for \(a\)'s regularity and \(e^{2\omega_0}\) are available on this same canonical cylinder. Set \(Z=e^{2/\rho}\), \(s=(e^{2y/\rho}-1)/(Z-1)\), \(y=y(s)\). For \(k\ge0\) define
\[
 f_k(s)=a_k(y(s))e^{ky(s)/\rho}y'(s),\qquad
 y'(s)=\frac{\rho(Z-1)}{2[1+(Z-1)s]} .
\]
Suppose verified measurements give upper bounds \(d_{k,m}\) on the magnitude of the left side of (5) for \(0\le k\le K,\ 0\le m\le N\). For complex pair data the division by \(2\pi\), trace amplitudes \(e^{(m+k)/\rho}\) on the lower circle, algebraic combinations of real measurements and all trace-coordinate errors must be included in these \(d_{k,m}\).

For \(0\le j\le N\), expand the normalized nonnegative Bernstein kernel
\[
 p_{Nj}(s)=(N+1){N\choose j}s^j(1-s)^{N-j}
   =\sum_{m=0}^N b_{jm}\,[1+(Z-1)s]^m .
\]
The coefficients are determined by substitution \(s=(z-1)/(Z-1)\) and ordinary polynomial multiplication. Define \(D_k=\max_j\sum_m |b_{jm}|d_{k,m}\). Then \(|\int p_{Nj}f_k|\le D_k\) with the same input errors throughout. Each \(p_{Nj}\) has integral 1, mean \((j+1)/(N+2)\), and variance at most \(1/[4(N+3)]\), by direct beta integrals. For any target \(s\), choose \(j\) whose mean has distance at most \(1/(N+2)\) from \(s\). If \(\operatorname{Lip}f_k\le B_k\), Cauchy–Schwarz gives
\[
 \|f_k\|_\infty\le D_k+
 B_k\left(\frac1{N+2}+\frac1{2\sqrt{N+3}}\right).
 \tag{6}
\]
For an independently verified continuous modulus \(w_k\), the last term may instead be bounded by \(w_k(\eta)+2\|f_k\|_\infty^{\rm prior}[(N+2)^{-2}+(4(N+3))^{-1}]/\eta^2\), \(0<\eta\le1\). This follows from splitting the integral by \(|s'-s|\le\eta\) and applying the second moment bound to its complement. Divide (6) by the positive minimum of \(e^{ky/\rho}y'(s)\) to get \(A_k\), an upper bound for \(\|a_k\|_\infty\).

If \(\|\partial_\theta a\|_\infty\le B_\theta\), the Fejér kernel of order \(K\) satisfies
\(F_K(t)\le \min(K+1,\pi^2/[(K+1)t^2])\) for \(0<|t|\le\pi\). Integrate \(|t|F_K(t)/(2\pi)\), splitting at \(1/(K+1)\). It follows that
\[
 \|a\|_\infty\le A_0+2\sum_{k=1}^K
 (1-k/(K+1))A_k+
 \frac{B_\theta}{K+1}\left[\frac1{2\pi}+\pi\log(\pi(K+1))\right].
 \tag{7}
\]
Finally divide by \(\rho\inf e^{2\omega_0}\) to bound the actual relative metric operator in this common marked chart. Once the exact marked normalization and collar gluing are available, (7) is a sufficient condition on the whole continuum surface when both lips meet the stated accuracy. An unmatched modulus or unmatched boundary marks require their separate real registration and transition costs as in R886/Run98. The signs of finite quadrature residuals, a low cutoff \(K\), or the density theorem by itself supply none of the constants in (6)–(7).

## 4. Obtaining and varying the mass measurements on the actual physical surface

Let \(L\) denote the positive Dirichlet Laplace–Beltrami operator with homogeneous boundary condition in \(L^2(dA_g)\), and let its lowest eigenvalue be at least \(\lambda>0\). One may take \(\lambda=\pi^2 \inf\lambda_{\min}(A_g)/\sup b\) in the unit-width material rectangle. The screened solution satisfies \(u_{\mu,h}=u_h-\mu(L+\mu)^{-1}u_h\), since their difference has zero trace. Testing against the zero-trace differences gives
\[
 \frac{E_\mu(h,k)-E_0(h,k)}{\mu}
      =\langle u_h,[I-\mu(L+\mu)^{-1}]u_k\rangle_{dA_g}.
\]
Thus in matrix order
\[
 \frac{E_\mu-E_0}{\mu}\preceq M\preceq
 \left(1+\frac{\mu}{\lambda}\right)\frac{E_\mu-E_0}{\mu}.
 \tag{8}
\]
With true lower/upper variational integrals from R888 this brackets \(M\) using \((L_\mu-U_0)/\mu\) and \((1+\mu/\lambda)(U_\mu-L_0)/\mu\), expressed on exactly the same trace basis including the common constant. The direct unscreened product (4) avoids subtracting two neighboring screened measurements when the harmonic functions are already available.

For a change in the physical Cartesian word, let \(v_i\) solve the zero-trace Poisson problem \(\int Dv_i^T A_g D\phi=\int b u_i\phi\). Differentiate (4), use the differentiated harmonic equation for the zero-trace variation of \(u_i\), and substitute \(v_j\) as a test. The resulting shape derivative is
\[
 \delta M_{ij}=\int \delta b\,u_i u_j
 -\int (D u_i)^T\delta A_g D v_j
 -\int (D v_i)^T\delta A_g D u_j.
 \tag{9}
\]
This formula is also exact for a fixed Galerkin form at fixed nodes. It uses the same physical \(\delta A_g,\delta b\), shared static initial controls and physical five-arc Cartesian transpose as R888. Run100 uses the full matrices (4) and (9) in its physical shape solve, alongside positive-screening responses, area, all original Gram and geometry equations, and a separate true two-rim registration. Finite numerical evaluations remain evidence at their stated resolutions. The complete equality hypothesis of §2 and the constants in §3 remain outstanding for a README example.
