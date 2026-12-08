# R1341 — 原 Heegner 映射的两种 Frobenius 像及目标提升障碍

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-actual-frobenius-images-of-the-marked-heegner-map-and-its-target-obstruction.md)。以下保留全部证明正文。

# The two actual Frobenius images of the marked Heegner map

Let \(K=\mathbf Q(\sqrt{-3})\). Use the entire marked Heegner map \(b:X\longrightarrow A\), \(A:y^2=x^3-72\), of the [fixed two-torsion calculation](../notes/2026-12-08-the-complete-two-digit-heegner-residue-at-one-fixed-two-torsion-target.md). It comes from the specified \(B=E_{-8}\) row for the \(E=E_{-648}\) problem, with its complete old projectors. Clear a fixed denominator to realize the map in the integral CM Hom group over a fixed number field. Rescale its logarithm back by that same factor at the end. The fixed good exclusions include primes of bad reduction of this data, primes dividing the degree of \(b\), and primes where the chosen marked \(t\)-chart is not étale at \(P\). Write \(b^*\omega_A=f\,dt\), with \(\omega_A=dx/(2y)\), on the marked curve; \(f\) is a fixed rational function. At the specified point \(P\), \(t(P)=0\), and the full row has ramification \(e\ge3\), so \(\operatorname{ord}_P f=e-1\). Write \(L\) for the target group logarithm centered at \(b(P)\), with \(dL=f\,dt\). The semilinear conjugates of the curve, map, differential and mark below always travel together. They need not be fixed in the finite old field.

For all sufficiently large \(p\), put \(\epsilon=(-3/p)\), \(m=p-\epsilon\), and let \(\tau=t+O(t^4)\) be the fixed horizontal ratio for \(E_t:y^2=x^3+t x+1\). Use \(I_p=m[\tau^m]L\). By the [crystalline wedge formula](../notes/2026-12-08-the-complete-heegner-residue-from-one-relative-crystalline-frobenius-matrix.md) one has, in characteristic zero,
\[
 I_p=\operatorname{Res}_P Q^{1-\epsilon p}\,dL,\qquad
 Q=Z/g_p,\qquad Z=-6F_{21}/(pF_{22}).                              \tag{1}
\]
Here \(F\) is Frobenius for the actual relative de Rham cohomology of \(E_t\) evaluated at \(a=t^p\) and \(\Delta(t)=27+4t^3\). The unit \(g_p\) is exactly the one in that formula. The ordinary unit-root square in \(g_p\) belongs to \(E_1\). The ordinary Frobenius on the target \(A\) used below can differ from it by the old twist. Infinitude of the entire usual \(p\)-primary Tate–Shafarevich group of \(E\) forces \(I_p\in p^2\) by the original ordinary or inert comparison.

## Comparing the two source Frobenius lifts

Work over the completion of an unramified large-prime coefficient ring. On a smooth étale affine open of \(X\) over the \(t\)-line, the map \(a:t\mapsto t^p\), with Witt Frobenius on the coefficients, lifts the relative Frobenius uniquely to the formal étale chart. We denote this map by \(\phi_a:X\to X^\sigma\). This existence follows by formal étaleness starting from relative Frobenius modulo \(p\); the open may be chosen to contain \(P\). On a dense ordinary open there is a second lift \(\phi_s\), the quotient by the connected order-\(p\) subgroup of the elliptic modular object. Transport the full prime-to-\(p\) marking; on the rigidified chart let \(s=\phi_s^*t^\sigma\). Then \(s=a+p\delta\). For the short family the target Weierstrass coefficient at degree zero is normalized to one using the lift of the prescribed residue of a sixth root, possible étale-locally since \(p>3\). Equivalently, on the ordinary generic chart the quotient has the unique étale lift of the target chart point prescribed by relative Frobenius. This construction and the formulas below descend on overlaps. One can also characterize the underlying \(j(s)\) as the connected root of the integral modular equation \(\Phi_p(j(t),j(s))=0\), with \(j(s)\equiv j(t)^p\). Generically this root is simple by Kronecker's congruence. No root at the supersingular center is selected by a simple-root assertion.

Let \(F_s\) denote the crystal for the lift \(s\). It is the pullback by the actual quotient isogeny in its normalized target frame. In particular its lower left entry is zero and its lower right entry is a unit on the ordinary locus. The Taylor isomorphism of the Gauss–Manin connection takes a class evaluated at \(a\) to its expansion at \(s\), and \(F_a\) is \(F_s\) composed with this isomorphism. Consequently \(F_{21}/F_{22}\) is the ratio of the two lower Taylor entries. Put \(x=a-s\), \(k=9/(2\Delta)\), and \(d=t^2/\Delta\). In the column convention \(\nabla\omega=-d\omega+k\eta\) and the lower diagonal entry for \(\nabla\eta\) is \(d\). Hence \((M^2)_{21}=0\) for the trace-zero connection matrix \(M\). The two lower Taylor entries are \(x k(s)+x^2 k'(s)/2+O(p^3)\) and \(1+x d(s)+O(p^2)\). Indeed all iterated covariant derivatives are integral on this open before division by factorials and \(n-v_p(n!)\ge3\) for \(n\ge3\) and \(p\ge5\). Expand \(s=a-x\); then
\[
 {F_{21}\over F_{22}}
 =xk(a)+x^2\{-k'(a)/2-k(a)d(a)\}
 =\frac{9x}{2\Delta(a)}+\frac{45a^2x^2}{2\Delta(a)^2}
 \pmod{p^3}.
\]
Thus the complete two digits of the normalized wedge are
\[
 Z=\frac{27\delta}{\Delta(a)}
       -\frac{135p\,a^2\delta^2}{\Delta(a)^2}\pmod{p^2}.             \tag{2}
\]
This equality holds in the generic ring of integral functions and therefore in its meromorphic localization modulo \(p^2\). In particular it can be read as a Laurent expansion at an inert supersingular \(P\). To do so extend \(\delta\) meromorphically by solving (2), whose linear coefficient is a unit on the smooth affine \(t\)-line. The right hand side uses the genuine meromorphic \(F_{21}/(pF_{22})\) there. This is not an analytic extension of the canonical subgroup through \(P\).

## A difference on the original elliptic target

Form on the ordinary open the point
\[
 D=b^\sigma\circ\phi_s-b^\sigma\circ\phi_a\in A,\qquad
 J=\frac1p\log_A D.
\]
Both terms reduce to the same point. Thus \(D\) is a point of the kernel of reduction on the entire open, not a difference of two independently chosen logarithms. The target coordinate \(v=-x_A/y_A\) is integral there after pullback and belongs to \(p\mathcal O\). Its Néron logarithm is \(v+O(v^7)\) on this short \(j=0\) model, with \(n\)-th coefficient in \(n^{-1}\mathcal O\). In particular \(\log_A D/p\equiv v(D)/p\bmod p^2\); construction of \(D\) to three digits suffices. Its integrality comes from reduction to the identity and the logarithm bound. This also applies to the target differences in the next section.

Put \(u=\phi_a^*(f^\sigma)\), \(v_1=\phi_a^*(\partial_{t^\sigma} f^\sigma)\). The invariant differential of the common target gives Taylor integration between the two actual nearby points of the marked chart:
\[
 J=u\delta+\tfrac p2 v_1\delta^2\pmod{p^2}.
\]
The same factorial estimate bounds all remaining terms; translation on \(A\) leaves its differential invariant. Inverting at the generic point and substituting into (2) gives the meromorphic integral row
\[
 Q\equiv\mathcal Q=\frac1{g_p}
 \left\{\frac{27 J}{\Delta(a)u}
    -p\left(\frac{27v_1}{2\Delta(a)u^3}
             +\frac{135a^2}{\Delta(a)^2u^2}\right)J^2\right\}
 \pmod {p^2}.                                                        \tag{3}
\]
Here \(u\bmod p=\bar f^p\) is nonzero in the function field. Dividing by \(u\) at this stage is an operation on meromorphic sections: its local expansion at \(P\) has a pole in its inverse. Every displayed denominator is invertible in the Laurent ring over \(\mathcal O/p^2\) if its reduction is a nonzero Laurent series. Identity (3) is thus valid at the prescribed \(P\) including the cancellations there. The ordinary expression for \(J\) itself extends in this meromorphic sense using the preceding quadratic expansion and (2). The exceptional zeros of \(f\) away from \(P\) have not been deleted from a global residue equality. Equations (1) and (3) in particular replace \(Q\) by \(\mathcal Q\) inside the complete local power to two digits. The replacement is valid also for the negative split exponent since \(\bar Q\ne0\) in the Laurent field.

## The arithmetic differential character of the target for both splitting types

There is a second use of the same integral lift \(\phi_a\), valid on the étale neighborhood including \(P\) regardless of its reduction type. For ordinary \(A\), let \(\pi_A\) be the CM lift of residue Frobenius, with \(v_p(\pi_A)=1\) on \(\omega_A\), and \(\alpha_A=p/\pi_A\). All CM endomorphisms are defined over the enlarged unramified field. At an inert prime \(a_p(A)=0\) and relative Frobenius squared on the reduction of the rational model \(A\) is \([-p]\). Define
\[
 H=\begin{cases}
 p^{-1}\log_A\big(b^\sigma\circ\phi_a-[\pi_A]b\big),&\epsilon=1,\\
 p^{-1}\log_A\big(b^{\sigma^2}\circ\phi_a^{(2)}+[p]b\big),&\epsilon=-1,
 \end{cases}                                                        \tag{4}
\]
where \(\phi_a^{(2)}\) means the composite with its semilinearly transported second copy. Both differences reduce identically to the origin, by naturality of relative Frobenius for the entire \(b\). At a split prime the rational Frobenius endomorphism of the special elliptic curve is in its CM ring and is the specified lift: its differential is zero modulo \(p\) and its characteristic polynomial is \(X^2-a_p(A)X+p\). Its ordinary companion is separable on reduction and cannot be substituted. The two cases of (4) are the evaluation on this chosen lift of the original target arithmetic differential character of [Buium–Poonen, §4.3 (4.8), §4.6 (4.16) and §4.7](https://math.mit.edu/~poonen/papers/local.pdf). Their order-one nonunit root \(up\) is \(\pi_A\); the order-two middle coefficient vanishes here. The algebraic group formulas (4) establish the normalization also when the old number field is not completely split at \(p\), with \(\sigma\) on all old coefficients.

On the completed disk \(\phi_a^*t^\sigma=t^p\) exactly. Its value at \(P\) is \(P^\sigma\): the section of the fixed finite étale chart over \(t=0\) with its prescribed reduction is unique. Centering at that value, the two formal identities in characteristic zero are
\[
 H-H(P)=
 \begin{cases}
 p^{-1}\{ L^\sigma(t^p)-\pi_A L(t)\}
       =-(\pi_A/p)L(t)+O(t^{ep}),&\epsilon=1,\\
 p^{-1}L^{\sigma^2}(t^{p^2})+L(t)
       =L(t)+O(t^{ep^2}),&\epsilon=-1.
 \end{cases}                                                         \tag{5}
\]
The error order is an order in the formal parameter, with no claim that each error series divided by \(p\) is separately integral. Let \(\lambda_p=-\pi_A/p\) or \(1\), respectively. Thus \(m[\tau^m]H=\lambda_p I_p\) exactly, as \(\tau/t\) is a unit series and \(ep>p+1\). Likewise \(\operatorname{ord}_P Q^{1-\epsilon p}=-m\), so integrating against the full derivative gives
\[
 \lambda_p I_p=\operatorname{Res}_P Q^{1-\epsilon p}\,dH
 \equiv\operatorname{Res}_P\mathcal Q^{1-\epsilon p}\,dH
 \pmod{p^2}.                                                         \tag{6}
\]
A constant in \(H\) has no effect. While the calculation of \(\mathcal Q\) in (3) uses both Frobenius lifts, (4) uses only the integral coordinate lift. The canonical-lift reciprocity theorem for an ordinary modular source in Buium–Poonen's Theorem 3.5 states a criterion for combinations of values at canonical-lift points of an appropriate open. It does not assert nonvanishing of the coefficient in (5) at the prescribed single point. At an inert center the underlying elliptic curve of the modular object is supersingular.

## A nonzero global obstruction in the exact Heegner component

For a smooth curve \(Y\) over an unramified base define \(\operatorname{DI}_Y\in H^1(Y_k,F^*T_{Y^\sigma_k})\) by the differences of local lifts of relative Frobenius over \(W_2\), divided by \(p\). Use the ordering \((\phi_s-\phi_a)/p\) on the overlap above. Its vanishing is equivalent to a global Frobenius lift over \(W_2\): changing local lifts by Frobenius derivations gives all coboundaries. With invariant target differential the coefficient sheaf for \(Y=A\) is \(\mathcal O_A\). The functoriality
\[
 (F^*db)_*\operatorname{DI}_X=b^*\operatorname{DI}_A
\]
has the same convention as [Dupuy–Zureick-Brown, Theorem 1.2](https://www.numdam.org/item/10.5802/jtnb.1086.pdf), which treats smooth morphisms or closed immersions. For the present ramified map the required formula follows directly: compose source and target local lifts with the genuine map \(b\); the two composites have identical reductions, and their divided differences are local Frobenius derivations along \(b\). Their coboundary is the difference of the displayed two classes. This argument includes the ramification of \(b\).

At every sufficiently large inert prime \(\operatorname{DI}_A\ne0\). In fact a hypothetical global Frobenius lift \(G\) gives a regular invariant differential \(G^*\omega_A/p\bmod p=c\,\bar\omega_A\). Cartier of this form is the target differential in its Frobenius frame: locally \(G^*z^\sigma=z^p+p h\), giving \(z^{p-1}dz+dh\) on divided pullback of \(dz^\sigma\), and the statement for a general differential follows by semilinearity. Supersingularity gives \(C_A\bar\omega_A=0\), a contradiction. Serre duality in genus one and trace for the fixed map now give
\[
 \langle b^*\operatorname{DI}_A,b^*\bar\omega_A\rangle_X
 =(\deg b)\langle\operatorname{DI}_A,\bar\omega_A\rangle_A\ne0.       \tag{7}
\]
This uses the original map and holds for every sufficiently large inert \(p\). At ordinary \(p\) the CM Frobenius lift exists on \(A\), so this obstruction on \(A\) vanishes.

On the overlap of the ordinary and integral source charts, the particular cocycle after applying \(F^*db\) is \(\bar J=\bar\delta\,\bar f^p\). At the specified inert point (2) shows \(\bar\delta\) has a simple pole: \(\Delta(0)\) is a unit and \(Q=t^{-1}+O(1)\) with unit leading coefficient modulo \(p\). Thus \(\bar J\) is regular there of order \(p(e-1)-1\). In particular this component of the actual Čech representative contributes zero at \(P\) against the regular test \(b^*\bar\omega_A\). The native first digit instead satisfies the exact local identity
\[
 I_p\bmod p=\frac{27}{\bar g_p}\operatorname{Res}_{P}
     \bar J\left(\frac{1}{t\Delta(t)\bar f}\right)^p
                  b^*\bar\omega_A.                                    \tag{8}
\]
Indeed \(\bar Q^p-t^{-p}\) is regular, \(\bar Q\,b^*\bar\omega_A\) is regular at \(P\), and \(\Delta(t^p)=\Delta(t)^p\) modulo \(p\). The function inside the parentheses is the reduction of a fixed rational function on \(X\). The test in (8) has pole order \(ep-e+1\) at \(P\), before counting its other poles. Allowing poles of just this order there already kills \(H^1(X_k,\mathcal O((ep-e+1)P))\) for large \(p\), by Serre duality. In particular (7) cannot be paired with this meromorphic test by ordinary proper Serre duality. One would have to compute the other local contributions with a chosen meromorphic representative. Formula (6) retains both digits without this substitution. The nonzero proper pairing (7) alone gives no assertion that \(I_p\) is nonzero modulo \(p^2\) for infinitely many \(p\).

The scalar in (7) also has a crystalline calibration. On a good affine cover of \(A\) choose integral local Frobenius lifts \(G_i\). A Čech–de Rham representative of \(\Phi_A\omega_A/p\bmod p\) has local differentials \(G_i^*\omega_A/p\), and on an overlap its functions are the first-order Taylor difference of the two lifts divided by \(p\), contracted with the Frobenius transport of \(\omega_A\). This follows by integrating the invariant differential between the two lifts into the same target point modulo \(p\): the degree at least two terms in a Taylor primitive are zero after division by \(p\) and reduction. Therefore the projection of the divided crystalline class to \(H^1(A,\mathcal O_A)\) is exactly \(\operatorname{DI}_A\) in this frame, up to reversing the Čech difference convention on both sides. For \(r^6=-72\), the isomorphism \(E_1\to A\) gives \(\omega_A\mapsto r^{-1}\omega_1\) and \(\eta_A=x_A\omega_A\mapsto r\eta_1\). The inert factor of (7) is consequently
\[
 \pm\,(\deg b)\,\frac{C_p}{p\,r\sigma(r)}
          \langle [\eta_A],[\omega_A]\rangle_A \pmod p.                \tag{9}
\]
The sign agrees with the ordering of the Čech and Serre pairings. The last pairing is a fixed unit. Since \(\sigma\zeta=\zeta^{-1}\) for \(\zeta^6=1\) at these inert primes, the scalar is independent of the chosen sixth root. This supplies the size of the complete proper pairing without treating the meromorphic test in (8) as a proper dual vector.
