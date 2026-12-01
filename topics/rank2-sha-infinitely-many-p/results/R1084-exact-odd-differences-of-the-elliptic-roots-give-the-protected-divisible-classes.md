# Exact odd differences of the order-p² elliptic roots give the protected divisible classes on the original neutral field

**已证明（同一四标签加强选择，且沿用完整通常负号根及其配对）。** Take the original neutral field \(N/K\), \(k=\mathbf F_p,\ k_2=\mathbf F_{p^2}\), and the two actual order-\(p^2\) negative strict elliptic classes on \(N\). There is a normalization of their \(p\)-multiples by \(v\in k_2\) such that their two odd group differences give
\[
 x\Gamma(v)-y\Gamma(\lambda v)=d(v)\qquad\hbox{in }\Sha(E/N).
 \tag{1}
\]
Here \(\Gamma(v)\) is chosen in the genuine negative weight-four subgroup, \(\lambda\in k_2\) is the specified tangent of the original anisotropic quadratic, and \(d(v)\) is the restriction of the protected base order-\(p^2\) member with \(p\)-multiple \(X(v)\). In particular \(d(v)\) belongs to the maximal divisible subgroup of \(\Sha(E/N)^+\), and its actual order is \(p\) for \(v\ne0\). This identity involves only the original field \(N\). It also identifies the whole six-dimensional strict residual positive group as the span of odd differences of negative strict classes at depths one and two.

## Coefficient depths on the genuine positive differences

Use [the complete strict comparison](R1084-the-entire-marked-residual-kernel-on-the-neutral-field-is-strict-ordinary.md), [the negative integral Smith computation](R1084-the-complete-strict-negative-ordinary-group-on-the-neutral-plane.md), and [its primitive elliptic pairing](R1084-a-primitive-order-p-squared-elliptic-cassels-tate-plane-from-the-two-strict-roots.md). In the last article write \(\mu,\nu\) for the genuine negative elementary classes in weights two and six. Write \(\mathcal G\) for the genuine weight-four subgroup, isomorphic to \((\mathbf Z/p^2)^2\). Then \(p\mathcal G=P_N\), the common image of the proper cyclic negative pairs, and \(I p\mathcal G=0\). On every target depth in this argument reserve the additional input places in those theorems and in the whole point-lattice comparison.

For \(A\in\mathcal G\), both \(xA,yA\) have order dividing \(p\) and have strict representatives at level \(p^2\). They also have genuine strict representatives at level \(p\). Indeed the reduction of either level-two class to \(E[p]\) has WC value zero and all local values zero at the old marks. Its global Kummer point is consequently in the strict residual point subspace \(L_{\rm pts}/pL_{\rm pts}\) proved by the complete comparison. Every element of that lattice has a point lift Kummer-zero to depth two at all marks, after the designated preliminary depth. Subtract its level-two Kummer class from the given level-two representative. The result is in the image of the true coefficient inclusion from \(E[p]\), has the same WC value, and has zero local values there already at level two. The local coefficient map on \(H^1\) is injective at every old mark because all \(E[p^2]\) is rational there, so its level-one preimage is also strict. The preimage is ordinary elsewhere by the finite Kummer exact sequence, since its WC class is locally trivial. Signs may be projected integrally. The classes \(x\mu,y\mu,x\nu,y\nu\) are strict residual positive directly, from their strict residual representatives. We use genuine WC operations on these classes.

The coordinates \(x,y\) in what follows can be taken throughout as \((s-s^{-1})/2,(t-t^{-1})/2\). In the integral Smith comparison these are odd coordinates with unit linear coefficient, as are the half-power centered variables. Repeating its calculation with the present coordinates has full circle relations of the form \(p x U_x,p y U_y\) in \(W\) with even units \(U_x,U_y\): their cubic coefficients are multiples of \(p\) and the fourth label power vanishes. Thus \(W\) still has its homogeneous presentation with degrees \((1,2,2,1)\), and the weight-four coordinates can be chosen with precisely these variables. Equivalently their difference from the half-power coordinates begins in degree three, so their products of degree two agree on the relevant weights modulo degree four. We keep these variables both in (1) and in all character quotients.

## Simultaneous traces of a weight-four root

Take \(e=p-1\), the two positive horizontal entries \(F,L\), and \(x=y r(y)\), \(\lambda=r(0)\), using [all the cyclic positive traces](R1084-the-simultaneous-traces-of-all-positive-strict-classes-to-the-proper-neutral-fields.md). Write \(U=x-\lambda y\), \(\bar U=x+\lambda y\). The leading cubics reduce modulo the anisotropic quadratic to
\[
 T_i=A_i U^3+\bar A_i\bar U^3,\qquad i=1,2 ,
\]
where \(A_1,A_2\) are \(k\)-independent. Along \(x=\lambda y\) the leading node constants are \(f_0=(2\lambda)^3\bar A_1,\ l_0=(2\lambda)^3\bar A_2\), in the conventions of the preceding trace formula. For \(X(c)=(a_1,a_2)\) in the protected basis, namely
\((\operatorname{Tr}(c l_0),-\operatorname{Tr}(c f_0))\), these normalizations give
\[
 A_1a_1+A_2a_2=D c,\qquad
 D=(2\lambda)^3(A_1\bar A_2-A_2\bar A_1)\in k^\times .
\]

Use the top pairing in [the common cyclic image](R1084-the-common-image-of-the-negative-strict-pairs-from-all-mixed-neutral-subfields.md) to label \(P_N\simeq k_2\). If a mixed cyclic quotient \(\chi\) has generator parameter \(u\) and linear entries \((a,b)\), let \(b_\chi(X(c))\) denote the genuine negative class whose \(u\)-difference is \(\operatorname{res}_{C_\chi}X(c)\). The restriction of this class has label \(D c(a-\lambda b)\). To check the exact factor, before dividing the actual label \(xy\) its top-minus-one vector is \(N_H u^{e-1}\), \(H=\ker\chi\). Pairing this divided vector against any linear form \(v\) extracts the full top coefficient of \(vN_H u^{e-1}\), because multiplication by \(xy\) identifies the two top pairings. The result is \(\chi(v)/u\) to leading order: \(N_H u^e=N_G\) with full top coefficient one, and the kernel coordinate times \(N_H\) is zero. Thus the value on \(U\) is exactly \(a-\lambda b\). The quotient on the two rows is \(A_1\) times the first value plus \(A_2\) times the second as in the common-image proof.

Choose \(\Gamma(v)\in\mathcal G\) with \(p\Gamma(v)\) of label \(D v\). The choice inside that fiber does not affect either first difference because \(I p\mathcal G=0\); these first differences are \(k\)-linear in \(v\). Since \(N_H\Gamma=p\Gamma\), the corestriction to every mixed \(C_\chi\) restricts to \(p\Gamma(v)\). The complete relative WC kernel for \(N/C_\chi\) is positive by [the full point-margin theorem](R1084-complete-neutral-point-margins-under-the-two-opposite-block-local-tests.md). Uniqueness on the negative side therefore gives the true identity
\[
 \operatorname{cor}_{N/C_\chi}\Gamma(v)
       = b_\chi\bigl(X(v/(a-\lambda b))\bigr).
\]
On the actual cyclic pair \(u^2 b_\chi=0\) in WC, since its first derivative comes from the base. Hence the corestrictions of \(x\Gamma(v)\) and \(y\Gamma(v)\) have the profile \(X\) of respectively
\[
 \frac{av}{a-\lambda b}=\frac v2(1+\tau_\chi),\qquad
 \frac{bv}{a-\lambda b}=\frac{v}{2\lambda}(\tau_\chi-1),
 \qquad \tau_\chi=\frac{a+\lambda b}{a-\lambda b}.
\]
The restriction from the base to \(C_\chi\) is understood on each displayed protected value. The preceding positive trace theorem shows that the two coefficients of the affine function \(c_0+c_1\tau_\chi\) determine the positive class modulo the positive mixed image \(J=i_*\Sha(B)^+\). Two distinct mixed \(\chi\) already suffice, so this argument uses no assumption on a pure negative relative kernel. The formulas show the images of \(x\mathcal G,y\mathcal G\) together span the whole four-dimensional quotient by \(J\).

## Recover the mixed kernel and remove the point ambiguity in (1)

The classes \(x\mu,y\mu\) lie in \(J\). Indeed \(N_H\mu=0\) for every \(H\), as \(\mu\) is killed by \(p\) and \(I^4\), and \(p-1\ge4\). Its genuine corestrictions to the mixed fields are therefore zero by the negative restriction injection. The same holds for both differences. The affine-profile formula then puts them in \(J\).

For a linear form \(v'\in W_1\) let \(\Gamma_{v'}\) denote a weight-four root in the integral Smith coordinates; this index is temporarily independent of the physical label \(v\). For any quadratic \(q\) the even group action there gives \(q\Gamma_{v'}=[qv'/\ell]\,\nu\) and \(q\mu=p\Gamma_{-x[yq/\ell]+y[xq/\ell]}\), where \(\ell\) generates \(W_3\). These are identities of genuine negative WC classes. In particular for any nonzero \(\beta\in kx+ky\) there exist a linear form \(\alpha\) and \(v'\) such that \(\beta\alpha v'\ne0\) in \(W_3/p\). This follows from the perfect pairing \(W_1W_2\to W_3\) and the fact that \(W_2\) is spanned by products of two linear forms. The elliptic pairing gives
\[
 \langle\beta\mu,\alpha\Gamma_{v'}\rangle_N
      =-\langle\mu,\beta\alpha\Gamma_{v'}\rangle_N\ne0
\]
because \(\langle\mu,\nu\rangle_N\ne0\). Thus \(J=\langle x\mu,y\mu\rangle_k\). The six positive strict classes are all obtained by the asserted odd differences.

Finally \(x\Gamma(v)-y\Gamma(\lambda v)\) has the constant profile \(X(v)\); by the true comparison for the divisible base lifts it equals \(d(v)+\beta\mu\) for some linear \(\beta\). Multiply this relation by either \(\alpha=x\) or \(\alpha=y\). Its left side belongs to \(k\nu\) by the explicit even action on the chosen weight-four subgroup. Its right side belongs to \(p\mathcal G\) by the even action on \(\mu\), since the base restriction \(d(v)\) is invariant. These two negative subspaces intersect trivially by the genuine Smith comparison. It follows that \(x\beta\mu=y\beta\mu=0\). If \(\beta\ne0\), choose \(\alpha,v'\) as above. Evaluation of the formula for \((\alpha\beta)\mu\) in \(p\mathcal G\) shows it is nonzero whenever one of \(x\alpha\beta,y\alpha\beta\) is nonzero in \(W_3/p\), a contradiction. Thus \(\beta=0\), giving (1).

As another consequence, \(x\nu=y\nu=0\) in ordinary elliptic WC. Their mixed proper traces vanish by the same argument as for \(\mu\), so they lie in \(J\). They pair trivially with \(x\mathcal G,y\mathcal G\), since every quadratic applied to \(\mathcal G\) is a multiple of \(\nu\). These tests cover the entire positive quotient by \(J\), and \(J\) pairs perfectly with the two nonconstant positive directions by the actual mixed elliptic comparison. This proves the claim. Identity (1) gives divisibility of the displayed odd difference in the positive part. The nonzero \(p\Gamma(v)\) in the negative part still has no \(p^2\)-division in \(\Sha(E/N)\).
