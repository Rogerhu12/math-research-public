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
