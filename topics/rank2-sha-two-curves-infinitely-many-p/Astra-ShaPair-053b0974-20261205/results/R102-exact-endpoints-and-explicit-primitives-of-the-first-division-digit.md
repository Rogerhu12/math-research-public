# R102: exact endpoints and explicit primitives of the first division digit

**Proved intermediate result.** This makes the Frobenius primitives of the already proved native division array explicit. It retains the two original old divisors; no infinite-prime conclusion follows here.

Let \(p=4n+3\ge7,\ q=p^2,\ E_1:y^2=x^3-x,\ X=x^2,\ \omega=dx/(2y)\). Write \(D\) for the invariant derivation dual to \(\omega\). Use the Néron-normalized odd division polynomial, with leading term \(p(-x/y)^{1-q}\) and \(\psi_p(0,0)=-1\). Its first digit is \(S=(\psi_p+1)/p\bmod p\). All equations on the special fibre below are identities of rational functions.

The starting coefficient formula is the complete first-digit calculation in [the six-digit division array](R102-the-complete-original-division-polynomial-array-through-six-digits.md). Define \(C_i=4^{-i}\binom{2i}{i}\),
\[
 H_k=\sum_{a+b=k}C_aC_b/(4a+1),\qquad
 J_0=0,\qquad J_k=(1+2\sum_{a<k}H_a)/(4k)\quad(k>0).
\]
Reduce \(h=\sum_{k=0}^{n}H_kX^k,\ j=\sum_{k=0}^{n}J_kX^k\) modulo \(p\). With \(G=(C_n/4)\int_0^X t^n(1-t)^{2n+1}dt\), the cited formula gives
\[
                              S=j^p+Gh^p.                              \tag{1}
\]
The integrand has degree \(3n+1\), so the integral and its zero constant are specified over \(\mathbf F_p\).

## Both endpoints cancel

Over \(\mathbf Q\) let \(\mathcal A=\sum C_iX^i/(4i+1)\), \(\mathcal H=\sum H_iX^i=\mathcal A/\sqrt{1-X}\), and \(\mathcal J=\sum J_iX^i\). The two equations
\[
 4X(1-X)\mathcal H'+(1-3X)\mathcal H=1,\qquad
              4(1-X)\mathcal J'=1+2\mathcal H                         \tag{2}
\]
follow from \(4X\mathcal A'+\mathcal A=(1-X)^{-1/2}\) and the definition of \(J_i\). In characteristic \(p\), the polynomials \(h,j\) satisfy these same equations exactly. The first has just one possible defect, the degree-\(n+1\) coefficient \(-(4n+3)H_n=0\). Evaluating at \(1\) gives \(1+2h(1)=0\). In the second equation all coefficients below \(n\) agree, and its last defect is \(-4nJ_n-2H_n=-1-2h(1)=0\). In particular the characteristic-zero coefficient \(J_{n+1}\) reduces to zero because \(4(n+1)=p+1\).

The coefficient recursion in the first equation also gives
\[
 H_n=\prod_{k=1}^{n}\frac{4k-1}{4k+1}
 =\prod_{l=0}^{n-1}\frac{4l+4}{4l+2}=C_n^{-1}\quad\bmod p .
\]
The second equality uses \(l=n-k\) and \(4n+3=p\). Differentiating \(C_nX^{n+1}(1-X)^{2n+2}h\) and using \(4(n+1)=1\bmod p\) and (2) yields \(G'\). Its degree-\(p\) coefficient is \(C_nH_n=1\) and its constant is zero. Consequently
\[
               G=C_n X^{n+1}(1-X)^{2n+2}h-X^p .                       \tag{3}
\]
This also determines the coefficient which differentiation alone misses.

## Identification of the two rational functions

Since \(DX=4xy,\ Dy=3X-1\), (2) gives \(D(yh)=-1\). Moreover \(y^2=x(X-1)\) implies \(DG=-C_n y^p\). Equations (1) and (3) therefore give the unique normalized identities
\[
 \begin{split}
 V&=-C_n\,y h,\qquad DV=C_n,\qquad DS=V^p,\\
 J_{\rm RR}&=Xh-j,\qquad S=C_n^{-1}V^{p+1}-J_{\rm RR}^p .             \tag{4}
 \end{split}
\]
Indeed \(y^{p+1}=X^{n+1}(1-X)^{2n+2}\) and \(C_n^p=C_n\). Frobenius is injective. Thus (4) specifies the actual roots, including their additive constants, in [the previous exact Frobenius formula](R102-the-exact-frobenius-correction-and-its-original-pth-power-remainder.md). They have only the pole at \(O\), with orders at most \(p,p+1\), respectively.

There is a characteristic-zero formula for the second function. In the half-period uniformization put \(u^2=-x,\ X=u^4,\ v=\sqrt{1-u^4},\ y=-uv,\ z=u\mathcal A(X)\), with \(du/dz=v\). Let \(B(0)=\partial_z B(0)=0,\ \partial_z^2 B=u^2\). This is the same \(B=\log\Theta_0\) used in the six-digit polynomial. Then
\[
                 X\mathcal H-\mathcal J=z\,\partial_zB-B .             \tag{5}
\]
In fact \(X\mathcal H=zu^3/v\), \(dv/dz=-2u^3\), and (2) gives \(d\mathcal J/dz=u^3/v+2zu^2/v^2\). The derivative of the left side is \(zu^2\) and its constant vanishes. Thus \(J_{\rm RR}\) is the reduction of the degree-\(n+1\) prefix in \(X\) of the *combined* Euler expression (5), using \(J_{n+1}=0\bmod p\). This asserts integrality of that combined prefix without termwise division of a residue-class integral.

## The actual old translates

Transport the old points on either \(E_d,\ d=137,219\), to \(E_1\) by the same \(\iota_d\) as in the six-digit formula. The factor \(d^{(q-1)/2}\) in its division polynomial cancels in the marked product because \(\sum_Q e_Q=0\). All formulas in this section use the flat frame of \(E_1\) after transport. For an old nonzero prime-to-\(p\) torsion point \(Q\) let \(U(Q)=\zeta(z_Q)-\pi\bar z_Q/{\rm area}(\Lambda)\). This is algebraic and equivariant for the actual old field and fixed differential. For example choose a fixed odd \(a>1\) congruent to 1 modulo the order of \(Q\). The identity
\[
       D\log\psi_a(Q)=aU(aQ)-a^2U(Q)=a(1-a)U(Q)
\]
establishes both assertions and excludes only finitely many primes for its reduction. The same identity with \(a=p\), without requiring \(pQ=Q\), gives
\[
 V(Q)^p=DS(Q)=\psi_p(Q)(U(pQ)-pU(Q))
             =-U(pQ)=U(Q)^q \quad \bmod p .
\]
The final equality uses \(U(-P)=-U(P)\) and \({\rm Frob}_{q}(Q)=[-p]Q\), since \({\rm Frob}_p^2=[-p]\) on the supersingular reduction. Hence \(V(Q)=U(Q)^p\) with its actual phase.

For completeness the integration constant at an individual old point admits a fixed-unit description on every reduced residue class of \(p\) modulo an even integer \(M\) killing \(Q\). Fix an odd positive representative \(a\) and set \(w=\psi_a(Q),\ A=\psi_{a+M}(Q)/w,\ B_0=\psi_{a+2M}(Q)w/\psi_{a+M}(Q)^2\). These fixed algebraic numbers are nonzero. For \(p=a+kM\) the sigma division formula and sigma quasi-period for the single period \(Mz_Q\) give \(\psi_p(Q)=wA^kB_0^{k(k-1)/2}\). Indeed the ratio of successive terms in this arithmetic progression changes by a fixed factor: the exponential of the quasi-period is linear in \(k\) in that ratio and the denominator \(\sigma(z_Q)^{(a+kM)^2}\) contributes a linear exponent as well. The three displayed initial values fix both factors. Outside their fixed bad places, in the old unramified completion of residue degree \(f_v\), write \(\mathfrak q_v(c)=(c^{p^{f_v}-1}-1)/p\bmod p\) on its units. As \(\psi_p(Q)=-1+pS(Q)\bmod p^2\), \(\mathfrak q_v(\psi_p(Q))=S(Q)\). Additivity then gives
\[
  2M^2 S(Q)=\mathfrak q_v\!\left(w^{2M^2} A^{-2aM}B_0^{a(a+M)}\right).
\]
This concerns a single initial value. The complete smoothed Robert function \(f\) has \({\rm div}f=\sum e_Q[Q]\), \(e_{-Q}=-e_Q\). The constants \(\log\psi_p(-Q)\) cancel pairwise in its original product, and each nontrivial tame projector also kills any constant. The formulas give no nonvanishing supply from this Fermat quotient.

One can check directly what translating the polynomial equation adds to the full curve. Work on the special fibre. Put \(Z=-yh,\ b=D\log f,\ T_\pm=(\pm1,0),\ b^\sharp=(b(P+T_+)+b(P+T_-))/2\). Write subscripts \(Q\) for evaluation at \(P-Q\). Set \(\nu=-d\log(x^2-1)/4,\ \kappa=2x\omega/(x^2-1)\). By (2), \(dZ=\omega\) and \(dj=\nu+Z\kappa\). The addition law gives \(\kappa=(x(P+T_+)+x(P+T_-))\omega/2\). Comparing the divisors of the product of the \((x_Q^2-1)^{e_Q}\) with the corresponding shifts of \(f\) gives \(\sum e_Q\nu_Q=(b-b^\sharp)\omega\). The logarithmic derivative in characteristic zero has \(Db=-\sum e_Q x(P-Q)\) by the sigma product, hence \(\sum e_Q\kappa_Q=-db^\sharp\) after reduction. Write \(K_Q^p=Z_Q-Z\), which exists since \(dZ_Q=dZ\). Then
\[
           d\left(\sum_Q e_Qj_Q+Zb^\sharp\right)
                         =b\omega+\sum_Q e_Q K_Q^p\kappa_Q .          \tag{6}
\]
The complete Frobenius identity \(d(-\sum e_Q S_Q)=-b^q\omega\) and (4) give \(\sum e_QK_Q=b/C_n\). The Cartier operator fixes \(d\log f\), commutes with translations over the perfect geometric field in its absolute convention, and gives \({\cal C}(x\omega)=-C_n\omega\). Indeed the coefficient of \(x^{p-1}\) in \(x(x^3-x)^{(p-1)/2}\) is \((-1)^{n+1}\binom{2n+1}n=-C_n\bmod p\), using \(2^{(p-1)/2}=(2/p)=(-1)^{n+1}\); the higher possible Cartier terms are absent by degree. Applying Cartier to (6) gives \(b\omega-C_n\sum e_QK_Q\,\omega=0\). This identity holds for the actual complete divisor, without a half-period eigencharacter assumption. It supplies no further conditional equation on the two original tame coordinates. The precision needed for the usual Selmer test remains the value of the original row \(R\bmod p^3\).
