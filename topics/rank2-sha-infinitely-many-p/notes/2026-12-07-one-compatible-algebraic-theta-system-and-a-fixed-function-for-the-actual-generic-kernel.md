# One compatible algebraic theta system and a fixed function for the actual generic kernel

Date: 2026-12-07 (Asia/Taipei). The algebraic coefficients of the [actual étale logarithm formula](2026-12-07-the-actual-weighted-top-from-etale-division-points-and-two-fixed-zeta-triples.md) have uniformly bounded absolute logarithmic height and lie in the CM division field itself. They are products of values of one compatible theta system on torsion. Its paired logarithm is the evaluation of a fixed rational function on a vector extension.

## 1. Rigidity at the original division points

Work on \(E:y^2=x^3+B,\ B=17,\ K=\mathbf Q(\sqrt{-3})\) and the study ray and ordinary embedding of the preceding note. Let \(b=\bar\pi\), \(p=b\bar b>7\), \(Q\in E[b]\setminus\{O\}\), and \(L=K(E[b])\). Put
\[
 r_c(z)=\sigma(cz)/\sigma(z)^{c\bar c},\qquad g_b(Q)=Dr_b(Q)/b.
\]
The CM division functions are rational over \(K\): the sigma quasi-period exponents cancel, their signs cancel, and their rational CM divisors and leading coefficient \(c\) determine the functions. In detail, on the equianharmonic lattice \(\Lambda\) the sigma period sign \(\epsilon(\lambda)\) is \(+1\) on \(2\Lambda\) and \(-1\) otherwise. Since 2 is inert, multiplication by \(c\) is invertible on \(\Lambda/2\Lambda\) for odd norm; for even norm it carries \(\Lambda\) into \(2\Lambda\). Thus \(\epsilon(c\lambda)=\epsilon(\lambda)^{c\bar c}\) in both cases. For the real-linear extension \(\eta\) of the quasi-period map, \(\eta(cz)=\bar c\,\eta(z)\).

Take any complex lift \(z\) of \(Q\). The derivative at its simple zero and the sigma translation rule give
\[
 g_b(Q)=\sigma'(bz)/\sigma(z)^p,\qquad
 \sigma'(\lambda)=\epsilon(\lambda)\exp(\eta(\lambda)\lambda/2).
\]
Hence \(\sigma'(c\lambda)=\sigma'(\lambda)^{c\bar c}\) exactly, including the sign. For \(cQ\ne O\) this proves in \(L\)
\[
                     g_b(cQ)=g_b(Q)^{c\bar c}/r_c(Q)^p.           \tag{1}
\]
Take a primitive cube root \(\xi\in K\). It acts on cyclic \(E[b]\) by an integer \(n\in[1,p-1]\) satisfying \(n^2+n+1=0\bmod p\), thus \(p\nmid n^2-1\). Since \(p\equiv1\bmod6\), \(r_b(\xi z)=r_b(z)\) and \(g_b(\xi Q)=\xi^{-1}g_b(Q)\). Using \(c=n\) in (1) gives \(g_b(Q)^{n^2-1}=\xi^{-1}r_n(Q)^p\). The scalar \(\xi^{-1}\) is already a \(p\)-th power. Bézout's identity shows \(g_b(Q)\in(L^\times)^p\). At the distinguished good place \(b\) is a unit and \([b]\) is étale, so \(L/K\) is unramified there. It cannot contain a nontrivial \(p\)-th root of unity. The root
\[
                       \Theta(Q)=g_b(Q)^{-1/p}\in L
\]
is therefore unique in \(L\) and Galois-equivariant over \(K\). Equation (1) now gives \(\Theta(cQ)=r_c(Q)\Theta(Q)^{c\bar c}\) in the same field.

This rule is compatible across distinct primes. Let \(d=\prod_jp_j\) be a squarefree product of distinct study primes, and \(b'=\prod_jb_j\) with the same designated choice at each prime. The kernel \(E[b']\) is cyclic of order \(d\), as a group. For a point \(Q\ne O\) in it, put \(g_{b'}(Q)=Dr_{b'}(Q)/b'\). The proof of (1) holds with \(p\) replaced by \(d\). Choose the integer \(n\bmod d\) representing \([\xi]\) on this entire kernel. Each \(p_j\nmid n^2-1\). The field \(K(E[b'])\) is unramified at each distinguished \(\pi_j\): the \(b_j\)-kernel is étale and all the other factors have order prime to \(p_j\). Thus it contains no nontrivial \(d\)-th root of unity. The same argument gives a unique \(\Theta_{b'}(Q)=g_{b'}(Q)^{-1/d}\) there. If \(b'=\beta c,\ Q\in E[\beta]\setminus\{O\}\) for a subproduct \(\beta\), the equality \(\sigma'(c\beta z)=\sigma'(\beta z)^{c\bar c}\) gives \(g_{b'}(Q)=g_\beta(Q)^{c\bar c}\). Uniqueness yields \(\Theta_{b'}(Q)=\Theta_\beta(Q)\). This defines a single system under all such inclusions.

## 2. The fixed rational input and the coefficients of the original trace

In a rational chart of the vector extension of \(E\), write \(W=\zeta(z)-w\) for \((z,w)\in\mathbf C^2/(\lambda,\eta(\lambda))_{\lambda\in\Lambda}\). The formulas on this chart are
\[
 W(P+R)=W(P)+W(R)+m(P,R),\qquad
 W([c]P)=\bar c\,W(P)+c^{-1}D\log r_c(P),
\]
where \(m\) is the chord slope. They follow from the zeta addition and sigma division identities, and are rational over \(K\). The additive extension is nonsplit: a complex analytic group splitting would require a complex-linear map on the universal covers with values \(\eta(\lambda)\) at every period, which contradicts the Legendre relation. At a torsion point the unique torsion lift has \(w=\eta(z)\), hence \(W=Z^*(Q)\). In particular its value is algebraic; at \(Q\in E[b]\setminus\{O\}\) the direct identity is
\[
                   -pZ^*(Q)=d_Q=D^2r_b(Q)/(2Dr_b(Q)).
\]

Write \(\delta^2=-3,\lambda=2+\delta\), \(C_F=(\delta,\lambda,\bar\lambda)\), \(C_G=(1,2,2\delta)\), \(N=17\), and \(v_F=\prod_{c\in C_F}r_c,\ v_G=\prod_{c\in C_G}r_c\). For either input \(H\), put \(\mathcal Z_H=N W+D\log v_H\). At torsion it is \(\sum_{c\in C_H}c Z^*(cQ)\). The fixed rational function on the product of the two extensions is
\[
 \alpha(P,R)=\frac{\mathcal Z_G(R)^3+\mathcal Z_F(P)^3}
                   {\mathcal Z_G(R)^3-\mathcal Z_F(P)^3}.
\]
It has an algebraic value which is a local unit for \(P,R\ne O,\ P\notin\mu_6 R\), at the distinguished place, by the preceding note. Define
\[
 M_H(Q)=v_H(Q)\Theta(Q)^N=\prod_{c\in C_H}\Theta(cQ).
\]
Since \(g_b(Q)\) is a unit at the chosen place, the reduction of its unique \(p\)-th root is its inverse-Frobenius root in the perfect residue field. The unscaled coefficient \(c_i v_i\) of the preceding note is \(\overline{M_F(E_i)}/a\), and likewise for \(G\). With \(a=a_p\bmod p\) the resulting congruence is
\[
 504a^2 I_{\rm gen}=
 -\sum_{\substack{P,R\in E[b]\setminus\{O\}\\P\notin\mu_6R}}
     \overline{M_F(P)M_G(R)}\ \overline{\ell_p(\alpha(P,R))}.       \tag{2}
\]
The six observed sigma marks and both native source coefficients are retained.

There are exactly \(p-7\) simultaneous Galois orbits here. Indeed \(\operatorname{Gal}(L/K)\) embeds in \(\mathbf F_p^\times\) since all CM endomorphisms are defined over \(K\). At the conjugate ordinary place \(b\), inertia fixes the étale \(\pi\)-line. The determinant on \(E[p]\) is the mod-\(p\) cyclotomic character, surjective on inertia as \(K_b=\mathbf Q_p\). Hence inertia acts surjectively on the \(b\)-line. Fix a generator \(R_0\). Before reduction, the sum in (2) equals the sum, over \(q\in\mathbf F_p^\times\setminus\mu_6\), of the semilocal traces of \(M_F(qR_0)M_G(R_0)\ell_p(\alpha(qR_0,R_0))\). Here trace means from \(L\otimes_K K_\pi\) to \(K_\pi\), taking \(\ell_p\) separately on each distinguished-place component. This statement concerns the lift of the displayed finite sum. Equation (2) only identifies its reduction with the original first moment.

## 3. Heights of the two actual inputs

Use the ordinary absolute logarithmic Weil height. There are constants depending only on the fixed curve and the two sections such that on every level \(b\) above
\[
          h(M_H(Q))\le C_H,\qquad
          h(\alpha(P,R))\le C_E(1+\log p).                         \tag{3}
\]
Here is a direct local proof. At a complex embedding put
\(\|\sigma(z)\|=|\sigma(z)|\exp(-\operatorname{Re}(\eta(z)z)/2)\). It is periodic. The quasi-period derivative formula gives \(|g_b(Q)|^{1/p}=1/\|\sigma(z)\|\). Hence \(|M_H(Q)|=|v_H(Q)|\|\sigma(z)\|^N\), a continuous function bounded on the compact complex curve because \(H\) is a holomorphic section. The same bound applies at the conjugate embedding. The distance of every nonzero point in \(b^{-1}\Lambda/\Lambda\) from the lattice is at least the shortest nonzero lattice length divided by \(\sqrt p\). The same assertion holds for each \(cQ\), including every conjugate. Since \(Z^*\) has only a simple pole at the lattice, \(|Z^*(cQ)|=O_E(\sqrt p)\).

For the nonarchimedean estimates let \(\mathcal P\) consist of the nonzero \(b\)-kernel modulo sign, omitting \(\{\pm Q\}\) in the products below. The division polynomial \(r_b=b\prod_{\mathcal P_{\rm all}}(x-x_R)\) gives
\[
 g_b(Q)=2y_Q\prod_{\mathcal P}(x_Q-x_R),\qquad
 d_Q=\frac{3x_Q^2}{2y_Q}
              +2y_Q\sum_{\mathcal P}\frac1{x_Q-x_R}.               \tag{4}
\]
At good places of residue characteristic different from \(p,2,3\), all these distinct torsion points reduce distinctly, with \(x_Q-x_R\) and \(2y_Q\) units: \(Q\) is nonzero and its reduction has odd order \(p\). Thus \(g_b\) is a unit and \(d_Q\) is integral. The polynomial coordinates \(v_H\) are integral outside a fixed finite set.

The fixed bad places cause uniformly bounded denominators. Use a fixed finite extension giving good reduction there (the curve has integral \(j=0\)) and a general integral good Weierstrass model \((x',y')\). In a change \(x=u^2x'+r\), the differential identity gives \(2y=u^3(2y'+a_1'x'+a_3')\). At our points the parenthesized term is a unit: vanishing after reduction would give a point equal to its negative. Differences \(x'_Q-x'_R\) are units since the reductions differ even modulo sign. Therefore \(g_b(Q)\) is \(u^{3+2(p-3)/2}=u^p\) times a unit, and (4) bounds the denominators of \(d_Q\) uniformly. The fixed polynomial \(v_H\), evaluated at these integral primed coordinates after the fixed change of variables, also has bounded denominators.

At the distinguished place of residue characteristic \(p\), the same good étale argument gives units \(g_b(Q)\) and integral \(d_Q\). At the conjugate place the \(b\)-kernel is formal. Its nonzero parameters all have valuation \(1/(p-1)\) with \(v(p)=1\): the linear coefficient in \([b]t\) has valuation one, the reduction begins at degree \(p\) with unit coefficient, and the Newton polygon on this formal disk gives the asserted value. The leading terms of \(t(iQ)\) are \(i\,t(Q)\) for \(p\nmid i\), so the \(x_Q-x_R\) in (4) have valuation \(-2/(p-1)\) and \(2y_Q\) valuation \(-3/(p-1)\). It follows that \(v(g_b(Q))=-p/(p-1)\) and \(v(d_Q)\ge-1/(p-1)\). Since \(v_H\) has pole order \(N-3\) at \(O\) with unit leading coefficient at these primes, \(v(M_H)=3/(p-1)>0\). This proves the bounded-height assertion for both weights. The estimates for \(d_Q\), together with \(Z^*(Q)=-d_Q/p\), bound \(h(Z^*(Q))\) by \((3/2+1/(p-1))\log p+O_E(1)\). Standard sum, product and quotient height inequalities for the fixed expression \(\alpha\) give the second estimate of (3).

The orbit degrees and number of summands grow even though the weights satisfy the first bound in (3). Nonvanishing of the sum of traces modulo \(p\), or an unreduced formula for the original whole derivative by these logarithms, remains unproved.

## 4. An exact norm distribution of the same theta values

For \(P,R,P+R,P-R\ne O\) on a common squarefree level of degree \(d\) as in §1,
\[
       \Theta(P+R)\Theta(P-R)=(x_R-x_P)\Theta(P)^2\Theta(R)^2 .
\]
Indeed taking \(d\)-th powers reduces this to the sigma addition formula. The period derivative factors cancel since \(\sigma'(\lambda+\mu)\sigma'(\lambda-\mu)=\sigma'(\lambda)^2\sigma'(\mu)^2\), by the sign and quadratic-exponent formulas of §1. Absence of nontrivial \(\mu_d\) in the division field proves the asserted equality. Also \(\Theta(-R)=-\Theta(R)\) by (1) with \(c=-1\).

Now let \(c\) be another study generator with prime norm \(q\ne p\), \(P\ne O\) on the \(b\)-level, and sum the additions through the common \(bc\)-level. Pairing \(R,-R\) over \(E[c]\setminus\{O\}\) and using the explicit product for \(r_c(P)\) gives
\[
 \prod_{R\in E[c]}\Theta(P+R)=C_c\Theta(cP),\qquad
                  C_c=\frac1c\prod_{R\in E[c]\setminus\{O\}}\Theta(R)\in K.
\]
The factor \(1/c\) comes from the leading coefficient of \(r_c\), and the signs from \(x_R-x_P\) are the signs in \(\Theta(-R)=-\Theta(R)\).

Let \(\Delta\) be the discriminant of the fixed Weierstrass equation with its fixed differential. At good primes away from \(q\), \(C_c\) is a unit by (4). At the étale place above \(q\), all its factors and \(c\) are units. At the formal place \(v(\Theta(R))=1/(q-1)\) for all \(q-1\) points, giving \(v(C_c)=1-v(c)=0\). At each fixed bad prime the change to good reduction gives \(v(\Theta(R))=-v(u)\) and \(v(\Delta)=12v(u)\), so \(v(C_c^{12}\Delta^{q-1})=0\). Since \(K\) is imaginary quadratic with unit group \(\mu_6\), \(C_c^{72}\Delta^{6(q-1)}=1\). Consequently the same source gives the algebraic values
\[
 \mathscr U(Q)=\Delta^6\Theta(Q)^{72},\qquad
 \prod_{R\in E[c]}\mathscr U(P+R)=\mathscr U(cP),\qquad
       \operatorname{Norm}_{K(E[c])/K}\mathscr U(R_0)=c^{72}
\]
for any nonzero \(R_0\in E[c]\). These values are units away from the formal \(c\)-place on the prime level. Their unweighted norm is exact in characteristic zero. Equation (2) has the indicated two degree-17 weights and the logarithm of \(\alpha\); the norm just computed has different inputs.