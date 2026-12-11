# R1981 — The powers of one motivic unit on the two marked Robert coverings

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-powers-of-one-motivic-unit-on-the-two-marked-robert-coverings.md)。以下保留全部证明正文。

# The powers of one motivic unit on the two marked Robert coverings

Use \(C:y^2=x^3+225\), \(A:y^2=x^3+784\), \(F=K(\sqrt[3]{15/28})\), the marked isomorphism \(i:A_F\to C_F\), and the actual motivic Rankin–Eisenstein element \(\Xi\) of [the motivic cubic unit and the two global Robert classes](../notes/2026-12-11-the-motivic-cubic-unit-and-the-two-global-robert-classes-on-the-same-pair-of-curves.md). Fix its rational \(h^1(C)\otimes h^1(A)\) projection on the compact product. Define on \(C\times A\) the normalized line
\[
 L_i=\big((P,Q)\mapsto P+iQ\big)^*\mathcal O_C([0])
                    \otimes\operatorname{pr}_1^*\mathcal O_C([0])^{-1}
                    \otimes\operatorname{pr}_2^*\mathcal O_A([0])^{-1}
\]
with the axis rigidifications; a constant line has no effect on its divisor class. Choose \(b=\langle c_1(L_i),\Xi\rangle\in F^\times\otimes\mathbf Q\), the product in motivic cohomology followed by pushforward to the field. This is the old cubic motivic unit, with graph \(\Gamma_{-i}\) rather than \(\Gamma_i\). Its sign as an additive unit changes with the sign of \(i\). This does not change its rank or its norm-one condition. Fix a common nonzero integer on the motivic side to get a genuine non-torsion unit as in that proof and use the same multiple throughout. We describe one specific lattice in the rank-one group \(\mathbf Q b\). It uses powers of the displayed line with its physical covering identifications.

Fix a sufficiently large inert prime \(p\), an integer \(a\ge1\), \(m=p^a\), and \(n\ge a\). For \(F_n=FK_n\) in the anticyclotomic tower, let \(x_n\in H^1(F_n,C[m])\) and \(y_n\in H^1(F_n,A[m])\) be the reductions of the following integral global classes:
\[
 x_n=z_{C,n},\qquad
 y_n=\sum_{j=0}^{p^n-1}\binom j2\gamma^j z_{A,n}.
\]
Here \(\gamma\) acts on \(K_n\) and fixes \(F\). The \(z\)'s are the original two norm-compatible Robert systems with the normalizations of the preceding result. Take their associated *marked \(m\)-coverings* \(f_x:X\to C\), \(f_y:Y\to A\), and write \(f=f_x\times f_y\). Thus over the algebraic closure the cover maps are multiplication by \(m\), with descent twisted by the cocycles \(x_n,y_n\). Let \(\overline L_i^{\,m}\) on \(\overline X\times\overline Y\) denote the transported \(m\)th power of the indicated line. Changing the covering identification by an \(m\)-torsion translation preserves this line class.

**The exact obstruction on the marked product.** The line \(\overline L_i^{\,m}\) is invariant in geometric Picard but may have a Brauer obstruction to descent as a line bundle. Its obstruction, up to reversing the convention for the obstruction map on the Picard group, is the *actual* cup
\[
 \Delta_{a,n}=x_n\cup_{e_m}i_*y_n\in\operatorname{Br}(F_n)[m].
 \tag{1}
\]
One can use the following cochain convention to specify the sign. Take the theta group of automorphisms of the total line covering translations, and the obstruction cocycle \(s_g\,{}^gs_h\,s_{gh}^{-1}\). In this convention (1) has the displayed sign. The two axes have canonical splittings \(S_u,T_v\), because the Poincaré biextension to the \(m\)th power is the pullback by multiplication by \(m\) in either one of its variables. These splittings are defined over \(F\). They satisfy
\[
 S_u T_v S_u^{-1}T_v^{-1}=e_m(u,iv).
\]
For example identify the two elliptic factors by \(i\) over the complex numbers, normalize their lattice to \(1,\tau_0\), and write
\(u=(a_1+b_1\tau_0)/m\), \(iv=(a_2+b_2\tau_0)/m\).
In the analytic frame the Poincaré line to the \(m\)th power has multiplier \(\exp(-2\pi i m w)\) under \(z\mapsto z+\tau_0\), and \(\exp(-2\pi i m z)\) under \(w\mapsto w+\tau_0\). Lifts along the axes have respective multipliers \(\exp(-2\pi i b_1w)\), \(\exp(-2\pi i b_2z)\). Thus their commutator is \(\exp(2\pi i(a_1b_2-b_1a_2)/m)\), the positive Weil pairing. Taking the section \(s_g=T_{y_n(g)}S_{x_n(g)}\) now gives exactly \(e_m(x_n(g),i g y_n(h))\). In particular this computes descent on a specified Poincaré graph rather than choosing an abstract identification of two one-dimensional cohomology groups.

Let \(B_1,B_\delta\) denote the two integral global convolutions in the preceding result and \(B=B_1-B_\delta/\delta\). At \(t=\gamma-1\),
\[
 \operatorname{Cor}_{F_n/F}\Delta_{a,n}=[t^2]B_1\bmod p^a
 \quad\text{in }\operatorname{Br}(F)[m].
 \tag{2}
\]
Indeed \(1+t\) has \(p^n\)th power 1 modulo \((p^a,t^3)\). Consequently quadratic coefficient extraction on the finite group ring is the weighted sum with exactly the displayed \(\binom j2\), and the projection formula gives (2). Equation (1) uses reductions of integral Tate classes. Away from \(p\) their local cup before reduction vanishes: rational local \(H^1\) of the elliptic Tate representation vanishes and the local degree-two Tate target is torsion-free. Hence \(\Delta_{a,n}\) has support in the three primes above \(p\). Each is totally ramified from \(F\) to \(F_n\). Local Brauer corestriction preserves the Hasse invariant rather than multiplying it by \(p^n\), and there is only one place above each of the three base places. The global Hasse exact sequence shows that corestriction is injective on these supported Brauer classes. In particular (2) computes the order on the actual covering field \(F_n\).

For the generator \(\tau r=\omega r\) of \(\operatorname{Gal}(F/K)\), we have \(2\tau B_1=-B_1-B_\delta\). Thus the valuations of the two \(\mathbf Z_p\)-coordinates of \(B\) at the real-marked place determine the least valuation of \(B_1\) at the three places. More explicitly the coordinates are \(B_1(w)\) and \(B_\delta(w)=-B_1(w)-2(\tau B_1)(w)\), and the third local invariant of \(B_1\) is the negative of the other two. The matrix uses only \(p\)-units. Also \(1,\delta^{-1}\) form a \(\mathbf Z_p\)-basis of the unramified quadratic coefficient ring at \(p>3\). In the notation of the previous note put
\[
 \rho_p=v_p\big(\overline J_p\lambda_v[t^2]\mathcal L_C\big),
 \qquad v_p(0)=+\infty .
\]
By integrality of the original convolutions, \(\rho_p\ge0\). The quadratic formula and (2) give
\[
 \operatorname{ord}(\Delta_{a,n})
       =p^{\max(0,a-\rho_p)}.
 \tag{3}
\]
This is independent of the choice \(n\ge a\).

**The integral group of graph powers seen by the motivic unit.** For an integer \(k\), a line bundle \(L_{a,n,k}\) over \(X\times Y\) whose transported geometric class is \(\overline L_i^{\,mk}\) exists exactly when \(\operatorname{ord}(\Delta_{a,n})\mid k\). This follows from the obstruction just calculated and the Picard–Brauer exact sequence. Once the line bundle class exists it is unique, by Hilbert 90. If it exists, the projection formula on the actual covers gives
\[
 \big\langle c_1(L_{a,n,k}),\, f^*\Xi\big\rangle
          = b^{\,m^3k}
          \quad\text{in }F_n^\times\otimes\mathbf Q,
 \tag{4}
\]
in multiplicative notation on the right. To calculate the exponent, \(f\) is finite flat of degree \(m^4\) and its pullback of \(L_i\) has transported geometric class \(\overline L_i^{\,m^2}\). Thus \((L_{a,n,k})^{m}=f^*(L_i^k)\) in \(\operatorname{Pic}(X\times Y)\), again by injectivity into geometric Picard. Applying the divisor norm gives \(\operatorname{Norm}_f L_{a,n,k}=L_i^{\,m^3k}\) modulo \(m\)-torsion in Picard. Such torsion vanishes on pairing with the rational motivic class. The proper pushforward of the product proves (4). One can work with fixed integral multiples and take values modulo roots of unity to obtain the same cyclic subgroup inside \(F_n^\times/\mu(F_n)\).

Since \(b\) has infinite order, the subgroup of \(\langle b\rangle\) obtained by (4) from all descended powers \(\overline L_i^{\,mk}\) is exactly
\[
           \left\langle b^{\,p^{\,3a+\max(0,a-\rho_p)}}\right\rangle .
 \tag{5}
\]
No claim is made about all motivic classes or all line bundles on the coverings. Equation (5) uses this fixed primitive Rankin–Eisenstein class and the specified transported graph powers. The \(3a\) term is the exact covering contribution already present when descent in (1) is unobstructed. It cannot be charged to the unknown derivative.

There is a different, prior obstruction if the \(m\)th power is omitted. For torsor classes \(\bar x,\bar y\) in \(H^1(F_n,C),H^1(F_n,A)\), the geometric Néron–Severi class of \(L_i^j\) has obstruction in \(H^1(F_n,\operatorname{Pic}^0(\overline C\times\overline A))\) given, up to the sign of the polarization, by
\((j i\bar y,j i^{-1}\bar x)\). This follows by translating the biextension in its two axes. Thus invariance of the unscaled geometric Picard class cannot be deduced from vanishing of its subsequent Brauer obstruction. At \(j=m\) both contributions to this first obstruction are killed, and (1) retains the marked \(m\)-division data even for coverings that are trivial as elliptic torsors.

More precisely let \(k'=F_n\), \(Z=X\times Y\), and let
\[
 D_{X,Y}=\partial_Z\bigl((\operatorname{Pic}^{0}\bar Z)^{G_{k'}}\bigr)
       \ \subset\ \operatorname{Br}(k').
\]
Any invariant line class in the Néron–Severi slot of \(\overline L_i^{\,mk}\) differs from it by a point of
\((\operatorname{Pic}^0\bar Z)^{G_{k'}}=C^\vee(k')\times A^\vee(k')\). Since \(\partial_Z\) is a homomorphism, an arbitrary representative of this slot can descend exactly when \(k\Delta_{a,n}\in D_{X,Y}\). Pullback from each torsor along its projection identifies this subgroup with the sum of their two individual Picard–Brauer boundary images. Formula (3) is the order in the Brauer group itself; the order modulo \(D_{X,Y}\) can be smaller. The axis rigidifications define the initial line and its canonical deck splittings on the split product. No pair of rational origins on \(X,Y\) is assumed; the class specified by the markings is what descends when (1) vanishes. Uniqueness there is uniqueness of the line bundle up to isomorphism. An isomorphism can still be multiplied by a field scalar.



There is a useful integral restriction on such corrections. Both of the fixed-base groups \(C^\vee(F)\) and \(A^\vee(F)\) have zero image in \(D_{X,Y}\) for these marked covers. For a point its Picard boundary on a torsor is, up to the choice of polarization sign, the local Tate pairing of the torsor with the point. This can equally be computed by cupping the \(m\)-covering cocycle with the Kummer cocycle of the point. These are reductions of integral classes, so the calculation above gives support only at \(p\). For the first factor corestriction sends this pairing to the one with \(x_0=z_{C,0}\), whose localization vanishes since \(\mathrm{loc}\,z_C=t^2Y\). For the second factor corestriction of \(y_n\) is \(\binom{p^n}{3} z_{A,0}\bmod m=0\). The injectivity on supported Brauer classes used in (2) proves both assertions. In fact for any \(0\le l\le n-a\) the points of \(A^\vee(F_l)\) have zero boundary on \(Y\). Under \(\operatorname{Cor}_{F_n/F_l}\), the coefficient of \(\gamma^j z_{A,l}\) in \(y_n\) is
\(\sum_{k=0}^{p^{n-l}-1}\binom{j+p^l k}{2}\). The power sums of \(1,k,k^2\) in this expression are all divisible by \(p^{n-l}\) in \(\mathbf Z_p\) because \(p>3\). The local corestrictions at the three places are still injective on their supported subgroup. At the full level the points of \(C^\vee(K_n)\) and \(A^\vee(K_n)\) also have zero boundary: the corresponding supported global Brauer vector is invariant under the transitive three-place permutation \(\operatorname{Gal}(F_n/K_n)\), and its three entries sum to zero. These arguments allow all the indicated points as Picard corrections while preserving exactly (3). They do not impose a rank bound on \(C^\vee(F_n)\) or \(A^\vee(F_n)\).

The question of finiteness of the whole usual primary group on infinitely many study primes now corresponds, on this family, to a strict containment of (5) in \(\langle b^{p^{3a}}\rangle\) at some depth for infinitely many \(p\). The fixed motivic unit is always nonzero and the cross-pairing in (4) is literal. Proving that strict containment across the varying primes still requires an independent input on descent of the marked graph powers.
