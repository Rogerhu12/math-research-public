# R1426 — 同号角族全盘消失与同一原始 theta 对的两个半首导

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-same-sign-angular-family-vanishes-and-the-two-primitive-logarithms-each-give-half-the-original-derivative.md)。以下保留全部证明正文。

# The same-sign angular family vanishes and the two single logarithms each give half the original derivative

Let \(i=A,O\) be one of the original two ordered quaternionic rows \((225,25),(-1800,-200)\). Write \(N_i(T)={\cal N}_{A0}(T)\) or \({\cal N}_{OD}(T)\) in those orders; \(N_i(0)=0\). Let \(\Omega=\Omega_i\) be the original full right torus character in the ideal convention, \(\Lambda\) any surviving full left companion. The quadratic field is \(K=\mathbf Q(\sqrt{-3})\). With \(c\) denoting its complex conjugation, the two old primitive ideal characters satisfy
\[
                  \chi(\chi')^c=\Omega^{-1},\qquad
                  \chi\chi'=\Lambda .                              \tag{1}
\]
Both are cuspidal CM characters by the [toric-factor criterion](../notes/2026-12-08-the-fixed-toric-factor-of-every-ray-frequency-and-the-full-wild-weight-two-shell.md). Fix a single stratum or a primitive-dilation array \(J\) in [the individual-frequency theorem](../notes/2026-12-08-each-individual-old-frequency-and-one-primitive-theta-product-give-the-full-signed-series.md), including its fixed algebraic scalar \(a_J\). For instance for the primitive array define \(NJ_x=N(d_x),NJ_y=N(d_y)\), with \(d_x,d_y\) the fixed old dilation generators, and set
\[
 g(X)=V_{NJ_x}G_\chi(X),\qquad h(X)=V_{NJ_y}G_{\chi'}(X).
\]
Here \(G_\chi(X)=\sum\chi((a))X^{\sigma(a)}q^{Na}\) over nonzero integral ideals prime to \(p\mathfrak f_\chi\), with \(\sigma(a)=\log_p(a/\bar a)/(2\log_p\gamma)\); the individual \(p\)-unit restrictions are used in both factors. For full strata put the finite old Euler operators back, using their native scalar and dilation convention. Write \(g=g(1), h=h(1)\), and \(g_l,h_l\) for the same two forms with each ideal weighted by its unscaled angular logarithm \(l(a)=\log_p(a/\bar a)\). At every relevant \(p\), old dilation generators are products of \(2,\delta,5\), with \(\delta=\sqrt{-3}\); their angular logarithms are zero.

Define a fixed class-space projector \(P_{75}\) using all good Hecke operators on one finite congruence level that includes \(J\) and its single-coordinate conjugate. Let \(P_{75}^q\) be the corresponding polynomial in weight-two Fourier operators. The primitive output mask is \({\rm dep}_M=\prod_{\ell\mid M}(1-V_\ell U_\ell)\), applied to the product. For each sufficiently large inert study prime outside the finite Hecke denominators and support, write
\[
       {\cal P}_{m,p}=(-p)^{-m}U_p^{2m}P_{75}^q\,{\rm dep}_M.
\]
The fixed multiplier \(c(J)\) is the exact old integral \(\int_D J\overline W/\int_D|W|^2\) on the old-unit norm locus, in the normalization \(W(z)=-f(\bar z)\); here \(\bar z\) means quaternionic conjugation. For a nonzero full individual Fourier coefficient its multiplier is positive, and for each such coefficient at least one fixed primitive dilation has \(c(J)\ne0\). For the *same* array \(J\) and the same projector,
\[
\begin{aligned}
 \lim_m {\cal P}_{m,p}\big(36a_J\,g h_l\big)
     &= 12c(J)(\log_p\gamma/p)N_i'(0)\,f_{75}^{[M]},\\
 \lim_m {\cal P}_{m,p}\big(36a_J\,g_l h\big)
     &=-12c(J)(\log_p\gamma/p)N_i'(0)\,f_{75}^{[M]} .            \tag{2}
\end{aligned}
\]
These identities hold at every output index, with no auxiliary quadratic sign restriction. They include the genus pair specified by [the four true companion values](../notes/2026-12-08-one-specified-genus-factor-for-both-physical-derivatives-and-four-certified-companion-values.md). They apply to other surviving pairs as well. In (2) the limits are coefficientwise in the physical \(p\)-adic field. When the fixed-weight realization applies they give the corresponding finite-slope expressions; the identities themselves follow from the full angular disk.

## One conjugated array

Write \(z=x+jy\) with \(j^2=-1\), and define \(J^\natural(x,y)=J(\bar x,y)\), where **only** \(x\) undergoes field conjugation. This is another fixed finite array on the integral quaternion order. The old norm \(Nx+Ny\), and hence the output mask, is unchanged. At every old place the ideal of the first dilation, its conductor restrictions and the stratum modulus are conjugation-stable since \(2,3,5\) are nonsplit. Moreover \(\bar d_x/d_x\in\mu_6\), and the residue characters are trivial on the global units. Thus the first character changes to \(\chi^c\) with no old scalar change. The second character stays \(\chi'\). Equivalently the formula below follows directly by changing \(x\mapsto\bar x\) in the unrestricted sum over generators on the conjugated array; this also tracks every primitive divisibility condition. With the native convention for relative angular weight, the two arrays give
\[
 \mathcal B_J(X;q)=36a_J g(X)h(X^{-1}),\qquad
 \mathcal B_{J^\natural}(X;q)=36a_Jg(X^{-1})h(X^{-1}).             \tag{3}
\]
Here no conjugation of the external scalar or of any \(p\)-adic coefficient is made. Each formula already includes the fixed two dilation operators and all six generators in each coordinate. The old finite Euler factor \(1-\chi(\mathfrak l)V_{N\mathfrak l}\) is also unchanged under field conjugation when it is present: the prime ideal is fixed and its angular logarithm is zero. The raw table sums in (3) are still multiplied by the old-unit output mask on applying \({\cal P}_{m,p}\).

The new right and left torus weights in the *same* ideal convention follow by direct multiplication:
\[
   \chi^c(\chi')^c=(\chi\chi')^c=\Lambda^{-1},\qquad
   \chi^c\chi'=(\chi(\chi')^c)^c=\Omega .                          \tag{4}
\]
Thus on the conjugated array the two full weights have exchanged places. The argument needs the *left* weight before the order-unit average, and does not require any nonzero Fourier coefficient of the original table with this new pair. We give the descent at the ramified uniformizer explicitly. In the residue class model left multiplication of \(z\) by \(u\) acts as \((ux,\bar u y)\); right multiplication sends \((x,y)\) to \((xu,yu)\). In the class coordinate \(g=\bar z\) their sides are reversed, with the inverses prescribed by residue-to-ideal reciprocity. These two transformations give (4) for all old units. Conjugation by \(\delta_{\rm old}\) sends \((x,y)\) to \((x,-y)\). It preserves \(J^\natural\), its full divisibility domain and \(D\). Both weights in (4) take value one on the full principal old tuple \(\delta_{\rm old}\); they have trivial infinity factor and all omitted finite components evaluate a unit trivially. In \(\Gamma'\backslash H'\) extend the pre-average function from \(H\) to \(H'=H\sqcup\delta_{\rm old}H\) by left \(\delta_{\rm old}\)-invariance, using \(\delta_{\rm old}^2\) central. Conjugation invariance makes it right \(\delta_{\rm old}\)-invariant too. Together with the specified components at 2 and 5 this determines both full characters at the 3-uniformizer. This argument preserves their individual local signs; no claim that the 3-component of either character is trivial is needed.

Let \(u^\natural\) be the resulting class function after the original left average by order units. We claim
\[
                             P_{75}u^\natural=0.                   \tag{5}
\]
Indeed in an inner product against any vector of the automorphic \(\pi_{75}\)-space at this fixed class level, the left \(\Gamma'\)-average on the array can be removed. The test vector is already rational-left-invariant. Integrate first on the full compact field torus on the left of the class coordinate. Its character is \(\Omega\) (or its inverse under simultaneous dual conventions). The class number one computation identifies this compact projection, at each right translate, with the global toric period of that translate; all good local factors are spherical and infinity has weight zero. Both orientations have vanishing central product
\[
      L_K(1/2,\theta_{75}\Omega)\,L_K(1/2,\theta_{75}\Omega^{-1})=0 .
\]
This is the original central vanishing of \(E_{225}\) or \(E_{-200}\), according to the row. Waldspurger's period formula gives zero for every vector in the entire representation, including every old translate. The pre-average function is therefore orthogonal to the whole \(\pi_{75}\)-space. This proves (5) without an assertion about its other eigensystems. In particular no quadratic twist of the global projector or assumption on other old multiplicities is involved.

## The two complete shell limits

The ancestor intertwining of [the fixed class-set theorem](../notes/2026-12-08-recovering-the-original-signed-series-from-one-fixed-companion-toric-character.md) is linear in an arbitrary class function on this enlarged fixed level. It commutes in the limit with every good Hecke polynomial. To apply it, in both cases the finite full relative angular sum can be left-averaged: on \(z\mapsto z\epsilon\), \(\epsilon\in\mu_6\cup j\mu_6\), its slope \(y/x\) either stays unchanged or changes to \(-1/\overline{y/x}\), so the angular logarithm and both \(p\)-unit conditions are invariant. One must apply this averaging to the entire relative sum **before** extracting either single differentiated slot. The single logarithm by itself need not be invariant under the \(j\)-operation.

For \(J^\natural\), use (5) and then (3). For \(J\), use its actual coefficient \(P_{75}u_J=c(J)f_i\). Thus the locally uniform limits on every closed subdisk of \(|X-1|<1\), coefficientwise in the output variable, are
\[
\begin{aligned}
 \lim_m{\cal P}_{m,p}\big(36a_Jg(X^{-1})h(X^{-1})\big)&=0,\\
 \lim_m{\cal P}_{m,p}\big(36a_Jg(X)h(X^{-1})\big)
    &=-\frac{12}{p}c(J)D_p^+(X)N_i(X-1)\,f_{75}^{[M]} .           \tag{6}
\end{aligned}
\]
Here \(D_p^+(1)=1\) in the original angular normalization (the product of the normalized cyclotomic half factors). Equivalently one can use directly the differentiated native identity with normalization \(24\log_p\gamma/p\). Replacing \(X\) by \(X^{-1}\) in the first line gives zero for the other common sign too. In particular every derivative of the same-sign family at the center has zero projected limit. This is an identity of the actual signed shell on an open disk; it concerns the same two primitive forms as the nonzero right side when \(N_i\) is nonzero.

The uniform convergence on a slightly larger closed disk permits differentiation at its center. Multiply both derivatives by \(-2\log_p\gamma\). From the first line we obtain zero for the projected sum \(36a_J(g_lh+gh_l)\). From the second we obtain \(24c(J)(\log_p\gamma/p)N_i'(0)f_{75}^{[M]}\) for the projected difference \(36a_J(gh_l-g_lh)\), since the base mass \(N_i(0)\) vanishes. Taking half of the sum and difference proves both limits and their signs in (2); it also proves their separate existence. The same argument works directly for the complete old Euler combinations as announced. For a primitive pair with nonzero \(c(J)\), the coefficient at \(q^1\) of just one of these two projected products is nonzero precisely when the original physical derivative is nonzero, with no unit requirement on that derivative.

For the prescribed character with \(\chi/\chi^c=\epsilon_5|_K\), (2) relates the complete original derivative to the logarithm on the fixed genus factor without imposing a norm-sign mask. The value of that *projected product* still requires an arithmetic nonvanishing input for infinitely many study primes.

