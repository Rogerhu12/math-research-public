# First divided Cartier transfer on every actual étale torsion mark

Date: 2026-12-07 (Asia/Taipei). The zero-order transfer on the original ordinary sigma space extends to an explicit first divided derivative at every étale \(p\)-torsion mark. The resulting formulas retain the marked cross terms of the original integral.

## 1. The ordinary input and the universal divided identity

Use the curve, tame sigma frame and prime conditions of the [degree-17 core calculation](2026-12-07-the-degree-seventeen-core-cubic-spectrum-and-original-type-zero-descent.md). Write \(\omega=dx/(2y),\ D=d/\omega,\ b=\bar\pi,\ A=a_p\in\mathbf Z,\ a=A\bmod p\in\mathbf F_p^\times\). For \(N=17,34\), \(F=\sigma^N v\in\mathcal S_N\), let \(f=s_b(F)=r_b^N v\circ[b]\), \(r_b=\sigma(bz)/\sigma(z)^p\). The zero-order identity is \(C(f\omega)=v\omega\) after reduction. We use absolute Cartier with its inverse-Frobenius semilinearity on the residue field. Write \(B(h)=(D^ph-A Dh)/p\) on integral rational functions over an unramified extension. Since \(D^p=aD\) on the residue function field, this is integral in the function-field valuation at the generic point of the special fiber. One may discard finitely many poles before reducing a rational differential.

For any such \(h\), put \(v_h=C(\bar h\omega)/\omega\) on the special fiber, where a bar denotes reduction. The projection
\[
   h_0=\bar h-D^{p-1}\bar h/a
\]
is in \(\ker D=k(E)^p\) over the perfect residue field \(k\), and \((\bar h-h_0)\omega=d(D^{p-2}\bar h/a)\) is exact. Since \(C\omega=a\omega\), we obtain
\[
                        v_h^p=a\bar h-D^{p-1}\bar h.                  \tag{1}
\]
Choose any integral rational lift \(V_h\) of \(v_h\); rational functions over the residue field lift by lifting their polynomials. Then \(g=(D^{p-1}h-Ah+V_h^p)/p\) is integral, and on the generic fiber
\[
              B(h)\omega=dg-V_h^{p-1}dV_h.
\]
The Cartier identities for exact forms and \(u^{p-1}du\) give
\[
               C(\overline{B(h)}\omega)=-dv_h.                      \tag{2}
\]
In particular the first divided transfer at the unmarked point is precisely \(-dv\) on \(s_b(F)\). It is independent of the auxiliary lift \(V_h\).

There is also a symmetric product formula, valid for two such functions:
\[
 C\big(\overline{B(f)}\bar g\,\omega+\bar f\,\overline{B(g)}\omega\big)
        =-d\!\left(C(\bar f\bar g\,\omega)/\omega\right).           \tag{3}
\]
In Leibniz's expansion of \(B(fg)\), each intermediate term has coefficient \(\binom pi/p\equiv(-1)^{i-1}/i\). Integration by parts under Cartier gives \(C(D^i\bar f\,D^{p-i}\bar g\,\omega)=(-1)^i C(\bar f D^p\bar g\,\omega)\). The common coefficient is \(-\sum_{i=1}^{p-1}i^{-1}=0\). Applying (2) proves (3). For \(f=s_b(F),g=s_b(G)\) of degree 17, the right side is \(-d(v_Fv_G)\), by the degree-34 zero-order identity.

For the original \(S\), its rational coordinate \(v_S=x^2P_4(x^3)\) has highest power \(x^{14}\). The nonzero differential \(-dv_S\) therefore has a primitive with zero coefficient at \(x^{17}\). The massful vector \((x^3+17)S\) does have a highest \(x^{17}\) term, but its actual R300 projection is \(-51 S\), whose rational coordinate again ends in degree 14. The top test in the [native Cartier calculation](2026-12-07-the-degree-p-isogeny-and-cartier-polynomial-of-the-original-generic-integral.md) depends on the marked terms, not just (2) or (3).

## 2. All étale marks, with the actual sigma frame

Work over a sufficiently large finite unramified extension and let \(T\in E[b]\) be the étale lift of its reduction. For a fixed \(N\) prime to \(p\) as above, use the rational functions
\[
 w_T(P)=\left(\frac{r_b(P+T)}{r_b(P)}\right)^N,\qquad w_O=1.
\]
For \(T\ne O\) their divisor is \(Np(O)-Np(-T)\) because \(\operatorname{div}r_b=[b]^*(O)-p(O)\). The functions and their reciprocals are integral at the generic point of the special fiber: \(r_b\) there has nonzero reduction and translation by the integral \(T\) preserves that property. As \([b](P+T)=[b]P\), we have an identity on the generic fiber
\[
                w_T f=f\circ\tau_T,\qquad\tau_T(P)=P+T.            \tag{4}
\]
Cartier commutes with the reduced translation. Equations (4) and the unmarked zero-order transfer hence give \(C(\bar w_T\bar f\omega)=(v\circ\tau_T)\omega\) for all \(T\).

Modulo \(p\), \(d\log\bar w_T\) is regular, since all multiplicities in its divisor are multiples of \(p\). Write \(d\log\bar w_T=\theta_T^0\omega\), for a scalar \(\theta_T^0\). The identity \(w_{T+S}=w_T(w_S\circ\tau_T)\) shows that these scalars add. If \(T\ne O\), then \(\bar w_T\notin k(E)^p\), as otherwise the divisor \(N(O)-N(-T)\) would be principal, contradicting \([N]T\ne O\). Thus \(T\mapsto\theta_T^0\) is injective; its \(p\) values are all roots of \(X^p-aX\), by \(D^p=aD\). The functions \(\bar w_T\) are eigenvectors of \(D\) with distinct eigenvalues. As \([k(E):k(E)^p]=p\), they form a basis over \(k(E)^p\).

Take the unique Hensel lift \(\theta_T\) satisfying \(\theta_T^p=A\theta_T\) and reducing to \(\theta_T^0\), including \(\theta_O=0\). Define the rational differential
\[
               \eta_T=C\!\left(\overline{(d\log w_T-\theta_T\omega)/p}\right).
\]
The argument of Cartier is integral. Its only possible poles are simple at \(O,-T\), with residues \(N,-N\) when \(T\ne O\). This follows on the smooth model from the displayed divisor: in a local parameter about either lifted point \(w_T\) is its indicated power times a regular unit; after subtracting the simple pole its differential is regular, and division by \(p\) is justified by the constant reduction off the poles. The pole bound and residues persist after Cartier. At \(T=O\), \(\eta_O=0\).

Write \(r=(D\log w_T-\theta_T)/p\). Expanding derivatives of \(w_T\) gives
\[
 \frac{D^n w_T}{w_T}\equiv \theta_T^n+
 p\sum_{i=0}^{n-1}\binom{n}{i+1}\theta_T^{n-1-i}D^i r\pmod{p^2}.
\]
Induction with \(D w_T/w_T=\theta_T+pr\) proves this formula. At \(n=p\) only \(i=p-1\) survives in the correction. Consequently (1) gives
\[
          \overline{B(w_T)}/\bar w_T=D^{p-1}\bar r-a\bar r
                              =-(\eta_T/\omega)^p .
\]
Insert this and (4) in (3) to obtain the marked identity
\[
 \boxed{\qquad C(\bar w_T\,\overline{B(f)}\,\omega)
        =-d(v\circ\tau_T)+(v\circ\tau_T)\eta_T .\qquad}             \tag{5}
\]
All first-order inputs in (5) have been specified by \([b]\) and its integral torsion. The unmarked formula is the \(T=O\) case.

Here the zero-order coefficients themselves admit a single rational expression. Write \(\bar f=\sum_T F_T^p\bar w_T\). For \(T\ne O\), reduction of the divisor and leading coefficient gives
\[
 \bar w_T\bar w_{-T}=k_T(x-x_T)^{-Np},\qquad
 k_T=\overline{(-1)^N(Dr_b(T)/b)^{2N}} .
\]
To check the normalization, \(r_b\sim b\,t^{1-p}\) at \(O\); since \(r_b\) is even and its zeros at the nonzero \(b\)-kernel are simple, the leading terms of its translates at \(T,-T\) have opposite derivatives. The reduced leading coefficients are units because \([b]\) is étale and the reduced divisor still has simple zeros there. For \(S\ne-T\), the product \(\bar w_S\bar w_T\omega\) is exact, by its nonzero derivative eigenvalue. Applying Cartier to \(\bar w_T\bar f\omega\) therefore yields
\[
 F_{-T}=a^{-1}k_T^{-1/p}(x-x_T)^N(v\circ\tau_T),\qquad F_O=v/a.
\]
The formula for \(F_{-T}\) has no pole except possibly at \(O\), of order at most \(2N\); at \(-T\) its explicit zero factor cancels the pole of \(v\circ\tau_T\).

## 3. What the original marked sum still requires

For any rational \(m=\sum_T m_T^p\bar w_T\), (5) gives the exact first-order formula
\[
 C(m\,\overline{B(f)}\,\omega)
 =\sum_T m_T\{-d(v\circ\tau_T)+(v\circ\tau_T)\eta_T\}.             \tag{6}
\]
In the native Cartier polynomial, \(L_j(f)=D^{j-1}B(f)\). The first divided product \(C(L_j(f)D^kg\,\tau)\), with \(\tau=dt/t\), is obtained from (6) by using
\[
  m=(-1)^{j-1}D^{j-1}\!\big((D^k\bar g)\tau/\omega\big)
\]
and the second term uses the interchanged input. Integration by parts under Cartier proves this substitution. The other harmonic and \(t^{-p}W_j\) contributions in that construction are retained. In particular (6) determines the marked operator, but a uniform nonzero value of the specified weighted sum of translated terms and \(\eta_T\)'s at its top coordinate is still missing.
