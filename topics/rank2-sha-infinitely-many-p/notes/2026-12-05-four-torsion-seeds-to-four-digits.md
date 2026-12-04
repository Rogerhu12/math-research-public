# A fixed four-torsion fibre and the two reflected seeds to four digits

**已证明。** The two moving seeds in the reflected residue functional admit four fixed coefficient sequences of linear common logarithmic denominator cost. The original rank-two CLS functional retains its separate formal logarithm.

## Tangent ratios

Work on \(Y^2=X^3+1\) with \(\omega=dX/(2Y)\), after the fixed scaling from \(y^2=x^3+17\). Put \(d=\sqrt3\), \(\epsilon=(2d-3)/9\), \(a=1+\epsilon\). Choose \(T=(X_T,Y_T)\) with \(X_T=-1-d\) and either choice of \(Y_T\). Write \(m=3X_T^2/(2Y_T)\) and \(M=m^2\). Substitution gives \(\epsilon Y_T^2=-1\). The relation \((X_T+1)(X_T^2+2X_T-2)=0\) gives \(2Y_T^2=3X_T^2(X_T+1)\). Thus the tangent at \(T\) is \(Y=m(X+1)\) and passes through \((-1,0)=2T\). Duplication gives \(M=2X_T-1=-3-2d\).

Set \(H=(1+\epsilon Y^2)^{-1}\) and choose compatible radicals and the local parameter \(t^6=H\) at the identity so that
\[
 X=\epsilon^{-1/3}t^{-2}(1-at^6)^{1/3},\qquad
 Y=\epsilon^{-1/2}t^{-3}(1-t^6)^{1/2}.
\]
For \(c=-\epsilon^{1/6}\), differentiation gives
\[
 \omega=c(1-at^6)^{-2/3}(1-t^6)^{-1/2}dt
       =c\sum_{n\ge0}A_nt^{6n}dt .
\]
Adjoin the displayed fixed constants to the coefficient field. For a primitive cube root \(\zeta\), write \(T_j=(\zeta^j X_T,Y_T)\), \(m_j=\zeta^{2j}m\), and put
\[
 U_j=(Y-m_jX-m)/(Y+m_jX+m),\qquad
 \rho_j=(6\epsilon Y_T(\zeta^jX_T)^2)^{-1}.
\]
The two tangent lines have the same third intersection, giving \(\operatorname{div}U_j=2(T_j)-2(-T_j)\). The residues of \(H\omega\) at these points are \(\rho_j,-\rho_j\), since \(d(1+\epsilon Y^2)=3\epsilon X^2dX\). Thus \(H\omega-\frac12\sum_j\rho_jd\log U_j\) is holomorphic and is a constant times \(\omega\). At the identity \(H(O)=0\), \(U_j=1+2cm_jt+O(t^2)\), and \(\rho_jm_j=-1/4\). Consequently
\[
 H\omega=\tfrac34\omega+\tfrac12\sum_j\rho_jd\log U_j.
\]

Set \(s=-m(X+1)/Y\), \(\alpha=cm\). Then \(s=\alpha t+O(t^3)\). For \(s_j=-(m_jX+m)/Y\) we have \(s_j(t)=s(\zeta^{2j}t)\), \(U_j=(1+s_j)/(1-s_j)\). Let \(p=6h+1\ge7\) be any integer and \(N=(p-1)/2\). The rotation factors cancel at differential degree \(p-1\), giving
\[
 A_{h-1}-\tfrac34 A_h
  =\frac{3\rho_0}{c}[t^{p-1}]\frac{s'(t)}{1-s(t)^2}.
\]
In this coefficient residue substitute the inverse \(t=t(s)\). Because \(s\) is odd, \(B(v)=s/(\alpha t(s))\) belongs to \(1+vK[[v]]\), where \(v=s^2\). Since \(3\rho_0\alpha/c=-3/4\),
\[
 A_{h-1}-\tfrac34 A_h=-\tfrac34\alpha^{p-1}
 [v^N]\frac{B(v)^p}{1-v}. \tag{1}
\]

## Four fixed coefficient sequences

Set
\[
 w=1/(X+1),\quad R=1-3w+3w^2,\quad P=R+w^3/\epsilon,\quad
 F=\frac{1-dw}{(1+dw)\sqrt R}.
\]
The identities \(Y^2=R/w^3\), \(v=Mw/R\), \(t^{-6}=\epsilon P/w^3\) and \(\alpha^6=\epsilon M^3\) give \(B(v(w))^6=P/R^3\). In (1) the change \(v=Mw/R\) supplies the factor
\[
 M^{-N}R^N\frac{R-wR'}{R-Mw}
   =M^{-N}R^N\frac{1-3w^2}{(1+dw)^2}
   =M^{-N}R^N\frac{1-dw}{1+dw}.
\]
Since \(N-p/2=-1/2\) and \(\alpha^{p-1}M^{-N}=c^{p-1}\), this proves exactly
\[
 A_{h-1}-\tfrac34 A_h=-\tfrac34c^{p-1}[w^N]F P^{p/6}. \tag{2}
\]
For good primes \(p=6h+1\) away from fixed denominators, reduction at any place above \(p\) gives
\[
 A_{h-1}-\tfrac34 A_h\equiv
 -\tfrac34 c^{p-1}\sum_{r=0}^3\frac{(p/6)^r}{r!}
 [w^N]F(\log P)^r\pmod {p^4}. \tag{3}
\]
Up to degree \(N<p\), \(\log P\) is integral. Terms \(r>N\) vanish and the other factorials are units. At primes totally split in the fixed coefficient field, (1) and \(B(0)=1\) give \([v^N]B^p/(1-v)\equiv1\) and \(\alpha^{p-1}\equiv1\), recovering \(A_{h-1}\equiv\frac34(A_h-1)\).

The fixed-unit contribution can also be separated exactly. Since \(\alpha^6=\epsilon M^3=-(2+d)^2\), expansion in the tangent parameter gives
\[
 A_{h-1}-\tfrac34(A_h-1)
 =-\tfrac34(\alpha^{p-1}-1)
 -\frac{3p}{4\alpha}\sum_{\substack{1\le k<p\\ k\ {\rm odd}}}
 \frac1k[t^p]s(t)^k .
\]
Indeed the term \(k=p\) in the logarithmic expansion contributes \(\alpha^p\). The remaining sum is explicit. No evaluation in base-2 Fermat quotients is available from this formula.

There is an integer \(C\ge2\), independent of \(J\), such that the coefficients \([w^n]F(\log P)^r\) for \(n\le J,\ 0\le r\le3\) have common denominator dividing \(C^J\operatorname{lcm}(1,\ldots,J)^3\) in the integer ring of a fixed number field. Choose \(C\) so all coefficients of \(P(Cw)\), \((1+dCw)^{-1}\), and \(R(Cw)^{-1/2}\) are integral. For the last series use \(\binom{-1/2}{n}\in4^{-n}\mathbb Z\). The logarithmic derivative of \(P(Cw)\) is integral, so \(n[w^n]\log P(Cw)\) is integral. Convolution proves the bound, whose logarithm is \(O(J)\). At all archimedean embeddings Cauchy's estimate on a fixed disk of analyticity likewise gives an exponential upper bound.

Although the cover \(\sqrt R\) is rational, adjoining \(\sqrt w\) to accommodate the half index includes the quotient \(D^2=wR(w)\), having four simple branch points and genus one. It is isomorphic to \(Y^2=X^3+1\) via \(X=1/w-1,\ Y=D/w^2\). Both radicals cannot simultaneously be rationalized on a rational curve.

## Both seeds and the original functional

With \(y_0=\sqrt w\) choose \(Y=y_0^{-3}\sqrt R\). Then \(\omega=-dy_0/\sqrt R\), \(t=\epsilon^{-1/6}y_0P^{-1/6}\), and \(H=w^3/(\epsilon P)\). Taking the residue of \(t^{-p}\omega/c\) and then inserting \(H=t^6\) gives both seeds individually:
\[
 A_h=c^{p-1}[w^N]R^{-1/2}P^{p/6},\qquad
 A_{h-1}=c^{p-1}[w^N]R^{-1/2}H P^{p/6}.
\]
Each has the same four-term expansion and linear common-denominator bound as (3), with the indicated fixed factor replacing \(F\).

For the rational primitive of R1136 put \(G(w)=g(w^3/R(w))\), since the original quotient coordinate becomes \(1/Y^2\). The additive uniformizer for \(\omega\) is
\[
 L=-y_0V(w),\qquad V(w)=\sum_{k\ge0}\frac{[w^k]R(w)^{-1/2}}{2k+1}w^k.
\]
The residue of \(G L^{-p}dL\) gives
\[
 \frac{D_\omega^{p-1}G(O)}{(p-1)!}=[w^N]G(w)R(w)^{-1/2}V(w)^{-p}.
\]
On \(E_{17}\) the normalized derivative is this expression times \(17^{(p-1)/6}\), from \(x=17^{1/3}X,\ y=17^{1/2}Y\). In fact \(L/(ct)=P^{1/6}V\). Thus the factors \(P^{p/6}\) and \(P^{-p/6}\) cancel identically when one restores the whole original functional. Its remaining logarithmic coefficients involve \(V\). The four-digit seed computation does not control their cofactor-weighted determinants or prove the rank-two usual-Sha assertion.
