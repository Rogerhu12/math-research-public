# The first divided bidifferential under the fixed norm-five change of axes

Let \(p\equiv11\bmod12\) be sufficiently large and put \(n=p+1\). Use the same physical parameter \(dz=dx/(2y)\) on \(E_1:y^2=x^3+1\) for both sections. Take \(f=s_{-648}\) and \(g=s_{81}\), in their common degree \(m=72\) chart after pullback by \([2]\), and write \(u_j=f^{(j)}(0), v_j=g^{(j)}(0)\). The same calculation below holds for any two full \(\mu_6\)-invariant sections of the same positive degree \(m\) with \(u_0=0\) and the stated integral jet normalization. In the original pair \(u_0=0,\ v_0=1\), and \(u_j=v_j=0\) unless \(6\mid j\). Both jet arrays are integral away from a fixed denominator, by shifting to the regular half-period frame of [the unary differential recurrence](2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md).

For a polynomial in two commuting indeterminates put \(E(X^iY^j)=u_i v_j\) and extend \(E\) linearly. Put \(L=aX+bY,\ K=cX+dY\) with integer coefficients satisfying \(ac+bd=0,\ a^2+b^2=c^2+d^2=t\); in the application the two columns of the norm-five matrix give \((a,b)=(1,-2),\ (c,d)=(2,1)\) and \(t=5\). The evaluated operator \(E((LK)^n)\) is the actual bidegree \((n,n)\) mixed derivative of \(f(az+cw)g(bz+dw)\). For the rank-two target's native bad-prime condition the [signed interpolation bound](2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md) and the calibrated [same-degree square](2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md) give \(u_n,u_{2n}\in p^2\mathcal O\). Indeed \(n,2n\) are both divisible by twelve, the reference jets are units by the restricted-power formula with \(k=1,2<p\), and each normalized central-value ratio has valuation at least four. The fixed comparison constants and their powers are units at these primes. For general sections impose \(u_n,u_{2n}\in p^2\mathcal O\) as hypotheses.

With \(\kappa_p=\binom{(p-1)/2}{(p-2)/3}\bmod p\), the exact first divided relation is
\[
 \frac{E((LK)^n)}p\equiv m t \kappa_p
    \frac{E(L^n)+E(K^n)}p\pmod p .                                     \tag{1}
\]
On the right \(E(L^n)=(f(az)g(bz))^{(n)}(0)\), and the second term uses \(c,d\). The orthogonality of the two columns is essential. Their common degree \(mt\) on each restriction is fixed.

To prove (1), write \(L^{[p]}=a^pX^p+b^pY^p\) and \(H_L=(L^p-L^{[p]})/p\in\mathbf Z[X,Y]\). Likewise define \(K^{[p]},H_K\). Then
\[
 (LK)^n\equiv LK L^{[p]}K^{[p]}
             +p LK(H_L K^{[p]}+H_K L^{[p]})\pmod{p^2}.
\]
After \(E\) the first term uses only \(u_{2n}v_0,u_nv_n,u_0v_{2n}\). The other candidate indices have a nonzero residue modulo six in one of the two slots, since \(p\equiv-1\bmod6\). Our hypotheses make this entire first term zero modulo \(p^2\). For any integral polynomial \(T\), the original inert restricted iterate at the origin in the regular frame gives
\[
 E(X^p T)\equiv m\kappa_p E(\partial_X T),\qquad
 E(Y^p T)\equiv m\kappa_p E(\partial_Y T)\pmod p .
\]
This follows term by term from \(u_{p+j}\equiv m\kappa_p j\,u_{j-1}\) (and the corresponding formula for \(v\)), including \(j=0\). Reducing \(c^p,d^p\) to \(c,d\), the term containing \(K^{[p]}\) is thus \(m\kappa_p E(D_K(LK H_L))\), with \(D_K=c\partial_X+d\partial_Y\). Orthogonality gives exactly
\[
 D_K(LK H_L)=t L H_L - LK(ca^pX^{p-1}+db^pY^{p-1}).
\]
Indeed \(D_KL=0,\ D_KK=t\) and differentiate \(L^p-L^{[p]}\) over \(\mathbf Z\) before dividing by \(p\). The last two terms after evaluation can only involve \(u_nv_0\) or \(u_0v_n\): for example \(X^{p-1}LK\) has second exponent \(0,1\) or \(2\), and only zero survives the two original unit projections. Both evaluations vanish modulo \(p\). The contribution from \(L^{[p]}\) with the two axes interchanged is \(m\kappa_p t E(K H_K)\). Finally \(LH_L=(L^n-L L^{[p]})/p\); the omitted term after evaluation uses only \(u_n v_0,u_0 v_n\), both zero modulo \(p^2\). Interchanging \(L,K\) finishes (1) and also proves the indicated individual divisions are integral.

Geometrically, if \(F=f(z+2w)g(-2z+w)\), then \(F\) is in the line of degrees \((360,360)\) on \(E_1^2\) with zero mixed polarization. On the other side, pullback of a pair of degree-120 sections along \((z,w)\mapsto(\delta z,\delta w)\), \(\delta^2=-3\), gives that same polarization. The original bidegree of the untransformed left-hand pair is recovered by \(5^{-2n}((\partial_z+2\partial_w)(-2\partial_z+\partial_w))^n\) on \(F\). Evaluating a different bidifferential requires the mixed terms above. To use a finite old projector on (1) one must verify its action on *the complete old tensor*, and retain the hypotheses at the true origin in each row to which this proof is applied. The two restricted derivative values on the right have not been shown to have nonzero sum modulo \(p^2\) at infinitely many primes.

## The full integral section space and the 27 old translates

There is a stronger proof after the change of variables. It applies to the full trace in [the positive binary comparison, (7)–(9)](2026-12-08-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md), including every term from nonzero old points. In the following, a jet means the derivative in the invariant variable \(dz=dx/(2y)\), with its factorial included. We use the same reduced analytic theta frame as the two physical sections.

Let \(m=360\), and let \(V_m\) be the integral lattice of algebraic sections in that frame. Here is an explicit model. Take \(Q_0=(-1,0)\) and the reduced half-period section \(S\) of the unary recurrence, with \(S(0)=1\). Write each section as
\[
       S(z)^mP\big(x(Q_0+z),y(Q_0+z)\big).
\]
In a fixed number field containing the old points and the algebraic coefficients of the compared rows, take the basis \(1,x,\ldots,x^{\lfloor m/2\rfloor}\) together with \(y,xy,\ldots,x^{\lfloor(m-3)/2\rfloor}y\) for \(P\). Their distinct pole orders at infinity give precisely the functions having pole order at most \(m\) and no other pole. Their integral span over the ring of integers localized at a fixed finite set of primes thus supplies a lattice for the entire linear system. In particular the basis has \(m\) elements. Use the tensor product lattice in degrees \((m,m)\). The external tensor products of these basis vectors span all sections on the product, by Künneth for global sections. Each of the 27 fixed old translates in (7) belongs to that lattice after excluding a single further finite set of primes: the reduced translations are rational torsion theta-group operators after a fixed number-field extension and the degree-72 normalizations are the algebraic half-period normalizations. Equivalently one may clear the finitely many algebraic coordinates of the 27 vectors in the product basis. Fixed row-specific common complex scalars can be canceled before using this model. Sixth-root rotations preserve it after the same localization. There is one choice of denominators for all subsequent primes and orders.

Write \(e(s)=s(0)\) and \(j_l(s)=s^{(l)}(0)\). All these functionals are integral on \(V_m\) away from the fixed finite set. Indeed the unary differential operator of R1397 is
\[
       \mathcal L=\partial-x\partial_Z +m Z,\qquad
       \partial=2y\partial_x+3x^2\partial_y,
       \qquad j_l(s)=(\mathcal L^lP)(-1,0,0).
\]
This formula is linear in the arbitrary input \(P\) and requires no finite-character symmetry of the section. For an inert prime \(p>3\) put \(n=p+1\). In (5) of R1397 take the free input \(P\) and the recurrence index 1. The Hasse scalar is zero, and \(\partial^{p-2}x\) vanishes at \(Q_0\) by oddness. The result on the entire lattice is
\[
       j_n-\mu e\in pV_m^\vee,\qquad
       \mu\equiv m\binom{(p-1)/2}{(p-2)/3}\pmod p.                \tag{2}
\]
Any integral lift of the displayed binomial expression can be used. For \(J\in V_m\otimes V_m\) put \(J_{ab}=(\partial_z^a\partial_w^bJ)(0,0)\). Tensoring the *two differences* in (2) gives
\[
       J_{nn}\equiv \mu(J_{n0}+J_{0n})-\mu^2J_{00}\pmod{p^2}.    \tag{3}
\]
The expression on the right is independent modulo \(p^2\) of the chosen common lift, by (2) on each axis. Formula (3) holds for each of the individual translated tensors before applying either angular projection. For these tensors \(J_{00}\) and individual mixed angular coefficients can be nonzero. The proof retains them. More generally, for \(0\le a,b<p\), put \(\mu_a=a!(m\kappa_p)^a\) using an integral lift of \(\kappa_p\). For each basis input, (5) of R1397 with recurrence index \((a-1)p+a\) gives \(j_{a(p+1)}\equiv a m\kappa_p j_{(a-1)(p+1)}\pmod p\). Induction starts from \(e\); there is no angular restriction on the initial section. Applying the resulting congruences on both factors gives
\[
 J_{an,bn}\equiv \mu_b J_{an,0}+\mu_a J_{0,bn}-\mu_a\mu_b J_{00}
                \pmod {p^2}.                                      \tag{4}
\]

Now apply (3) to the complete finite sum in (7), with the weights \(\tfrac16{\bf1}_{E[\delta]}-\tfrac1{18}{\bf1}_{E[\delta^3]}\), followed by the two genuine sixth-root averages. For the original two-curve application take \(p\equiv11\pmod{12}\), so that all the displayed jets occur in the retained archimedean component. Equations (7)–(9) identify the resulting entire tensor with
\[
       J(z,w)=k_1 h_1(\delta z)j(\delta w).
\]
Here \(h_1\) is the true \(E_{-200}\) row, \(j\) is the true \(E_{5625}\) rank-zero row, \(h_1(0)=0\), and \(k_1 j(0)\ne0\). In an algebraic normalization this fixed nonzero product is a unit outside finitely many primes. The section \(j(\delta w)\) lies on the degree-360 line even if \(j(w)\) was originally defined on a cover. Exactly,
\[
 J_{00}=J_{0n}=0,\qquad J_{n0}=k_1j(0)\delta^n h_1^{(n)}(0),\qquad
 J_{nn}=k_1\delta^{2n} h_1^{(n)}(0)j^{(n)}(0).                    \tag{5}
\]
Equation (2) on the numerator implies that \(J_{n0}\) is divisible by \(p\). Consequently
\[
       J_{nn}/p\equiv \mu k_1j(0)\delta^n
                   h_1^{(n)}(0)/p\pmod p .                        \tag{6}
\]
The change of invariant variable is visible here: since \(\delta^p\equiv-\delta\pmod p\), one has \(\delta^n\equiv3\). Thus the restricted scalar for \(h_1(\delta z)\) is \(3\cdot120\kappa_p=360\kappa_p\), agreeing with (2). On the unprojected change of axes with \(f(0)=0\), (3) also gives (1) with \(mt=360\) directly. After the complete old projection the mixed first divided value is exactly the fixed nonzero multiple in (6) of the original \(E_{-200}\) first carry. The 27-point sum removes the other-axis and constant terms through the identities of entire sections. Hence its mixed first divided value and its first-axis first divided value supply one congruence at these primes.
