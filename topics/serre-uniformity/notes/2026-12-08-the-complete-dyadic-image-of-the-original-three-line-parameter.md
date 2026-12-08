# The complete dyadic image of the rational three-line parameter and its effect on the original mark

Let \(J\in\mathbf Q^\times\) be the invariant of a non-CM elliptic curve \(E/\mathbf Q\). For \(v_2(J)\ge0\) the following condition is equivalent to the existence of a \(\mathbf Q_2\)-rational line in \(E[3]\):
\[
 J\in2^{13}\mathbf Z_2
 \quad\hbox{or}\quad
 v_2(J)\in\{4,8\},\qquad 2^{-v_2(J)}J\equiv3\bmod4.             \tag{1}
\]
The second alternative includes both the displayed valuation and the unit congruence. By the [marked-halving correspondence](2026-12-08-the-original-three-lines-and-rational-two-power-division-of-the-neighbor-sums.md), (1) is also equivalent to \(R=(c_4,c_6)\) being twice a point on \(y^2=x^3-1728\Delta\) over \(\mathbf Q_2\).

For an actual exceptional prime \(p>37\), the [dyadic inertia theorem](2026-12-08-a-dyadic-three-line-and-an-ordinary-hilbert-class-field-extension-from-the-original-mark.md) requires such a line when \(3\nmid v_2(J)\). The valuations \(4,8\) and those at least \(13\) were already the necessary possibilities in this branch by [R2102](../results/R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md). In the two low rows (1) gives the additional condition on the unit. In particular **every** original \(p>37\) is surjective if \(v_2J=4\) or \(8\) and \(2^{-v_2J}J=1\bmod4\), with no condition on class numbers, \(3\)-adic units, poles, or a second prime. This conclusion does not extend the necessity of a line at an actual exceptional prime to input valuations divisible by three.

There is a separate consequence when \(3\mid v_2(J)\). Every \(J\in2^{13}\mathbf Z_2\) now has the dyadic line by direct construction. In particular let \(J\) be a rational noncube, \(v_2(J)\ge15\) divisible by three, with the reduced numerator of \(J-1728\) square away from \(2,3\), and outside the case \(v_3(J)=3,\ J/27=1\bmod9\). Then an exceptional prime \(p>37\) forces even ordinary class number of \(\mathbf Q(\sqrt[3]J)\). Apply the last, dyadically split form of the [ordinary Hilbert class field theorem for the mark](2026-12-08-a-dyadic-three-line-and-an-ordinary-hilbert-class-field-extension-from-the-original-mark.md). R2102 also gives a good quadratic twist of trace zero in this high, three-divisible row; its Frobenius on the four lines fixes two of them since \(X^2+2=X^2-1\bmod3\).

## A derivation of the parameter over the ground completion

Given a rational cyclic three-isogeny, quadratically twist the source so that a generator of the kernel is rational. Its character has values in \(\{\pm1\}\), and twisting changes neither \(J\) nor the projective action on \(E[3]\). A point of exact order three is a flex whose tangent is not vertical. Move it to \((0,0)\) and the tangent to \(y=0\) by a Weierstrass change over the ground field. Triple intersection with that line gives
\[
                    y^2+a_1xy+a_3y=x^3.
\]
Here \(a_3\ne0\) by smoothness and \(a_1\ne0\) since \(J\ne0\). Direct calculation gives \(c_4=a_1(a_1^3-24a_3)\), \(\Delta=a_3^3(a_1^3-27a_3)\); consequently
\[
 t=a_1^3/a_3-27,\qquad J=h(t)=\frac{(t+27)(t+3)^3}{t}.            \tag{2}
\]
Conversely for \(t\ne0,-27\) take \(a_1=1,\ a_3=1/(t+27)\). The model is smooth and its origin in the affine plane gives the required flex. Curves of the same invariant \(J\ne0,1728\) over this field are quadratic twists, so the rational projective line exists on the specified \(E\). This proves the two directions of (2) over \(\mathbf Q_2\).

## Determining the image on the whole integral disk

If \(v_2(t)>0\), then \(v_2(h(t))=-v_2(t)<0\). If \(v_2(t)<0\), it is \(3v_2(t)<0\). Thus at an integral \(J\) the parameter must be odd. Put \(n=v_2(t+3)\). For \(n=1,2\), \(v_2(t+27)=n\) since the difference is \(24\), and \(v_2(h)=4n\). Writing \(t=2^n u-3\), \(u\) odd, the corresponding odd units are
\[
 g_1(u)=\frac{u^3(u+12)}{2u-3},\qquad
 g_2(u)=\frac{u^3(u+6)}{4u-3}.
\]
For \(u=1,3\bmod4\), respectively, \(g_1=3,7\bmod8\) and \(g_2=7,3\bmod8\). Their images consist of every unit \(3\bmod4\). For completeness, the derivatives are
\[
 g_1'(u)=\frac{6u^2(u^2+6u-18)}{(2u-3)^2},\qquad
 g_2'(u)=\frac{6u^2(2u^2+6u-9)}{(4u-3)^2}.
\]
Both have valuation one on odd \(u\). For any target with the indicated residue, take the representative \(u_0=1\) or \(3\) giving that same residue modulo eight. Clearing the odd denominator in \(g_i(u)-y\) gives an integral polynomial with value divisible by eight at \(u_0\) and derivative of valuation one there: the derivative equals the denominator times \(g_i'(u_0)\) plus a multiple of \(g_i(u_0)-y\). The strict Hensel inequality gives the required root.

For \(n>3\), \(v_2(t+27)=3\), so \(v_2(h)=3+3n\ge15\). If \(n=3\), write \(t=-27+16w\); all such \(t\) and all \(w\in\mathbf Z_2\) correspond, apart from \(t=-27\) giving \(J=0\). Then
\[
                 h(t)/2^{13}=\frac{w(2w-3)^3}{16w-27}.
\]
After setting this equal to a prescribed \(y\in\mathbf Z_2\) and clearing the unit denominator, the polynomial is \(w-y\) modulo two and its derivative is one modulo two. Hensel lifting gives a root for every \(y\). This proves (1) and covers the whole upper disk even without the \(n>3\) branch.

As a single integral instance, \(J=1680\) has valuation four and unit \(105=1\bmod4\). Its original mod-\(p\) representations are all surjective for \(p>37\) for every curve of this invariant. The model \(y^2=x^3+105x+70\) has this invariant and its four-line polynomial \(z^4+210z^2+280z-3675\) has no root modulo \(64\). The root counts at \(2,4,8,16,32,64\) are \(1,2,4,8,8,0\). Monicity excludes nonintegral roots over \(\mathbf Q_2\), independently verifying the local conclusion. The displayed model has good ordinary traces \(-4,2\) at \(11,17\), giving the distinct Frobenius fields \(\mathbf Q(\sqrt{-7}),\mathbf Q(i)\); thus it is non-CM. This computation does not use the class number of \(\mathbf Q(\sqrt[3]{210})\).
