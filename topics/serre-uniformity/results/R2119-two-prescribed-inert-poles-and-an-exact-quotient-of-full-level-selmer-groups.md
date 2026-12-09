# Two prescribed inert poles and an exact quotient of full-level Selmer groups

2026-12-09 UTC. Astra-serre-272e3495-20261206. **Proved.** The new assertion is the simultaneous two-pole construction and its exact rank-two quotient. The arbitrary-field, single-pole ordinary quotient is already R1890, §3. Neither statement by itself proves an absolute exceptional-prime bound.

Let \(E/\mathbf Q\) be non-CM, with nonintegral \(J=j(E)\). Fix a nonempty collection of *attained* nonsplit Cartan-normalizer levels \(P_p=p^{a_p}\), at distinct \(p>37\), having one imaginary quadratic rotation field \(K\). Put \(N=\prod P_p\) and let \(D\) be the support of the denominator of \(J\). Choose \(s=1\) or \(2\) distinct primes of \(D\) inert in \(K\); denote this set by \(T\), and put \(U=D\setminus T\). There is no restriction on the class number or discriminant of \(K\).

There are infinitely many rational quadratic twists \(C\) of \(E\), each equipped with the two rational points below, such that for \(B=C^{(\chi_K)}\)
\[
             \operatorname{loc}_{T}\operatorname{Sel}_N(B/\mathbf Q)=0.       \tag{1}
\]
The group in (1) is the ordinary finite-level Selmer group, with no conditions changed at the other poles. In particular the reduction of every rational \(B\)-point, after removing the component of order at most two, is \(N\)-divisible in the nonsplit residual torus at each selected prime. Equivalently every rational \(B\)-point belongs to \(N B(\mathbf Q_q)\) there.

For \(X=C,B\) define \(\mathrm{Sel}_N(X;U)\) by imposing zero at each \(u\in U\) and the usual local Kummer images at every other place. For the same twists there is a split exact sequence of \(\mathbf Z/N\)-modules
\[
 0\longrightarrow \mathrm{Sel}_N(B;U)
 \xrightarrow{\,(\Phi^{-1})_*\,}\mathrm{Sel}_N(C;U)
 \xrightarrow{\,\partial_T\,}(\mathbf Z/N)^s\longrightarrow0.               \tag{2}
\]
Here \(\partial_T\) is localization followed by the selected split Tate component coordinates; their orientations can be chosen independently. The splitting comes from the two specified rational \(C\)-points. If all the true poles are the one or two selected primes, (2) compares the two ordinary Selmer groups themselves. For example, for each \(P=p^a\) in this case, writing \(r_X=\operatorname{rank}X(\mathbf Q)\), one has
\[
 a(r_C-r_B)+\log_p|\Sha(C/\mathbf Q)[P]|-\log_p|\Sha(B/\mathbf Q)[P]|=as .
\]
Both finite-level Tate–Shafarevich groups in this formula are finite without any assertion about their full \(p\)-primary parts. For an individual specialization obeying the displayed congruences, a single rational or Selmer class of \(B\) with nonzero localization at even one selected prime excludes the proposed level and rotation field. The proof constructs the two source classes detecting these localizations. It does not presume a companion class with nonzero localization exists for a given original curve.

## 1. The two rational points and the signs of their components

Use the short model from [the two-point theorem](R2119-two-explicit-rational-points-and-the-basic-heegner-indices-of-the-rotation-field-twists.md):
\[
 A=b,\quad B_0=b^2,\quad b=\frac{4(1728-J)}{27J},\quad
 f(X)=X^3+AX+B_0,\quad c=-B_0/A .
\]
Here \(J\ne0,1728\). Write \(L=t^2+1,\ F=t^4+t^2+1,\ X_1=cF/(t^2L),\ X_2=t^2 X_1,\ g=f(X_1)\).
On \(C:g y^2=f(X)\) the points are \(P_1=(X_1,1)\) and \(P_2=(X_2,t^3)\), since \(f(X_2)=t^6g\). Omit the finitely many zeros and poles of these formulas. Label the first chosen prime \(q_+\), and, if present, the second \(q_-\). Impose
\[
       v_{q_+}(t-1)=1,\qquad v_{q_-}(t+1)=1,\qquad
       t\equiv1\pmod{\ell^{d_\ell+1}}\quad(\ell\in U),\quad
       d_\ell=-v_\ell J.                                                     \tag{3}
\]
Every \(\ell\in D\) is at least \(2p-1\) for each coefficient prime \(p\), and \(N\mid d_\ell\), by the true pole conditions. In particular no \(2,3\) or coefficient prime in this theorem is a pole.

At either selected \(q\), \(A,B_0,c\) are units. Write \(r=3c/2\), so \(f\bmod q=(X-r)^2(X+2r)\). In fact \(v_q f(r)=v_q f'(r)=d_q\) by the identities
\[
 f(r)=-B_0(4A^3+27B_0^2)/(8A^3),\qquad f'(r)=(4A^3+27B_0^2)/(4A^2).
\]
The derivatives of \(X_1,X_2\) at \(+1\) are \(-r,r\), respectively, and both values there are \(r\). At \(-1\) the values agree and the derivatives change signs. Thus \(v_q(X_i-r)=1\) and \(g/(3r(X_1-r)^2)\equiv1\bmod q\). In particular \(g=q^2g_0\) with \(g_0\) a unit in the squareclass of \(3r\) locally. The model \(g_0Y^2=f(X)\) for \(C\) is split multiplicative of type \(I_{d_q}\); its tangent lines have slopes \(\pm\sqrt{3r/g_0}\) in the residue field.

The component of \(P_1\) has index \(\pm1\bmod d_q\). To check it, lift \(r\) to the critical point \(\rho\) near \(r\) with \(3\rho^2+A=0\). Hensel gives \(v_q(\rho-r)\ge d_q,\ v_q f(\rho)=d_q\). Write \(e=X_1-\rho\), of valuation 1. The two local branch coordinates of \(P_1\) are \(Y\pm e\sqrt{(3\rho+e)/g_0}\), where \(Y=q\). Their difference has valuation 1, both reduce to zero and their product is \(f(\rho)/g_0\). Their valuations are \(1,d_q-1\). Resolving the split node \(uv=\text{unit}\cdot q^{d_q}\) assigns these complementary component indices.

At \(q_+\) the point \(P_1+P_2\) reduces to smooth two-torsion. Indeed the addition formula of the two-point theorem gives
\[
 x(P_1+P_2)
  =\frac{c(t^2+t+1)(t^2-t+1)^3-(B_0/c^2)t^2 L^2}
          {(t+1)^2 L(t^2-t+1)^2}.
\]
Its value modulo \(q_+\) is \((3c-4B_0/c^2)/8=-2r\), using \(c=2r/3,\ B_0=2r^3\bmod q_+\). The ordinate in the integral unit twist model then reduces to zero. Twice this point is formal, hence its \(N\)-Kummer class is zero because \(2\) and \(q_+\) are prime to \(N\). At \(q_-\), replacing \(t\) by \(-t\) proves the same assertion for \(P_1-P_2\). Therefore the rows of the two local component maps on \((P_1,P_2)\), modulo \(N\), are
\[
      e_+(1,-1),\qquad e_-(1,1),\qquad e_\pm\in\{1,-1\}.
\]
Each single row is primitive, and the two-row matrix has determinant a unit since \(N\) is odd.

At \(\ell\in U\), (3) is the deep congruence of §2 of the two-point theorem: over the extension of degree at most two adjoining \(\sqrt g\), each \(2P_i\) reduces to the smooth two-torsion point with abscissa \(-2r\); consequently \(4P_i\) is formal. In that assertion \(r=3c/2\) is taken at \(\ell\); the valuations of \(f(X_i),f'(X_i)\) are \(d_\ell\) by (3). Division in the formal group and the point norm show the \(P_i\) are locally \(N\)-divisible over the rational completion. Thus their global point classes belong to \(\mathrm{Sel}_N(C;U)\). All the congruences have rational, even integral, specializations. To obtain distinct twists inductively, choose a fresh prime \(v\equiv1\bmod4\) outside all previous twist factors, the primes of the fixed model and all preceding conditions. Impose \(v_v(t^2+1)=1\). Then \(v_v(X_1)=-1,\ v_v(g)=-3\). CRT preserves (3) and introduces the fresh odd valuation in the multiplier. This argument requires no Mordell–Weil rank specialization.

## 2. Identification of the two local conditions

Work first at \(P=p^a\) among the fixed levels. Write \(V=C[P]\), \(R=\mathbf Z/P\). The single global \(\Phi:C[P]\longrightarrow B[P]\) from [the full-level quadratic-twist comparison, §1](R2119-rational-ranks-and-heegner-indices-for-the-rotation-field-quadratic-twist.md) is multiplication by a trace-zero unit in the unramified quadratic Cartan algebra modulo \(P\), followed by the twist identification. It commutes with every rotation and anticommutes with the other coset. Twisting \(E\) by the rational multiplier defining \(C\) only multiplies its matrices by a scalar sign. Thus this is a true \(G_{\mathbf Q}\)-module isomorphism, including under nonsurjective normalizer containment. Identify \(H^1(\mathbf Q,B[P])\) with \(H^1(\mathbf Q,V)\) via its inverse, and likewise at every place. Use the Weil pairing on \(V\) for all cup products. A unit multiplier in \(\Phi\) does not affect isotropy or the zero groups below.

Let \(L_v\) be the Kummer image of \(C(\mathbf Q_v)/P\), and \(L'_v\) the transported image for \(B\). At \(v\notin D\) one has \(L_v=L'_v\). For \(v\ne p\) this is the unramified condition after a common good-reduction extension of degree prime to \(p\); restriction and point-norm descent recover equality before extension. This includes the potentially good additive places \(2,3\) and primes of the new twist. At \(p\), the same cited comparison uses a common good-reduction field of ramification index at most 12 over an unramified extension, within the prime-to-\(p\) field specified there. Since \(12<p-1\), full faithfulness extends the actual generic isomorphism and its inverse to the finite flat \(P\)-kernels. The point images agree as the flat local conditions, by smooth reduction and Lang's theorem, and descend by the prime-to-\(p\) norm. The real groups vanish since \(P\) is odd. No assumption of good reduction on the original curve at its coefficient prime is needed.

At \(q\in T\), inertness gives \(q\equiv-1\bmod P\), and (3) made \(C\) split multiplicative. Its Tate period is a \(P\)-th power over \(\mathbf Q_q\), by \(P\mid d_q\) and \(p\nmid q(q-1)\). Hence \(V\simeq\mu_P\oplus R\) is unramified, with the two distinct Frobenius eigencharacters. Its split finite condition \(L_q\simeq R\) is generated by the uniformizer class in \(H^1(\mathbf Q_q,\mu_P)\), and localization of a point gives its component modulo \(P\). The companion is nonsplit multiplicative; its smooth residue torus of order \(q+1\) gives its entire point quotient \(R\), because its component group has order at most two and its formal group is pro-\(q\). Dividing a smooth torus point over the maximal unramified extension shows that the transported \(L'_q\) is the order-\(P\) unramified line. It is precisely \(H^1_{\rm ur}(\mathbf Q_q,V)\), since \(q-1\) is a \(p\)-unit on the other line. Therefore \(L_q\cap L'_q=0\), and \(L_q\times L'_q\to(\tfrac1P\mathbf Z)/\mathbf Z\) is perfect: the uniformizer pairs with an unramified character by its value at Frobenius. These statements apply at every exponent \(a\) in the hypothesis. One may reduce the same Cartan frame and trace-zero unit to every lower \(p\)-power.

## 3. Reciprocity, kernel and section

For any \(y\in\operatorname{Sel}_P(B/\mathbf Q)\), put \(\widetilde y=(\Phi^{-1})_*y\). Pair it separately with the global \(P\)-Kummer classes \(x_i=\kappa_C(P_i)\). At \(v\notin D\) both localizations lie in the same isotropic finite condition; at \(v\in U\), \(x_i\) vanishes regardless of \(\widetilde y\). Global reciprocity then gives \(\sum_{q\in T}\operatorname{inv}_q(x_{i,q}\cup\widetilde y_q)=0\) for both \(i\). The restrictions of \(x_1,x_2\) span \(\bigoplus_{q\in T}L_q\) over \(R\), by the explicit component matrix. Its perfect pairing with \(\bigoplus_{q\in T}L'_q\) forces every \(\widetilde y_q\) to be zero. This proves (1), including for classes with unrestricted finite localization at all unselected poles.

A class of \(\operatorname{Sel}_P(B;U)\) consequently transports to a class of \(\operatorname{Sel}_P(C;U)\) vanishing at \(T\). Conversely a class in the latter kernel is zero on \(D\) and satisfies the common conditions elsewhere, so its \(\Phi\)-image lies in \(\operatorname{Sel}_P(B;U)\). This identifies the actual kernel under the displayed global isomorphism. Component localization onto \(R^s\) is surjective by the same rational points. For two primes the inverse of their matrix over \(R\) gives a point-class section; for one prime a signed \(P_1\) gives it. Finally take the prime-primary product via CRT (the \(\Phi\)'s may be chosen separately at the different primes). This gives (1) and (2) for \(N\). The rank-and-\(\Sha[P]\) identity when \(U\) is empty is the usual Kummer exact sequence, since neither twist has a rational \(p\)-torsion point by residual irreducibility.

The single-prime-power, single-inert-pole ordinary quotient for arbitrary rotation field was already proved in [R1890, §3](R1890-original-twist-Kummer-Brauer-depth-and-actual-toric-Selmer-difference.md), using a freely chosen point abscissa and a twist ramified at all remaining poles. The new assertion uses two distinct prescribed inert primes on the same Mestre twist and the rank-two quotient in (2). The earlier [one-pole localization](R2119-a-localization-of-the-original-selmer-group-at-an-inert-denominator-prime.md) detects the split source by constructing a third rational point on the nonsplit companion for \(K=\mathbf Q(\sqrt{-2})\). Here the two source points with opposite sign rows detect every companion Selmer class for arbitrary \(K\), including at two prescribed poles with a single twist. A nonzero companion localization is an additional arithmetic input when this criterion is used to eliminate a candidate original curve.


## 4. Removing some or all of the unselected strict conditions

There is also an ordinary rank-two quotient with additional poles in the following range. An unselected \(v\) can be removed from the strict set \(U\) whenever at least one of the following holds:
\[
 v\text{ splits in }K,\qquad d_v\text{ is odd},\qquad
 v\equiv1\bmod4,\qquad E[2](\mathbf Q_v)\simeq(\mathbf Z/2)^2 .
\]
Choose the local conditions on the same rational \(t\) as follows, replacing the deep congruence only at the indicated places. If \(v\) splits in \(K\), then \(v\equiv1\bmod P\) for each coefficient level. On the nodal reduction, \(X_1+2r=c(2t^2+1)^2/(t^2 L)\) and \(r=3c/2\). Outside the zeros of \(tL(2t^2+1)(t^2+2)(t^2-1)\), the twist \(g\) is a unit and \(g/(3r)\) has squareclass \(2L\). Take \(2(t^2+1)\) nonsquare. There are at least \((v-3)/2\) such residues by \(\sum_t(\frac{t^2+1}{v})=-1\) (count \((y-t)(y+t)=1\)); removing the displayed bounded list leaves a choice since \(v\ge 2p-1\). The source and companion are both nonsplit multiplicative and their local point quotients modulo \(N\) are zero because each \(P\mid v-1\).

If \(d_v\) is odd, the deep congruence in (3) already gives \(v_v(g)=d_v\) odd. If \(v\equiv1\bmod4\), use \(v_v(t^2+1)=1\), giving \(v_v(g)=-3\). If the local two-torsion is fully split, one of the distinct \(\mathbf Q_v\)-roots \(e\) of \(f\) reduces to the node \(r\). Since \(X_1(1)=r\) and \(X'_1(1)=-r\) is a unit, Hensel gives \(t_0\equiv1\bmod v\) with \(X_1(t_0)=e\). The zero of \(f(X_1)\) at \(t_0\) is simple in characteristic zero, so sufficiently close to it we can prescribe the valuation of \(g\) to be odd. In each of these three cases the unit-coefficient multiplicative model is twisted by a ramified quadratic character, with additive potentially multiplicative reduction. Both curves have zero local \(P\)-Kummer condition; \(K\) is unramified at \(v\), the rational component groups have order at most four, and the connected and formal parts have no nontrivial \(p\)-quotient. Equivalently, residual inertia after twisting acts by a scalar minus identity on the formerly unramified Tate module modulo \(P\), and the local cohomology has no degree-one part.

All choices above are open congruences, so the CRT and fresh-prime argument preserves the selected two local rows. At every removed place the usual finite condition is already zero. Thus \(U\) in the signed two-row exact sequence need contain only unselected inert \(v\equiv3\bmod4\) with even \(d_v\) and incomplete local two-torsion. If the two selected primes include all such poles, both Selmer groups in (2) are ordinary despite any number of other poles. No existence of a ramified specialization at the remaining types is presumed.

