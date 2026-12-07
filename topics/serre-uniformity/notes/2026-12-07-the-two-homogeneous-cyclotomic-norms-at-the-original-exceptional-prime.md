# The two homogeneous cyclotomic norm tests at the original exceptional prime

Let \(u,v\) be coprime distinct positive integers prime to 6, \(S=u^2-v^2\), \(D=u^2+v^2\). Consider the original non-CM curve \(C:y^2=x^3-3S^2x+2DS^2\), its exceptional prime \(p>37\), and an exponent \(P=p^h\), \(h\ge1\), for which \(u=x^P,v=y^P\). The actual residual pole conditions give \(p\equiv2\bmod3\) and \(\ell\equiv\chi_{-3}(\ell)\pmod p\) at each \(\ell\mid uv\). As in the companion note on primitive layers, level \(t\le h\) and sign \(\sigma\) use \(X=x^{p^{t-1}},Y=\sigma y^{p^{t-1}}\). The primitive factor is \(\Phi_p(X,Y)/p^{[X\equiv Y\bmod p]}\), where \(\Phi_p(X,Y)=(X^p-Y^p)/(X-Y)\). Its prime factors are outside \(6p\), have the full prescribed order \(p^t\) or \(2p^t\) for \(x/y\), and their valuations equal their valuations in \(S\). An active prime is one for which this valuation is prime to 3. We use only the actual residual pole congruences, so no lifting of an exceptional representation to level \(P\) is implicit. Put \(e=\chi_{-3}(xy)\), so \(x\equiv ey\bmod p\). In this section assume \(3\nmid h_p^-\), the relative class number of \(\mathbf Q(\zeta_p)\). The criterion below has no condition on \(x,y\bmod9\). For \(a>0\) coprime to \(p\) put
\[
 d(a)=\min_{\ell\mid a}v_p(\ell^{(p-1)v_\ell(a)}-1),\qquad d(1)=+\infty,\qquad d_0=v_p(x-ey).
\]
If a primitive factor on **either** sign at **any** attained level is free of active primes, then
\[
 d_0\ge\max(d(x),d(y)).                                       \tag{8}
\]
For every endpoint \(a\in\{x,y\}\) supported on a single prime one has the sharper conclusion
\[
 d_0=v_p(a^{p-1}-1).                                         \tag{9}
\]
Failure of either necessary condition gives a separate active prime on each sign at each attained layer. In particular this holds if one endpoint is 1. Here and below the endpoints are coprime, distinct positive integers, so \(d_0\) is finite.

For the proof fix \(t\), put \(m=p^{t-1}\), \(X=x^m\), \(Y=\sigma y^m\), \(r=X/Y\), and use \(K=\mathbf Q(\zeta)\), \(\zeta=\zeta_p\), \(\lambda=1-\zeta\), \(j=3^{-1}\bmod p\). The equalities \(r\equiv+1\) and \(r\equiv-1\bmod p\) give the two cases. Put \(A=(X-\zeta Y)/(1-\zeta)^b\), where \(b=1\) in the first case and \(b=0\) in the second. Inactivity means \(\Phi_p(X,Y)/p^b\) is a cube. The conjugates of \(A\) are pairwise coprime integers. A common prime would divide \(pY\), but \((X,Y)=1\), and \(A\) is a unit over \(p\) in either case. Their product is that cube. Write \((A)=\mathfrak a^3\). The hypothesis on \(h_p^-\) makes \(\overline{\mathfrak a}/\mathfrak a\) principal, since its class is in the minus part of the 3-primary class group. Thus \(\overline A/A\) is the cube of an element times a unit. On dividing by the complex conjugate, the quotient of conjugate units is a root of unity in \(\mu_{2p}\) and hence a cube. As \(2\) is prime to \(3\), this gives \(\mu^3=\overline A/A\) in \(K\). The root is unique and satisfies \(\bar\mu=\mu^{-1}\). This argument is the homogeneous form of the ideal argument in Dupuy, Proposition 4.1.

Set \(\alpha(r)=A/Y\). Define two functions along the actual cubic root by
\[
 f(r)=
 \begin{cases}
 \alpha(r)(\mu+\zeta^j)^3,&r\equiv1\bmod p,\\
 \alpha(r)(\mu-1)^3,&r\equiv-1\bmod p .
 \end{cases}
\]
Write \(r_0=1,-1\) respectively, normalizing at \(\mu(r_0)=1,\zeta^{-j}\); at \(p\) these are the actual local analytic branches, because the residue field is \(\mathbf F_p\) and has a unique cube root of each element. The integral factor \(Yf\) is a unit outside primes of \(Y\) and, in the second case, \(p\). At primes dividing \(A\), the negative valuation of \(\mu\) cancels \(v(A)\) exactly and at primes dividing \(\bar A\) the summand added to \(\mu\) is a unit. Elsewhere use
\[
 \bar A+\zeta A=Y(1+\zeta)\quad (b=1),
 \qquad\bar A-A=Y(\zeta-\bar\zeta)\quad (b=0).
\]
At \(\ell\mid Y\), all \(\ell\ge5\), \(A\) is a unit. A prime of \(K\) over \(\ell\) contributes either zero or \(3v_\ell(Y)\) to \(Yf\): if the indicated linear factor vanishes modulo that prime, the other factor of the difference or sum of cubes is a unit. For \(b=0\) the prime over \(p\) contributes exactly 3 in uniformizer valuation, by the second identity and \(\mu\equiv1\bmod\lambda\). This is the valuation of \(f(-1)\). Indeed \(Nf(-1)=p^3\); in the first case \(Nf(1)=1\). Norms here are from \(K\) to \(\mathbf Q\). We obtain the exact positive rational number
\[
 N(f(r)/f(r_0))=\prod_{\ell\mid y}\ell^{(3k_\ell-(p-1))m v_\ell(y)},
 \qquad k_\ell\in\{0,2,\ldots,p-1\}.                           \tag{10}
\]
Here \(k_\ell\) is the sum of residue degrees of the primes where the linear factor vanishes. These primes form a set stable under complex conjugation, because both the selected root and \(\mu\) transform into their inverses. A conjugate pair contributes an even degree, and a self-conjugate unramified prime has even degree. This proves the parity assertion. The empty product equals 1.

At \(p\), the same norm satisfies
\[
 v_p\big(N(f(r)/f(r_0))-1\big)=v_p(r-r_0).                   \tag{11}
\]
For \(b=1\) put \(\Delta=r-1\). The first-order calculation gives
\[
 \frac{f(r)}{f(1)}
 =1+\Delta\,\frac{\zeta^j-\zeta}{(1+\zeta^j)(1-\zeta)}
   + O_p\big((\Delta/\lambda)^2\big).
\]
This follows from \(\alpha=1+\Delta/\lambda\) and the binomial series for the unique cube root of \(\bar\alpha/\alpha\). The error has valuation \(>v_p(\Delta)\). The displayed coefficient is integral and its trace is \((j-1)/2\pmod p\), a unit. This recovers Dupuy, Corollary 2.2 and §6, with \(r\) only required to be \(p\)-integral. For \(b=0\) one can remove the apparent pole before expanding:
\[
 f(r)=\frac{(\zeta-\bar\zeta)^3}
 {(r-\zeta)^2(1+\mu+\mu^2)^3},\qquad
 \frac{f'(r)}{f(r)}=-\frac{1+\mu}{\mu^2(r-\zeta)} .
\]
Around \(r=-1\) the ratio \(f(r)/f(-1)\) has integral Taylor coefficients because the indicated denominators and \(3\mu^2\) are units. The logarithmic derivative is \(1\bmod\lambda\). Its trace is \(-1\bmod p\), since the reduction of every conjugate of an integral element at the totally ramified prime is the same. Multiplication over the \(p-1\) embeddings now proves (11) also for this sign.

By (11), the norm in (10) reduces to 1 at \(p\), so raising it to the \(p-1\) power preserves the valuation of its distance from 1. Equation (10) gives a lower bound \(t-1+d(y)\). Since \(v_p(r-r_0)=t-1+d_0\), this proves the \(y\) inequality. The original primitive form is symmetric up to simultaneous sign after interchanging \(x,y\), yielding the \(x\) inequality. If \(y\) is supported on a single prime, the integer \(3k_\ell-(p-1)\) is even and lies strictly between \(-p\) and \(2p\). It is nonzero since \(3\nmid p-1\), hence a \(p\)-unit. The valuation obtained from (10) is then exact. The same argument works whenever exactly one prime in the endpoint attains the minimum defining \(d(y)\). Indeed each multiplier \(3k_\ell-(p-1)\) is a \(p\)-unit and a product with a unique shallowest principal-unit factor has precisely that depth. Interchanging the endpoints gives the other half of (9).

For the matched two-division fields previously identified, at the original \(p\) the input \(3\mid v_p S\) is already paid. If \(3\nmid h\) and one endpoint is a prime power \(a\) with \(v_p(a^{p-1}-1)=h\), every sign at every attained layer has a primitive active prime. Indeed elementary lifting gives \(v_p S=h+d_0\), whereas inactivity and (9) would give \(v_p S=2h\). Both endpoints may be arbitrarily large in this criterion. The assumption \(3\nmid h_p^-\) remains in force.

Reference: Benjamin Dupuy, *A class number criterion for the equation \((x^p-1)/(x-1)=py^q\)*, Acta Arithmetica 127 (2007), 391–401, Corollary 2.2, Propositions 4.1–4.2, §§5–6. [Published paper](https://www.impan.pl/shop/en/publication/transaction/download/product/83678).


## Cancellation between the two signs at one layer

Suppose the minimum defining \(d(y)\) is attained at just one prime, and all other primes in \(y\), if any, have depth at least \(d(y)+2\). This includes every prime-power \(y\). At every level \(t\) for which \(d_0+t-1\ge2\), at least one of the two primitive factors has a genuine active prime. The same holds with \(x\) in place of \(y\). Thus whenever \(p^2\mid x-ey\), this reaches the original first layer. Even if \(p^2\nmid x-ey\), it reaches every attained layer above the first. The assumption \(3\nmid h_p^-\) still applies.

To prove the assertion, use the common parameter \(R=(x/(ey))^m\), and expand the two normalized rational norms \(M_+(R),M_-(-R)\) at \(R=1\). Subscripts here refer to the two residues of \(r\) at \(p\). Their coefficients of \(R-1\) are exactly
\[
 c_+=-j,\qquad c_-=p+1,\qquad j=(p+1)/3 .
\]
In fact for \(1\le a<p\) one has
\[
 \operatorname{Tr}(\zeta^a/(1+\zeta))
    =(p(-1)^{p-a}-1)/2
\]
by expanding \(2/(1+\zeta)\) as the alternating sum of the first \(p\) powers of \(\zeta\). For \(c_+\), write \(\chi_j=-(\zeta+\cdots+\zeta^{j-1})/(1+\zeta^j)\), use \(j^{-1}\equiv3\bmod p\), and note that \(3a<p\) for \(1\le a<j\). The alternating signs sum to 1 in the trace formula because \(j\) is even. This gives \(\operatorname{Tr}\chi_j=(j-1-p)/2=-j\). For \(c_-\) take the trace of the logarithmic derivative at \(-1\), including \(d(-R)/dR=-1\). The result is \(-\operatorname{Tr}((\zeta^{2j}+\zeta^j)/(1+\zeta))=p+1\), since \(j\) and \(2j\) are both even and lie strictly between 0 and \(p\). Consequently, writing \(s=v_p(R-1)=d_0+t-1\),
\[
 v_p\big(M_+(R)^3M_-(-R)-1\big)\ \ge\ 2s.                    \tag{12}
\]
Before taking the norm the worst second-order error is \(O_p((R-1)^2/\lambda^2)\). Multiplying conjugates preserves the lower valuation \(2s-2/(p-1)\) of the remainder after removing the rational linear term. The rational remainder has integral valuation, hence valuation at least \(2s\). This also applies to the product in (12), whose linear term vanishes exactly.

If both factors at this level were inactive, (10) would give the product in (12) as \(\prod_{\ell\mid y}\ell^{m v_\ell(y) C_\ell}\) with
\[
 C_\ell=3(3k_{\ell,+}+k_{\ell,-})-4(p-1),\qquad
 0<|C_\ell|\le8(p-1)<p^2 .
\]
Indeed \(C_\ell\not\equiv0\bmod3\). Raising the product to \(p-1\) preserves its depth, also when it equals 1. The uniquely shallowest factor then has depth at most \(t-1+d(y)+1\); all other factors have greater depth. Hence the depth of the product is at most \(t-1+d(y)+1\). By (9) and its unique-minimum version, \(d(y)=d_0\). Equation (12) gives \(2s\le s+1\), contradicting \(s\ge2\). All conclusions count distinct primitive primes from distinct layers.
