# Recovering the complete moving conformal metric from marked curvature moments

Use the essential marked ribbon and the two true rim conditions of the two-rim registration theorem. On each actual cut annulus write \((p,z)=(p,H/c)\), \(p\bmod L\), \(0\le z\le T=L/C\), \(g=\Lambda(dp^2+dz^2)\), \(c=C/L\). Normalize the common comparison rectangle by \(\xi=p/L,\ h=H=z/T\). Put \(f(\xi,h)=\log\Lambda(L\xi,Th)\). The two ends of the cut are copies of the genuine core \(u=0\). They are geodesics since its ribbon metric is \((1+u^2)ds^2+du^2\). This boundary fact is required below. Assume the conformal immersions are \(C^2\) up to these ends, or that the same weak curvature equation and Neumann reflection are otherwise supplied.

For integer \(k,l\), take the Fourier coefficient on the unit horizontal circle and the even vertical extension of period two:
\[
 \widehat f_{kl}=\int_0^1\int_0^1
    f(\xi,h)e^{-2\pi ik\xi}\cos(\pi l h)\,d\xi\,dh,\qquad
 \omega_{kl}=(2\pi k/L)^2+(\pi l/T)^2 .
\]
The zero coefficient is the flat mean. Every other coefficient satisfies the exact physical identity
\[
 \widehat f_{kl}=\frac{2C}{L^2\omega_{kl}}
 \int_M K e^{-2\pi ikp/L}\cos(\pi lH)\,dA .
\]
The integral is on the complete physical annulus, with its unnormalized area and its actual Gaussian curvature. Both real and imaginary parts and their common angular phase enter a moving comparison. A finite list of their absolute values leaves phase information undetermined.

To prove the identity in the stated regularity, take the tangent frame \(e_1=X_p/\sqrt{\Lambda},\ e_2=X_z/\sqrt{\Lambda}\). The connection form \(\alpha=\langle de_1,e_2\rangle\) has components \((-f_z/2,f_p/2)\) in unscaled \(p,z\) coordinates, differentiating the three conformality identities. In distributions \(d\alpha=-\sum_i de_{1,i}\wedge de_{2,i}=-K\Lambda\,dp\wedge dz\). Indeed only the normal components of the differentials contribute, and their determinant is \(K\Lambda\). The formula uses first derivatives of the tangent frame and applies by smoothing these \(C^1\) coefficients in the distributional product rule. A geodesic horizontal rim gives \(\alpha_p=0\), hence \(f_z=0\) there. Even reflection of \(f\) and \(K\Lambda\) across both rims introduces no boundary measure. On the flat doubled torus,
\[
  -(L^{-2}\partial_{\xi\xi}+T^{-2}\partial_{hh})f=2K\Lambda.
\]
The normalized even Fourier transform, \(dA=\Lambda(L^2/C)\,d\xi\,dh\) on the undoubled rectangle, proves the identity. The mean curvature measure vanishes here by the same equation (equivalently, both boundary geodesic curvatures vanish and the annulus has Euler characteristic zero).

## A uniform upper from finitely many physical integrals

Let the physical area be \(A\), assume \(\Lambda\le B\) on the genuine chart and \(|K|\le K_*\) on the entire surface. A certified reach \(\rho>0\) for a \(C^2\) embedded carrier permits \(K_*=\rho^{-2}\). Here (B) is an independent, directed bound for the true conformal chart, for example from a uniform lower bound on the actual harmonic speed. A reach lower bound alone does not furnish (B); a future successful metric match cannot be used to supply this input. Set
\[
    V=2C A K_*/L^2,\qquad F=2B K_*,\qquad
    a=\min((2\pi/L)^2,(\pi/T)^2).
\]
Then \(|\omega_{kl}\widehat f_{kl}|\le V\) for every nonzero mode and \(\|\Delta f\|_\infty\le F\) for the physical flat Laplacian just displayed. For any positive heat time \(t\) and integer \(N\ge1\), define
\[
 U_{t,N}(\xi,h)=\sum_{0<\max(|k|,|l|)< N}
 e^{-t\omega_{kl}}\widehat f_{kl} e^{2\pi ik\xi+i\pi l h}.
\]
Including both vertical signs accounts for the cosine normalization. Equivalently, if the sum is written with nonnegative vertical indices, use each horizontal frequency as above, coefficient one for the vertical constant mode, and coefficient twice the displayed Fourier coefficient times the cosine for each positive vertical index. The following explicit bound needs no top-order derivatives of \(K\) or \(\Lambda\):
\[
 \|f-\widehat f_{00}-U_{t,N}\|_\infty
 \le Ft+\frac{8V}{a}e^{-atN^2}
       \left(\frac1N+\frac{1}{2atN^2}\right).
\]
Indeed the heat semigroup is a positive contraction on the flat torus, so \(\|(I-e^{t\Delta})f\|_\infty\le t\|\Delta f\|_\infty\), first on smooth functions and then by regularization in the distributional equation. The absolute omitted heat tail is bounded using the \(8m\) modes with \(\max(|k|,|l|)=m\) and \(\omega\ge am^2\). For the decreasing function \(u^{-1}e^{-atu^2}\), its sum from \(N\) is at most its value at \(N\) plus its integral from \(N\), which is at most \(e^{-atN^2}/(2atN^2)\). Thus a sequence with \(t\downarrow0\), \(tN^2\to\infty\) gives a uniform tail tending to zero for fixed bounded data. One may use separate times and cutoffs on the two metrics.

For a shape \(M_t\) and a base \(M_0\) use their own \(T_j,C_j,A_j,\omega_j\), with common \(L\) fixed by the genuine ribbon. Let \(\theta\) be the angular shift and \(d=\theta/L\). If the supremum of the two computed polynomials' difference \(U_t(\xi+d,h)-U_0(\xi,h)\) is bounded by \(E\), add both explicit tail bounds to get \(\varepsilon\). The polynomial bound may use the sum of absolute coefficient differences, or a sharper directed evaluation on the complete flat torus. Errors in curvature integrals and capacities must also be included. There is then a constant \(c_*=\widehat f_{t,00}-\widehat f_{0,00}\) with
\[
   |f_t(\xi+d,h)-f_0(\xi,h)-c_*|\le\varepsilon .
\]
The total physical areas determine its scale without evaluating a logarithmic zero-mode integral. In fact \(m_j=\int_{[0,1]^2}\Lambda_j\,d\xi\,dh=C_j A_j/L^2\), and integration after exponentiation gives \(|c_*-\log(m_t/m_0)|\le\varepsilon\). Therefore
\[
 \|f_t(\xi+d,h)-f_0(\xi,h)\|_\infty
       \le |\log(C_t A_t/(C_0 A_0))|+2\varepsilon .
\]
At equal capacities the logarithmic scale in this last bound reduces to the absolute log area ratio. With exact inputs, equality of \(C,A\) and of all the nonzero, translated **log-density coefficients** implies equality of the entire translated metric multiplier. Equal \(C\) makes the eigenvalues \(\omega\) equal as well, so this is equivalent to matching all the corresponding curvature moments. The two separate physical rim points then suffice to glue and preserve the entire true band by the two-rim theorem. At unequal capacities this uniform bound supplies its uncorrected scalar input; its height factor, two rim comparisons and actual collar correction still enter the closed Gram estimate. A finite mesh angle defect, a heat polynomial without its tail or a harmonic-coordinate estimate without a verified positive speed does not supply these continuum hypotheses.

This use of curvature moments compares entire moving, generally nonaxisymmetric density profiles. The earlier R937 result treats area moments as exclusions for comparison with a prescribed longitudinally symmetric target.
