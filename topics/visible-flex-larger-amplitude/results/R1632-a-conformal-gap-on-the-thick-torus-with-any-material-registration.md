# R1632. A conformal gap on the thick torus with any material registration

Take the original broad closed torus of [R1607](R1607-two-macroscopic-quarter-screw-torus-families.md), with the full reach result of [R1625](R1625-the-full-broad-quarter-screw-torus-has-a-uniform-two-sided-reach.md). Write $I_0,I_1$ for the actual first forms at its endpoints. On any one material torus take arbitrary diffeomorphisms $\Phi_i$ onto these two parameter tori, arbitrary continuous positive functions $b_i$, and any positive continuous metric $g$. Then
$$
 \max_{i=0,1}\ \sup_M
 \|g^{-1}(b_i\,\Phi_i^*I_i)-1\|_{g,\mathrm{op}} > .025709 .
$$
In particular even the entire area correction in [R1628](R1628-exact-material-area-form-on-the-thick-broad-quarter-screw.md), including its optional metric correction on a finite set, cannot give the common metric. A componentwise tolerance in an orthonormal frame of $g$ must exceed $.0128545$ on at least one component somewhere. The result applies to changed spatial images whenever their respective conformal structures agree with the indicated endpoints.

The [earlier harmonic-coordinate fits](../notes/2026-12-10-r1625-complete-normal-layers-and-whole-harmonic-coordinates.md) changed shapes and measured marked density and modulus numerically. R1628 used total area to exclude all registrations of the original two images. Here the inequality survives arbitrary pointwise rescaling and every integral change of period basis. It uses three explicit closed forms and no estimates on the solution of an elliptic equation.

## Three trial forms

On either torus use $x=q/(2\pi)$ and $y=r/2$ modulo one. Denote by $\mathcal D_I(\omega)=\int|\omega|_I^2\,dA_I$ the Dirichlet energy of a one-form. For explicit periodic trigonometric polynomials $u,v$ the [directed whole-surface quadratures](../notes/2026-12-10-r1632-whole-surface-energy-bounds-from-closed-forms.md) give
$$
 \mathcal D_{I_0}(dx+du)<.274430684,\qquad
 \mathcal D_{I_1}(dy+dv)<3.461240810,\qquad
 \mathcal D_{I_1}(dx)<.309284673 .
$$

Pull the first form in this list back by $\Phi_0$, calling it $\alpha$. Pull the last two back by $\Phi_1$, calling them $\beta,\gamma$. The latter give an integral cohomology basis, since their exact summands do not change periods. The former is a nonzero integral class. Consequently
$$
 \max\left\{\left|\int_M\alpha\wedge\beta\right|,
             \left|\int_M\alpha\wedge\gamma\right|\right\}\ge 1.
$$
Indeed each integral is the signed determinant of the two period vectors in a unit coordinate system. Both determinants could vanish only for the zero vector. The absolute values allow either orientation.

Assume a common spectral error $\epsilon<1$. In a $g$-orthonormal eigenframe for $B_i=b_i\Phi_i^*I_i$ the energy integrand for $B_i$, expressed against $dA_g$, has eigenvalues $\sqrt{\lambda_2/\lambda_1},\sqrt{\lambda_1/\lambda_2}$, with $\lambda_j\in[1-\epsilon,1+\epsilon]$. Therefore
$$
 \mathcal D_g(\xi)\le\sqrt{\frac{1+\epsilon}{1-\epsilon}}\,\mathcal D_{B_i}(\xi).
$$
The last energy ignores $b_i$ exactly in dimension two. Use this inequality on the two forms with nonzero wedge integral, choosing their own endpoint metrics. The pointwise area inequality for the wedge and Cauchy–Schwarz give
$$
 1\le \mathcal D_g(\alpha)\max(\mathcal D_g(\beta),\mathcal D_g(\gamma))
 <\frac{1+\epsilon}{1-\epsilon}\, .94987069 .
$$
Rearrangement proves the claim. If the initial metric itself is the reference and only the terminal form has error, the prefactor reduces to its square root, giving the stronger bound $\epsilon>.05138$. Both estimates concern these two conformal classes. Moving a center curve independently of its cross sections can change the conformal class and requires a new test.
