# R1082：原全读数的单一Cayley原函数系数与完整换参补偿

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

从已付的原三个PF系数区间逐一换参，保留真实W而合为同一个Cayley原函数的一次系数提取。这里的每个等式均在原点formal branch，未把它延拓过U的零点。整性、2p项抵消及全部模p⁴补偿范围逐项说明；原跨p上界仍待证明。

Let \(p\ge11\) be inert, \(m=p+1,\ \mu=1/m,\ B_0=B(0)\), and use the [marked PF comparison](R1082-fixed-jacobi-picard-fuchs-weighted-residue.md) and [full coefficient ranges D1--D3](R1082-three-picard-fuchs-ranges-original-trace.md). In particular \(U=A+\lambda^mB/p\), \(A(0)=1\), and \(R(\lambda)\) is the physical transported algebraic function on the fully marked Jacobi family, measured in its chosen differential. Its constant and linear terms vanish. On the fixed central formal branch put \(z=V/U\), \(G(z)=R(\lambda(z))U(\lambda(z))=\sum g_nz^n\) and \(I(z)=\int_0^zG(w)\,dw\). The inverse here is at the origin. The transported marking contributes the same fixed unit phase to all of \(G\). In particular \(g_0=g_1=0\). Define integral central coordinates through degree \(3m+1\) by
\[
 Z=\lambda(B/(B_0A))^{1/m},\quad c=B_0/p,\quad
 W(Z)=V(\lambda(Z))/A(\lambda(Z)).
\]
Then at the actual marked roots \(Z(\lambda_H)=d_0\rho_H\), with \(d_0\) of D1, and as an identity of characteristic-zero Taylor series \(z=W/(1+cZ^m)\).

**E1. The telescoping identity.** Make the change to \(Z\) in the three coefficient residues D2, or expand the transformed outer kernel directly. The three terms are \(\sum_{j=1}^3(-1)^{j-1}c^{-j}[Z^{jm}]J(Z)\) times \(-4h_0b_pd_0/(p^2-1)\), for
\[
 J(Z)=\frac{R(\lambda(Z))\lambda'(Z)}{(4-\lambda(Z)^2)A(\lambda(Z))}.
\]
The change of local parameter is invertible and its coefficients through the needed order are integral. More explicitly one may change variables separately in each formal coefficient residue in D2, so no assertion about a continuation of the inverse central Cayley branch to the exterior annulus is needed. The Wronskian gives \(dz/d\lambda=4/((4-\lambda^2)U^2)\). Hence
\[
 J(Z)=\frac14(1+cZ^m)\frac{d}{dZ}I\!\left(\frac{W(Z)}{1+cZ^m}\right).
\]
The intermediate terms cancel pairwise in the alternating three-term combination. The surviving constant of the derivative is \(g_0=0\), giving
\[
 C^{\rm norm}\equiv
 -\frac{h_0b_pd_0}{p^2-1}\,(3m+1)(p/B_0)^3
 [Z^{3m+1}]I\!\left(\frac{W(Z)}{1+(B_0/p)Z^m}\right)
 \pmod{p^4}.
\]
This involves one fixed primitive with its full change of parameter. It does not require continuation of \(I\) to a pole of \(V/U\).

**E2. A cancellation in the change of parameter.** Put \(X=V/\lambda\), \(\widetilde B=B/B_0\). If \(L=W/Z\), then
\[
 L^m=X^{p+1}/(A^p\widetilde B).
\]
All calculations here are as truncated integral Taylor series through degree \(3m\). To see that \(L\equiv1\bmod p\) in this complete range, denote \(H_{\rm low}=H/(H'(0)\lambda)\) from D3. The even coefficients of \(X,\widetilde B\), with exponents \(2r,\ 0\le r<p\), agree modulo \(p\) with \(H_{\rm low}\). For \(r\le(p-3)/4\) this is the same initial recurrence as in D3. For the remaining \(r<p\) the valuation test on the explicit factorial/product coefficients gives zero. For the next portion, \(r=p+t,\ 0\le2t\le 3m-2p\), the same recurrence starts again with the initial multipliers
\[
 [\lambda^{2p}]X\equiv1/32,\qquad [\lambda^{2p}]\widetilde B\equiv3/32.
\]
For the former, the numerator block \(\prod_{j=0}^{p-1}(4j+3)^2\) has the single multiple \(p\) before squaring, and \((2p+1)!\) has multiples \(p,2p\). The ratio after removing these multiples is \(16^{-1}/2\) by the full nonzero residue products. For the latter, the shifted block for \(U\) starts at \(j=(p+1)/2\), with single numerator multiple \(3p\) and denominator multiples \(2p,3p\), giving \(16^{-1}\,9/6\). In the next block both sets of coefficients are these respective multipliers times \(H_{\rm low}\); from the first zero to \(2t\le p+3\), the same factorial valuations again give zero. Since \([\lambda^2]A=1/32\), \([\lambda^2]X=3/32\), the extra \(2p\) coefficient in \(X/\widetilde B\) cancels the one in \((X/A)^p\). This proves the assertion for \(L^m\), hence for \(L\), since \(p\nmid m\) and the constant equals one. The replacement \(W=Z\) does fail at the next precision. Its quadratic relative coefficient is
\[
 [Z^2](W/Z)=\frac1{16}+\frac{1}{p+1}
 \left(\frac1{32}-\frac{(2p+3)^2}{16(p+3)(p+2)}\right)
 \equiv p/64\pmod {p^2}.
\]

**E3. Which off-diagonal critical coefficients survive.** Let \(K(Z)=(W(Z)/Z-1)/p\) in the truncated order just proved. The physical Gauss scaling \(Z=\varpi Y,\ \varpi^m=p\) shows that \(z(\varpi Y)/\varpi\) has integral coefficients and integral compositional inverse through this order. Likewise \(G(z(\varpi Y))=R(\lambda(\varpi Y))A(\lambda(\varpi Y))(1+B_0Y^m)\) is coefficientwise divisible by \(\varpi^2\), since \(R\) begins in degree at least two. The original \(g_n\) have unramified coefficients. Consequently
\[
                    v_p(g_n)\ge-\lfloor(n-2)/m\rfloor,\qquad 2\le n\le3m .
\]
This scaling argument uses only the indicated Taylor range. Let \(P=p/B_0\). After removing the common unit \(-h_0b_pd_0/(p^2-1)\), the diagonal part of E1 equals
\[
 P^3g_{3m}-(3m+1)P^2g_{2m}
          +(3m+1)(m+2)P g_m/2 .
\]
To this one must add the following off-diagonal part. Sum over \(1\le l\le3,\ 2\le n<lm,\ t=lm-n\); odd \(n\) have zero \(g_n\). Its summand is
\[
 (3m+1)(-1)^{3-l}P^l{n+3-l\choose 3-l}g_n
 \left(p[Z^t]K +\frac{n}{2}p^2[Z^t]K^2\right).
\]
Indeed the unexpanded factor is \([Z^t](1+pK)^{n+1}/(n+1)\), so its linear and quadratic coefficients have the displayed values. For all higher terms of degree \(a\) in \(pK\), the coefficient is \(\binom{n}{a-1}/a\); one has \(a-v_p(a)\ge3\) for \(a\ge3,\ p\ge11\). Since \(P^lg_n\) already has valuation at least one, these terms vanish modulo \(p^4\). The linear part is zero modulo \(p^4\) unless \(n\ge (l-2)m+2\), and the quadratic part is zero unless \(n\ge(l-1)m+2\). Thus the first correction uses at most the last two degree blocks and the second uses only the last one. These are actual corrections from the physical coordinate and its nonzero \(p/64\) coefficient. The comparison does not establish nonvanishing of the complete expression.


## E2末端估价及同一固定G

For completeness the zero tail in E2 also holds at the end of the truncated range, including p=11. Put d=(p-3)/4 and r=p+t, with d+1<=t<=(p+3)/2. In

X_(2r)=16^(-r) prod_(0<=j<r)(4j+3)^2/(2r+1)!,

the numerator already includes j=d and j=p+d. Thus its valuation is at least four, whereas the denominator has at most three p factors, since 2r+1<=3p+4<p². For Btilde_(2r)=p U_(m+2r)/B0 the numerator likewise contains j=(3p-1)/4 and j=p+(3p-1)/4; the denominator m+2r<=4p+4<p² has at most four p factors. The exterior p gives valuation at least 1+4-4=1. These estimates cover the denominator crossings; the low recurrence is not continued through a nonunit denominator without this check.

The fixed central G and every one of its critical coefficients are identified in the [unified marked Cayley calculation](R1082-fixed-marked-cayley-critical-coefficients.md). The physical phase epsilon(c_sigma)^(-1) multiplies all coefficients together. The formula above keeps every off-diagonal term before any possible collective cancellation; a further simplification must prove such cancellation for the entire sum.
