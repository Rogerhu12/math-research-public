# A nonzero logarithm trace on all 48 level-17 torsion orbits, and its comparison with the original Cartier coefficient

Date: 2026-12-07 (Asia/Taipei). The same 48 torsion orbits and algebraic weights recover both the original Cartier coefficient modulo the study prime and the entire original Mellin transform. The latter formula uses degree-34 translated sections with explicitly known nonzero masses. Two comparisons built from logarithms of the original divisor and of these masses are nonzero in full \(p\)-adic precision for every sufficiently large prime. Their directly normalized first digits differ from the corresponding target digits at \(p=13873\). An arithmetic comparison sufficient to transfer nonvanishing remains open.

## 1. A fixed interpolation functional

Put \(K=\mathbf Q(\sqrt{-3})\), \(B=17\), \(E:y^2=x^3+B\), \(X=x^3\), and \(\omega=dx/(2y)\). Use the original sections and frame from the [six-factor note](2026-12-07-six-sigma-factors-and-the-original-exceptional-cones.md). The strengthened local pole calculation for the [Cartier construction](2026-12-07-the-degree-p-isogeny-and-cartier-polynomial-of-the-original-generic-integral.md) gives \(\eta_p=dH_p\), where, with the additive constant fixed at \(x=0\),
\[
 H_p=x^2P_p(X),\qquad \deg P_p\le5,\qquad
 -34[X^5]P_p=504 I_{\mathrm{gen}}\pmod p.
\]
Indeed \(x^{17}\sim t^{-34}\), \(t=-x/y\). Here \(p>35\) is a good split study prime with the original CM generators \(\pi,\bar\pi\equiv1\bmod68\).

The prime 17 is inert in \(K\), and \(E[17]\) is free of rank one over \(\mathcal O_K/(17)=\mathbf F_{289}\). Let \(T\) range over the 48 orbits of its nonzero points under \(\mu_6\). The function \(X\) is the quotient map by \(\mu_6\), and no such point has \(x=0\), \(y=0\), or a nontrivial stabilizer. The normalised 17-division polynomial is
\[
 D(X)=\psi_{17}(x)/17=\prod_T(X-X_T),\qquad X_T=x(T)^3.
\]
The Weierstrass convention is \(\psi_2=2y\); the odd \(\psi_{17}\) has leading term \(17x^{144}\). The \(X_T\) are distinct on each good fiber of characteristic prime to \(6\cdot17\). By CM reciprocity they form the regular orbit of \(G=(\mathcal O_K/17)^\times/\mu_6\) over \(K\). In particular, the standard Weber function is a nonzero \(K\)-constant times \(X\) on this \(j=0\) model. Equivalently use Kato's canonical CM pair of modulus \((17)\) and transport its distinguished point and unit orbit along a complex CM isomorphism. The quotient coordinate is unchanged up to the fixed scale from the chosen model.

Define \(\beta_T=X_T^{42}/D'(X_T)\). Lagrange interpolation in the separable degree-48 algebra gives
\[
 [X^5]P_p=\sum_T \beta_T\, H_p(T)/x(T)^2.
 \tag{1}
\]
In fact for every polynomial \(Y\) of degree at most 47, \(\sum_T Y(X_T)/D'(X_T)=[X^{47}]Y\); take \(Y=X^{42}P_p\). In particular \(\sum_T\beta_T=0\). This is a full-orbit formula without choosing six interpolation nodes.

### A full-depth formula for the original Mellin transform

Write \(\mathcal M_p(A;Z)=\int_{\mathbf Z_p^\times}(1+Z)^{\ell(x)}d\nu_A(x)\), so that \(\mathcal M'_p(S;0)=G'_S(0)=J\) exactly. In the common sigma frames, the six-factor note §3 proves the separated-section identity
\[
 W(u,z)=U(u+z)V(u-z)\in\mathcal S_{34}(u)\otimes\mathcal S_{34}(z).
\]
Apply \(\mathcal M_p(\cdot;Z)\) in the second factor. The result in the first factor is \(\mu_6\)-invariant: \(W(\zeta u,\zeta z)=W(u,z)\) and the Mellin test is unchanged by multiplication by \(\zeta\). Consequently it has the unique form \(\sigma(u)^{34}x(u)^2 P(X(u);Z)\), with \(\deg_XP\le5\). Indeed the invariant sections have the basis \(\sigma^{34}x^{2+3j}\), \(0\le j\le5\), by their distinct pole orders after division by the frame. Evaluation at \(u=0\) reads its top coefficient and \(W(0,z)=84S(z)\). Evaluating the separated algebraic coordinates at \(u=T\), and applying the same interpolation as (1), therefore gives the exact identities
\[
 \begin{split}
 K_T(z)&=\frac{U(T+z)V(T-z)}{\sigma(T)^{34}x(T)^2},\quad
 L_T(Z)=\mathcal M_p(K_T;Z),\\
 84\mathcal M_p(S;Z)&=\sum_T\beta_T L_T(Z),\qquad
 84J=\sum_T\beta_T L'_T(0).
 \end{split}                                                     \tag{1a}
\]
Here the displayed analytic expression for \(K_T\) specifies a section with algebraic coordinates in the \(z\)-slot, by the separated-section proof. It requires no analytic evaluation of a formal disk series at a tame torsion point. The Mellin transform is invariant under the change of representative \(T\mapsto\zeta T\): the section in \(z\) is then the old one at \(\zeta^{-1}z\). In particular (1a) supplies an independent all-depth formula alongside the mod-\(p\) formula (1).

## 2. A fixed logarithm trace and its nonvanishing

For the six multipliers \({\cal A}=(1,\delta,2,2\delta,2+\delta,2-\delta)\), \(\delta^2=-3\), put \(r_c(z)=\sigma(cz)/\sigma(z)^{N(c)}\). The original fixed rational function and its invariant cube are
\[
 f=\frac{S}{\sigma^{34}}=-\frac1{84}\prod_{c\in{\cal A}}r_c
   =x^2(X+B)(X-8B)(X^2-4BX/7+16B^2/7),\qquad s=f^3.
\]
Thus \(s(T)=s(X_T)\) is independent of the orbit representative. All \(c\) are prime to 17, so these values are defined and nonzero. We claim that the 48 algebraic numbers \(s(T)\) are multiplicatively independent modulo roots of unity.

Fix a complex embedding. On the equianharmonic torus there is a real constant \(C\) for which \(\lambda(z)=-\log|\sigma(z)|+C|z|^2+\mathrm{const}\) is the archimedean Néron function invariant under \(\mu_6\). This follows from the sigma quasi-periods, or the reduced theta formula; the weight-two correction vanishes by the sixfold symmetry. Since \(|cz|^2=N(c)|z|^2\), we get \(\log|r_c(T)|=N(c)\lambda(T)-\lambda(cT)+\mathrm{const}_c\). Consequently the nontrivial character Fourier coefficients of \((\log|s(T)|)_T\) are three times those of \(\lambda(T)\) multiplied by
\[
 34-\sum_{c\in{\cal A}}\chi(c)^{\pm1},
\]
where the common sign depends on the Artin convention. This multiplier has absolute value at least 28.

Here is a way to verify every nontrivial Fourier coefficient of \(\lambda\) is nonzero even though some of the original multipliers divide 6. Use only the auxiliary ideal \((5)\) in Kato's (15.5.1). The injection of \(\mathcal O_K^\times\) into \((\mathcal O_K/17)^\times\) holds; \((5)\) is prime to \(6\cdot17\). Kato's normalized inverse theta function for \((5)\) and \(r_5\) have the same divisor, hence their ratio is constant on the fixed curve. A nontrivial character kills that constant after taking logarithms. Kato's formula makes the \(\chi\)-Fourier coefficient of \(\log|r_5(T)|\) a nonzero scalar times \((25-\chi((5))^{-1})L'_{K,(17)}(\chi,0)\). Every nontrivial character of this ray group has exact conductor \((17)\), since 17 is inert and the class number is one. The simple zero at 0 follows from the primitive Hecke functional equation and the nonvanishing at 1 of a nontrivial finite-order Hecke \(L\)-function. Equivalently at 1 use the factorization of the Dedekind zeta function of the ray class field and its simple pole. Finally the coefficient of \(\log|r_5(T)|\) is \((25-\chi(5)^{\pm1})\widehat\lambda(\chi)\), proving the claim about \(\widehat\lambda\). This argument applies Kato's smoothing hypotheses only to \((5)\).

If \(\prod_Ts(T)^{n_T}\) is a root of unity, all its \(G\)-conjugates have complex absolute value one. The resulting convolution equations and the nonzero Fourier coefficients imply that \(n_T\) is constant on all 48 orbits. The 17-adic valuation eliminates the constant relation. Over \(a^6=17\) identify \(E_1:y^2=x^3+1\) with \(E\) by multiplying \(x,y\) by \(a^2,a^3\). Then \(f_{17}=a^{28}f_1\) under this identification. The curve \(E_1\) has good supersingular reduction at 17. Every nonzero 17-torsion point has \(v_{17}(t)=1/288\), normalized by \(v_{17}(17)=1\): the power series \([17](t)/t\) has constant 17, all coefficients through degree 287 divisible by 17 and a unit coefficient at degree 288 by height two. Thus \(v_{17}(x)=-1/144\), and the leading term \(x^{14}\) of \(f_1\) gives
\[
 v_{17}(s(T))=3(28/6-14/144)=329/24
\]
at every such point. A nonzero constant vector cannot give a root of unity.

Remove the finite rational primes below a non-unit of some \(s(T)\). At any remaining \(p\), for any embedding of the coefficient field in \(\overline{\mathbf Q}_p\), the 48 logarithms \(\log_p s(T)\) are linearly independent over \(\mathbf Q\): the kernel of the logarithm on the units of a finite local field consists of its roots of unity. Brumer's Theorem 1 upgrades this to independence over the embedded \(\overline{\mathbf Q}\). In particular the full-orbit scalar
\[
 \mathcal U_p=\frac{1}{3}\sum_T\beta_T\log_p s(T)
 \tag{2}
\]
is nonzero. This assertion concerns its full \(p\)-adic value. Its first digit can vanish.

There is a CM Frobenius interpretation of (2). The exact sigma division identity
\[
 \frac{r_c(\pi z)}{r_c(z)^p}
 =\frac{r_\pi(cz)}{r_\pi(z)^{N(c)}}
\]
follows by writing \(\sigma(c\pi z)\) in the two possible orders. Each marked point is fixed by \([\pi]\) on the study ray. Apply the logarithm at the marked points, sum over the six \(c\)'s and weight by \(\beta_T\). Constants cancel by \(\sum\beta_T=0\). One may use three times the identity to remove the \(\mu_6\) representative ambiguity. This gives \((1-p)\mathcal U_p\) as the same weighted sum of \(\sum_c\log_p r_\pi(cT)-34\log_p r_\pi(T)\). No moving pole of \(r_\pi\) lies at the marks.

The same fixed donor also has an explicit elliptic-polylogarithm interpretation. Write \(E^{\mathrm{col}}_{1,1}(T)\) in the convention of Bannai–Furusho–Kobayashi, Theorem 1.2. Their translated reduced theta value at \(T\) differs from the sigma value by the quadratic normalization and a choice of representative. In \(\theta_{cT}(0)/\theta_T(0)^{N(c)}\) the quadratic normalization cancels since \(|cT|^2=N(c)|T|^2\); a change of a torsion representative contributes a root of unity. The discriminant term in the second limit formula is constant on the orbit. Consequently
\[
 \mathcal U_p=\sum_T\beta_T\left(34E^{\mathrm{col}}_{1,1}(T)
                         -\sum_{c\in{\cal A}} E^{\mathrm{col}}_{1,1}(cT)\right).
\]
This is a specialization at the same fixed marks of the Coleman function of bidegree \((1,1)\). Formula (1a) uses the Mellin derivative of the positive-degree sections \(K_T\).

### Nonzero marked masses

Put \(g(X)=f/x^2=(X+B)(X-8B)(X^2-4BX/7+16B^2/7)\). The genuine unit-mass formula for the degree-34 section space in the six-factor note §3 gives
\[
 m_T=L_T(0)=(1-1/\bar\pi)K_T(0)
       =-84(1-1/\bar\pi)g(X_T)\ne0.
\]
The mass sum vanishes exactly since \(\deg g=4\) and \(\sum_T\beta_T g(X_T)=0\). It follows from (1a) that
\[
 84J=\sum_T\beta_T m_T \left.\frac{d}{dZ}\log\!\big(L_T(Z)/m_T\big)\right|_{Z=0}.
 \tag{3}
\]
The same independence proof applies to the 48 algebraic numbers \(g(X_T)\). In fact \(r_\delta=\delta x\). The nontrivial Fourier multipliers now become \(28-\sum_c\chi(c)^{\pm1}+2\chi(\delta)^{\pm1}\), of modulus at least 20. At 17 the scale for \(g\) is \(a^{24}\), the leading term on \(E_1\) is \(x^{12}\), and each valuation is \(24/6-12/144=47/12\). In particular \(\sum_T\beta_T g(X_T)\log_p g(X_T)\ne0\) at every sufficiently large prime. This is a second nonzero comparison scalar using the actual mass at each point. Formula (3) retains the derivatives of their actual Mellin series.

## 3. An exact first-digit comparison at the previously studied prime

Take \(p=13873,\ \pi=1+68\delta\). Work in \(A=(\mathbf Z/p^2)[X]/(D)\). With \(\ell=\log_p/\log_p(1+p)\), compute
\[
 Y=\frac{s(X)^{p-1}-1}{p(p-1)}\pmod p
 \quad\text{using the degree-47 representative before division by }p.
\]
All 48 marks are fixed by Frobenius, and \(s\) is a unit at them, so the division is valid in \(A\). On each lift, \(Y(X_T)=\ell(s(T))\bmod p\). Thus \(3\mathcal U_p/\log_p(1+p)\bmod p\) is \([X^{47}](X^{42}Y\bmod D)\). This accounts for the Teichmüller lift of every root via its exact defining polynomial.

For reproduction, compute the normalized division polynomials \(u_n=\psi_n\) for odd \(n\) and \(u_n=\psi_n/(2y)\) for even \(n\). Start with \(0,1,1,3x^4+12Bx,2(x^6+20Bx^3-8B^2)\). For \(n=2m\) use \(u_m(u_{m+2}u_{m-1}^2-u_{m-2}u_{m+1}^2)\). For \(n=2m+1\) use \(u_{m+2}u_m^3-u_{m-1}u_{m+1}^3\), multiplying the first term by \(16(x^3+B)^2\) for even \(m\) and the second for odd \(m\). Set \(D(x^3)=u_{17}/17\), then power the displayed \(s(X)=X^2[(X+B)(X-8B)(X^2-4BX/7+16B^2/7)]^3\) by repeated squaring modulo \(D,p^2\).

Executing the integer calculation gives the first three coefficients of \(Y\) as \(6766,7518,6890\). The top-coefficient method and a separate direct sum over all 48 distinct roots modulo \(p\) both give \(12310\). Therefore \(\mathcal U_p/\log_p(1+p)=13352\bmod p\). By the [independent coefficient calculation](2026-12-07-fourier-multipliers-on-the-complement-of-the-six-original-cones.md), \(I_{\rm gen}=7238\bmod p\), so (1) equals \(-504(7238)/34=13484\bmod p\). The ratio in this normalization is \(2557\bmod p\).

For (3), the substitution of \(\ell(m_T)\) for each logarithmic derivative, with \(\log_p p=0\) when extending \(\ell\), gives the candidate
\[
 -(1-1/\bar\pi)\sum_T\beta_T g(X_T)\ell(g(X_T)).
\]
The common logarithm of \(-84(1-1/\bar\pi)\) cancels. Replacing \(Y\) by the reduction of \(g(X)(g(X)^{p-1}-1)/(p(p-1))\) gives the sum \(10913\) by each of the two integer methods, and \(\bar\pi=2\bmod p\) gives the candidate \(1480\bmod p\). The original \(J=603\bmod p\). Thus the derivative of the whole Mellin family at each mark contains additional information beyond its nonzero mass.

The exact equalities in (1), (1a), and (3) and the cross-prime nonvanishing of (2) leave a comparison of different inputs at the same marks. The normalization tested here already gives unequal first digits. A proof for the original \(G'_S(0)\) would need an independently specified arithmetic comparison with its full depth or an independent nonvanishing result for its first digit.

### Primary sources

- K. Kato, *\(p\)-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), §§15.4–15.5, especially (15.5.1). [Paper](https://www.numdam.org/item/AST_2004__295__117_0/)
- A. Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967), 121–124, Theorem 1. [Paper](https://doi.org/10.1112/S0025579300003703)

- K. Bannai, H. Furusho, and S. Kobayashi, *\(p\)-adic Eisenstein–Kronecker series for CM elliptic curves and the Kronecker limit formulas*, Theorem 1.2 and Definition 5.1. [Paper](https://arxiv.org/pdf/0807.4007)
