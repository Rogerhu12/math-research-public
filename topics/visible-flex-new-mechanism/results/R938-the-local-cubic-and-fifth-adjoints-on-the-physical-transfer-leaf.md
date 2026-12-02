# The cubic and fifth derivatives on the leaf of inverse caps with a fixed exterior

Fix one regular positive inverse cap. Its canonical function is \(w\), its potential is \(q=w^2-w'/2\), and its true normalized first mode is \(a=\exp(-2\int_0^s w), b=a'/2\). A previously changed material with control \(f_0\) uses \(w=w_{\rm original}-f_0'/2\). Fix a compact interval of variations in the interior of the first nonconstant shoulder. Fix the *entire* unit-frequency transfer through that shoulder as in the [exterior-preserving construction](R938-compact-inverse-shoulder-changes-preserve-the-entire-exterior-diameter-and-reach.md). Use an interval on which its three derivative constraints are independent. For any newly chosen baseline this rank must be checked or deduced from its actual shoulder. The physical scale \(d=\chi^2>0\), sphere angle and first mode on the exterior are then fixed. Let the unit-frequency columns be \((Y,V=Y')\), \((U,U')\).

**Result.** For the unit even planar waist mode and the convention of zero free third-order resonant waist coefficient, the two true resonant functionals \(I_3,I_5\) admit the reduced adjoint below. Its forward equation needs twelve dynamic scalars, in addition to the explicit first field and a single running integral. The backward equation has five rows for the three eliminated nonresonant traces and the two requested functionals. The restricted derivative has rank two exactly when the five scalar functions specified below are linearly independent on the chosen open interval. Evaluation of a five-point sufficient certificate needs only local algebraic second derivatives of the forward vector field. This is a criterion for the actual center of a calculation. It assigns no rank to an unevaluated center and asserts no common zero.

## The reduced forward equation and its physical normalization

Use the [canonical annulus and pole recursion](R938-a-polynomial-fifth-polar-obstruction-on-the-first-and-cubic-conical-port-locus.md). In its dimensionless variables the two differential rows are \(A_s=B_u-TW,\ B_s=(W-qA)_u\), with
\[
 S=(d+V^2)/d,\qquad T=YV/(d+V^2),\qquad
 W_j=S\sum_{h=1}^{j-1}(B_hB_{j-h}+qA_h A_{j-h}-A_hW_{j-h}).
\]
Write \(a_{jk}\) for the cosine coefficient of \(A_j\) and \(b_{jk}\) for the sine coefficient of \(B_j\); a constant has its ordinary mean coefficient. Thus \(a_{12}=a,\ b_{12}=b\). A mode advances by
\[
 a_{jk}'=k b_{jk}-T W_{jk},\qquad b_{jk}'=k(q a_{jk}-W_{jk}).
\]
A zeroth sine component is identically zero. Use the twelve dynamic scalars
\[
 Z=(Y,V,\ a_{20},a_{24},b_{24},\
 a_{32},b_{32},a_{36},b_{36},\ a_{40},a_{44},b_{44}).
\]
The first pair advances by \(Y'=V,\ V'=qY\). At the waist \(Y=1,V=0\); the three shape initial coordinates \(a_{24},a_{36},a_{44}\) are \(c=(c_{24},c_{36},c_{44})\); the other listed shape coordinates vanish. The physical first waist has \(a=1,b=0\).

Only \(W_{52}\) is needed at order five. In the \(1+4\) products its fourth-order inputs have frequencies 0 and 4. In the \(2+3\) products the contributing frequencies come from \(0,4\) and \(2,6\). The fourth-order frequency 8 cannot enter the projection. The spherical angular equations are rotation equivariant with the identical cosine/sine addition rules: the fourth-order physical second forms at frequency 8 multiply the first-order forms at frequency 2 to give only 6 or 10 at order five. Homogeneous matching of the fourth frequency 8 on the disk can thus be omitted when computing this fifth frequency 2. The fourth/fifth frequencies 8 and 10 remain separate checks for a complete spatial jet.

At the physical round boundary put \(x=\tan^2(\theta/2)=(Y_e-V_e)/(Y_e+V_e)\), \(s_\theta^2=d/Y_e^2=4x/(1+x)^2\). In the unit sphere polynomial representation let \(H_{j,k}\) be the sum of the real mean-curvature coefficients of monomials \(\zeta^r\bar\zeta^t\) with \(r-t=\pm k\), weighted by \(x^{(r+t)/2}\). Let \(Q_{j,\pm k}\) denote the corresponding weighted sums from the Hopf polynomial with \(r-t+2=\pm k\), evaluated after the lower orders have been matched and before a homogeneous correction in the current mode. Real coefficients suffice in this reflection sector. All monomials have even total degree: multiplication and conjugation preserve parity, the paired differentiation and \(\bar\partial\)-primitive in the recursion restore it, and the homogeneous monomials have degree \(k-2\) for even \(k\). For \(k>0\) the genuine polar particular traces satisfy
\[
 A^p_{jk}=s_\theta^2H_{j,k}-x(Q_{j,+k}+Q_{j,-k}),\qquad
 F^p_{jk}=kx(Q_{j,+k}-Q_{j,-k}),\qquad
 P_{jk}=k A^p_{jk}+F^p_{jk}=k s_\theta^2H_{j,k}-2kxQ_{j,-k}.
\]
Indeed the pole fields are \(H-\Re V_p,\Im V_p,H+\Re V_p\) for \(V_p=(1+x)^2 e^{2iu}Q/4\), and \(s_\theta^2(1+x)^2/4=x\). A holomorphic monomial of degree \(k-2\) changes \(A^p\) by minus its coefficient times \(x^{k/2}\), and leaves \(P\) unchanged. Use it to register the seam \(a_{jk}\) before passing to higher order. This gives a purely algebraic pole evaluation without angular quadrature, with the same normalization as the recorded [independent physical solver](../scripts/r938_algebraic_canonical_cones_on_an_actual_cubic_material.py).

Use \(R_{jk}=k(a_{jk,e}+b_{jk,e})-P_{jk}\). Solve
\(C=(R_{24},R_{36},R_{44})=0\) in the three waist variables \(c\). Its total derivative \(C_c\) is lower triangular with diagonal \(H_4,H_6,H_4\), where \(H_k=k(\alpha_e+\beta_e)\) for the homogeneous pair \(\alpha'=k\beta,\ \beta'=kq\alpha,\ (\alpha,\beta)(0)=(1,0)\). In its own order a waist coefficient affects only the single linear annular mode, while its corresponding polar Robin particular depends on the lower orders. Thus only \(H_4H_6\ne0\) is required for these three eliminations.

In this convention the two output functionals are exactly
\[
 I_3=-a_e R_{32},\qquad
 I_5=\int_0^{s_e} g_5\,ds+a_eP_{52},\qquad
 g_5=(4a-2Tb)W_{52}.
\]
For the fifth identity differentiate \(2(b a_{52}-a b_{52})\). The homogeneous terms cancel and give \(g_5\). The waist contribution vanishes; at the pole interface \(b_e=-a_e\), so the integral equals \(-2a_e(a_{52,e}+b_{52,e})\). This proves that the fifth output is \(-a_eR_{52}\) without integrating either fifth shape component. On the cubic zero locus it is the resonant fifth obstruction; off that locus the chosen waist convention specifies the extension used for continuation.

## Five adjoint rows and elimination of the waist data

Write \(Z'=F(Z;q,a,b,d)\). Work with an extension in which \(d,x\) and the outside first trace are fixed when taking derivatives. This gives the genuine derivative on the full-transfer leaf, because their variations vanish on its tangent space. For the five outputs \(C_1,C_2,C_3,I_3,I_5\) write their terminal function as \(\psi_i(Z_e)\) and their running function as \(g_i\), with only \(g_5\) nonzero (the fifth output row). The five rows solve
\[
 -\lambda_i'=\lambda_i F_Z+(g_i)_Z,\qquad
 \lambda_i(s_e)=(\psi_i)_Z .
\]
Let \(E\) inject the three waist numbers into \(Z(0)\). The three constraint rows of \(\lambda(0)E\) give \(C_c\); its two output rows give \(I_c\). For each output replace its adjoint and running derivatives by their linear combination with the constraint rows using coefficients \(-I_c C_c^{-1}\). This annihilates the full coefficient of \(\delta c\) in the variation of the eliminated functional. Denote the combined row by \(\bar\lambda\) and \(K_v=\bar\lambda F_v+\bar g_v\) for \(v=q,a,b\). All derivatives include the dependence of the regular polar particular on every retained lower terminal coefficient.

A compact change \(f\) of the first generating field gives exactly, to first order,
\[
 \delta q=f''/4-wf',\qquad \delta a=af,\qquad \delta b=bf+af'/2 .
\]
Consequently
\[
 DI[f]=\int\!\left[K_q(f''/4-wf')+(aK_a+bK_b)f+(aK_b/2)f'\right]ds .
\]
This weak form can be paired with compact bumps directly. In a smooth interior, integration by parts and \(a'=2b\) give the pointwise weight
\[
 H_I=(K_q)''/4+(wK_q)'+a(K_a-(K_b)'/2).
\]

## Pointwise weights without radial numerical differentiation

An equivalent implementation adjoins \(a,b,J\) to the twelve forward coordinates with \(a'=2b,\ b'=2qa,\ J'=g_5\). The two end costs now use \(I_5=J_e+a_eP_{52}\). The resulting fifteen-dimensional system is
\[
 X'=F_0(X)+q F_1(X).
\]
Each \(W_j\) is affine in \(q\) with \(X,d\) fixed, by induction in its recursion. All five adjoints are now homogeneous. On this larger state \(a,b\) are transported by the potential variation, so \(K=\bar\lambda F_1\) already includes their response. With \([G,H]=DH\,G-DG\,H\), put \(D=[F_0,F_1]\). The product rule for a homogeneous adjoint gives
\[
 K'=\bar\lambda D,\qquad
 K''=\bar\lambda\{[F_0,D]+q[F_1,D]\}.
\]
Hence the same localized weight is obtained from
\[
 H_I=\bar\lambda\{\tfrac14([F_0,D]+q[F_1,D])+wD+w'F_1\}.
\]
At a point \(w=-b/a,\ w'=2(w^2-q)\). The expression uses only the local values, first derivatives and mixed second derivatives of the algebraic vector fields. It avoids finite differences of adjoints. Endpoint-freezing choices may add a combination of the three transfer weights to an unconstrained representative and leave its derivative on the prescribed leaf unchanged.

## Exact criterion and interface to measured data

For the fixed exterior, let \(L^*K=K''/4+(wK)'\) and take \(G=(L^*Y^2,L^*(YU),L^*U^2)\) using \((Y,U)\) as a fundamental pair. The tangent space of compact changes on an open shoulder interval is specified by its three integrals against \(G\). Assuming these constraints have rank three there, the two residuals have rank two on that tangent space precisely when the five functions
\[
 G_1,\quad G_2,\quad G_3,\quad H_{I_3},\quad H_{I_5}
\]
are linearly independent there. Indeed a functional that vanishes on the kernel of three independent functionals is a linear combination of them, and equality of its pairings with all smooth compact tests gives the equality of its continuous density on the interval. Equivalently there exist five interior points at which the corresponding five column vectors are independent. Small unit-integral bumps around those points keep the determinant nonzero. This argument also gives a necessary and sufficient degeneracy test: some nonzero real linear combination of the last two weights lies in the span of the first three throughout the interval.

The stored [signed continuation](../scripts/r938_signed_first_preserving_fifth_on_three_returned_inverse_materials.py) records the material parameters, controls, actual independent end data, true higher polar fields and the broad ten-control finite-difference sensitivities. Its NPZ does not store dense radial forward states. An actual local analysis must authenticate the frozen coefficients, recover \(d,c\) from the independent output, reconstruct one forward dense trajectory and check its end fields, then propagate the five rows backwards on those same pieces. A rank certified on five point intervals establishes a local right inverse on that shoulder. Obtaining a common zero at nonzero residual requires a separate existence argument with a quantitative neighborhood. The remaining nonresonant matching and the full finite cap problem retain their independent conditions.
