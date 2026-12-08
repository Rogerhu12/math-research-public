# R2118 — One oriented discriminant character at every original prime and both actual contact sides


Let \(k=\mathbf Q(\sqrt{-3})\), \(\mathcal O=\mathbf Z[\zeta_3]\). We work on the actual simultaneous comparison branch of [R2118](R2118-detecting-all-depths-except-simultaneous-two-and-Cartan-congruences-to-CM.md). Its data are a non-CM rational \(E_0\) after the common quadratic normalization, \(A=A_c:y_A^2=x_A^3+c\) over \(\mathbf Q\), and actual isomorphisms
\[
 E_0[P]\simeq A_c[P],\qquad E_0[2]\simeq A_c[2].
\]
Here \(P=P_A>1\) is any whole group product of the assigned original prime powers \(p^{h_p}\), \(p>37\), all inert in \(k\). The sign field of the common two-division representation is \(k\), its image is \(S_3\), and \(J=j(E_0)\). We allow any number and size of poles and of primes in \(U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q\). When using a level-four conclusion we additionally require a true joint linear marking \(E_0[4]\simeq A_c[4]\) and \(4\mid e_q=-v_qJ\) at every pole. These are the marked fourth-level hypotheses of the [quarter-power argument](../notes/2026-12-08-a-uniform-quarter-power-cost-for-the-first-dyadic-pole-stratum.md); divisibility of pole orders alone need not supply the marking. In the integral case the pole conditions are empty. The claims below apply to this given group, with no small-prime-factor deletions.

Write \(J=1728(1-y^2)\) and \(W=(1+y)/(1-y)\), with \(y\in\mathbf Q\setminus\{0,\pm1\}\). There is a unique \(s\in\{1,-1\}\) such that \([c]=[W^s]\) in \(\mathbf Q^\times/\mathbf Q^{\times3}\). Divide \(U\) into its **direct side** \(s\,v_qW>0\) and **opposite side** \(s\,v_qW<0\). Changing \(y\) to \(-y\) interchanges \(W,W^{-1}\) and \(s,-s\), preserving both sides. At each \(q\mid U\), let \(\epsilon_q=-\mathrm{sgn}(v_qW)\in\{1,-1\}\); then \(y\equiv\epsilon_q\bmod q\). Put \(T_1=\prod_{q\ge5,\ v_qJ<0,\ v_2(e_q)=1}q\). 
In the short comparison equation for \(E_0\) write \(B=-2\delta^3J/(J-1728)\) for its constant coefficient. Here we determine the sign of the discriminant square root using the unique original two-torsion marking. Define
\[
                 D_*=-s\,B/(cy)\in\mathbf Q^\times .
\]
Its square is \(\Delta(E_0)/\Delta(A_c)\) on these equations. For a prime at which its valuation is even, \((D_*/q)\) denotes the unramified quadratic sign, computed by removing the even power of \(q\) before reduction. The square class is invariant under all changes of equations consistent with the comparison, and under \(y\mapsto-y,\ s\mapsto-s\). It is supported, away from six, exactly on the true poles with \(v_2(-v_qJ)=1\).

**At level two.** The canonical symplectic first-difference scalar character at the step from two to four is exactly \(\chi_{D_*}\) on the whole absolute Galois group. For every opposite contact prime \(q\) and every \(p\mid P\), \(q\ne p\) and
\[
 \left(\frac{-p}{q}\right)=
 \begin{cases}
 1,&p\equiv3\bmod4,\\
 (D_*/q)(D_*/p)^{[q\equiv2\bmod3]},&p\equiv1\bmod4.
 \end{cases}                                                     \tag{1}
\]
Every direct split contact \(q\) satisfies \((D_*/q)=1\). For every direct inert contact \(q\) and every original \(p\equiv1\bmod4\) one has \((D_*/q)=(D_*/p)\); this includes \(q=p\). Thus the \(p\)-row and \(q\)-row use the same distinguished rational square class; there is no independently selectable local character at either sort of prime.

**At level four.** Suppose a genuine fourth-level marking exists and, if its multiplier is three, compose with the rational degree-three isogeny \(A_c\to A_{-27c}\). Compute \(D_*\) for the resulting companion with direct marking. Then \(D_*\) is a rational square. Every opposite contact \(q\) splits simultaneously in \(\mathbf Q(\sqrt{-p})\) for **each** \(p\mid P\). Every opposite contact split in \(k\) has \(q\ge(4P)^2/4\).

**At level eight.** With an actual eighth-level comparison the [four-component calculation](R2118-a-fixed-rank-one-curve-for-all-eisenstein-eighth-order-comparisons.md) permits choosing the degree-three isogenous representative so that its multiplier is one modulo eight. In addition to all the preceding splitting conditions, every opposite \(q\) splits in \(\mathbf Q(\sqrt{-2})\), equivalently \(q=1,3\bmod8\). At an opposite \(q\) split in \(k\) one has a representation \(4q=a^2+3b^2\) with \(8P\mid b\) if \(q=1\bmod4\), and \(8P\mid a\) if \(q=3\bmod4\). Both coordinates are nonzero, so \(q\ge(8P)^2/4\), improved to \(3(8P)^2/4\) in the first row. The conditions test every actual prime on the indicated side, with no size restriction on the opposite-side product or the direct-side product.

## 1. The orientation and its fourth roots

For any two elliptic curves with Weierstrass two-division roots \(e_i,a_i\) identified by an actual Galois module isomorphism at two, consider the ratio
\[
                   d=\prod_{i<j}\frac{e_i-e_j}{a_i-a_j}.
\]
It is rational, because reordering the common labels preserves the ratio. If the common module has image \(S_3\), its automorphism group commuting with Galois is trivial, so there is no other labeling isomorphism giving a different sign. The square of \(d\) is the discriminant ratio, while \(d\) itself contains additional orientation data.

We claim that \(\chi_d\) is the scalar first-difference character using symplectic frames. Use Fukuda and Yoshikawa, [The 12th roots of the discriminant of an elliptic curve and the torsion points](https://arxiv.org/abs/1503.06449), Corollary 4.5, Remark 4.9 and Theorem 5.1. They construct, from the finite module at four, a torsor \(T_4\) for its exterior square. Under the Weil pairing, the map \(w_4\) identifies this with the \(\mu_4\)-torsor of fourth roots of the indicated Weierstrass discriminant. Under the map to \(T_2\) the square of \(w_4\) is \(w_2\); on an ordered triple of the nonidentity two-torsion points it is
\(4(e_1-e_2)(e_2-e_3)(e_3-e_1)\). Changes of Weierstrass variables multiply \(w_4\) by the cube of the rational scaling factor, hence multiply the square \(w_2\) by its sixth power.

Choose any geometric symplectic lift \(\phi:A_c[4]\to E_0[4]\) of the common two-marking; it exists by lifting symplectic bases. Since it identifies the two exterior-square actions with the identity on \(\mu_4\), the quotient \(a=w_{4,E_0}(T_4(\phi)X)/w_{4,A_c}(X)\) is independent of \(X\) in the torsor and \(a^2=d\) by the compatible two-level formula. For \(g\) in the absolute Galois group the ratio \(g(a)/a\) is the action on this pair of relative square roots of \(g(\phi)\phi^{-1}\). This matrix lies in \(1+2\mathfrak{sl}_2(\mathbf F_2)\). Its action is a conjugacy-invariant linear functional to \(\{\pm1\}\), and it is nontrivial: \(-I=I+2I\) negates all three slopes in the formula for \(w_4\) in Corollary 4.5. The three rank-one nilpotents belonging to the three lines of \(\mathbf F_2^2\) form a basis of \(\mathfrak{sl}_2\), permuted transitively by \(\mathrm{GL}_2(\mathbf F_2)\). So the only nonzero invariant functional is the sum of the three coordinates. This proves the claim, including its value on the nonsplit residual coset. A rational symplectic lift gives \(a\in\mathbf Q^\times\) and hence \(d\in\mathbf Q^{\times2}\).

To evaluate \(d\) here, let \(k_0=J/(J-1728)=1-y^{-2}\), \(\beta^3=-c\), and let \(\zeta\) be a primitive cube root. Label \(a_i=\beta\zeta^i\). The Cardano roots of \(E_0\) can be labeled
\[
                 e_i=\delta(u\zeta^i+v\zeta^{-i}),\qquad uv=k_0
\]
where \(\{u^3,v^3\}=\{k_0(1+y^{-1}), k_0(1-y^{-1})\}\) and \(u^3\) has the cube class of \(c\). In fact \(u=\beta t\) with \(t\in\mathbf Q^\times\) since these rational cube classes agree; then \(e_i=\delta(t a_i+k_0/(t a_i))\), so this labeling is a rational two-torsion bijection and therefore the prescribed one. For \(i\ne j\) the ratio of the two differences is \(\delta(u-v\zeta^{-(i+j)})/\beta\). Taking the product yields \(\delta^3(u^3-v^3)/(-c)\). The plus Cardano quantity represents \([W^{-1}]\) and the minus quantity \([W]\) by the explicit identity in Appendix A. Thus \(u^3-v^3=-s(2k_0/y)\), giving exactly \(d=-sB/(cy)=D_*\). This evaluation also proves directly that the square is the discriminant ratio and that the class scales correctly. The support assertion is the parity-of-minimal-discriminant computation in Appendix A.1. The distinguished sign does not depend on which radical \(\beta\) is chosen.

## 2. Recovering the original Weil multiplier at \(p\) without a global fourth-level mark

Write \(d_p\) for the Legendre sign of the multiplier of the actual original \(p\)-marking. For \(p=3\bmod4\) its positivity was proved in Appendix A, by comparing to an odd-degree finite-field isogeny and applying quadratic reciprocity. For \(p=1\bmod4\) we prove
\[
                         d_p=(D_*/p).                              \tag{2}
\]
Recall the common good models over the totally ramified \(\mathbf Q_p(p^{1/12})\) with residue \(\mathbf F_p\), including the case of \(p\) a direct contact. Their special fibers are supersingular and their arithmetic Frobenius has characteristic polynomial \(X^2+p\). The two residual Frobenius matrices are the same transposition \(N\), since \(p\) is inert in the common sign field \(k\), and reduction preserves the actual common two-division identification. The quadratic character \(\chi_{D_*}\) is unramified at \(p\), since \(p\) is never a pole and its remaining support away from six is at the stated shallow poles. Its value on any Frobenius lift after this totally ramified base change is thus \((D_*/p)\).

Take symplectic bases modulo four on the two special fibers reducing to the given shared frame. After a common change of basis we can assume \(N=I+e_{12}\). Write the two Frobenius matrices as \(B_E=(1+2z)B_A\), \(z\in\mathfrak{sl}_2(\mathbf F_2)\); they are obtained from a common lift of Frobenius on the good models. Equality of their integer traces implies \(\operatorname{tr}(zN)=0\), hence \(z\) is \(aI+b e_{12}\). Its scalar coordinate is \(a+b\) since \(I\) is the sum of the three nilpotent basis vectors. For a matrix \(X=(x_{ij})\) over \(\mathbf F_2\),
\[
        X+NXN^{-1}
       =\begin{pmatrix}x_{21}&\operatorname{tr}X+x_{21}\\0&x_{21}\end{pmatrix}.
\]
Thus an intertwiner \(I+2X\) between the two mod-four Frobenius matrices can be chosen with \(x_{21}=a\) and \(\operatorname{tr}X=a+b\). Its Weil multiplier equals \(1+2(a+b)\bmod4\), on the symplectic frames. Section 1 identifies \((-1)^{a+b}\) with \((D_*/p)\), for these actual modules. The integral two-adic companion-basis argument, integral Tate Hom theorem, and odd-degree separable isogeny approximation in Appendix A.3 now apply to this **chosen finite-field intertwiner**. At \(p=1\bmod4\) the characteristic-\(p\) Weil sign equals the sign of this multiplier modulo four, by that finite-flat and reciprocity argument. This yields (2) without any global four-marking. Equivalently one may apply the fourth-root discriminant torsor to this finite-field four-marking after a degree-three isogeny when its multiplier is three. The scalar calculation avoids any ambiguity of the common symplectic frame. The use of a finite-field discriminant congruence for a specialized denominator was already present in [R2052](R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md) and [its quartic-denominator source](../notes/2026-12-07-the-quartic-denominator-at-a-single-eisenstein-numerator-prime.md), using the isogeny Corollary 6.1 of Fukuda–Yoshikawa. Here it is the full marked two-module, the signed \(w_2\) quotient, and the relative \(w_4\) torsor that give the same globally specified class for every original prime and every active contact in \(U\). In particular the \(p\)-sign is paid at its own characteristic, not read off from a prime-to-\(p\) trace alone.

## 3. Quadratic splitting restrictions

For each contact \(q\) the ratio \(B/c=-s\,yD_*\) is unramified as a quadratic class and \(y\equiv-\mathrm{sgn}(v_qW)\bmod q\). Its local sign is thus
\[
    (B/c\,/q)=
     \begin{cases}(D_*/q)&q\text{ direct},\\(-D_*/q)&q\text{ opposite}.\end{cases}
\]
All original \(p\mid U\) are direct, by the action of tame descent on the one-dimensional Lie space of the finite-flat \(p\)-torsion; see Appendix A.2. Write \(t_q=0,1\) according as this local sign is \(+1,-1\). At split \(q\) Appendix A gives a local sixth power on the direct side and \((q/p)=(3/p)^{t_q}\) on the opposite side. At inert \(q\ne p\) the Freitas–Kraus theorem instead gives \(d_p=(q/p)^{[q\ {\rm opposite}]}(3/p)^{t_q}\), and at \(q=p\) the special-fiber degree-three comparison gives \(d_p=(3/p)^{t_p}\). Since \((3/p)=1\) for the inert \(p=3\bmod4\), and \((3/p)=-1\) for the inert \(p=1\bmod4\), substituting (2) gives the direct assertions and (1) by quadratic reciprocity. In particular for \(p=3\bmod4\), \(({-p}/q)=(q/p)\); for \(p=1\bmod4\), \(({-p}/q)=(-1/q)(q/p)\). With a rational symplectic four-lift §1 makes \(D_*\) a square and the right side of (1) becomes one throughout.

## 4. The simultaneous two-power row

Let \(2^b=4\) or \(8\) according to the available direct marking, with multiplier one modulo \(2^b\). Use the local prime-to-\(q\) symplectic identification with \(A_B\) at each \(q\mid U\) from the common good special fiber in Appendix A. Identify both sextic twists over \(\overline{\mathbf Q}_q\) with the same \(A_1\), using Weierstrass isomorphisms preserving the principal polarization. In particular the determinants of intertwiners on these same two-adic CM coordinates are their actual quantized Weil multipliers. The primitive inertia cube root generates \(\mathcal O_k/2^b\), just as it does modulo the odd original powers, because \(2\) is unramified inert and \(\zeta_3-\bar\zeta_3\) is a unit. Thus on the opposite side every intertwiner is semilinear for the nonidentity CM automorphism at this level too.

At a split opposite \(q\), with the same lift of Frobenius and the same complex multiplication choice over all primes, the comparison in Appendix A becomes \(\pi=u_q\bar\pi\bmod 2^bP\) for the single fixed sixth-root phase. Its cube is the sign of \(B/c\), now \((-1/q)\). Rotate \(\pi\) by a geometric unit so \(u_q=(-1/q)\). Writing \(2\pi=a+b'\sqrt{-3}\) gives \(2^bP\mid b'\) if \(q=1\bmod4\), and \(2^bP\mid a\) otherwise. This gives the advertised norm bounds. For \(2^b=8\) the other coordinate is even and after dividing the norm equation by four its half is odd, so \(q\equiv1\bmod8\) in the first case and \(q\equiv3\bmod8\) in the second.

For an inert opposite \(q\), write \(\sigma\) for conjugation on the quadratic two-adic ring. Relative to a CM basis the good reference Frobenius is \(m_\pi\sigma\), where \(m_\pi\) denotes multiplication by a unit and \(N\pi=-q\): the determinant of \(\sigma\) is \(-1\) and that of Frobenius is \(q\). Let \(\alpha,\beta\in\mu_6\) be the two sextic twisting phases at one common Frobenius lift. Thus the source and target actions on this lift are \(m_{\alpha\pi}\sigma,m_{\beta\pi}\sigma\). If the opposite intertwiner has the form \(m_x\sigma\), its intertwining equation gives \(x/\bar x=(\beta/\bar\alpha)(\pi/\bar\pi)\). Hence \((x/\pi)/\overline{(x/\pi)}=\alpha\beta\). The cube of \(\alpha\beta\) is exactly the unramified quadratic sign of \(B/c\), since its two factors cubed are the local quadratic Kummer characters. Multiplication of \(x/\pi\) by a sixth-root unit removes the cubic part and leaves its norm unchanged. If the resulting phase is \(+1\), \(x/\pi\) after rotation is a rational scalar; if it is \(-1\), dividing also by the trace-zero unit \(\sqrt{-3}\) makes it a rational scalar. These assertions hold modulo \(2^b\): in coordinates \(r+t\zeta_3\), invariance forces \(t=0\) since \(\zeta_3-\bar\zeta_3\) is a unit, and \(\sqrt{-3}\) is itself a unit.

It follows that \(\det(m_x\sigma)=-Nx\) belongs to \(q\,3^{t_q}\) times the unit squares modulo \(2^b\). With the direct eighth-level marking this determinant is one and all odd squares are one modulo eight. At an opposite prime \(t_q=(1-(-1/q))/2\); hence \(q=1\bmod8\) when \(q=1\bmod4\) and \(q=3\bmod8\) when \(q=3\bmod4\). Along with the split case this proves the full eighth-level row. This further quadratic restriction and (1) constrain which primes may occur in the actual positive cubic support and do not bound that support from above.


## Appendix A. Full local foundation for the two actual contact sides

The following proofs supply the local statements used above. In this appendix
\(\chi_q\) denotes the unramified sign of \(B/c\), and
\(t_q=(1-\chi_q)/2\). The parity calculation expresses it using a temporarily unspecified class \(\kappa\) supported at \(2,3,\infty\); the main theorem identifies the distinguished oriented class \(D_*\) and removes this ambiguity. The labels (A2)–(A6) below belong to this appendix.

### A.1. Labeling and normalizing the actual two representations

The sign-field identity is equivalent to \(J-1728=-1728y^2\). For \(k_0=J/(J-1728)=1-y^{-2}\), write \(E_*:Y^2=X^3-3k_0X-2k_0\). There is a rational \(\delta\) with \(E_0=E_*^{(\delta)}\); use the short equation with coefficients \(-3\delta^2k_0,\ B=-2\delta^3k_0\). The two Cardano quantities for the two-division polynomial of \(E_*\) are \(k_0(1\pm y^{-1})\). For the plus sign,
\[
 k_0(1+y^{-1})=-W^2(1-y)^3/y^3;
\]
their product is \(k_0^3\). Thus its splitting field over \(k\) is the cubic Kummer field of \(W\). Rational quadratic twisting preserves the full two-division representation. For \(A_c\) this cubic field is obtained by adjoining a cube root of \(-c\). The cube lines over \(k\) are equal and nontrivial since the image is \(S_3\). Restriction on rational cube classes is injective, by taking norms and using \(2\) prime to three. This proves the claim about \(s\). At \(q\ge5\), positive \(v_qJ\) means \(y\equiv\pm1\bmod q\) and \(v_qJ=|v_qW|\). Hence, at \(q\mid U\),
\[
 v_qB\equiv |v_qW|,\qquad v_qc\equiv s\,v_qW\pmod3.            \tag{A2}
\]
The two valuations agree modulo three on the direct side and are inverse on the opposite side.

Use the actual common normalization from R2118 §4: at \(q\ge5\) the \(A_c\) parameter has even valuation (the possible quadratic twists are supported at \(2,3,\infty\)). At a \(q\mid U\), both normalized representations have potentially good reduction of defect three; this applies to the curves, including \(q\mid P\). At all other primes \(q\ge5\), \(A_c\) has good reduction. The normalized \(E_0\) has good reduction away from \(6U\) and its poles, and has multiplicative reduction at its poles. Equivalently a potentially multiplicative ramified quadratic twist would give a minus sign on inertial eigenvalues of \(E_0[p]\) for any assigned \(p\ne q\), while \(A_c[p]\) is unramified. No original \(p\) is a pole, by the original local Cartan theorem. At \(q\ge5\), the minimal discriminant valuations of \(E_0\) are respectively \(0\), \(4\) or \(8\) (types IV, IV*), and \(e_q\). All \(e_q\) are even by the sign field. Valuations for an arbitrary global rational equation differ by multiples of twelve.

Write its discriminant \(\Delta=-3d^2\), \(d\in\mathbf Q^\times\). The identity \(c_6^2=(J-1728)\Delta\) gives \(c_6=\pm72dy\), and \(B=-c_6/864\) in the chosen equation. At \(q\ge5\) the parity of \(v_q d\) is odd exactly at \(q\mid T_1\). As \(v_qc\) is even at every such prime, there is one fixed \(\kappa\) as in the following parity identity
\[
                    [B/c]=[\kappa y T_1]\quad\bmod\mathbf Q^{\times2}.       \tag{A3}
\]
At every active prime the two valuations \(v_qB,v_qc\) are even. For \(B\), one can equally use \(v_q\Delta=2v_qB\) at \(q\mid U\) in the chosen equation: the two terms \(4a_4^3,27B^2\) have distinct valuations since \(v_qk_0>0\). This gives \(v_qB=2,4\bmod6\). For any \(q\mid U\) the quadratic class of \(B/c\) is unramified, and its arithmetic Frobenius sign is exactly \(\chi_q\) by (A3).

### A.2. A common good special fiber and transport of inertia

At \(q\mid U\), \(E_0\) and the local reference \(A_B:Y^2=X^3+B\) have canonically compatible prime-to-\(q\) systems after fixing the equation and a single sixth root \(u=B^{1/6}\): replace \(X,Y\) by \(u^2 x,u^3 y'\) in each. Both reduced curves are \(y'^2=x^3+1\), since
\[
 v_q((-3\delta^2 k_0)/u^4)=v_q(k_0)/3>0.
\]
The descent on this common fiber is the same; the sixth-root factors in \(g(u)/u\) and the residue-field action on the fixed curve coincide for both. Good reduction identifies all their prime-to-\(q\) torsion with the same geometric special-fiber torsion, equivariantly for this descent, including powers and their pairings. This comparison is an assertion about local torsion, and requires no local isogeny between \(E_0\) and \(A_B\).

First let \(q=p\mid U\) be an original characteristic. Use a totally ramified base \(L=\mathbf Q_p(p^{1/12})\), whose degree \(12<p-1\); its residue field is exactly \(\mathbf F_p\). In fact a cubic extension suffices for the normalized models, but this common choice accommodates arbitrary short coordinates. Set \(w=p^{1/12}\), \(m=v_pB,\ m'=v_pc\). Good models use the coordinate scalings \(u=w^{2m},u'=w^{2m'}\). Their reductions are \(y'^2=x^3+Bp^{-m}\) and \(y'^2=x^3+cp^{-m'}\), with coefficients taken modulo \(p\). For \(E_0\) use again the positive valuation of its reduced \(x\) coefficient. Enlarge first by an unramified extension containing \(\mu_{12}\) to check descent. Inertia \(g(w)=\zeta_{12}w\) acts on the special fibers by the indicated coordinate homotheties with factors \(\zeta_{12}^{2m}\), \(\zeta_{12}^{2m'}\), or both inverses according to the coordinate convention. It acts trivially on the algebraic residue field. By Raynaud's finite-flat extension theorem at ramification index \(12<p-1\), the actual generic isomorphism \(E_0[p]\simeq A_c[p]\) extends uniquely over this valuation ring. Uniqueness makes it commute with the two descent actions. The Lie space of the special \(p\)-torsion is the Lie space of the elliptic curve: multiplication by \(p\) has zero differential in characteristic \(p\). It has dimension one, and the multiplier on it of the homothety \((x,y')\mapsto(\alpha^2 x,\alpha^3 y')\) is \(\alpha^{-1}\) in the parameter \(-x/y'\). Hence \(\zeta_{12}^{2m}=\zeta_{12}^{2m'}\), in particular \(m\equiv m'\bmod3\). By (A2) this excludes every \(p\mid P\) from the opposite side. The two reduced sextic parameters differ by a square in \(\mathbf F_p^\times\) exactly when \(\chi_p=1\).

Suppose next that \(q\) splits in \(k\). It is automatically different from every \(p\mid P\). The two local sextic characters \(\theta_B,\theta_c\) of \(G_{\mathbf Q_q}\) belong to \(\mu_6\), defined using sixth roots of the indicated rational parameters. Choose the same twist convention for both curves with reference \(A_1\). At every \(p^h\Vert P\) their actions lie in the fixed CM algebra \(\mathcal O/p^h\) acting by multiplication; the reference Frobenius acts by the same generator \(\pi\) of one prime over \(q\), independently of \(p\). Here one uses the Frobenius endomorphism of the reduced good \(A_1/\mathbf F_q\), viewed in its CM order: its norm is \(q\). Fixing a complex multiplication embedding chooses between the two conjugates simultaneously. The twist factors multiply this \(\pi\) by \(\theta_B(g),\theta_c(g)\) for one Frobenius lift \(g\) chosen once. The inertia characters of order three are equal on the direct side and inverse on the opposite side by (A2): the residue units have unramified sixth roots, and a tame generator evaluates to the same primitive sixth root to exponents \(v_qB,v_qc\). Both even exponents give primitive cubic values.

A primitive cube root generates \(\mathcal O/p^h\) over \(\mathbf Z/p^h\). Therefore an invertible intertwiner commuting with it is CM-linear (the rank-one action is regular), and an intertwiner exchanging it with its inverse is semilinear for conjugation. Apply this to the genuine \(E_0[p^h]\simeq A_c[p^h]\) after the local transport above. In the first case all reference factors cancel, giving \(\theta_B=\theta_c\) on the entire local group, since \(\mu_6\) injects modulo \(p\). Hence \(B/c\in\mathbf Q_q^{\times6}\) and \(\chi_q=1\). In the second case, at the fixed \(g\), one gets
\[
                          \pi=u_q\bar\pi\pmod{P\mathcal O}                     \tag{A4}
\]
for a single \(u_q\in\mu_6\). Indeed the product or inverse product of the two fixed twist phases on \(g\) is independent of the residue characteristic and any conjugating linear scalar cancels. On cubing, \(u_q^3=\chi_q\): each phase cubed is the quadratic character of its parameter, so their product equals the character of \(B/c\). Multiplying \(\pi\) by a sixth root of unity multiplies \(u_q\) by a cubic root and permits \(u_q=\chi_q\). Write \(2\pi=a+b\sqrt{-3}\) for the adjusted generator. If \(\chi_q=1\), (A4) implies \(P\mid b\); otherwise \(P\mid a\). Both coordinates are nonzero for a split rational prime \(q\ge5\), and \(4q=a^2+3b^2\). This proves the ordinary assertions, including every full depth and the lower bound.

### A.3. The common Weil type at each original prime

Let \(d_p\in\{\pm1\}\) be the Legendre type of the actual chosen \(p\)-marking. We show that one has
\[
 d_p=1\quad(p=3\bmod4),\qquad
 d_p=\left(\frac{-1}{r}\right)\quad(p=1\bmod4\text{ with a level-four marking}),          \tag{A5}
\]
where \(r=1\) or \(3\bmod4\) is its Weil multiplier and \(({-1}/r)\) denotes the character modulo four. In the second formula no compatibility between chosen conjugating matrices at \(2\) and \(p\) is assumed.

First reduce both curves over \(L=\mathbf Q_p(p^{1/12})\). Neither has a pole here and both acquire good reduction: away from \(U\) they are good already, while at \(U\) the models have just been given. The residue is \(\mathbf F_p\); \(A_c\) is supersingular by \(p\) inert in \(k\). Raynaud's finite-flat theorem extends the \(p\)-marking and its inverse and preserves its Weil multiplier on the special fiber by uniqueness applied also to the Weil-pairing morphisms. The special \(p\)-torsion group schemes are isomorphic, so the other curve is also supersingular. Write \(E',A'\) for the two fibers. Both Frobenius polynomials are \(X^2+p\). On their two-torsion Frobenius is a transposition: the common sign field is \(k\), unramified inert at \(p\), and \(L/\mathbf Q_p\) is totally ramified. In particular both Frobenius matrices modulo two are cyclic. Lift a cyclic vector on each to its two-adic Tate module; the vector and its Frobenius translate remain a basis. The two two-adic Frobenius matrices thus have the same companion form. Any prescribed mod-four Frobenius intertwiner lifts to a two-adic intertwiner: in these bases the centralizer is exactly the polynomials \(a+bF\) at either modulus, by the image of the cyclic vector, so coefficients lift. Invertibility follows modulo two. In particular a level-four marking gives such a prescribed invertible map on the fibers with the same multiplier; without one an invertible intertwiner is available anyway.

Tate's isogeny theorem over a finite field identifies the integral Frobenius-equivariant \(2\)-adic Hom module with \(\mathrm{Hom}_{\mathbf F_p}(E',A')\otimes\mathbf Z_2\). Approximate the chosen map modulo four by a genuine rational homomorphism of these finite-field curves. It is an isogeny of odd degree and, when a multiplier was prescribed, has degree congruent to \(r\bmod4\) by the Weil pairing. Factor off the purely inseparable Frobenius power; it is defined over \(\mathbf F_p\) with the same Frobenius-twisted source, so what remains is a separable \(\mathbf F_p\)-isogeny of odd degree \(n\). Its degree is prime to \(p\) because the source is supersingular. If \(p\equiv1\bmod4\), the removal of powers of \(p\) preserves the residue of the degree modulo four.

For each odd \(\ell\) of odd valuation in \(n\), divide off as many full multiplications by \(\ell\) from the isogeny as possible. Its remaining kernel then meets the source \(\ell\)-torsion in an \(\mathbf F_p\)-rational line: it cannot vanish since an odd positive valuation persists, and cannot be full. Thus \(X^2+p\) has a root modulo \(\ell\), giving \(({-p}/\ell)=1\). If \(p\equiv3\bmod4\), reciprocity gives \((\ell/p)=1\); if \(p\equiv1\bmod4\), it gives \((\ell/p)=(-1/\ell)\). On multiplication these show \((n/p)=1\) in the first case, and \((n/p)=(-1/n)\) in the second. As \(n\) is odd, there is no factor at two to handle. The isogeny thus induces a known special-fiber similitude on \(p\)-torsion. Every automorphism of a supersingular elliptic curve's \(p\)-torsion group scheme over \(\mathbf F_p\) has square multiplier (Freitas–Mocanu, Proposition 8.5). Comparison with the extended actual original isomorphism proves (A5). This argument is needed for \(p=11\bmod24\), where \((2/p)=-1\), and for the fourth-level assertion at \(p=1\bmod4\). With a fourth-level marking, the degree-three isogeny \(A_c\to A_{-27c}\) switches \(r=3\) to \(1\) if needed, is invertible at two and every \(p\mid P\), and multiplies \(c\) by the cube \(-27\). Use this representative from the start in (A2)–(A5) to obtain \(d_p=1\) for every original prime.

### A.4. Inert contact primes and the simultaneous rows

Take any inert \(q\mid U\) and any assigned \(p\ne q\). Both curves have tame potentially good defect exactly three, and \(p\ge5\). They are actually isomorphic on \(p\)-torsion over \(G_{\mathbf Q_q}\), not just on inertia. These are precisely the hypotheses of Freitas–Kraus, Theorem 1(i), for \(q\equiv2\bmod3\). The theorem makes the symplectic type unique and specifies it as
\[
 d_p=(q/p)^{r_q}(3/p)^{t_q},\qquad
 r_q=0\text{ on the direct side},\quad r_q=1\text{ on the opposite side}.       \tag{A6}
\]
Indeed their minimal discriminant valuations modulo three equal \(2v_qB\), \(2v_qc\) respectively, as \(v_qk_0>0\); this identifies \(r_q\) by (A2). For the second bit the theorem compares the existence of rational three-torsion over \(\mathbf Q_q\). Local torsion transport identifies that of \(E_0\) with \(A_B\). For \(A_h:Y^2=X^3+h\) the nonzero three-torsion has \(X=0\) or \(X^3=-4h\). The second possibility has no rational solution for \(h=B,c\) since \(3\nmid v_q h\). Thus the first curve has a rational point of order three exactly when \(B\) is a local square, and the second exactly when \(c\) is. Their square classes are unramified and their ratio has sign \(\chi_q\), proving the claimed \(t_q\).

When an original \(p\mid U\) is itself the inert prime, Appendix A.2 already places it on the direct side. The two good fibers there have \(j=0\) and coefficient quotient of square sign \(\chi_p\). Over \(\mathbf F_p\), the cubing map is bijective, so the two curves are isomorphic if \(\chi_p=1\). Otherwise they are linked by the rational degree-three isogeny on \(j=0\) curves followed by an isomorphism: \(-27\) is a nonsquare since \(({-3}/p)=-1\). Hence their special-fiber \(p\)-torsion has type \((3/p)^{t_p}\) by the pairing and the same finite-flat and automorphism comparison as in Appendix A.3. This proves \(d_p=(3/p)^{t_p}\) also at this direct contact; no invocation of Freitas–Kraus at equal characteristics was made.

Finally \(p\equiv11,23\bmod24\) is precisely the inert group with \(p=3\bmod4\) and \((3/p)=1\), whereas \((3/p)=-1\) at \(p\equiv5,17\bmod24\). For opposite inert primes apply (A5)–(A6); at opposite split primes the norm representations already give their claimed Legendre symbols. For direct primes use the sixth-power test in Appendix A.2 and (A6) together with its equal-characteristic replacement. Under the level-four normalization all \(d_p=1\), so one choice \(t_q\) works over all \(p\mid P\). Hensel lifting of units and CRT give the corresponding simultaneous square-class statement at every full original power.

The original integral single-prime ordinary phase and simultaneous inert sign methods are in [the ordinary orientation note](../notes/2026-12-07-the-ordinary-frobenius-orientation-in-the-original-cubic-conductor.md) and [the inert conductor note](../notes/2026-12-07-cancelling-an-unbounded-inert-cubic-conductor-in-one-original-neighbour-direction.md). They have different hypotheses and allow a quartic discrepancy. Here the stated local norm-form direction, the exclusion of equal original characteristic on one side, the common fourth-level Weil sign, and the fixed-small-character rows use the actual shared linear CM marking. The local symplectic theorem is Freitas–Kraus, [On the symplectic type of isomorphisms of the p-torsion of elliptic curves](https://arxiv.org/abs/1607.01218), Theorem 1(i), pp. 12–13 of the arXiv PDF. For Raynaud descent and the finite-field automorphism criterion see Freitas–Mocanu, [Local points on twists of X(p) with applications](https://arxiv.org/abs/2509.04294), Proposition 8.1 and its proof (ramification \(e<p-1\)), Proposition 8.5 and Lemma 8.12. The odd-degree two-adic construction above removes the residue class restriction on their isogeny-degree calculation in the present marked situation. Tate's integral Hom theorem is [Endomorphisms of abelian varieties over finite fields](https://doi.org/10.1007/BF01404549), Main Theorem, p. 134.


## Appendix B. What the eighth-level quadratic row does and does not add

The splitting in \(\mathbf Q(\sqrt{-2})\) is compatible with the precise Chen8 parametrization and is not an independent exclusion of all its rational parameters. Indeed, with its rational parameter \(R\), put
\[
 F=R^2-40R-32,\qquad
 G=R^4+176R^3+5632R-1024.
\]
One has \(y_0=G/F^2\) and the exact identities
\[
 F^2+G=2R(R+16)^3,\qquad F^2-G=-256(R-2)^3 .
\]
Consequently \(W=-R(R+16)^3/[128(R-2)^3]\) and \([c]=[W^{-1}]\), since the Chen coordinate gives \([c]=[2/R]\). For \(q\ge5\) in \(U\), the opposite contacts are precisely those in the numerator of \(R\) with valuation not divisible by three. On the true eighth-level curve
\[
 R=20+6(m/n+3n/m)=\frac{2(3m^2+10mn+9n^2)}{mn},\qquad (m,n)=1 .
\]
Set \(A_0=3m^2+10mn+9n^2\). The identity
\[
                     3A_0=(3m+5n)^2+2n^2
\]
shows directly that each \(q\ge5\) dividing this numerator already splits in \(\mathbf Q(\sqrt{-2})\): such a \(q\) does not divide \(n\). The common splitting in all the fields \(\mathbf Q(\sqrt{-p})\), the oriented shallow-level character, and the full \(4P\) or \(8P\) norm-coordinate divisibility retain their separate hypotheses and conclusions. No upper bound on the index or on either contact support has been proved here.

## Verification and sources

The full immutable inputs are [the contact-side proof](https://github.com/Rogerhu12/math-research-public/blob/cc714c16beca4990ddee2601892a6ff50af25dd3/topics/serre-uniformity/notes/2026-12-08-the-two-actual-sides-of-an-eisenstein-cubic-contact.md) and [the oriented-discriminant proof](https://github.com/Rogerhu12/math-research-public/blob/e717f129f1cb92a59b89d08c885be2be8f482c40/topics/serre-uniformity/notes/2026-12-08-one-oriented-discriminant-character-for-both-eisenstein-contact-sides.md), both read in full by the root reviewer and independently by the second reviewer.

The root directly checked Fukuda–Yoshikawa, Corollary 4.5, Remark 4.9 and Theorem 5.1; Freitas–Kraus, Theorem 1(i) in arXiv:1607.01218v5; and Freitas–Mocanu, Propositions 8.1 and 8.5 with their proofs in arXiv:2509.04294v4. In addition to the algebraic arguments above, all 48 conjugations of \(\mathfrak{sl}_2(\mathbf F_2)\) by \(\mathrm{GL}_2(\mathbf F_2)\), the 16 transposition-intertwining identities, and the complete fixed and anti-fixed lattices modulo four and eight have been checked exactly. Their unit norms are respectively \(1\) and \(3\), with no loss of two-adic precision. The two polynomial factorizations in Appendix B have been checked coefficient by coefficient.
