# R1980 — A degree-three Hecke correspondence and a simple-pole return for the original supersingular Hankel functional

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-degree-three-hecke-correspondence-and-a-simple-pole-return-for-the-original-supersingular-hankel-functional.md)。以下保留全部证明正文。

# A degree-three Hecke correspondence and a simple-pole return for the original supersingular Hankel functional

Let \(p=12m+5+6\epsilon>11\) be inert in \(\mathbf Q(\sqrt{-3})\), with \(\epsilon=0,1\). Continue the notation of [the complete marked Lamé residues](../notes/2026-12-11-the-actual-marked-residues-on-the-commutator-elliptic-curve-and-their-return-at-the-ordinary-critical-points-of-a-fixed-lame-equation.md). Write \(A\) for the Hasse invariant, \(C=E_{p+1}\bmod p\), \(Q=E_4,\ R=E_6\), and \(E_1\) for the commutator elliptic curve covering \(X(1)\) with degree six. Its ordinary critical divisor is the simple zero divisor of \(\gamma=C/\eta^{2(p+1)}\). For the original full harmonic input \(M_c\) of weight \(p+3\), including its required division by \(p\), and any weight-two holomorphic cusp test \(\phi\) on the fixed old cover, put \(F=d^{-1}\operatorname{Tr}(M_c\phi^p)\), of weight \(3p+3\). All traces away from this displayed normalization will be unnormalized. Exclude primes dividing the fixed old denominators and cover degrees. Denote the marked functional \(e_b^tH^{-1}y\) by \(B(F)\), with the normalization of the linked proof.

## Two degeneracies and their normalization

On \(X_0(3)\) put \(G_1=G(\tau),\ G_2=G(3\tau)\) for a level-one form \(G\). Relative invariant differentials are normalized by these \(q\)-expansions. Then
\[
 A_1=A_2,\qquad C_1-3C_2=A\,g,\qquad
 g=E_2(\tau)-3E_2(3\tau)=-2\Big(\sum_{\alpha\in\mathcal O_K}q^{N\alpha}\Big)^2.          \tag{1}
\]
The first two identities follow by the \(q\)-expansion principle, since \(A(q)=1\) and \(C(q)=E_2(q)\) in characteristic \(p\). The logarithmic derivative of \(\Delta(\tau)/\Delta(3\tau)\) gives the weight-two modular form \(g\). The standard binary hexagonal theta series in (1) is weight one with character \(\chi_{-3}\); its square has trivial character, and \(\dim M_2(\Gamma_0(3))=1\). Its constant term fixes the stated scale.

The two ordinary critical divisors \(C_1=0,\ C_2=0\) are disjoint. Indeed the weight-two form \(g\) has a double zero in an elliptic parameter above the order-three orbifold point of \(X_0(3)\). This follows from its weight and the stabilizer there, and exhausts its valence \(2[\operatorname{SL}_2(\mathbf Z):\Gamma_0(3)]/12=2/3\). Neither cusp is a zero, by (1) and the Fricke transform. The same valence argument applies to its nonzero reduction away from 2,3. Thus \(g\) vanishes only above \(j=0\), which is supersingular here. At a supersingular point \(C_1=3C_2\) and both values are nonzero by the simple Hasse divisor. Each pulled-back ordinary divisor is reduced on a common neat cover, since prime-to-\(p\) isogenies induce étale maps on the open modular stacks. The cusp frames of \(A,C_1,3C_2\) are units at both cusps.

The weight-six form \(h=Q^2/g\) is holomorphic on \(X_0(3)\), by the order-two zero just computed. Its trace satisfies
\[
 \operatorname{Tr}(1/g)=4R/Q^2.                                                          \tag{2}
\]
The product by \(Q^2\) is holomorphic of weight six on \(X(1)\), hence a multiple of \(R\). At infinity the identity coset of \(1/g\) has constant \(-1/2\); each of the three remaining cosets has constant \(3/2\), since \(g|_2S=E_2(\tau)-\tfrac13 E_2(\tau/3)\). This proves (2). For an explicit fixed numerator one has
\[
 h=\frac{547}{364}R(\tau)-\frac{729}{364}R(3\tau)
    +\frac{6804}{13}\eta(\tau)^6\eta(3\tau)^6.                                         \tag{3}
\]
The constant, \(q\), and \(q^2\) coefficients are \(-1/2,-234,-28134\) on both sides; the weight-six Sturm bound at level three is two. Equation (3) is optional; the definition \(Q^2/g\) works at the primes dividing its displayed denominators too.

## The derivative-free return

Define the complete level-one form of weight \(3p+9\)
\[
 J(F)=4RF+27\operatorname{Tr}\,[h(\tau)F(3\tau)] .
\]
Then the original functional has the exact ordinary simple-pole formula
\[
 \boxed{\displaystyle B(F)=-\frac1{24}
  \sum_{\gamma(T)=0\text{ on }E_1}\operatorname{Res}_T
     \frac{J(F)}{A^2 Q^2 C}\frac{dq}{q}.}                                               \tag{4}
\]
The sum has all \((p+1)/2\) actual points. At each of them \(A,Q\) are units. In particular (4) uses only values of its full marked numerator, and retains the genuine integral normalization inside \(M_c\).

To prove it, pull the supersingular simple-pole formula of the linked note to the degree-four Hecke correspondence and replace \(C_1^2\) by \(C_1\,3C_2\). The residues there agree by (1). The division by four in the overall factor \(1/24\) accounts for the added edges. Apply the residue theorem, changing the supersingular sum with its negative sign to the positive sum on \(C_1=0\) and \(C_2=0\). There are no cusp residues, since \(F\) is cuspidal. To carry this argument on schemes, pull to the common cover for the commutator markings at both ends of the isogeny, and if needed a fixed auxiliary neat level stable under the Fricke involution. Divide traces by the auxiliary degrees. Equivalently, do the trace first on the smooth modular stacks and pull back to \(E_1\); the sum of residues on \(E_1\) multiplies the coarse stack sum by six with its elliptic stabilizers accounted for.

The normalized Fricke transform on weight \(k\) carries \(G_1\) to \(3^{k/2}G_2\). Put \(\chi=(3/p)\). In characteristic \(p\) the multipliers are \(\chi\) on \(A\), \(\chi\) interchanging \(C_1,3C_2\), and \(27\chi\) taking \(F_1\) to \(F_2\). The complete weight-two differential thus takes \(F_1\) to \(27F_2\) above the same product denominator. Moving the second ordinary divisor to the first gives numerator \(F_1+27F_2\). At every simple zero of \(C_1\) replace \(3C_2\) by \(-Ag\) for this residue. Pushing the resulting simple-pole expression down the four edges gives (4), by (2) and \(h=Q^2/g\). The \(27\) comes from the weight of the original complete trace. Omitting it changes the correspondence.

## Which tests give a cohomological vanishing

The residue identity used here holds for every holomorphic weight-two cusp test \(\phi\) on the old curve: \(M_c\phi^p\) is holomorphic at all noncuspidal points and its trace is cuspidal. In particular the semilinear functionals of \(\phi\) obtained from the supersingular and ordinary divisors, with their signs in (4), agree on the whole space. Over a perfect coefficient field, taking their \(p\)-th roots therefore yields the same Serre-dual class in \(H^1(\mathcal O)\). For the actual Selmer implication one has vanishing on \(\ker(\operatorname{Cartier}:H^0(\Omega)\to H^0(\Omega))\), as in [the original weight-\(p+3\) pairing](../notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md). Its annihilator is \(\mathrm{im}\,F\) on \(H^1(\mathcal O)\) by Cartier–Frobenius adjunction. Thus the two geometric descriptions, including the derivative-free one, give a common class in that image under the bad-prime hypothesis. A further argument on its ordinary component or on the original scalar would be required to conclude more.

## 补证：Complementary Jacobi quadrature and a linear window of complete marked residue moments

完整补证原稿见 [来源笔记](../notes/2026-12-11-complementary-jacobi-quadrature-and-a-linear-window-of-complete-marked-residue-moments.md)。以下保留全部证明正文。

# Complementary Jacobi quadrature and a linear window of complete marked residue moments

Retain \(p=12m+5+6\epsilon>11,\epsilon=0,1,\ a=2m+\epsilon,\ b=m+\epsilon,\ L=1728\), the normalized beta probability measure \(\mu\) with parameters \(1/3,1/2\), and the complete original polynomial \(R_y\) of [the marked supersingular Hankel column](../notes/2026-12-11-fixed-beta-quadrature-and-the-least-polar-degree-of-a-primitive-for-the-original-supersingular-hankel-column.md). On \(E_1:v^2=1-u^3\) put \(x=u^3,\ j=Lx,\ \omega=du/v,\ \partial=v\,d/du\). Let \(\alpha=A/\eta^{2(p-1)},\gamma=C/\eta^{2(p+1)}\) be the two [Lamé functions](../notes/2026-12-11-the-actual-marked-residues-on-the-commutator-elliptic-curve-and-their-return-at-the-ordinary-critical-points-of-a-fixed-lame-equation.md). We first compare the two characteristic-zero quadratures which lift their zero sets, then evaluate a full vector of residues of the genuine marked primitive at those zeros in characteristic \(p\).

## The ordinary divisor supplies the complementary quadrature

In the variable \(x\), let \(P_m(x)\) be monic orthogonal for \(x(1-x)^\epsilon\,d\mu\). The coarse zero divisor of \(\alpha\) is the reduction of the root set of \(D_S=x(x-1)^\epsilon P_m\). To get the coarse zero set of \(\gamma\), use the same rational Jacobi lift and differentiate \(u v^\epsilon P_m(u^3)\). For \(\epsilon=0\) this gives \(v(P_m+3xP_m')\). For \(\epsilon=1\) it gives \((1-5x/2)P_m+3x(1-x)P_m'\). In the first case let \(D_C\) be \(x-1\) times the monic normalization of the bracket. In the second let it be the monic normalization of the displayed expression. The leading constants \(3m+1\) and \(-(3m+5/2)\) are units at the corresponding primes. These reductions give the entire coarse critical set by \(\partial\alpha=-\gamma/(8\delta)\), including the correct endpoint. The two coarse reduced divisors are simple and disjoint, since all actual zeros of the Lamé functions are simple and disjoint and the indicated endpoint has been retained once.

For \(\epsilon=0\) the interior bracket is orthogonal for \((1-x)d\mu\) through degree \(m-1\). In fact, up to constants,
\[
 P_m+3xP_m'=3x^{2/3}(x^{1/3}P_m)' .
\]
Integrating this expression against \(r(x)(1-x)d\mu\) by parts gives a constant multiple of the integral of \(P_m\) against \(x\,d\mu\) times \((1-x)r'-r/2\). Boundary terms vanish. For \(\epsilon=1\) the displayed critical polynomial is \(3x^{2/3}(1-x)^{1/2}(x^{1/3}(1-x)^{1/2}P_m)'\). Against \(r\,d\mu\) the integration by parts gives a multiple of \(\int P_m r' x(1-x)d\mu\), zero for \(\deg r\le m\). Consequently \(S,C\) give respectively left and right Radau rules of degree \(2m\) for \(\epsilon=0\); they give Lobatto and Gaussian rules of degree \(2m+1\) for \(\epsilon=1\). Here exactness follows by dividing by the monic node polynomial and applying these orthogonalities. All nodes are real in \([0,1]\) and interlace by differentiation of the displayed weighted \(P_m\) and Rolle's theorem. The endpoint zeros and discarded or retained endpoint weights are prescribed by these formulas.

Let \(\omega_t^S,\omega_t^C\) be the corresponding probability weights, and \(M_\ast(Z)=\sum_t\omega_t^\ast/(1-t Z)\), \(U_\ast(Z)=Z^{\deg D_\ast}D_\ast(1/Z)\). There is the exact characteristic-zero identity
\[
 M_C(Z)-M_S(Z)=\tau_m\,\frac{Z^{a+1}}{U_S(Z)U_C(Z)},\qquad
 \tau_m=\frac{(-1)^\epsilon C_m}{m+1/3+\epsilon/2},\qquad
 C_m=\frac{(1/3)_{m+1}(1/2)_{m+\epsilon}m!(5/6)_{m+\epsilon}}{(5/6)_{2m+\epsilon}^{\,2}}.                \tag{1}
\]
Indeed the union consists of \(a+2\) nodes including 0. The rational difference has numerator of degree at most \(a+1\); exactness kills the first \(a+1\) coefficients. For the next coefficient the \(S\) rule has error \(\mu(x^{a+1})-\mu_S(x^{a+1})=(-1)^\epsilon 6 C_m/p\). The \(C\) rule has the opposite sign, and the ratio of the absolute errors \(C\) to \(S\) is \((m+1/2)/(m+1/3)\) for \(\epsilon=0\), and \((m+1)/(m+5/6)\) for \(\epsilon=1\). To check these ratios, integrate the difference between \(x^{a+1}\) and its degree-\(a\) interpolant by subtracting the monic polynomial \(x(x-1)^\epsilon P_m^2\) on \(S\); on \(C\) subtract \((x-1)P_{m,C}^2\) or \(P_{m+1,C}^2\), respectively, with monic interior polynomials. For a measure \(x^{A}(1-x)^B dx/\mathrm B(1/3,1/2)\), the squared monic norm in degree \(r\) is
\(\mathrm B(r+A+1,r+B+1)/(\binom{2r+A+B}{r}\mathrm B(1/3,1/2))\). Substitution gives the stated ratios. Their sum with one cancels the apparent factor \(1/p\) in the difference, yielding (1). In particular \(\tau_m\) is a \(p\)-unit. Reduction of the Lagrange weight expressions is valid since the nodes have distinct étale reduction, and the moments needed to define each weight are integral. On the union the coefficients of the signed measure, positive side \(C\) and negative side \(S\), are \(\tau_m/(D_SD_C)'(t)\), including \(t=0\), by partial fractions or Lagrange interpolation in top degree.

## The complete marked primitive on both divisors

Write
\[
 \lambda=\mu(R_y(Lx)),\quad
 J_y=\tfrac13uv\,(q_y(x)+\lambda B_a(x)),\quad
 Z_p=\tfrac13uv B_a(x),\qquad B_a(x)=3\sum_{i=0}^{a}\frac{(5/6)_i}{(4/3)_i}x^i.
\]
Here \(q_y\) is the unique polynomial of degree \(<b\) from the marked primitive formula, so \(dJ_y=R_y(j)\omega,\ dZ_p=\omega\). All the entries of \(y\), and the original division of the harmonic input by \(p\), enter \(J_y\). Let \(O\) be the cusp and \(w=q^{1/6}\) its width-six parameter in the normalization above. Define \(c_p=[w^{-p}]Z_p\), a nonzero scalar since \(Z_p\) has pole order exactly \(p\). For \(0\le j_0<m\) set \(h_{j_0}=u^2v x^{j_0}\). If \(z=1/j_{\rm mod}\), let \(q(z)=z+O(z^2)\) be the fixed inverse \(q\)-expansion and write \(E_2\) for the classical Eisenstein series with constant term one. One has
\[
 \boxed{\displaystyle
 \sum_{T:\,(\alpha\gamma)(T)=0}
 \frac{J_y(T) h_{j_0}(T)}{\partial(\alpha\gamma)(T)}
 =
 \frac{2\,c_p\,\lambda}{L^{j_0+1}}\,
   [z^{j_0+1}]\frac1{E_2(q(z))}.}                                                        \tag{2}
\]
The sum is over \(p\) distinct geometric points, with both original divisors in the same coordinate. The first entry is \(c_p\lambda/36\). Thus the complete vector vanishes exactly when the marked test does. Each ratio of a later coordinate to the first, when defined, is the reduction of a fixed rational number.

Indeed \(\alpha\gamma\) has only one pole, at \(O\) and of order \(p\), and only simple zeros. For any function with its only pole of order \(\le p\) at \(O\), the numerator times \(\omega/(\alpha\gamma)\) is regular at \(O\), hence has sum of residues zero over those \(p\) points. Apply this to \((J_y-\lambda Z_p)h_{j_0}\). Its polar order is at most \(6b-1+7+6j_0\le p\). For the remaining term the exact cuspidal expansion is
\[
 \alpha\gamma=AC/\eta^{4p}=E_2(q)/\eta^{4p}
 \quad\text{in characteristic }p .
\]
Since \(dZ_p=\omega\) is regular, \(Z_p=c_p w^{-p}+O(1)\); any other negative Laurent coefficient would have visible derivative. Also \(\eta^{4p}=w^p(1+O(w^{6p}))\). Therefore \(Z_p/(\alpha\gamma)=c_p/E_2(q)+O(w^p)\). Multiplication by \(h_{j_0}\omega\) cannot contribute a residue from the error because its pole order is \(7+6j_0<p\). Now \(h_{j_0}\omega=x^{j_0}dx/3\), \(x=(Lz)^{-1}\), and the cusp-to-\(z\) map has ramification six, prime to \(p\). The residue at \(O\) is consequently
\(-2 c_p L^{-(j_0+1)}[z^{j_0+1}]1/E_2(q(z))\). The residue theorem gives (2), with its sign. In the first slot one uses \([z]1/E_2(q(z))=24\).

The marked vector (2) has a growing number of rows but a single variable scalar. Neither interlacing nor the nonzero first coefficient \(1/36\) supplies a nonzero value of that scalar. To use the window for a cross-prime determinant one would still have to realize its evaluations of \(J_y\) on a common integral matrix, with the original angular and old projections intact.