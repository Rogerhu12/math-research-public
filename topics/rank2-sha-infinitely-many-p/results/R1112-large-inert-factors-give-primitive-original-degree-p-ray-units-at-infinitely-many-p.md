# Large inert factors remove the entire prime-to-\(p\) projective-ray norm

For some absolute \(\delta,\epsilon>0\), every sufficiently large interval \(X<\ell\le2X\) contains \(\gg X/(\log X)^{3/2}\) primes \(\ell\equiv11\bmod16\) with a prime factor \(p>X^{1/2+\delta}\) of \(\ell+1\) that is also \(3\bmod4\). It has exponent one. Thus both primes are Gaussian inert and
\[
 \ell\equiv-1\pmod{4p},\qquad p\parallel\ell+1,\qquad
 u=(\ell+1)/p\ll p^{1-\epsilon}.
\]
For these pairs take the original odd scalar-line unit \(V_C(P)\) of E137 at any nonzero \(P\in E[p]\) and any line \(C\subset E[\ell]\). Let \(G\) be the full projective ray group of order \(\ell+1\) and \(H\) its subgroup of order \(u\). The genuine partial norm \(V^{(p)}=N_H V_C(P)\) in \(I(E[p])H_{p,\ell}\), where \(H_{p,\ell}/I\) is the true degree-\(p\) ring-class subfield, is not a \(p\)-th power even in \(I^{\rm ab}\). Its norm down the remaining degree-\(p\) ray is exactly one. Its \(\mathbf F_p[C_p]\)-cyclic Kummer module has length \(\gg p^\epsilon/\log p\), which survives the actual arithmetic \(\mu_4\)-projector over \(\mathbf F_{p^2}\).

## A half-dimensional sieve with both residue conditions

Fix \(0<\delta<1/20\); its final value will be a sufficiently small absolute constant. Take primes \(X<\ell\le2X\) in the progression \(11\bmod16\), and put \(n=(\ell+1)/4\equiv3\bmod4\). Sieve \(n\) by all primes \(q\equiv3\bmod4\) below \(z=X^{1/2-\delta}\). For squarefree \(d\) composed of these primes, \(d\mid n\) imposes the single coprime prime residue modulo \(16d\) given by \(\ell\equiv-1\bmod d,\ \ell\equiv11\bmod16\). The local density is \(g(d)=1/\varphi(d)\), against the total main term \((\operatorname{Li}(2X)-\operatorname{Li}(X))/8\). The classical Bombieri–Vinogradov theorem bounds the sum of absolute remainders for \(d\le D=X^{1/2-\delta/2}\) by \(O_A(X/(\log X)^A)\) for fixed \(\delta,A>0\) and large \(X\): the moduli \(16d\) are distinct and lie below \(X^{1/2}/(\log X)^{B(A)}\); its maximum over reduced residues covers the CRT residues. Taking the difference of the counts to \(2X\) and \(X\) only doubles the bound. Mertens' theorem in the fixed progressions modulo four gives the half-dimensional prime product
\[
 V(z)=\prod_{\substack{q<z\\q\equiv3\ (4)}}\left(1-\frac1{q-1}\right)\asymp(\log z)^{-1/2}
\]
and its corresponding Mertens product inequality on subintervals (the factor \(1/(q-1)-1/q\) is absolutely summable). The lower half-dimensional beta sieve at \(s=\log D/\log z=1+\delta/(1-2\delta)\) gives
\[
 \#\{\ell\ \mathrm{sifted}\}\ge c\sqrt{\delta}\,\frac{X}{(\log X)^{3/2}}.
\]
Here \(c>0\) is absolute for small fixed \(\delta\) and all sufficiently large \(X\) depending on it. For the uniform behavior in \(\delta\), the lower function satisfies \(f(1+t)\asymp\sqrt t\) as \(t\downarrow0\). Its \(O((\log D)^{-1/6})\) sieve error is absorbed after fixing \(\delta\). See Kurlberg, Lester and Rosenzweig, *Superscars for arithmetic point scatterers II*, Theorem 2.1 and the explicit asymptotic after (2.23), [published paper](https://doi.org/10.1017/fms.2023.33). For the prime distribution input see Bombieri, [*On the large sieve*](https://doi.org/10.1112/S0025579300005313).

Every sifted \(n\) has exactly **one** prime \(p\equiv3\bmod4\) counted with multiplicity. Their total number is odd from \(n\equiv3\bmod4\), and any three exceed \(2X\) since \(z^3>2X\). Hence \(n=kp\), where \(k\) has only split prime factors, including the possibility \(k=1\), and \(p\ge z\). If \(p\le X^{1/2+\delta}\) then
\[
 \tfrac14X^{1/2-\delta}\le k\le X^{1/2+\delta}.
\]

For each such \(k\) a two-dimensional upper sieve gives, uniformly,
\[
 \#\{b:\ X<4kb-1\le2X,\ b,4kb-1\ {\rm prime}\}
 \ll\frac{X}{k(\log X)^2}\frac{k}{\varphi(k)}. \tag{1}
\]
Indeed put \(Y=X/k\), so \(\log Y\asymp\log X\) with absolute constants. Sieve the interval for \(b\) by the roots of \(b(4kb-1)\bmod q\) for every prime \(q<Y^{1/40}\). There are two forbidden roots when \(q\nmid4k\), and one otherwise. For squarefree \(d\) the remainder is \(O(2^{\nu(d)})\), since every one of the CRT residue classes is counted on an interval with error at most one; \(\nu(d)\) denotes the number of distinct prime factors. Its sum at level \(\sqrt Y\) is \(O(\sqrt Y\log Y)\) by \(2^{\nu(d)}\le\tau(d)\). The dimension-two upper beta sieve at \(s=20\) (same Theorem 2.1) has uniform constants since its interval product inequality follows by bounding densities at odd primes by \(2/q\), and \(q=2\) has one root. The prime density product is
\[
 \ll(\log Y)^{-2}\prod_{q\mid k}\frac{q-1}{q-2}
 \ll(\log Y)^{-2}\frac{k}{\varphi(k)};
\]
use the convergence of \(\prod_{q\ge3}(q-1)^2/(q(q-2))\) and that \(k\) is odd. This proves (1), with its remainder absorbed; both counted primes exceed the sifting level.

Write \(b_0(k)=1\) when all prime factors of \(k\) are \(1\bmod4\), zero otherwise. The half-dimensional upper sieve on integers \(a\le y\), deleting inert primes up to \(y^{1/20}\), gives \(\sum_{a\le y}b_0(a)\ll y/\sqrt{\log(2y)}\): use level \(\sqrt y\), densities \(1/q\) and individual remainders \(O(1)\). We need the weighted estimate
\[
 B(y)=\sum_{k\le y} b_0(k) k/\varphi(k)\ll y/\sqrt{\log(2y)}.
\]
Expand \(k/\varphi(k)=\sum_{d\mid k}\mu^2(d)/\varphi(d)\). For \(d\le\sqrt y\), apply the preceding upper bound to the complementary variable and sum the convergent series \(\sum_d1/(d\varphi(d))\). For \(d>\sqrt y\), the trivial bound \(y/d\) and \(\varphi(d)\ge\sqrt{d/2}\) give \(O(y^{3/4})\). In particular partial summation on \([a,b]=[X^{1/2-\delta}/4,X^{1/2+\delta}]\) yields
\[
 \sum_{a\le k\le b}\frac{b_0(k)}{\varphi(k)}
 \le \frac{B(b)}b+\int_a^b\frac{B(t)}{t^2}\,dt
 \ll \frac1{\sqrt{\log X}}+\delta\sqrt{\log X}.
\]
Indeed \(\log(b/a)=2\delta\log X+\log4\), and throughout this interval \(\log t\asymp\log X\) with absolute constants. Only this short-interval upper bound is needed; it retains its factor of \(\delta\).

Summing (1), the total sifted primes with \(p\le X^{1/2+\delta}\) are at most \(C(\delta+1/\log X)X/(\log X)^{3/2}\), with an absolute \(C\). Choose \(\delta\) with \(C\delta<c\sqrt\delta/2\), then let \(X\) grow. This leaves the claimed lower bound. Since \(p>X^{1/2+\delta}\) and \(\ell\le2X\), the cofactor \(u=(\ell+1)/p\) is \(O(p^{1-\epsilon})\) for \(\epsilon=2-1/(1/2+\delta)=4\delta/(1+2\delta)>0\). The exponent-one assertion was established above.

## The original unit in the true degree-\(p\) auxiliary field

With \(V^{(p)}\) as above, the scalar-line height estimate gives
\[
 h(V^{(p)})\le u\,h(V_C(P))\ll p^{1-\epsilon}\log p.
\]
Its original \(\widetilde\omega\eta\)-Fourier coefficient from the full-conductor Kronecker-limit formula survives, because \(\eta\) of order \(p\) is trivial on \(H\) and tracing multiplies that coefficient by \(u\). Thus \(V^{(p)}\) is nontorsion. For sufficiently large \(p\) its height is below \(pc_I\), where \(c_I>0\) is the Amoroso–Zannier height gap for nontorsion elements of \(I^{\rm ab}\). This proves indivisibility in the entire abelian field. Its norm down the remaining ray is
\[
 N_{C_p}V^{(p)}
 =\frac{F([-\ell]P)/F(P)}{F([-\ell](-P))/F(-P)}=1:
\]
the full line-orbit runs once through \(E[\ell]\setminus\{0\}\) and \(-\ell\equiv1\bmod p\). In the notation of R1093 this same unit is \(a_\ell(a)/a_\ell(-a)\) for the given \(P=[a]e_p\). The rational scalars already run through all nonzero points of the selected line. The extra Chebotarev tests on the class group in R1093 are not used.

Write \(T=\tau-1\) with \(\tau\) generating the remaining degree-\(p\) ray. The nonzero \(\widetilde\omega\eta\)-component makes its first \(p-1\) conjugates multiplicatively independent modulo roots of unity, because \(\eta(\tau)\) is a primitive \(p\)-th root. Products of \(J=\lfloor c'p^\epsilon/\log p\rfloor\) of these conjugates are pairwise distinct modulo \(p\)-th powers in \(I^{\rm ab}\) by the height gap, for fixed \(c'>0\) sufficiently small. Their number \(\binom{p-1}{J}\) gives cyclic module length at least \(\log\binom{p-1}{J}/\log p\gg p^\epsilon/\log p\), using \(0<\epsilon<1\). Hence \(T^j[V^{(p)}]\ne0\) below that length. The scalar \(i\) acts at \(p\) independently of the ray, with square acting by inversion on the odd unit. Consequently both odd \(\mu_4\)-character projections of each nonzero difference survive over \(\mathbf F_{p^2}\), as they are conjugate under coefficient Frobenius.

The unit is already in the true degree-\(p\) ray at infinitely many study primes, and there is no auxiliary Hall character left. Indivisibility in the global Kummer group gives neither the \(p\)-local first Coleman digit nor nonvanishing on the full physical \(\mathbf F_{p^2}^\times\) character at the terminal ray difference. In particular it is consistent with the sign-forced zero of the first local angular value on every odd projective-ray quotient.

## Many full-order coefficient characters have long genuine ray components

For these same pairs write \(N=p^2-1\), take a generator \(g\) of the actual coefficient group \(\Delta\), and set
\[
 Q_N(g)=\prod_{q\mid N,\ q\ {\rm prime}}(1-g^{N/q}),\qquad U=Q_N(g)V^{(p)}
\]
in additive group-ring notation. On a complex or residual coefficient character with \(g\)-eigenvalue of order \(d\mid N\), this operator is nonzero precisely if \(d=N\). In fact \(d\) is proper exactly when it divides \(N/q\) for at least one \(q\mid N\). Since all roots of unity of order \(N\) lie in \(k=\mathbf F_{p^2}\), this accounts for all the individual residual characters after extending scalars. The sum of absolute coefficients is at most \(2^{\nu(N)}=p^{o(1)}\), using \(N\ge \nu(N)!\) to bound the number of distinct prime factors. The nonzero characteristic-zero \(\widetilde\omega\eta\) coefficient survives. Thus \(h(U)\ll p^{1-\epsilon+o(1)}\).

There are at least \(p^{\epsilon/2-o(1)}\) **different full-order** coefficient characters \(\rho\) for which \(e_\rho[V^{(p)}]\) has remaining \(C_p\)-length at least \(p^{\epsilon/2-o(1)}\). Moreover at least half the characters obtained in the proof restrict to the specified arithmetic character on \(\mu_4\).

To see this take \(J=\lfloor p^{\epsilon/2}\rfloor\) and \(j=\lfloor(1-\epsilon/2)J/2\rfloor\). There are \(\binom{p-1}{J}>p^j\) polynomials \(\sum_{a\in S} X^a\) with \(|S|=J\) inside \(\{0,\ldots,p-2\}\) for large \(p\). Reduce their first \(j\) coefficients in the expansion at \(X=1\) modulo \(p\). Two have identical images. Their difference \(A(X)\) has integer coefficients, degree strictly below \(p-1\), one-norm at most \(2J\), and is nonzero, whereas \((X-1)^j\mid A(X)\bmod p\). In particular \(A(\eta(\tau))\ne0\). The actual unit \(U'=A(\tau)U\) has height \(p^{1-\epsilon/2+o(1)}\) or smaller, and retains the nonzero \(\widetilde\omega\eta\)-coefficient.

The first \(n=\varphi(N)\) powers \(g^aU'\) are multiplicatively independent modulo roots of unity by their nonzero projection to a characteristic-zero coefficient character of order \(N\). Here \(n\gg p\) even by \(\varphi(N)\ge\sqrt{N/2}\). The height-gap subset argument for these conjugates with subset size \(J'=\min(\lfloor n/2\rfloor,\lfloor c_Ip/(4\max(1,h(U')))\rfloor)\) gives at least \(p^{\epsilon/2-o(1)}\) dimensions for the **\(\Delta\)-cyclic span alone**. For precision on this last inference, one may use any subset size \(p^{\epsilon/2-o(1)}\) below \(J'\) and below \(p^{\epsilon/2}\), for which \(\log(n/J')\) in the binomial lower bound is replaced by the logarithm of \(n\) divided by that chosen size, and is \(\gg\log p\). On extension of scalars to \(k\), this span is a cyclic module over the split semisimple ring \(k[\Delta]\). It therefore has exactly one dimension for each character with \(e_\rho[U']\ne0\). All such \(\rho\) have full order by the operator \(Q_N\). For each, \(A(\tau)\bmod p\) is divisible by \((\tau-1)^j\), whence \(e_\rho(\tau-1)^j[V^{(p)}]\ne0\). Finally these characters occur in coefficient-Frobenius pairs, and their faithful orders restrict to \(i\) and \(-i\) in opposite order because \(p\equiv3\bmod4\). This proves the stated simultaneous counts in the actual degree-\(p\) ray field. These estimates do not identify the one full character \(\rho=\omega\) or extend any specified ray component through the terminal power.

## Original arithmetic sources

The actual scalar-line unit and the uniform absolute-height bound are [R1110](R1110-small-height-proves-horizontal-primitivity-of-the-original-scalar-line-units.md); its full-conductor complex character is fixed in [R1093](R1093-the-original-relative-elliptic-unit-index-is-the-exact-relative-class-group-length.md). The specified small-tame-character selectors are [R1111](R1111-small-integral-selectors-preserve-the-prescribed-growing-tame-character.md), though the sieve and the simultaneous full-order counts above do not require such a selector. The height gap is Amoroso–Zannier, [Theorem 1.1](https://www.numdam.org/item/ASNSP_2000_4_29_3_711_0/). The sieve statements, including the near-boundary square-root lower function, are explicitly cited at their applications above. No density assumption or unproved large-prime-factor conjecture is used.
