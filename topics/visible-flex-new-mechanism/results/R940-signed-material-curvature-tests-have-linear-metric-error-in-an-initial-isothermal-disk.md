# Signed material Gauss-curvature tests have linear metric error in an initial isothermal disk

On the same material disk write \(g_0=e^{2v}|dz|^2\) for the **initial** metric in its actual isothermal coordinates \(D=\{|z|<1\}\). Suppose \(L^{-2}g_0\le g_1\le L^2g_0\) on that disk, where the second metric has integrable absolute Gaussian curvature. Put
\[
 k=(L^2-1)/(L^2+1),\quad t=k/(1-5k),\quad t_2=k/(1-k),\quad
 d=3^{3/4}t,\qquad 5k<1.
\]
Let \(f\in C_c^2(D)\) be a **fixed material test**, extended by zero to the plane, with support at distance greater than \(d\) from the edge of the chart. Write \(M_1=\int_D |K_1|\,dA_1\). For example \(M_1\le r^{-2}L^2\int_D e^{2v}\,dx\,dy\) if the second pose has reach at least \(r\). With planar derivatives and the modulus of continuity \(\omega_v\) on the \(d\)-neighborhood of the support,
\[
\left|\int_D f(K_1\,dA_1-K_0\,dA_0)\right|
\le d\,\|\nabla f\|_\infty M_1+
 [\log L+\omega_v(d)]\,\|\Delta f\|_1+
 \sqrt\pi(t_2+25t^2)\,\|\Delta f\|_2 .                            \tag{1}
\]
The cost is linear in \(k\) when \(v\) is Lipschitz. In particular if both poses are within \(\epsilon\) of a common target, the comparison value \(L=\sqrt{(1+\epsilon)/(1-\epsilon)}\) gives \(k=\epsilon\) exactly. Target derivatives and a spatial regularity bound on the material re-registration do not enter (1).

At one ppm in a genuine initial unit flat disk \(v=0\), if \(|K_1|\le1\) and \(\|\nabla f\|_\infty,\|\Delta f\|_\infty\le1\), then the absolute signed integral is less than **0.000013445**. This holds even if \(K_1\) changes sign arbitrarily often. Summing a partition of unity in actual initial isothermal charts gives a linear-error estimate on an entire closed surface. The [coordinate-free finite-radius comparison](R940-one-finite-material-test-detects-negative-gauss-curvature-throughout-every-thick-macroscopic-refinement.md) remains available without chart data.

## The material comparison

Write \(g_1=e^{2a}|dz+\mu\,d\bar z|^2\). Its two length singular values relative to \(g_0\) are \(e^{a-v}(1\pm|\mu|)\); their ratio and their arithmetic mean give \(|\mu|\le k\) and \(|a-v|\le\log L\). Extend \(\mu\) by zero outside \(D\) and take the principal Beltrami homeomorphism \(w\), normalized by \(w(z)-z\to0\) at infinity. For the planar Cauchy transform \(\mathcal C\) and its \(z\)-derivative, the Beurling transform \(\mathcal B\), it satisfies
\[
  w=z+\mathcal C\zeta,\quad w_z=1+\mathcal B\zeta,\quad
  \zeta=w_{\bar z}=\mu(1+\mathcal B\zeta).
\]
The \(L^2\) norm of \(\mathcal B\) is one; its \(L^4\) norm is at most \(\sqrt{24}<5\). Neumann series and \(\operatorname{supp}\zeta\subset\overline D\) give
\(\|\mathcal B\zeta\|_2\le\sqrt\pi\,t_2\),
\(\|\zeta\|_4\le\pi^{1/4}t\), and
\(\|\mathcal B\zeta\|_4\le5\pi^{1/4}t\).
The integral of \(|z-\xi|^{-4/3}\) over the unit disk is at most \(3\pi\), by radial rearrangement. Hölder in the Cauchy transform now gives \(\|w-\mathrm{id}\|_\infty\le d\), including outside the chart. [Bañuelos–Janakiraman, *\(L^p\)-bounds for the Beurling–Ahlfors transform*](https://www.math.purdue.edu/~banuelos/Papers/Beur_Ahl.pdf)

Use the new isothermal density \(e^{2u(w)}|dw|^2=g_1\), so \(u(w(z))=a(z)-\log|w_z(z)|\) a.e. The bound needed here is on the logarithm integrated against the **new** planar area element. Put \(x=|w_z|\) and \(b=|\mathcal B\zeta|\). For \(x\le1\), \(x|\log x|\le1-x\); for \(x\ge1\), \(x|\log x|\le x(x-1)\). Thus \(x|\log x|\le b+b^2\). Since the Jacobian of \(w\) is at most \(x^2\), its area formula gives
\[
 \|\log|w_z|\circ w^{-1}\|_{L^2(w(D))}
 \le\|\mathcal B\zeta\|_2+\|\mathcal B\zeta\|_4^2
 \le\sqrt\pi(t_2+25t^2).
\]
The support of \(f\) is contained in \(w(D)\) since its inverse displacement is at most \(d\). Replacing the true marked test \(f(z)\) by \(f(w(z))\) in the second integral costs at most \(d\,\|\nabla f\|_\infty M_1\). The remaining comparison is in the same planar variable and is exactly \(-\int (u-v)\Delta f\), by the isothermal curvature formula. At \(w(z)\) in the support, \(a(z)-v(w(z))\) is bounded by \(\log L+\omega_v(d)\). Applying the logarithmic estimate and Cauchy–Schwarz finishes (1). The disk can first be taken smooth; for \(C^2\) physical surfaces use local smooth approximation in the interior and the distributional isothermal curvature formula. All test supports have strict boundary clearance.

For the numerical example, \(M_1\le\pi L^2\), \(\|\Delta f\|_1\le\pi\), and \(\|\Delta f\|_2\le\sqrt\pi\). The resulting upper bound is \(\pi[dL^2+\log L+t_2+25t^2]<.000013445\). The computation concerns a material weight retained from the initial disk, rather than a test chosen anew in the terminal isothermal coordinates.
