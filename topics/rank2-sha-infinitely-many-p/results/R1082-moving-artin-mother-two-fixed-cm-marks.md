# One moving dihedral representation and two fixed 2-adic markings of the same supersingular CM vertex

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

原固定 E137、原 p-embedding、原 canonical companion 和完整 CW 读数均保留。本条给出同一变动 dihedral 表示上两个固定 2-adic 标记值的精确比，及其原指标估值；不是以参考 E274 的秩零结论替代原秩二曲线。

Use the original supersingular study primes \(p\equiv11\bmod56\), omitting finitely many fixed denominators. Put \(I=\mathbf Q(i)\), \(E_D:y^2=x^3-D^2x\), \(\psi=\psi_{137}\), and let \(\psi_{D}\) denote the CM character giving the usual \(L(E_D,s)\). A choice of the original \(p\)-place fixes all Teichmüller lifts. Write \(g=\theta(\psi\eta)\), \(\eta=[\,\bar\psi_p/\psi_p\bmod p\,]\), using the full original character, including its tame units. Write \(C=C_{137}^{\rm norm}\) for the published normalized physical elliptic-unit sum and \(t_p\) for the actual index of the negative Heegner point with respect to the primitive comparison point. Their already proved relation is \(v_p(C)=2v_\lambda(t_p)\).

## Exact characters and the division line

Choose \(\mathfrak r\mid137\) in \(I\) and a quartic character \(\kappa\) on \(\mathbf F_{137}^{\times}\). On ideals prime to 137 put
\[
 \nu((a))=\kappa(a/\bar a\bmod\mathfrak r).
\]
The ratio for each Gaussian unit is \(1\) or \(-1\), and \(\kappa(-1)=1\). Thus this defines a finite Hecke character, primitive at both split primes over 137, trivial on rational ideles, with \(\nu^c=\nu^{-1}\) and \(\nu^2=\chi_{137}\circ N\). Define
\[
 \Xi=[\psi_p\bmod p]^{-1},\qquad
 \Pi=\operatorname{AI}_{I/\mathbf Q}(\psi\nu\Xi),\qquad
 \Omega_1=\nu\Xi^{-1},\quad \Omega_0=\Omega_1(\chi_8\circ N).
\]
Here \(c\) acts on \(I\), \(\chi_8\) is the quadratic character of \(\mathbf Q(\sqrt2)\), and automorphic representations and local periods are unitarily normalized. The displayed CM characters in \(L(\psi_D,1)\) use the classical algebraic normalization. One has \(\Xi/\Xi^c=\eta\) and \(\Xi^{p+1}=\omega_p^{-1}\circ N\), where \(\omega_p\) is the cyclotomic Teichmüller character. The central character of \(\Pi\) is \(\Xi|_{\mathbf A_\mathbf Q^\times}=\chi_{-4}\omega_p^{-1}\): the unitary \(\psi\) restricts to \(\chi_{-4}\), and quadratic automorphic induction multiplies by another \(\chi_{-4}\). Both \(\Omega_j\) restrict to its inverse. On unramified principal ideals the algebraic factor \(\psi\Xi\) equals \(a/[a]\), so its residual representation, including the fixed prime-to-\(p\) parts, gives
\[
 \bar\rho_\Pi=\operatorname{Ind}_{G_I}^{G_\mathbf Q}\bar\nu .
\]
This is fixed irreducible dihedral of order eight. The local residual Frobenius at \(p\) has the distinct eigenvalues \(1,-1\): \(\nu\) is unramified there and \(\nu((p))=1\).

Using \(L(\alpha^c)=L(\alpha)\) and both original conjugate factors of base change gives exact equalities with all Euler factors,
\[
 L(1/2,\Pi_I\otimes\Omega_1)=L(E_1,1)L(g,1),\qquad
 L(1/2,\Pi_I\otimes\Omega_0)=L(E_2,1)L(g\otimes\chi_8,1).
 \tag{1}
\]
Indeed the two factors for \(\Omega_1\) are \(\psi\nu^2=\psi_1\) and \(\psi\Xi/\Xi^c\). Quadratic twisting \(\psi_{274}=\psi\,(\chi_8\circ N)\) does not change the canonical character \([\bar\psi_p/\psi_p]\). Thus \(g\otimes\chi_8\) is the canonical companion of the fixed \(E_{274}\).

Use the definite algebra \(B=B_{p,\infty}\) and an embedding \(I\hookrightarrow B\), maximal at \(p\), with the original chosen orientation. At \(p\) the inducing character has primitive regular residue character \(\vartheta=\Xi|_{\mathcal O_{I,p}^\times}\) or its conjugate according to the orientation. The depth-zero Jacquet–Langlands transfer on the division algebra restricts on \(\mathcal O_{I,p}^\times\) as the two distinct lines \(\vartheta,\vartheta^p\). This also follows by the standard index-two induction on \(I_p^\times(1+\mathfrak P_B)\), the rectifying unramified sign being fixed by the central character on \(p\). Use the line of actual character \(\Omega_1^{-1}\). It equals the \(\Omega_0^{-1}\) line on all \(I_p^\times\), because the norm of a uniformizer is \(p^2\) and the quadratic character at \(p\) is unramified. Agreement of the central characters on rational \(p\) removes any unspecified uniformizer sign. Thus the normalized toric matrix coefficient integrated with probability measure is one on this single line. With the local measures of Cai–Shu–Tian (2.1), unramified \(I_p\) gives volume one. Both adjoint and the quadratic-field local character give \((1+p^{-1})^{-1}\); the base-change factor at the center is also \((1+p^{-1})^{-1}\), from \(E_1\), or \(E_2\), while the other factor is ramified. Thus the normalized \(\beta_p\) is \(1-p^{-1}\) for both. In particular the factor of valuation \(-1\) is present on both sides.

## Fixed local projectors and two actual evaluations

At 2 the tame inertia of \(\psi\) is canceled exactly by \(\Xi\) and \(\nu\) is unramified. The inducing character on \(I_2\) is therefore an unramified character, extending by the norm of the ramified quadratic extension, since \(N(1+i)=2\). Stripping the common unramified determinant twist leaves the unitary principal series \(1\boxplus\chi_{-4}\) on the split algebra. In its induced-function model the nonsplit torus acts simply transitively on the rational projective line modulo the center. On restricting a function to \(I_2^\times\) the sole constraint is its central character. Choose the two toric eigenfunctions \(e_j\) with value one at the identity, restricting on the torus to \(\Omega_j^{-1}\) in the original model. Their norms are equal and they are orthogonal, as \((\chi_8\circ N)(1+2i)=-1\). A single local test vector \(e_1+e_0\) gives the same toric integral \(\operatorname{vol}(I_2^\times/\mathbf Q_2^\times)/2\) for both characters. After removing the common twist their toric characters are exactly the local characters of \(\psi_1\) and \(\psi_2\), including the value on \(1+i\). All four local base-change factors at 2 are one: \(\psi_1,\psi_2\) are ramified there and the canonical companions on tame inertia have the conjugate character of \(\psi_{137}\), respectively of \(\psi_{274}\), also ramified.

At 137, split in \(I\), the two toric characters agree even on the uniformizers because \(\chi_8(137)=1\). Keep both quartic inducing unit characters and the full physical quadratic character. In split coordinates write \(t=(x,1)\) modulo the center. In the Kirillov model choose \(W(x)=\mathbf1_{\mathbf Z_{137}^\times}(x)\Omega_1(x,1)^{-1}\). The compact Kirillov subspace contains this function. Its normalized toric matrix coefficient is zero off the units and integrates on the units to their nonzero volume; the same single test works in both periods. At every other finite good place the spherical integral normalized as in (2.1) equals one. At infinity the weight-two division type is trivial and the two characters coincide. In particular the displayed choices exhibit the required torus Hom at all places in the specified definite algebra.

Take identical pure tensors away from 2, the indicated common sum at 2, and denote the resulting automorphic vector by \(\phi=\phi_1+\phi_0\). The dual vector is its complex conjugate. Waldspurger's period formula on the very same representation gives
\[
 \frac{|\mathcal P_{\Omega_1}(\phi)|^2}{|\mathcal P_{\Omega_0}(\phi)|^2}
 =\frac{L(E_1,1)L(g,1)}{L(E_2,1)L(g\otimes\chi_8,1)} .
 \tag{2}
\]
Every local integral, the full Petersson norm and the adjoint value have either been compared as above or are shared exactly. The fixed central values here can be checked from Tunnell, Theorem 3 (pp. 328–329): \(L(E_1,1)/L(E_2,1)=1/\sqrt2\), and \(L(E_{274},1)\ne0\). For the latter, in the ternary formula after division by two the two representations of 137 use \(4x^2+y^2+8z^2\) and \(4x^2+y^2+32z^2\). Their counts are 24 and 8. For \(8z^2\), the contributions for \(|z|=0,1,2,3,4\) are \(4,0,0,16,4\); for \(32z^2\) they are \(4,0,4\). In the signed normalization of Tunnell's Theorem 1, the relevant coefficient is b(137)=8-24/2=-4, which is nonzero. The even coefficient is equivalently read from Tunnell's signed binary theta in Theorem 1 times \(\theta_4\).

The class number of \(I\) is one. Right translation by every local integral torus unit acts on \(\phi_j\) by \(\Omega_j^{-1}\), including the compact unit line at 137. Thus integration over \(I^\times\mathbf A_{\mathbf Q}^\times\backslash\mathbf A_I^\times\) leaves \(\mathcal P_{\Omega_j}(\phi)=\operatorname{vol}\,\phi_j(1)\); the other component integrates to zero already on the 2-adic units. Let \(t_2\) be the idele equal to \(1+2i\) at 2 and one elsewhere. The physical character \(\Omega_1(t_2)=-1\), since \(1+2i\equiv-1\bmod(2+2i)\) and at 2 \(\Xi\) on inertia is exactly inverse to \(\psi\). It follows that
\[
 r_p=\frac{\phi_1(1)}{\phi_0(1)}
 =\frac{\phi(1)-\phi(t_2)}{\phi(1)+\phi(t_2)},\qquad
 r_p\overline{r_p}=
 \frac{L(g,1)}{\sqrt2\,L(g\otimes\chi_8,1)} .
 \tag{3}
\]
The two values retain all fixed \(2,137\) test data on the same oriented supersingular \(I\)-vertex \(j=1728\). The moving test at \(p\) is one oriented line. No sum over unobserved \(p+1\) neighbours has been replaced by a single edge.

## Descent at the specified prime and the exact valuation

Work in an algebraic finite realization of the two test vectors with their shared normalization, so \(r_p\) is algebraic and insensitive to a common automorphic scalar. The arithmetic Frobenius \(\sigma\) on prime-to-\(p\) roots at the specified \(p\)-place acts as \(p\)-th power; use any decomposition-group lift. It acts by complex conjugation on \(i\) and the quartic values of \(\nu\). Since \(\Xi^{p+1}=\omega_p^{-1}\circ N\), the classical good Hecke eigenvalues and strong multiplicity one give
\[
 \Pi^\sigma=\overline\Pi\otimes(\omega_p^{-1}\circ\det),
 \qquad \Omega_j^\sigma=\overline{\Omega_j}\,(\omega_p\circ N).
 \tag{4}
\]
For the global quaternion inner form the determinant is the reduced norm. This uses the algebraic weight-two Hecke character and finite order twisting, so no Galois operation on a Petersson norm is involved. To fix both local scalars at 2, use unnormalized induction with the ordered characters distinguished by unramified versus ramified conductor. Under (4) the function in the induced model is transported by the determinant twist and pointwise conjugation. Its identity value is preserved, and therefore both \(e_j(1)=1\) are preserved under the same identification. At \(p\) the indicated line is unique, at every good place the spherical line is unique, and at 137 changing the additive character of the Kirillov model by a Galois unit replaces \(x\) by a unit multiple of \(x\), giving the same line and a common scalar for the two tests. Twisting at 137 is unramified and the supporting \(x\)'s are units. It follows by multiplicity one and evaluation at the identity that \(r_p^\sigma=\overline{r_p}\). In particular \(v_p(r_p\overline{r_p})=2v_p(r_p)\), even though complex conjugation alone need not preserve the chosen place of the full \((p^2-1)\)-th roots.

For the physical CW normalization apply the published complete companion formula to \(E_{137}\) and the quadratic twist \(E_{274}\). At the latter all its true 2-primary conductor labels are retained. Its opposite-character primitive is constructed with precisely its own prime-to-\(p\) finite modulus. The leading rank-zero value is a fixed nonzero algebraic multiple of \(L(\bar\psi_{274},1)/\Omega_{274}\). Reducing the integral marked quotients gives their common tame Frobenius conjugate, so \(C_{274}^{\rm norm}\) is a \(p\)-unit outside a fixed finite set, by the same prime-to-\(p\) quotient and canonical-companion proof as for any fixed rank-zero twist. The two explicit constants \((p^2-1)\bar\epsilon_D(p)[f_D/\bar f_D]s_{1,D}^{p-1}/(4f_D p)\) have equal valuation, as \(v_p(s_{1,D})=1/(p^2-1)\) on both. The real periods have ratio \(\sqrt2\) up to a fixed rational unit of the chosen models, which is a unit at every sufficiently large \(p\). Consequently (3) gives the specified single-place identity
\[
 v_p(r_p)=\tfrac12 v_p(C_{137}^{\rm norm})=v_\lambda(t_p).
\]
The denominator is nonzero for every sufficiently large study prime by the rank-zero marked-quotient calculation. When an original numerator vanishes the corresponding valuation is infinite. A bound \(v_p(r_p)\le1\) at infinitely many study primes would suffice for the original finiteness question. The argument supplies the exact two marked values defining this condition and their common fixed residual Artin representation; it establishes no such upper bound.

Sources: Cai–Shu–Tian, “Explicit Gross–Zagier and Waldspurger formulae”, §2, (2.1), https://arxiv.org/pdf/1408.1733 . Tunnell, “A Classical Diophantine Problem and Modular Forms of Weight 3/2”, Theorems 1, 3, https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf . The original companion normalization is R1082 (commit 9112890), and the physical rank-zero quotient reduction and Heegner comparison are the original same-embedding calculations in commits 16d0f04 and 444555d.

## Stronger descent of the physical ratio to Q(zeta_(p+1))

Retain the common moving representation \(\Pi=\operatorname{AI}_{I/\mathbf Q}(\psi\nu\Xi)\), torus characters \(\Omega_j\), ordered local tests, identity normalizations and the mark \(t_2\) of the two-mark calculation. Let \(r_p=\phi_1(1)/\phi_0(1)\). For every sufficiently large study prime its denominator is nonzero. One has
\[
                     r_p\in\mathbf Q(\zeta_{p+1}).
\]

Indeed, let \(\gamma\) be any automorphism of \(\overline{\mathbf Q}\) fixing this cyclotomic field. In particular it fixes the values in \(\mathbf Q(i)\) of \(\psi\) and \(\nu\), since \(p\equiv3\bmod4\). Its exponent on \(\mu_{p^2-1}\) is \(a=1+b(p+1)\). The identity \(\Xi^{p+1}=\omega_p^{-1}\circ N_{I/\mathbf Q}\) gives
\[
 \Pi^\gamma=\Pi\otimes(\omega_p^{-b}\circ\operatorname{nrd}),\qquad
 \Omega_j^\gamma=\Omega_j(\omega_p^b\circ N_{I/\mathbf Q}).
\]
The first equality follows on the algebraic good Hecke eigenvalues and then on the automorphic representation by strong multiplicity one and Jacquet–Langlands. At the division place the compact torus eigenspace is single. At the split place 137 the Kirillov unit test is single up to a scalar common to the two components; changing the additive character by a Galois unit only translates its argument by a unit. At the spherical places the lines are unique. At 2 use the algebraic unnormalized induction model with its two inducing characters ordered by unramified and ramified conductor. Its functions are determined by restriction to the torus with the prescribed central character. Both toric functions have value one at the identity, so transport by the determinant twist preserves the same relative scale for the two components. This reasoning also applies to a Galois automorphism acting on roots used to present the Whittaker model but fixing all the Hecke eigenvalues. Thus, in an algebraic automorphic realization, the only undetermined multiplier is common to \(\phi_0,\phi_1\). The norm twist evaluated at the identity is one. It follows that \(\gamma(r_p)=r_p\), giving the stated field. At each prime of this field over \(p\) its Frobenius is complex conjugation, since \(p=-1\bmod(p+1)\). This verifies \(v_p(r_p\bar r_p)=2v_p(r_p)\) at the specified physical place. The argument does not identify valuations at distinct places of this field.

In the fixed central-value check, Tunnell's Theorem 3 uses \(g\theta_4=\sum b(n)q^n\), giving \(L(E_{2n},1)=b(n)^2\beta/(2\sqrt{2n})\) for positive odd squarefree \(n\). Theorem 1 gives \(g=\sum_{u,v}(-1)^v q^{(4u+1)^2+8v^2}\). With the counts of the main text, \(b(137)=8-24/2=-4\): the even \(v\)'s account for 8 of the 24 triples before selecting the unique \(y\)-sign congruent to 1 modulo 4. These are the signed coefficient and the normalization used in the nonvanishing comparison.

## Audit and existing dependencies

The root read Tunnell's original Theorems 1 and 3, including the two different constants for odd and even twists, in the searchable original text (printed pp. 326 and 328-329). The same fixed b(137)=-4 was already established in [the conductor-eight companion calculation](R1082-cm137-conductor-eight-fixed-companion.md); it is used here as the reference factor, not as a new rank-two candidate. The root reread Cai--Shu--Tian, opening Section 2, equation (2.1), including its central-character condition, measures and every local L-factor. Geometry independently checked the actual division torus line, beta_p=1-p^(-1), both equal-norm 2-adic tests, the 137 unit test and the common Galois scalar. The [physical CW/Heegner relation](R1082-original-cw-heegner-index-square.md) supplies v(C)=2v_lambda(t_p). The remaining new task is v(r_p)=1 for infinitely many original study primes; no assertion of that nonvanishing or upper bound is made here.
