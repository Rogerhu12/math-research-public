# The Cassels–Tate pairing of the two original classes on the matched positive Mordell curve

Let \(u=A^2,\ v=B^2\) be distinct coprime positive squares prime to \(6\). Write \(U=u+v,\ V=u-v,\ S=UV,\ w=v_2(S)\). Assume \(w\ge5\) and \(z^3=U/V\) defines the cubic field \(F=\mathbf Q(z)\). The original negative-square-pole curve \(C:y^2=x^3-3S^2x+2(u^2+v^2)S^2\) has two descent classes
\[
 \xi_+=z^2+z+1,\qquad \xi_-=z^2-z+1
 \quad\text{in }F^\times/F^{\times2}.
\]
Suppose the positive Mordell comparison has the same two-division field. The marked alternatives \(W=U,V\) give respectively the actual \(\mathbf Q\)-isomorphism classes
\[
 E_U:y^2=x^3+(V/U)^2,\qquad E_V:y^2=x^3+(U/V)^2.
\]
Cube-class representatives give these isomorphisms by rational changes of variables. For whichever \(W\) occurs, suppose both \(\xi_\pm\) lie in \(\operatorname{Sel}_2(E_W/\mathbf Q)\) under the real-root identification of the two cubic algebras. The original comparison supplies this hypothesis for both targets when \(w\ge6\). On the positive target \(E_U\) it also holds for **every** original square-coordinate case with \(w=5\), by the explicit dyadic calculation below.

**The pairing of \(\xi_+\) and \(\xi_-\) on \(E_W\) vanishes for either marked alternative.** In particular, when their span is two-dimensional and \(\operatorname{rank}E_U(\mathbf Q)=0\) with finite Tate–Shafarevich group, \(16\mid\#\Sha(E_U/\mathbf Q)\). If \(\dim\operatorname{Sel}_2(E_U/\mathbf Q)=2\), both classes lift to \(\operatorname{Sel}_4(E_U/\mathbf Q)\). The latter assertion requires that the indicated two classes span the entire 2-Selmer group. The positive target in the \(U\) case and its negative quadratic twist have separate groups of rational points throughout the calculation.

For the local transfer, the independence tests, and the marking, see [the two individual classes](2026-12-07-the-two-individual-descent-classes-in-the-matched-pure-cubic-field.md) and [the original symplectic comparison](2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md).

## The individual classes on the positive target at depth five

The two-individual-classes result cited above proves all the local conditions away from two at \(w=5\). The remaining condition on \(E_U\) depends on the identified two-torsion point. Put \(r=1/z\). Since \(A,B\) are odd, \(v_2U=1\), \(v_2V=4\), and \(V/U=r_0^3\) for \(r_0=2a\in2\mathbf Z_2^\times\). The cube root of its unit part exists in \(\mathbf Q_2\). Let \(\omega^2+\omega+1=0\) in the unramified quadratic completion \(\mathbf Q_4\). In \(F\otimes\mathbf Q_2=\mathbf Q_2\times\mathbf Q_4\) take the two embeddings \(r\mapsto r_0,\omega r_0\). The two-torsion abscissa on \(E_U\) is \(-r^2\). After the rational scaling \((x,y)\mapsto (x/r_0^2,y/r_0^3)\) to \(A_1:y^2=x^3+1\), the two abscissae are \(-1,-\omega^2\). The true points \(T=(-1,0)\) and \(Q=(4,\sqrt{65})\) on \(A_1(\mathbf Q_2)\) have Kummer values
\[
   (3,\omega^2-1),\qquad (5,4+\omega^2).
\]

Multiplication by \(r^2\) replaces \(\xi_+\) by \(1+r+r^2\) in its square class. If \(a\equiv1\bmod4\), its two residues modulo \(8\) are \(7,\ 5+6\omega\). The first is the product of the two first Kummer values modulo squares. In the second component
\[
 5+6\omega\equiv(1+2\omega)^2(\omega^2-1)(4+\omega^2)\pmod8 .
\]
If \(a\equiv3\bmod4\) the residues are \(3,\ 5+2\omega\), and
\[
 5+2\omega\equiv(2+\omega)^2(\omega^2-1)\pmod8 .
\]
Every element of \(1+8\mathcal O\) is a square over these unramified dyadic fields by Hensel's lemma. Thus \(\xi_+\) is represented by \(T+Q\) in the first case and by \(T\) in the second. Replacing \(a\) by \(-a\) gives \(\xi_-\). This establishes the required two individual local conditions at \(w=5\) on \(E_U\). The choice of the second abscissa in this argument uses its specific cubic twist.

## The two positive targets

For \(W=V\), the point \((-1,2AB/V)\) belongs to \(E_V(\mathbf Q)\). At the two-torsion abscissa \(-z^2\) its Kummer class is \(z^2-1\). Since
\[
  (z^2-1)\xi_+\xi_-=z^6-1=4uv/V^2,
\]
the sum of the two Selmer classes comes from \(E_V(\mathbf Q)\). Alternation and the vanishing on global points give the assertion.

For \(W=U\) put \(L=V/U,\ r=1/z\), so \(r^3=L\). On \(E_U^{(-1)}:y^2=x^3-L^2\) there is a rational point \(Q_0=(1,2AB/U)\). On the distinct twist \(E_U^{(d)}:y^2=x^3+d^3L^2\) for \(d=2U\) there are rational points
\[
 Q_+=(-2V,4VB),\qquad Q_-=(2V,4VA).
\]
These three points give rational binary quartics for the classes on \(E_U\). For \(Q=(x_Q,y_Q)\) on the \(d\)-twist write
\[
 g_{d,Q}(X,Y)=\frac{X^4-6x_QX^2Y^2-8y_QXY^3-3x_Q^2Y^4}{d}.
 \tag{1}
\]
Use \(g_+,g_-\) for \(d=2U\) and \(g_0\) for \(d=-1\). Direct substitution gives \(I=0\), \(J=1728(x_Q^3-y_Q^2)/d^3=-1728L^2\). Thus their Jacobian in Fisher's normalization has coefficient \(-27J=6^6 L^2\) and is isomorphic to the positive \(E_U\) via the scale \(6\). The three-points construction also follows from [the two Mordell sections](2026-12-07-two-independent-mordell-sections-and-the-fixed-pole-division-point.md).

Take \(\varphi=12r^2\), so that \(\varphi^3+J=0\). The cubic invariant of (1) is \(16(x_Q/d^2+r^2/d)\). Its three values are
\[
 Z_+=8V(z-1)/U^2,\qquad Z_-=8V(z+1)/U^2,\qquad
 Z_0=16(z^2-1)/z^2.
\]
In particular \(2V(z-1)\xi_+=4v\) and \(2V(z+1)\xi_-=4u\). These equalities identify the two invariants with the required classes and \(Z_0\) with their product. They also verify all three local-solubility hypotheses for (1). Indeed the 2-Selmer classes already have everywhere soluble quartic representatives with the same invariants. The cubic-invariant criterion gives proper equivalence over \(\mathbf Q\), including the case \(I=0\). The point-to-cubic map is compatible with \(x-e\) under the same scale \(6\). See [Fisher, Lemma 2.1 and §2](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=2) and [Cremona–Fisher, Theorem 11 and the descent map in §4](https://www.dpmms.cam.ac.uk/~taf1000/papers/quarticequiv.pdf#page=7).

## The explicit Hilbert symbol

Use \(g_1=g_+,\ g_2=g_-,\ g_3=g_0\) in Fisher's Theorem 3.1. A square root of the product of their cubic invariants is \(m=32V(z^2-1)/(U^2z)\), so \(Z_-Z_0/m=4(1+r)\). With \(x=x_{Q_+}, y=y_{Q_+}\), the coefficients of \(X^2,XY,Y^2\) in Fisher's quadratic form \(H_1\), in that order, are
\[
 16(x/d^2+r^2/d),\quad 32y/d^2,\quad
 16x^2/d^2-16xr^2/d-32r^4 .
\]
They result by applying \(\frac1{12}\partial_X^2\) to \((4\varphi g_1+\operatorname{Hess}(g_1))/3\) and adding \(-2\varphi^2Y^2/9\), with the Hessian convention of that theorem. Since \(\varphi^2=144 Lr\), the coefficient of \(\varphi^2\) in \(4(1+r)H_1\) is
\[
 \gamma_1=-\frac{2}{9U}\Gamma,\qquad
 \Gamma(X,Y)=(X-2BY)^2+2U Y^2.                  \tag{2}
\]
More explicitly, the three coefficients of \(r\) in \((1+r)H_1\) are \(16/d^2\) times \(x,\ 2y,\ x^2-2Ld^2\). Substituting \(x=-2V,\ y=4VB,\ d=2U\) gives (2).

We may use \(g_3(1,0)=-1\) in the first slot of Fisher's formula. The factor \(-2/(9U)\) has globally trivial product of Hilbert symbols by reciprocity. In multiplicative notation the required pairing consequently equals
\[
 \prod_{\nu}(-1,\Gamma(X_\nu,Y_\nu))_\nu,
 \qquad g_+(X_\nu,Y_\nu)\in\mathbf Q_\nu^{\,2},\
 \Gamma(X_\nu,Y_\nu)\ne0.                        \tag{3}
\]
The local points can be chosen independently. At every place where a norm identity applies, any soluble local point away from the two zeroes of \(\Gamma\) suffices. See [Fisher, Theorem 3.1 and Remark 3.2(v)](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=3).

* At the real place \(\Gamma>0\). At an odd split prime \(q\equiv1\bmod4\), \(-1\) is a square.
* Since \(v_2(U)=1,\ w\ge5\) gives \(A^2\equiv B^2\bmod16\). Thus \(U/2\equiv1\bmod8\), and \(2U\) is a square in \(\mathbf Q_2\). Formula (2) is a sum of two squares.
* Let \(q\equiv3\bmod4\) be odd and divide \(6UV\). A prime dividing \(U=A^2+B^2\) would force \(q\mid A,B\). Also \(3\mid V\) since \(A,B\) are prime to \(3\). Thus \(q\mid V\) and \(2U\equiv(2B)^2\bmod q\) is a nonzero square. Hensel's lemma again makes (2) a quadratic norm.
* For \(q\equiv3\bmod4,\ q\nmid6UV,\ q\ge11\), the reduction of the double cover for \(g_+\) is smooth because the coefficients are integral and the discriminant is a unit. At most four points over the residue field lie above the roots of \(\Gamma\) on the projective line. The Hasse bound gives more than four points, so we can lift one for which \(\Gamma\) is a unit. Units are norms from the unramified quadratic extension.
* For \(q=7\) outside \(6UV\), first let \(7\nmid B\). Put \(k=A^2/B^2\bmod7\) and set \((X,Y)=(BT,1)\). For \(k=2,4\) choose \(T=6,5\), respectively. Direct substitution in (1) gives \(g_+(BT,1)/B^2=2\bmod7\) in both cases, and \(\Gamma(BT,1)/B^2=1,5\bmod7\), respectively. The case \(k=1\) has \(7\mid V\). For \(k=0\), take \(T=0\), giving \(g_+/B^2=1,\ \Gamma/B^2=6\bmod7\). If \(7\mid B\), take \(X=0,\ Y=1\) and divide both values by the square unit \(A^2\). The respective residues are \(1,2\). Each asserted square value lifts in \(\mathbf Q_7\).

This gives \(+1\) at every place in (3). It proves the vanishing on the positive curve even when the rational point \(Q_0\) used to manufacture the third quartic belongs to the negative twist.

## Rank zero and four-descent

Write \(H=\langle\xi_+,\xi_-\rangle\). When the two classes are independent, \(H\) is a totally isotropic plane. For instance the original component computation proves independence if \(u\) and \(v\) each have a prime divisor \(q\) with \((3/q)=-1\). There the two distinct original classes are individually nontrivial and the sum-of-points descent already shows their product is globally nontrivial. The criterion allows arbitrarily large pole primes.

If \(E=E_U\) has rank zero and finite \(\Sha\), its rational two-torsion vanishes since \(F\) is cubic, and \(H\) injects into \(\Sha(E)[2]\). The perfect pairing on the finite 2-primary subgroup gives \(|\Sha(E)[2^\infty]|=|H|\,|H^\perp|\). As \(H\subset H^\perp\), this proves divisibility by \(16\). More generally, if an independently computed 2-Selmer group has dimension \(d=2\) or \(3\), at least \(4-d\) independent members of \(H\) lift to the 4-Selmer group. Indeed the restriction of the pairing \(H\to\operatorname{Sel}_2(E)^\vee\) factors through the dual of \(\operatorname{Sel}_2(E)/H\). The kernel of the full 2-Selmer pairing is the image of the 4-Selmer group. If \(d=2\) and \(E\) has rank zero and finite \(\Sha\), the two lifts yield a subgroup \((\mathbf Z/4)^2\) in \(\Sha(E)\).

In the positive target's analytic-rank-zero case where the marked independent classes and the genuine local Kummer element of order \(p^e\) from the horizontal points are both available, the BSD order obeys
\[
             16p^{2e}\mid\#\Sha(E/\mathbf Q).
\]
Thus a computed order with smaller 2-part already excludes this matched case for the original curve, even if it passes the earlier odd-primary tests. Here \(e\) is the order exponent of the genuine \(p\)-primary class, and is taken to be zero when that class vanishes. The exponent \(2e\) comes from the alternating perfect \(p\)-primary pairing in rank zero. The CM rank-zero theorem and the marked local conditions for that calculation are those of [the positive 3-descent and BSD comparison](2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md). The square-coordinate hypothesis, the independence test, and the rank or Selmer dimension assumptions in these conclusions are all retained.
