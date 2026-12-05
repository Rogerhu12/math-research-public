# R22 supplement. The first connected shell and full outer residue of the original germs

**Proved intermediate identities.** This supplements [R22, (1)–(9)](R22-fixed-four-variable-coefficients-of-the-complete-original-ordinary-digits.md), commit 06c9a218e7ccad9d910c05da45548ca917593e87, and retains the original divisor and usual-primary comparison of R8. We fix an ordering of the slots that R22 left free for its diagonal. We first read the exact original finite-depth condition on a one-variable slice and then compute the weighted residue of the entire four-variable germ with the other three variables free.

## The simple residues of the three-zero slice

Number the fourth slot in R22 (4) as the outer variable of \(\mathfrak T(\mathfrak T q),\mathfrak S({\bf M})\), and \(\mathfrak V_3({\bf C})\), respectively. For either \(d\) and each old branch \(\sigma\), put \(S_{d,\sigma}(t)={\bf D}_{d,\sigma}(0,0,0,t)\). Take the actual first connected torsion points \(T_a=[a]\iota(\zeta_p-1)\) of [R8, (1)–(4)](R8-original-single-first-division-unit.md) in the same unramified embedding with \(p=\pi\bar\pi\). The simple Laurent residue \(R_{d,a}=\operatorname{Res}_{t=t(T_a)} S_{d,\sigma}(t)dt\) satisfies
\[
 R_{d,a}=-\frac1{16}\sum_{\epsilon\in\mu_4}
                  \epsilon^{-1}\log_p R_d([\epsilon]T_a),\qquad
 v_p(R_{d,a})=\frac5{p-1}.                                           \tag{10}
\]
The valuation holds outside a fixed finite set and applies to every \(a\ne0\). It is independent of the chosen old branch. The complete inverse-character sum of these residues tests the original depth:
\[
 v_p(c_p(d))\ge4
 \quad\Longleftrightarrow\quad
 v_p\!\left(\sum_{a\ne0}\omega(a)^{-1}R_{d,a}\right)
                  \ge4+\frac1{p-1}.                                  \tag{11}
\]
R8 also proves this projected sum is nonzero for each allowed prime. For these two rank-two curves, the strict reverse inequality gives finite usual primary group by CLS and R8. Usual primary infinitude implies the displayed deep condition; the condition's sufficiency for infinitude and the frequency of its failure are open.

For the proof, \(\mathfrak Tq(Q;0)=0,\ {\bf w}(Q;0)=0,\ {\bf a}(0)={\bf b}(0)=1\), so on the three-slot zero section the double-\(\mathfrak T\) term is zero and \({\bf M}=u/2\). The full remaining \(\mathfrak V_3({\bf C}_0)\) term is retained in the slice but is analytic on the entire formal unit disk: \(q,u\) have good integral expansions around every old mark, every translation stays in this same residue disk, and \(Z^2 Z'\) is analytic. Integration in characteristic zero preserves analyticity on the open formal unit disk. The unit \(\omega/dt=Z'\) does not vanish there. At \(T_a\) the local parameter \(z=Z(t)\) vanishes, and \(H(t)dt=(x(P(t))-z^{-2})dz\). The residue of \(H I^3 A_3(u/2)\,dt\) is therefore \(-I^2 A_3(u/2)(T_a)\).

Since \(D^2\log x=2u\), double integration at the base point \(Q\) gives
\[
 I^2 A_3(u/2)(Q;t)=\frac1{16}\sum_{\epsilon\in\mu_4}
  \epsilon^{-1}\log_p\!\left(\frac{x(Q+[\epsilon]P(t))}{x(Q)}\right)
                                 -\frac{q(Q)}2 Z(t).
\]
These ratios reduce to one on the entire disk. The product of the marked ratios, with their true exponents \(\gamma_Q\), equals \(R_d([\epsilon]P(t))\): its invariant logarithmic derivative before composition by \([\epsilon]\) is \(2\sum_Q\gamma_Q q(Q+P)=f_d(P)\), and its value at the origin is one. Since \(Z(T_a)=0\) this proves the first assertion in (10).

To see its exact size, \(t([\epsilon]T_a)=\epsilon t(T_a)\) and \(v_p(t(T_a))=1/(p-1)\). Averaging in (10) keeps precisely exponents \(j\equiv1\bmod4\) of \(\log R_d(t)\). The linear coefficient is zero by the old central identity. The coefficient of degree five is \(D^4 f_d(O)/5!\), since \(Z(t)=t+O(t^5)\) and the cubic term has no contribution to degree five. It is a fixed nonzero algebraic number by R6 (1) at exponent five, hence a unit outside finitely many places. On the other hand \(R_d(t)-1\in t^3\mathcal O[[t]]\) at all good primes by R8. The coefficient of \(t^j\) in its formal logarithm has valuation at least \(-\lfloor\log_p(j/3)\rfloor\) for \(j\ge3\). For \(5<j<3p\) its contribution at \(T_a\) has valuation \(>5/(p-1)\), and for \(j\ge3p\) one has \(j-(p-1)\lfloor\log_p(j/3)\rfloor>5\). Thus the fifth coefficient alone supplies the leading valuation in every residue.

Finally reindex \([\epsilon]T_a=T_{\epsilon a}\) in the true formal CM embedding. Then \(-4\sum_a\omega(a)^{-1}R_{d,a}=\sum_a\omega(a)^{-1}\log_p R_d(T_a)\). R8 (3),(4) identify the latter with \(p\Omega_1 M(-1)/g\), \(v_p(g)=(p-2)/(p-1)\), and identify the depth \(\ge4\) of \(M(-1)\) with CLS fourth divisibility. This proves (11). The open formal disk before the first connected shell has no nonidentity logarithm zero, by R8's integral multiplicative formal coordinate. Thus the Taylor expansion of this one-variable slice has exact \(p\)-adic radius \(p^{-1/(p-1)}\) at every remaining ordinary prime. This radius and the individual residues do not determine the valuation of their selected sum.

## The other three variables left free

For the same good prime and actual old action \(\sigma\), let \(a_i=Z'(t_i), b_i=(1-t_i)^{-1}, z_i=Z(t_i)\), \(V=P(t_2)\), and write
\[
 {\cal S}_{d,p}(t_1,t_2,t_3)
   =\sum_{a\ne0}\omega(a)^{-1}\operatorname{Res}_{t_4=t(T_a)}
                             {\bf D}_{d,\sigma}(t_1,t_2,t_3,t_4)\,dt_4 .
\]
The other three slots are independent formal variables. The following formulas hold coefficientwise there. Equivalently they hold on sufficiently small polydisks away from their removable polar presentations.

Use primitives on the formal disk, normalized at its origin, and put
\[
 F_1(P)=\log_p R_d(P),\qquad F_2(P)=\int_O^P F_1\,\omega,\qquad
 B_j(P)=\sum_{a\ne0}\omega(a)^{-1}F_j(P+T_a)\quad(j=1,2).
\]
Define the fixed old rational function
\[
 H_{d,\sigma}(P)=\sum_{Q=P_b}\gamma_b q(\sigma Q)\,q(Q+P)^2,\qquad
 \widetilde H(P)=\sum_{a\ne0}\omega(a)^{-1}
                         (I^2 H_{d,\sigma})(P+T_a).
\]
Here \(I^2\) denotes the two invariant integrations in the base variable on its formal disk. Different affine choices of primitive give the same projection at fixed \(P\), since \(Z(P+T_a)=Z(P)\) and the character is nontrivial. Use \(\mathfrak T\) from R22 (1), acting on the \(P\)-variable of \(B_1\). The complete outer residue is
\[
\begin{split}
 4{\cal S}_{d,p}
  = a_1a_2\Big\{&
    (\mathfrak T B_1)(O;t_3)-a_3 B_1(O)\\
    &+z_2\big[
        a_3\{q(V)^2B_2(O)-u(V)B_2(V)-q(V)B_1(V)\}
                    -2b_3\widetilde H(V)\big]\Big\}.                 \tag{12}
\end{split}
\]
At \(V=O\) use the regular extension of the complete bracket from the original sums. All Frobenius branches are retained. The endpoint \(\mathfrak V_3({\bf C})\) is analytic in slot four, including when its other three slots remain formal, so its outer residue is zero. It still contributes to R22's complete diagonal.

For (12), if \(D A=g\) on the relevant disk then the inverse-character residue of \(\mathfrak T g\,dt_4\) equals \(-\sum_a\omega(a)^{-1} A(Q+T_a)\). Indeed the residue is \(-I A_0g(T_a)\); the linear normalization at \(Q\) vanishes because \(Z(T_a)=0\), and reindexing \([\epsilon]T_a=T_{\epsilon a}\) cancels the \(\epsilon^{-1}\) from the first primitive. Likewise for \(D^2A=g\), the inverse-character residue of \(\mathfrak S g\,dt_4\) is \(-\sum_a\omega(a)^{-1} A(Q+T_a)\). In this case the sector weight and two integrations give \(\epsilon^{-3-2}=\epsilon^{-1}\), while the constant and linear choices of primitive disappear. These identities also apply with the older slots as independent parameters.

In the first term of R22 (4) a primitive with respect to \(Q\) commutes with \(\mathfrak T\) in slot three up to a \(Q\)-independent constant. Since \(D\log x=2q\), the signed sum of the resulting logarithms is \(F_1/2\) up to constants. This gives \(a_1a_2(\mathfrak T B_1)(O;t_3)/4\). The term \(a_1a_2a_3u/2\) of \({\bf M}\) gives \(-a_1a_2a_3 B_1(O)/4\), as in the slice calculation. The remaining term of \({\bf M}\) contributes the weighted double primitives of the two fixed functions in the variable \(S\),
\[
 \sum_Q\gamma_Q\,q(Q+S+V)^2 q(Q+S),\qquad H_{d,\sigma}(S+V),
\]
with common prefactor \(a_1z_2a_2/2\) and respective factors \(a_3,-b_3\). The elliptic identity
\[
 q(Z+V)^2q(Z)=q(V)^2q(Z)-u(V)q(Z+V)-q(V)u(Z+V)                    \tag{13}
\]
shows that the first of these functions is
\(\big(q(V)^2 f_d(S)-u(V)f_d(S+V)-q(V)D f_d(S+V)\big)/2\).
This proves (12). For (13), the simple poles at \(O,T_0\) have residues \(-q(V)^2,+q(V)^2\), with \(T_0=(0,0)\). At \(-V\) the double and simple coefficients are \(-q(V),u(V)\). Those at \(T_0-V\) have opposite signs. The displayed right hand side has every one of these principal parts, and the difference is a constant changing sign under \(Z\mapsto Z+T_0\).

For a formula at every branch solely in terms of the original \(f_d\) and the fixed curve, choose a nonzero Gaussian integer \(\beta_\sigma\) giving the old Frobenius action on the full fixed tame group, with \(\beta_\sigma\) prime to its odd conductor and to \(1+i\). Here this symbol denotes an endomorphism, not the real period of R6. The relevant residue classes are finite and can be represented once for all. Then
\[
 2H_{d,\sigma}(V)=\beta_\sigma^{-1}
    \sum_{U\in E[\beta_\sigma]} f_d(-U)q(V+U)^2
                        -D\!\left(q([\beta_\sigma]V) f_d(V)\right).    \tag{14}
\]
Indeed before the old signed summation the right partial fraction is
\[
\begin{split}
 q([\beta_\sigma]Q)q(Q+V)^2={}&
     \beta_\sigma^{-1}\sum_{U\in E[\beta_\sigma]}
                             q(V+U)^2 q(Q-U)\\
     &-\beta_\sigma u([\beta_\sigma]V)q(Q+V)
                    -q([\beta_\sigma]V)u(Q+V).
\end{split}
\]
The poles at \(Q=U,U+T_0\) have the indicated coefficients by the tangent \(\beta_\sigma\) and \([\beta_\sigma]T_0=T_0\). The double and simple terms at \(Q=-V,T_0-V\) are as in (13) with the indicated chain-rule factor. The constant difference vanishes by the same anti-invariance. The old normalization \(2\sum_Q\gamma_Q q(Q+P)=f_d(P)\) gives (14). The auxiliary kernel points have orders prime to the old conductor, so these fixed \(f_d(-U)\) are regular. On the old-split branch take \(\beta_\sigma=1\), where \(f_d(O)=0\) and \(2H_{d,1}=-D(q f_d)\). This branch exists independently of any auxiliary sieve. Formula (14) is also available on the other branches.

These identities compute the character projection as an analytic function in the remaining slots, including its value from (10) at their common origin. Condition (11) controls this last value. A uniform lower bound on its failure for either curve does not follow from (12). In particular, (11) does not assert a coefficientwise depth bound for this three-variable function or for its shifted primitives.

## Both genuine polar slots and the second negative moment

Keep the fourth-slot choice above, assigning the remaining \(\mathfrak T\) in the first summand of R22 (4) to slot three, \({\bf w}\) in \({\bf M}\) to slot two and \({\bf e}\) to slot three. The three remaining slots of \({\bf C}\) can be ordered arbitrarily since its slot-four contribution is analytic. On the full four-variable germ, sum the residues in slots three and four over all first connected points with weight \(\chi=\omega^{-1}\) in both slots. Denote the result, a function of \(t_1,t_2\), by \({\cal S}^{(2)}_{d,p}\). With \(F_2\) as above,
\[
 {\cal S}^{(2)}_{d,p}
   =-\frac{a_1a_2}4 J(\chi,\chi)
      \sum_{c\ne0}\omega(c)^{-2}F_2(T_c),\qquad
 J(\chi,\chi)=\sum_{x\ne0,1}\chi(x)\chi(1-x).                         \tag{15}
\]
Indeed every \(t_3\) factor in (12) is regular at this shell except \(\mathfrak T B_1\), since \(a_3=Z'(t_3)\) and \(b_3=1/(1-t_3)\) are analytic there. Its weighted residues are \(-\sum_b\chi(b)B_2(T_b)\) by the primitive identity already proved. Now \(T_a+T_b=T_{a+b}\) and \(F_2(O)=0\). At \(a+b=c\ne0\), make the substitution \(a=cx\) to obtain exactly \(J(\chi,\chi)\chi^2(c)\). The same calculation works for exponents \(j_1,j_2\equiv-1\bmod4\) replacing the two inverse characters, with Jacobi factor \(J(\omega^{j_1},\omega^{j_2})\) and character \(\omega^{j_1+j_2}\) in the last sum. For a fixed product character these give related readings of the same Fourier component.

For the exact scalar interpretation, take the original unit measure restriction \(\mathbf1_\times\mu_d\), the formal isomorphism \(\iota\), the period \(\Omega_1\), and \(M(s)\) of [R8](R8-original-single-first-division-unit.md). For \(k=1,2\) put \(g_k=\sum_{b\ne0}\omega(b)^k\zeta_p^{-b}\). The R8 argument with \(k\) primitives gives
\[
 M(-k)=\frac{g_k}{p\Omega_1^k}
         \sum_{a\ne0}\omega(a)^{-k}F_k(T_a).                          \tag{16}
\]
In detail, in the coordinate \(X\) of \(\widehat{\mathbf G}_m\) write \(\mathcal D=(1+X)d/dX\) and project by \(p^{-1}\sum_t\zeta_p^{-bt}\) times translation by \(\zeta_p^t\). On \(b\ne0\), the two analytic functions formed from this projection of \(F_k\) and \(\Omega_1^k\) times the Amice transform of \(\mathbf1_{b+p\mathbf Z_p}x^{-k}\mu_d\) have the same \(\mathcal D^k\). Their difference is a polynomial in \(\log(1+X)\) of degree \(<k\), by formal integration at zero and analytic continuation on this disk. That polynomial is invariant under torsion translation, whereas the two functions transform by the nontrivial character \(\zeta_p^b\), so the difference vanishes. Evaluate at zero and sum with weights \(\omega(b)^k\) to obtain (16).

For completeness \(v_p(g_k)=1-k/(p-1)\) for \(k=1,2\). Expand each \(\zeta_p^{-b}=(1+\varpi)^{[-b]_p}\). Through order \(p-2-k\) the sums of the relevant polynomial times \(b^k\) vanish modulo \(p\), while in degree \(p-1-k\) the leading coefficient times the sum of \(b^{p-1}\) is nonzero. Earlier terms divisible by \(p\) have strictly greater \(\varpi\)-order than this leading term. This also gives \(v_p(J(\chi,\chi))=0\): multiply the Gauss sums with inverse exponents and group terms by their sum to obtain \(J(\chi,\chi)=G(\chi)^2/G(\chi^2)\) for one fixed nontrivial additive character. The same expansion gives \(v_pG(\chi)=1/(p-1)\), \(v_pG(\chi^2)=2/(p-1)\).

Under the bad condition in (11), R8 gives \(M(-1)\in p^4\mathcal O\) and \(M(s)=T_s^2H_0(T_s)\) with \(T_s=(1+p)^s-1\), \(H_0\in\mathcal O[[Y]]\). Therefore \(H_0(T_{-1})\in p^2\mathcal O\), hence \(H_0(T_{-2})\in p\mathcal O\) and \(M(-2)\in p^3\mathcal O\). Equations (15)–(16) imply
\[
 v_p\bigl({\cal S}^{(2)}_{d,p}(0,0)\bigr)
                        \ge 3+\frac2{p-1}.                          \tag{17}
\]
The factor \(a_1a_2\) in (15) specifies the full remaining dependence. Thus a smaller valuation in (17) suffices for the usual-primary finiteness conclusion.

For the original usual \(\Sha(E_d/\mathbf Q)[p^\infty]\) itself to be infinite there is a stronger necessary inequality. From [CLS, arXiv:0901.3832v1](https://arxiv.org/pdf/0901.3832v1), (31)–(32), (37) and the parity argument in the proof of Theorem 2.2 (PDF pp. 8–10), the Selmer corank \(s_{\mathfrak p}=2+t_{\mathfrak p}\) is at least four. [R6](R6-first-division-moment-formula.md)'s integral comparison then gives \(\mathcal M(Y)\in Y^4\mathcal O[[Y]]\). Explicitly, at \(n_k=1+(p-1)p^k\) the same interpolation argument as in R6 bounds the original moment by \(4(k+1)\). If the first nonzero coefficient of \(\mathcal M\) had degree \(r<4\), evaluation at the corresponding parameters of valuation \(k+1\) would instead have valuation \(r(k+1)+O(1)\) for large \(k\), a contradiction. In particular \(M(-2)\in p^4\mathcal O\), so
\[
 \Sha(E_d/\mathbf Q)[p^\infty]\ \mathrm{infinite}
 \quad\Longrightarrow\quad
 v_p\bigl({\cal S}^{(2)}_{d,p}(0,0)\bigr)
                        \ge 4+\frac2{p-1}.                          \tag{18}
\]
This uses the same usual local conditions throughout. The two shell bounds (17) and (18) have different hypotheses.

These two negative moments give no third independent fourth-order reading beyond the two positive moments of [#84 R28](../../Astra-ShaPair-93e06dda-20261205/results/R28-two-fixed-kernels-for-the-full-original-ordinary-fourth-digit.md), commit 7fc40e2c32c3b7c262827522e3985ff0ec7d6403. Indeed the original first two central moments vanish, and, writing \(a=\frac12\int\log_p(x)^2\,d\mu_d\), \(b=\frac16\int\log_p(x)^3\,d\mu_d\), we have \(M(s)\equiv s^2a+s^3b\bmod p^4\) for the four fixed integers \(s=\pm1,\pm2\). Hence
\[
 \begin{pmatrix}M(-1)\\M(-2)\end{pmatrix}
 \equiv
 \begin{pmatrix}3&-1/2\\16&-3\end{pmatrix}
 \begin{pmatrix}M(1)\\M(2)\end{pmatrix}\pmod{p^4}.
\]
The matrix has determinant \(-1\) and square equal to the identity. Nonzero individual shell residues do not prove that either complete negative moment has a small valuation; this supplement does not prove \(M(-2)\ne0\).

## A differential equation cannot remove the actual poles

The pole in (10) also shows that the characteristic-zero series of the three-zero slice is not D-finite over its number field \(K\). Suppose
\(\sum_{j=0}^r a_j(t)S_{d,\sigma}^{(j)}(t)=0\), with \(a_j\in K[t]\) and \(a_r\ne0\). Choose a sufficiently large good ordinary \(p\) and a place of \(K\) above the designated Gaussian place. Outside a fixed finite set all coefficients of \(a_r\) are integral there and its lowest nonzero coefficient is a unit. Thus \(a_r(s)\ne0\) at every nonzero \(s\) with \(|s|_p<1\), because its lowest-degree term strictly dominates.

The slice formula preceding (10) extends \(S_{d,\sigma}\) meromorphically to \(|t|_p<1\): the integrated factors and \(Z'\) are analytic there, and the only possible denominator away from the removable center comes from \(Z^2\). Clearing a power of \(Z\) extends the assumed differential identity throughout this disk by the identity theorem. Take \(s=t(T_a)\). By (10) the slice has a genuine pole of some order \(e\ge1\) at \(s\). In its Laurent expansion the summand \(a_rS_{d,\sigma}^{(r)}\) has pole order \(e+r\), strictly larger than every order in the other summands. Its leading coefficient is nonzero in characteristic zero, including when \(r=0\). This contradicts the identity.

Taking a zero section preserves D-finiteness, so the displayed full four-variable germ is not multivariate D-finite either. This argument makes no assertion about the D-finiteness of its complete univariate diagonal. In particular it does not turn the pole statement into the required nonvanishing at infinitely many study primes.
