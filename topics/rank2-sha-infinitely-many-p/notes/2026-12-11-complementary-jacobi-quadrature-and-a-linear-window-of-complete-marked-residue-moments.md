# Complementary Jacobi quadrature and a linear window of complete marked residue moments

Retain \(p=12m+5+6\epsilon>11,\epsilon=0,1,\ a=2m+\epsilon,\ b=m+\epsilon,\ L=1728\), the normalized beta probability measure \(\mu\) with parameters \(1/3,1/2\), and the complete original polynomial \(R_y\) of [the marked supersingular Hankel column](2026-12-11-fixed-beta-quadrature-and-the-least-polar-degree-of-a-primitive-for-the-original-supersingular-hankel-column.md). On \(E_1:v^2=1-u^3\) put \(x=u^3,\ j=Lx,\ \omega=du/v,\ \partial=v\,d/du\). Let \(\alpha=A/\eta^{2(p-1)},\gamma=C/\eta^{2(p+1)}\) be the two [Lamé functions](2026-12-11-the-actual-marked-residues-on-the-commutator-elliptic-curve-and-their-return-at-the-ordinary-critical-points-of-a-fixed-lame-equation.md). We first compare the two characteristic-zero quadratures which lift their zero sets, then evaluate a full vector of residues of the genuine marked primitive at those zeros in characteristic \(p\).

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