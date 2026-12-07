# An explicit Mordell point and its inverse Selmer class on the matched negative-square line

Take the original non-CM negative-square family with coprime distinct positive \(u,v\) prime to \(6\), \(U=u+v,\ V=u-v,\ S=UV,\ D=u^2+v^2\), and \(J=-432S^2/(uv)^2\). Use the representative \(C:y^2=x^3-3S^2x+2DS^2\). Suppose \(P=p^h,\ p>37\), is a genuine original exceptional level in the nonsplit normalizer. Thus \(p\equiv2\bmod3,\ p\nmid uv,\ s=v_p S\ge2h\); \(u\) and \(v\) are \(P\)th powers. Write \(A_b:y^2=x^3+b^2\) for the rational cubic twist with the actual \(\mathbf Q\)-isomorphism \(C[P]\simeq A_b[P]\), choosing \(b>0\) cube-free. We use that very isomorphism and its quadratic twists. For a different initial quadratic form of \(C\), transport the final Selmer assertions by the corresponding quadratic twist.

We first give the fixed-sign form when \(uv\) is a square, so both \(u,v\) are squares. The last section gives the rational point and its exact local order for arbitrary endpoints, together with the additional square-free contribution to the height bound. Assume also that the two actual two-division splitting fields of \(C\) and \(A_b\) coincide. Let \(t=U/V,\ z^3=t,\ F=\mathbf Q(z)\). The two matched alternatives give a single \(W\in\{U,V\}\) with
\[
 [b]=[a],\qquad a=S/W^2,\qquad d^3=b/a\quad(d\in\mathbf Q^\times).
\]
Here and below brackets in this displayed formula mean modulo rational cubes. The [matched-line analysis](2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) gives \(3\mid v_p W,\ v_2W\equiv1\bmod3\). In particular \(W=U\) if \(w=v_2S\not\equiv2\bmod3\), since \(v_2U=1,\ v_2V=w-1\). The [two linear contacts](2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md) each have a prime \(q\ge5\) with \(3\nmid v_q S\); equivalently one may use the two-factor result at commit 02cbe19ac158d1162899297a3d8303fe39972c8a. In particular \(a\) is not a rational cube. Put
\[
 R=\prod_{q\ge5,\ 3\nmid v_qS}q,\qquad H=\max(u,v),\qquad
 \sigma=\begin{cases}+1&W=V,\\-1&W=U.\end{cases}
\]

## The original two-descent class is a Mordell–Weil class on a specified sign

On \(E_{\sigma,a}:y^2=x^3+\sigma a^2\) take the **rational** point
\[
  Q=(-\sigma,\;2\sqrt{uv}/W).
\]
Indeed \(\sigma(a^2-1)=4uv/W^2\). Multiplication of coordinates by \(d^2,d^3\) identifies this curve with \(A_b^{(\sigma)}\). Thus the point for \(W=U\) lives on the negative quadratic twist. In the same cubic field \(F\) the real two-root of \(E_{\sigma,a}\) is \(-z^2\) for \(W=V\) and \(z^{-2}\) for \(W=U\). Under the usual two-descent the true class of \(Q\), in both cases, is
\[
 [z^2-1]=[\xi_+\xi_-]\quad\hbox{in }F^\times/F^{\times2},
 \qquad \xi_\pm=z^2\pm z+1.
\]
The identity follows from \((z^2-1)\xi_+\xi_-=t^2-1=4uv/V^2\), a rational square. The rational change of coordinates multiplies the descent value by a square. The [first escaping two-adic quotient, §§5–7](2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) proves that \(\xi_+\xi_-\) is nontrivial and is the class of \(P_++P_-\) for \(P_+=(S,2vS),P_-=(-S,2uS)\) on \(C\). This also proves \(Q\) is nontorsion: \(E_{\sigma,a}\) has no rational two-torsion because \(a\) is not a cube, so all rational torsion is divisible by two. In the negative sign case the class previously put in \(\mathrm{Sel}_2(A_b)\) is consequently realized by a rational point on the negative twist, and by a point of \(A_b(\mathbf Q(i))\). If its image in \(\Sha(A_b)[2]\) is nonzero, restriction to \(\mathbf Q(i)\) kills it. This uses the natural two-torsion identification of the two quadratic twists (over \(\mathbf Q(i)\) the descent coordinates differ by squares).

## Inverse transport on the original rational curve

The global Kummer image of \(d^2,d^3\) times \(Q\) under the comparison
\[
 A_b^{(\sigma)}[P]\ \simeq\ C^{(\sigma)}[P]
\]
belongs to the actual group \(\mathrm{Sel}_P(C^{(\sigma)}/\mathbf Q)\). The order of the resulting class is exactly the order of the residue of \(Q\) in \(E_{\sigma,a}(\mathbf Q)/P\). The global cohomology isomorphism is invertible. Its preservation of this point's local conditions needs the following checks.

* At every pole \(q\mid uv\) we have \(q\ge5,\ q\ne p\), and \(W,a\) are \(q\)-units. In the good model \(E_{\sigma,a}\) the displayed point has reduction \((-\sigma,0)\), a two-torsion point. Since \(P\) is odd, that reduction is \(P\)-divisible; the smooth formal kernel is \(P\)-divisible as well. The entire Kummer class is therefore zero at \(q\), independent of the split sign of the original multiplicative curve.
* At all other finite \(q\ne p\), the two curves are potentially good. After a common extension of degree prime to \(p\) giving good reduction, both Kummer conditions are the unramified condition. Restriction and corestriction descend the assertion, since the Kummer subgroup is stable under corestriction. One may use the finite inertia extensions in the original two-point proof; equivalently the full three-torsion fields give good reduction at \(q\ne3,p\), and the four-torsion fields at \(3\), all of degrees prime to \(p>37\). The quadratic sign changes no such comparison.
* At \(p\) use the original small-ramification good models and the given \(P\)-torsion isomorphism. Over the common good field of ramification index \(e\le12<p-1\), full faithfulness of the finite-flat generic fiber gives the isomorphism of the finite-flat kernels. The local finite-flat Kummer conditions coincide, and descend through an extension of degree prime to \(p\). The sign quadratic character is unramified at the odd prime \(p\). These are the local conditions of [R2112's two-point comparison](../results/R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md), including the finite-flat argument. At the real place odd-order cohomology is zero.

When \(\sigma=-1\), restriction to \(\mathbf Q(i)\) identifies this class with a class in the **minus** eigenspace of \(\mathrm{Sel}_P(C/\mathbf Q(i))\). Restriction, corestriction and the idempotents \((1\pm\tau)/2\) give the usual eigenspace identifications since \(p\) is odd, including at the local Kummer images. Every class obtained by restricting the original rational classes of \(C\) is in the plus eigenspace.

## Its exact local order and a global lower bound with no bound on the pole set

If \(p\nmid W\), the order of the **local** Kummer class at \(p\) is
\[
                 p^{\max(0,h-\lfloor(s-1)/3\rfloor)}.
\]
If \(p\mid W\), it is \(p^{\max(0,h-(2s/3-1))}\), with \(3\mid s\). To see both statements, choose \(c^3=a\) and use \(X=x/c^2,\ Y=y/a\) on \(Y^2=X^3+\sigma\). Over \(\mathbf Q_p(c,\mu_3)\) the residual degree is at most two and \(e\le3\). The fixed \(j=0\) model has supersingular reduction, with numbers of points over \(\mathbf F_p,\mathbf F_{p^2}\) prime to \(p\). Every division of a formal point by \(p^k\) is therefore formal. Its formal logarithm and exponential are inverse isometries on the maximal ideal since \(e<p-1\). For a descended rational point the logarithm divided by \(c\) is rational; this follows from the differential under \((c^2X,c^3Y)\) and the identical formal descent action. Division of this logarithm by \(p^k\) therefore descends exactly when its valuation after division is positive.

If \(p\nmid W\) then \(v_p(a)=s,\ v_p(y(Q))=0\), and the good formal parameter \(-X/Y=-cx/y\) has depth \(s/3\). If \(p\mid W\), rescale already over \(\mathbf Q_p\), since \(3\mid s\) and its units are cubes. The reduced point is \((0,\pm\sqrt{\sigma})\); in the negative case \(p\mid u+v\) with \(u,v\) squares forces \(-1\) a local square. Lift this point by its exact rational three-torsion representative. At that section \(X\) is a uniformizer since \(2Y\) is a unit, so translation by the section gives exact depth \(v_p(X)=2s/3\). The torsion part is \(p^k\)-divisible for all \(k\). This proves the local formulas. In particular \(s\le3h,\ p\nmid W\) gives a nonzero original Selmer class, irrespective of the number of split multiplicative primes. In fact \(p\mid V\) and \(p\nmid U\) for **every** original \(p\) here. Write \(u=x^{2P}, v=y^{2P}\) with positive coprime integers \(x,y\). Each \(q\mid xy\) satisfies the original pole congruence \(q\equiv\chi_M(q)\bmod P\); multiplication gives \(x\equiv\pm1,\ y\equiv\pm1\bmod P\), and so \(u\equiv v\equiv1\bmod P\). Since \(p\mid x^2-y^2\), lifting the exponent gives \(s=v_p(V)=h+v_p(x^2-y^2)\ge2h\). For \(W=U\) the local class is therefore nonzero throughout \(2h\le s\le3h\), in all residue classes of \(p\); this is the only matched direction if \(w\not\equiv2\bmod3\). For \(W=V\) one has \(3\mid s\) as well. If \(h=1,2\), then \(s\ge3,6\) respectively; if \(h\ge3\), then \(2s/3-1\ge4h/3-1\ge h\). The local image in this second direction is always zero. Independently, \(3\mid V,\ 3\nmid U\) since the parameters are squares prime to three. The identity \(2D=U^2+V^2\) gives \([\sqrt{2D}]_3=[U]_3\) by \(1+(V/U)^2\in1+9\mathbf Z_3\); the matched choice \(W=V\) requires \([U/V]_3=1\) by the original three-adic comparison.

There are absolute effective constants in the global bound
\[
 \#\langle[Q]\rangle_{\mathrm{Sel}_P(C^{(\sigma)}/\mathbf Q)}
   \ \gg\ P\sqrt{\frac{\log(2R)}{\log(2H)}} .
\]
After the cubic scaling, any rational point of \(A_b^{(\sigma)}\) becomes a point on the fixed curve \(Y^2=X^3+\sigma\) with \(X^3=x^3/b^2\) rational. For each \(q\mid R\) its valuation is nonzero, since \(v_q b\not\equiv0\bmod3\). A nontorsion point has \(x\ne0\), and the height of this rational number is at least \(\tfrac12\log R\), by multiplying numerator and denominator in lowest terms. The canonical-height comparison on the two fixed curves gives \(\hat h\ge\tfrac1{12}\log R-O(1)\). There is an absolute effective positive gap for the remaining nontorsion points: the good-model coordinates have degree at most three; in bounded height enumerate the finitely many rational \(X^3\), and use duplication on the fixed curves. Thus every nontorsion rational preimage of \(Q\) has height \(\gg\log(2R)\). For \(Q\) itself, \(X^3=(-\sigma)^3/a^2\), so \(6\hat h(Q)=2h(a)+O(1)\ll\log(2H)\). Rational \(p\)-torsion is absent, for example by good inert reduction at a prime \(q\equiv2\bmod3\) with \(q+1\) prime to \(p\). If \(p^j\) divides \(Q\) in the rational Mordell–Weil lattice, comparison with the height of its preimage gives \(p^{2j}\ll\log(2H)/\log(2R)\). This proves the bound.

The new classes are on the stated sign of the actual comparison. Algebraic rank and the \(p\)-primary part of \(\Sha\) are alternative sources of a nonzero Selmer class. The support bound here concerns its order and imposes no finiteness assumption on \(\Sha\).

## A rational inverse class for arbitrary endpoints, with the odd pole valuations included

Return to arbitrary coprime positive \(u,v\) prime to six under the same attained level and matched-field hypotheses. Retain \(W,W',a,\sigma\), where \(W'\) denotes the other of \(U,V\); thus \(a=W'/W\), and set \(d=\sigma uv\). The actual quadratic twist to use is
\[
 B_d:\ y^2=x^3+d^3 a^2,\qquad
       Q_d=(-d,\,2(uv)^2/W),\qquad B_d[P]\simeq C^{(d)}[P].                  \tag{8}
\]
The last arrow uses \([a]=[b]\) and the original global isomorphism, twisted by the same rational quadratic character. Indeed \(d^3(a^2-1)=4(uv)^4/W^2\) in both choices of \(W\). When \(u,v\) are squares, dividing the two coordinates by \(uv\) and \((uv)^{3/2}\), respectively, recovers the previous fixed-sign point.

The two-descent value of \(Q_d\) in the matched field \(F=\mathbf Q(z),z^3=U/V\) is exactly \([\xi_+\xi_-]\). For \(W=V\), the real two-root of \(B_d\) is \(-d z^2\), giving \([uv(z^2-1)]\). For \(W=U\) the root is \(uv z^{-2}\), giving the same class after multiplication by \(z^2\). In both cases \((z^2-1)\xi_+\xi_-=4uv/V^2\). The [tangent proof for the original sum, §§5–7](2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) applies to arbitrary endpoints prime to six and makes this class nontrivial. The curve has no rational point of order two, since \([a]\ne1\); hence its rational torsion is of odd order and divisible by two. This proves that \(Q_d\) is nontorsion.

The entire rational Kummer class of \(Q_d\) modulo \(P\) belongs under (8) to \(\mathrm{Sel}_P(C^{(d)}/\mathbf Q)\). At a pole \(q\mid uv\) put \(v_q(uv)=k\); then \(q\ge5,\ q\ne p\) and \(v_q(a)=v_q(W)=0\). If \(k=2m+1\), divide the coordinates by \(q^{2m},q^{3m}\) on \(B_d\). The resulting equation has constant term of valuation three, and is a ramified quadratic twist of a \(q\)-adically good curve of \(j=0\). It has type \(I_0^*\) in residue characteristic at least five. The rational component group has order at most four, the smooth connected special group is additive, and the formal kernel is pro-\(q\). Thus all of \(B_d(\mathbf Q_q)\) is \(P\)-divisible. If \(k=2m>0\), the same scaling yields good reduction. The two coordinates of \(Q_d\) then have valuations \(0,m>0\). Its reduction is a nonzero two-torsion point, which is \(P\)-divisible; the formal kernel is also \(P\)-divisible. This proves zero on the original side at every pole. Elsewhere away from \(p\) the common potentially good comparison and prime-to-\(p\) descent of the earlier proof apply, including \(2,3\). At \(p\), \(d\) is a unit, so its quadratic character is unramified. The same common good field of absolute ramification index at most \(12<p-1\) and degree prime to \(p\) gives the finite-flat comparison over \(\mathbf Q_p\). At the real place the local cohomology vanishes. If \(d\) is nonsquare, restriction further identifies the resulting class with a class in the minus part over the actual \(\mathbf Q(\sqrt d)\); it is independent of every plus class coming from \(\mathbf Q\) whenever it is nonzero.

The local order at \(p\) is
\[
 \begin{cases}
 p^{\max(0,h-\lfloor(s-1)/3\rfloor)}, &p\nmid W,\\
 1, &p\mid W .
 \end{cases}                                                               \tag{9}
\]
To verify the exact division indices, choose \(c^3=a\) and use \(X=x/c^2,Y=y/a\) on the good curve \(Y^2=X^3+d^3\). The previous formal logarithm argument holds since \(d\) is a unit, the good model is a unit twist with trace zero over \(\mathbf F_p\), and the common residue degree is at most two. When \(p\nmid W\), the formal parameter \(-X/Y=-cx/y\) of \(Q_d\) has depth \(s/3\), giving exactly \(\lfloor(s-1)/3\rfloor\) possible rational \(p\)-divisions. When \(p\mid W\), \(v_p(a)=-s\) and \(3\mid s\); the cube-root scaling is rational. Moreover \(d\) is a square in \(\mathbf Q_p\): for \(W=V\) we have \(u\equiv v\), and for \(W=U\) we have \(u\equiv-v\). The image of \(Q_d\) reduces to a nonzero rational three-point with \(X=0\). Its difference from the lift \((0,\pm\sqrt{d^3})\) has exact depth \(2s/3\) since \(X\) is a local parameter with unit derivative there. Hence the maximal rational \(p\)-division exponent is \(2s/3-1\).

For the last step in (9), write \(u=x^P,v=y^P\). The Tate congruences of the individual pole primes give \(x\equiv\chi_M(x)\), \(y\equiv\chi_M(y)\pmod P\). Thus \(p\mid x^2-y^2\) and \(s=h+v_p(x^2-y^2)\ge2h\) by lifting the exponent. If \(p\mid W\), for \(h=1,2\) we have \(s\ge3,6\); for \(h\ge3\), \(2s/3-1\ge4h/3-1\ge h\). In fact the same signs are \(x,y\bmod3\), so \(3\) and \(p\) divide the same one of \(U,V\) at all endpoints. At \(p\nmid W\) the rational inverse class is detected locally precisely in the range \(2h\le s\le3h\). Formula (9) describes the local image and makes no assertion that a globally nontrivial class stays nontrivial at \(p\).

Finally let \(D_{\mathrm{odd}}=\prod_{q\mid uv,\ v_q(uv)\ {\rm odd}}q\), the positive square-free kernel of \(uv\). At all endpoints there is an absolute effective lower bound
\[
 \#\langle[Q_d]\rangle_{\mathrm{Sel}_P(C^{(d)}/\mathbf Q)}
       \gg P\sqrt{\frac{\log(2R D_{\mathrm{odd}})}{\log(2H)}} .              \tag{10}
\]
For any rational nontorsion point \((x_0,y_0)\in B_d(\mathbf Q)\), put \(t_0=x_0^3/(d^3a^2)=m/n\) in lowest terms. Each \(q\mid R\) gives \(v_q(t_0)\ne0\) by the noncube valuation of \(a\). Each \(q\mid D_{\mathrm{odd}}\) gives \(v_q(1+t_0)\) odd since \(y_0^2=d^3a^2(1+t_0)\). These two lists are disjoint. Thus \(R D_{\mathrm{odd}}\mid\operatorname{rad}(|mn(m+n)|)\le2e^{3h(t_0)}\). The three integers in that product are nonzero for a nontorsion point: \(x_0=0\) gives a three-point and \(y_0=0\) a two-point. Pass to \(Y^2=X^3+1\) by a rational quadratic and a cubic scaling over a field of degree at most six, with \(X^3=t_0\). The fixed height comparison gives \(6\hat h=h(t_0)+O(1)\); the bounded-degree effective height gap supplies \(\hat h\gg\log(2R D_{\mathrm{odd}})\) also at small heights. At the displayed point \(t_0=-1/a^2\) so \(\hat h(Q_d)\ll\log(2H)\). If \(Q_d\) is \(p^j\)-divisible, its rational preimage has height \(p^{-2j}\hat h(Q_d)\). Rational torsion has no \(p\)-part, either by irreducibility of the original representation or by good inert reduction away from \(p\) of order prime to \(p\). The lower bound on any such preimage proves (10). This sharpens the order estimate using the original poles of odd valuation, including in the case that the local class at \(p\) vanishes.
