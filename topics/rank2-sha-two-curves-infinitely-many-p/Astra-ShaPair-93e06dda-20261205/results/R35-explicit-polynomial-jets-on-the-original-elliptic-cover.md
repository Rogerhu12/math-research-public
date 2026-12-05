# R35. Explicit polynomial jet bounds for the two original difference towers

**Proved intermediate result.** The two actual towers of R33 admit fully explicit orders of vanishing for polynomial tests, including tests whose coefficients are polynomials in the invariant covering variable \(z\) or \(\xi=z^2\). The proof is elementary and keeps the dependence on the dilation \(b\). It extends the linear algebraic-coordinate bound of R34 to arbitrary polynomial degree and to the covering coordinates. These are characteristic-zero estimates, not bounds on the numerator or denominator of a nonzero arithmetic minor.

Fix \(b>1\), \(b\equiv1\bmod N\), and a height \(r\ge1\). Put \(n=2r\), and order the \(n\) original functions \(Y_{j,d}\) by height, with higher height the larger variable. On \(E:y^2=x^3-x\), take \(u=1/x\), so \(u=z^2+O(z^6)\). Evenness gives
\[
 f_d=F_d(u)/G(u),\qquad G(0)\ne0,\qquad
 s=\max(\deg G,\deg F_{137},\deg F_{219}),
\]
with fixed polynomials and fixed \(s\), independent of \(b\). Multiplication by \(b\) descends to the degree-\(b^2\) rational map
\[
 p_b(u)=A(u)/B(u),\qquad B(0)\ne0,\quad p_b(0)=0,\quad p'_b(0)=b^2.
\]
The actual equations are
\[
 Y_{1,d}(p_b(u))=Y_{1,d}(u)+f_d(u),\qquad
 Y_{j,d}(p_b(u))=Y_{j,d}(u)+Y_{j-1,d}(u)\quad(j>1).
\]
Here the left side denotes the functions in the even coordinate \(u\). These assertions follow directly from the original centered inverse series, rather than from an abstract model of the functions.

## 1. An explicit bound in the algebraic coordinate

For a nonzero polynomial \(P(u,Y)\), let \(\deg_u P\le L\), \(\deg_Y P\le D\), where the latter is total degree. Set
\[
 g=b^2+1,\qquad m=\binom{n+D}{D}-1.
\]
Then
\[
 \operatorname{ord}_{u=0}P(u,Y(u))
 \le g^m L+sD\frac{g^m-1}{g-1}.                         \tag{1}
\]
When \(D=0\), the second term is zero and this is the usual degree bound.

Use lexicographic order on the \(Y\) monomials, with higher layers first, and let \(a(u)\) be the leading coefficient of \(P\). Let \(U(u,Y)\) be the triangular tuple \(Y_{1,d}+f_d,\ Y_{j,d}+Y_{j-1,d}\). Both
\[
 \widetilde P=B^L G^D P(p_b,U),\qquad
 \widetilde a=B^L G^D a(p_b)
\]
are polynomials of \(u\)-degree at most \(b^2L+sD\). Triangularity makes \(\widetilde a\) the leading \(Y\)-coefficient of \(\widetilde P\). If \(P\) involves a \(Y\) variable, form
\[
                  P_{\rm new}=a\widetilde P-\widetilde aP.             \tag{2}
\]
This polynomial is nonzero. Otherwise \(P/a\) is invariant under the displayed functional map. Its actual substituted Laurent series is invariant under \(z\mapsto bz\), and is therefore constant by comparing Laurent coefficients. R33's algebraic independence over the elliptic field implies \(P/a\) was that constant polynomial, contradicting the presence of a \(Y\) variable.

The leading monomial strictly decreases in (2), the total \(Y\)-degree does not increase, and the new \(u\)-degree is at most \(gL+sD\). The substituted order cannot decrease: pullback by \(p_b\) preserves order, \(B,G\) are units at zero, and the remaining multipliers are polynomials regular at zero. There are only \(\binom{n+D}{D}\) possible \(Y\) monomials. After at most \(m\) such eliminations a nonzero polynomial in \(u\) remains. Its degree, and hence its order, is at most the right side of (1), by iterating the degree recurrence. This proves (1).

## 2. Independence after adding the covering variable

Write \(K\) for the union of all finite-index elliptic covering fields in R33. The actual variable \(z\) is transcendental over \(K(Y)\). Here is a proof paying that extra assertion.

Let \(\sigma h(z)=h(bz)\). Suppose \(z\) were algebraic over \(K(Y)\), with monic minimal polynomial of degree \(h\). Its constant term \(a\) is nonzero. Comparing that polynomial with its transformed monic polynomial under \(\sigma z=bz\) gives
\[
                         \sigma a=b^h a.                             \tag{3}
\]
By R33 write \(a\) as a quotient of polynomials in the algebraically independent \(Y\), with coefficients in \(K\). The ratio \(a_0\in K^\times\) of their leading coefficients has the same relation (3), since the triangular substitution preserves their leading monomials. Laurent expansion at zero then forces \(a_0=c z^h\), with \(c\ne0\). This is impossible for a periodic meromorphic function with a nonzero period. Thus \(z\), and also \(z^2\), is transcendental over \(K(Y)\). In particular evaluation is injective on polynomials in \((z,u,Y)\), and on polynomials in \((z^2,u,Y)\): \(u\) is already a transcendental coordinate on the elliptic function field, while R33 supplies independence over that field.

This also proves that a rational expression in these variables invariant under \(z\mapsto bz\) must be a constant rational expression. Its actual Laurent germ is constant, and evaluation is injective.

## 3. The same elimination with covering-variable coefficients

Let \(v=z\) or \(v=\xi=z^2\); write \(e=1\) or \(2\), respectively. For a nonzero polynomial \(P(v,u,Y)\), suppose
\[
             \deg_vP\le L,\qquad \deg_uP\le H_0,\qquad\deg_YP\le D .
\]
Use the transformation
\[
          (v,u,Y)\longmapsto (b^e v,p_b(u),U(u,Y)).
\]
The elimination (2) remains nonzero by the independence just proved. Its degree recurrences are
\[
               L_{\rm new}\le2L,\qquad
               H_{\rm new}\le gH+sD .
\]
The \(Y\) monomial still strictly decreases and the order along the actual germ still cannot decrease. After at most \(m\) steps a nonzero polynomial \(Q(v,u)\) remains, with degree bounds
\[
       A_m=2^mL,\qquad
       H_m=g^mH_0+sD\frac{g^m-1}{g-1}.                               \tag{4}
\]
Consequently the following completely explicit bounds hold:
\[
 \begin{array}{ll}
 v=z:&
 \operatorname{ord}_{z=0}P(z,u(z),Y(z))
       \le A_m+2H_m+4A_mH_m,\\[2mm]
 v=\xi=z^2:&
 \operatorname{ord}_{\xi=0}P(\xi,u(\xi),Y(\xi))
       \le A_m+H_m+4A_mH_m .
 \end{array}                                                         \tag{5}
\]
The terminal estimate needed for (5) is proved next. Thus there is no unspecified constant depending on \(b\) in (1), (4) or (5).

## 4. The terminal two-coordinate estimate on the actual elliptic curve

For every nonzero polynomial \(Q(z,u)\) of degrees at most \(A,H\),
\[
             \operatorname{ord}_{z=0}Q(z,u(z))\le A+2H+4AH .          \tag{6}
\]
Bihomogenize it on \(X=\mathbf P^1_z\times E\), pulling the second coordinate back by the degree-two map \(u:E\to\mathbf P^1\). Its effective divisor has numerical bidegrees \((A,2H)\). The flow of the global regular vector field
\[
                         V=\partial_z+D_E
\]
through \((0,O)\) is \(z\mapsto(z,\exp_E z)\), with \(D_E\) dual to the invariant differential \(\omega\).

Only irreducible divisor components \(C\) through \((0,O)\) matter. None is invariant under \(V\). If a projection is constant, its velocity at the marked point is nonzero in that factor, which excludes invariance. If both projections are nonconstant and \(C\) is invariant, pass to its normalization. The pulled-back meromorphic differentials \(dz\) and \(\omega\) agree: at the generic induced tangent field both evaluate to one. The first has a pole at every pole of the nonconstant function \(z\), whereas the second is holomorphic. This is impossible. The fibre \(z=\infty\) is invariant under \(V\), but it does not pass through the marked point and is not being counted.

Choose local equations \(g_C\) for \(C\). The classes \(Vg_C\bmod g_C\) glue to a nonzero section of \(\mathcal O_X(C)|_C\); replacing \(g_C\) by \(a g_C\) multiplies its derivative modulo \(g_C\) by the unit \(a\). This works for singular \(C\), since \(C\) is Cartier on the smooth surface. As \(C\) is integral, the section injects \(\mathcal O_C\) into that line bundle. The cokernel has total length \(C^2\): its length is the difference of Euler characteristics, which is the degree of the line bundle. Locally its length is precisely the intersection length of \((g_C,Vg_C)\).

If \(g_C\) has order \(M\ge2\) along the marked flow, evaluation of jets gives a surjection
\[
  \mathcal O_{X,(0,O)}/(g_C,Vg_C)
                \longrightarrow \mathbf C[z]/(z^{M-1}).
\]
Indeed the two generators vanish to orders at least \(M\) and \(M-1\), while the first coordinate \(z\) supplies every jet on the right. Therefore \(M\le1+C^2\), also true for \(M=1\).

For completeness, a line bundle on \(\mathbf P^1\times E\) has the form \(\operatorname{pr}_1^*\mathcal O(l)\otimes\operatorname{pr}_2^*\mathcal L\). After removing its degree on the \(\mathbf P^1\) fibres, it is trivial on those fibres; its pushforward and evaluation identify it with the pullback of a line bundle on \(E\). Put \(h=\deg\mathcal L\). Intersection of the two fibre classes gives \(C^2=2l_Ch_C\). For an effective irreducible curve both \(l_C,h_C\) are nonnegative and their sum is at least one. If the component multiplicities are \(m_C\), the total bidegree therefore gives
\[
       \sum m_C\le A+2H,\qquad
       \sum m_C l_Ch_C\le
                    \left(\sum m_Cl_C\right)\left(\sum m_Ch_C\right)
                    \le2AH .
\]
Adding their orders \(m_CM_C\) proves (6). Components away from the marked point only improve these inequalities. For \(Q(\xi,u)\), substitute \(\xi=z^2\), apply (6) with \(z\)-degree \(2A\), and divide the order by two. This gives \(A+H+4AH\) and completes (5).

## 5. Arithmetic scope and prior inputs

All Taylor coefficients in these assertions belong to the fixed number field of the original Robert rows. A sufficiently long finite jet matrix consequently has full column rank over that field, since it has full column rank after a complex embedding. Some minor is a nonzero element of the number field and remains nonzero under any characteristic-zero embedding. No assertion that its reduction at a varying prime is a unit follows.

The actual towers and their local integral hypotheses are R32, commit 46fab499cfa58a69cb87482e519ea0d18d93b64f; the independence used throughout is R33, commit bc8bc9360d568cf3723bc2744c6190ab383694a4. R34, commit 621a72a75e63ab10b4ab18e66fd3d1fd6427b8d6, already supplied the linear \(u\)-coordinate \(O((L+1)b^{16})\) bound; that special case is not being registered again as a new input here.

For published general multiplicity-estimate context see E. Zorin, *Multiplicity estimates for algebraically dependent analytic functions*, Proc. London Math. Soc. 108 (2014), 989–1029, [DOI 10.1112/plms/pdt052](https://doi.org/10.1112/plms/pdt052), [Theorem 5.7 in the author's text](https://arxiv.org/pdf/1211.0639). The estimates above have their complete proofs here and do not use that theorem as a black box. Their degree bounds still leave the denominator and net arithmetic estimate for the original Sha problem open.
