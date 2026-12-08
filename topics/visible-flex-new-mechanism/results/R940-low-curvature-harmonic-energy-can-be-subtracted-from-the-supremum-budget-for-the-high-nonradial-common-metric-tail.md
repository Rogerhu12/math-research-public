# Subtracting the observed curvature harmonics certifies the remaining log-density tail

Use a genuine degree-one conformal registration, with $g=e^{2w}\sigma$ on the round sphere, and fix its material axis. Write $\chi=K_g e^{2w}$. The already registered Liouville identity is $-\Delta_\sigma w=\chi-1$. Hence, for $\ell>0$, $w_{\ell m}=\chi_{\ell m}/[\ell(\ell+1)]$ in orthonormal spherical harmonics. Constants and zonal harmonics are allowed in a radial target.

Suppose a directed calculation on this one smooth physical sphere gives an upper bound $E\ge\int\chi^2\,dA_\sigma$ and a lower bound $e_L\le\sum_{\ell=0}^L\sum_{m=-\ell}^{\ell}|\chi_{\ell m}|^2$. For the nonzonal projection above degree $L$, Parseval and pointwise Cauchy–Schwarz imply
$$
 \|w_{>L,\ m\ne0}\|_\infty\le
 \frac{\sqrt{E-e_L}}{\sqrt{4\pi}(L+1)} .
$$
Indeed the addition theorem bounds the squared norm of the evaluation row by
$$
 \frac1{4\pi}\sum_{\ell>L}\frac{2\ell+1}{\ell^2(\ell+1)^2}
 =\frac1{4\pi(L+1)^2},
$$
using $1/\ell^2-1/(\ell+1)^2$ term by term. The low-mode energy subtracted above can include the zonal modes: all of them are orthogonal to the desired high tail. A valid physical energy is $\int K_g^2 e^{2w}\,dA_g$. If a bound $D$ on $\int|\nabla_\sigma\chi|^2$ is available, first subtract a lower bound on $\sum_{\ell\le L,m}\ell(\ell+1)|\chi_{\ell m}|^2$ from $D$, and gain the additional denominator $\sqrt{(L+1)(L+2)}$.

The finite nonzonal log-density polynomial requires a supremum bound of its own. Twice the sum of that bound and the tail bound controls the supremum of the log metric ratios to the radial factor obtained by taking the axial mean of $w$. This test needs an enclosure of the conformal registration, including its Jacobian in the energy. Signed curvature moments evaluated in a sampled orientation-preserving chart give observations until that input is controlled. Numerical, finite, nonaxial *area* moments through degree six do not evaluate this upper bound.
