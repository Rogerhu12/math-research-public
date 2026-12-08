# A whole-plane residual controls the spherical registration uniformly

Let \(D=D_+\cup D_-\) be the two disks of the smooth meromorphic seed, let \(\mu\) be the physical Beltrami coefficient supported on \(D\), and let \(k\) bound its **continuous** essential supremum. Write \(f(w)=w+\mathcal C\nu(w)\) for the principal solution and let \(v\) be any supported trial field. For \(2<p\le4\) put
\[
 M_4=4(1+\sqrt2)^2,\qquad M_p=M_4^{\,2-4/p},\qquad
 R_p(v)=\|v-\mu(1+\mathcal Bv)\|_{L^p(D)} .
\]
If \(kM_p<1\), the entire conformal coordinate satisfies
\[
 \|\nu-v\|_p\le \eta_p=\frac{R_p(v)}{1-kM_p},\qquad
 \|f-w-\mathcal Cv\|_\infty\le C_{p,D}\eta_p,\qquad
 C_{p,D}=\pi^{-1}
 \left[\frac{2\pi}{2-q}(|D|/\pi)^{1-q/2}\right]^{1/q},\quad q=p/(p-1).
\]
Every \(k<1\) allows \(p>2\) by continuity at 2. At \(p=8/3\), \(M_p=2(1+\sqrt2)\). The same estimates apply to complex components. This gives a uniform physical-area moment bound using only the total area of the surface. [Physical coefficient and normalization](R940-the-new-smooth-two-disk-register-admits-a-full-plane-contraction-and-a-certified-physical-area-moment-error-budget.md)

**Operator estimate.** For the real Hilbert transform, the Fourier support of \((h+iHh)^2\) on the positive half-line gives \(2H(hHh)=(Hh)^2-h^2\) for real Schwartz \(h\). Plancherel and Hölder imply
\(\|Hh\|_4^2\le\|h\|_4^2+2\|h\|_4\|Hh\|_4\).
The positive root bounds \(\|H\|_4\) by \(1+\sqrt2\). Apply this real inequality to \(\Re(e^{i\alpha}h)\) and average the fourth powers in \(\alpha\) to obtain the identical bound for complex \(h\). Integrating the resulting one-dimensional estimate on parallel lines bounds each directional Hilbert transform. The rotation average
\[
 R_j=\frac{\int_{S^1}\omega_j H_\omega\,d\omega}
              {\int_{S^1}|\omega_j|\,d\omega}
\]
has Fourier multiplier \(-i\xi_j/|\xi|\) by rotation covariance. Each \(R_j\) thus has norm at most \(1+\sqrt2\) on complex \(L^4\). The Beurling transform agrees with \(-(R_1-iR_2)^2\) under the stated Cauchy convention. Its \(L^4\) norm is bounded by \(M_4\), and its \(L^2\) norm is exactly one. Complex interpolation gives \(M_p\). Inversion of \(I-\mu\mathcal B\) gives the first estimate. The kernel of \(\mathcal C\) is \(1/(\pi w)\). Hölder and layer cake bound its translated \(L^q(D)\) norm by that on the centered disk of area \(|D|\), giving the displayed constant. Since \(D\) has finite measure, the solution in \(L^p\) is also in \(L^2\) and agrees with the normalized principal solution.

**Coefficient enclosures.** When an approximate coefficient \(\hat\mu\) is used, add \(\|(\mu-\hat\mu)(1+\mathcal Bv)\|_{L^p(D)}\) to its residual norm. Cells of area \(a\) left unresolved can therefore be charged at their full coefficient range times \(a^{1/p}\sup_{\rm cell}|1+\mathcal Bv|\). Trial disk polynomials give the last supremum through explicit rational or polynomial formulas. This form accommodates steep narrow layers in a smooth material field. The separate continuous ellipticity bound \(kM_p<1\) still applies to every cell.

**Actual change of one physical surface.** Use the same meromorphic material seed for both surfaces. Denote their coefficients by \(\mu_0,\mu_1\), their principal corrections by \(\nu_0,\nu_1\), and choose a baseline trial \(v_0\) and an increment \(d\). Put \(\delta\mu=\mu_1-\mu_0\). The residual to evaluate independently is
\[
 R_{\Delta,p}=\|d-\mu_1\mathcal Bd-\delta\mu(1+\mathcal Bv_0)\|_p .
\]
Subtracting the two **exact** Beltrami equations gives
\[
 \|(\nu_1-\nu_0)-d\|_p\le
 \frac{R_{\Delta,p}+\|\delta\mu\|_\infty M_p\eta_{0,p}}
      {1-\|\mu_1\|_\infty M_p}.
\]
Consequently \(C_{p,D}\) times this last bound controls the whole-plane sup error in the change of the unnormalized coordinate. Stable spherical normalization also requires control of its two anchors.

**Two exact anchor constants.** Set \(t=\pi/P\), \(D_\pm=B(\pm ic,R)\), \(c^2-R^2=t^2\), and \(A=f(0)\), \(b=f(t)-f(0)\). The Cauchy kernel at zero on the two disks has \(L^2\) norm
\[
 C_A=\sqrt{\tfrac2\pi\log(c^2/(c^2-R^2))}.
\]
The difference of the two anchor kernels has the smaller exact norm
\[
 C_b=\sqrt{\tfrac2\pi\log(1+R^2/(2t^2))}.
\]
Indeed expand each kernel in powers of \((z-ic)/R\). Orthogonality of monomials gives, on one disk, for exterior anchor positions \(a,b'\), the squared \(L^2\) norm of their kernel difference as
\[
 \pi^{-1}\log\left(1+
 \frac{R^2|a-b'|^2}{(|a-ic|^2-R^2)(|b'-ic|^2-R^2)}\right).
\]
The two disks contribute equally at \(a=0,b'=t\). The one-anchor formula follows by sending \(b'\) to infinity. Thus \(e_A=C_A\eta_2\), \(e_b=C_b\eta_2\) are valid for any independently certified \(L^2\) error, including \(\eta_2=|D|^{1/2-1/p}\eta_p\). If a continuous seed energy \(E_{\rm seed}=\int_D4|\mu|^2/(1-|\mu|^2)\) has been bounded above, \(\|\nu\|_2\le\sqrt{E_{\rm seed}}/[2(1-k)]\) and hence \(|b|\ge t-C_b\sqrt{E_{\rm seed}}/[2(1-k)]\).

Let \(\tilde f=w+\mathcal Cv\), \(\tilde A=\tilde f(0)\), \(\tilde b=\tilde f(t)-\tilde f(0)\), and \(b_*=|\tilde b|-e_b>0\). Stereographic projection and the actual polar rotation of \((f-A)/b\) give a unit vector \(U\). For the corresponding \(\tilde U\),
\[
 \sup_M|U-\tilde U|\le
 \min\!\left(2,\,[2C_{p,D}\eta_p+2e_A+e_b]/b_*\right).
\]
For a common numerator \(z\), the chord distance between the stereographic images of \(z/b,z/\tilde b\) is at most \(2|b-\tilde b|/(|b|+|\tilde b|)\). Changing just the numerator costs at most \(2|\delta z|/|b|\). These inequalities include the pole by continuity. For any spherical test \(Y\) Lipschitz in chord distance with constant \(L\), its raw area-moment error is at most \(L\,\operatorname{Area}_g(M)\sup|U-\tilde U|\). If the approximate moment is also numerically integrated, its physical integration error must be added separately.

For \(P=18.881051973846255\), \(R=.45314447248717427\), these constants are \(C_{8/3,D}<1.59263\), \(C_A<1.16455\), \(C_b<.99316\). The retained 26th/27th physical fields have sampled \(k=.121691251/.128099457\), for which \(1-kM_{8/3}\) is about .41242/.38148. Both numbers are diagnostics of sampled fields. Turning the displayed bound into a certificate for either physical shape requires verifying \(k\) and its residual over the complete material cells and controlling the material-area quadrature. No particular sharp Beurling norm is assumed.
