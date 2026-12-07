# A rank-two twist of the level-eleven curve and a full Farey formula for its tame quadratic coefficient

Date: 2026-12-07 (Asia/Taipei).

Let \(d=-47\), \(D=47\), and fix the smooth projective elliptic curve with its point at infinity
\[
 E:\qquad d\,v^2=4x^3-4x^2+1 .
\]
This note proves that \(E(\mathbf Q)\) has rank exactly two. Its complete quadratic Mazur–Tate coefficient at an auxiliary prime \(q\), at any eligible \(p\)-power depth, is expressed using one fixed table on \(\mathbf P^1(\mathbf F_{11})\), a sum over \(us+vt=47q\), and its explicit endpoint term. The complete coefficient being nonzero for infinitely many distinct \(p\) remains open.

## 1. The fixed curve and its rank

The curve \(A:y^2+y=x^3-x^2\) is \(X_1(11)\) and is 5-isogenous over \(\mathbf Q\) to \(X_0(11)\). Its normalized newform is the unique one of weight two and level 11, \(f(z)=\eta(z)^2\eta(11z)^2\). Indeed the eta product is cuspidal of this weight and level, has leading coefficient one, and \(X_0(11)\) has genus one. In particular \(A\) has rational 5-torsion. Also \(j(A)=-4096/11\), so \(A\) and its quadratic twist \(E=A^{(d)}\) are non-CM. The substitution \(Y_A=2y+1\) gives the displayed twist model.

[Fisher, *Rational points on \(X(11)\) over \(\mathbf Q(\mu_{11})\) via Galois equivariance of the Cassels–Tate pairing*, §1](https://www.dpmms.cam.ac.uk/~taf1000/papers/abl11.pdf)

Put \(F(x)=4x^3-4x^2+1\), choose a root \(\theta\), and write \(K=\mathbf Q(\theta)\). The polynomial is irreducible modulo 3. The element \(\alpha=2\theta\) satisfies \(t^3-2t^2+2=0\), of discriminant \(-44\), and is Eisenstein at 2. Thus \(K\) has signature \((1,1)\) and one prime of residue degree one above 2. Its absolute field discriminant is at most 44. The Minkowski bound \((4/\pi)(6/27)\sqrt{44}<2\) gives class number one.

Use monic coordinates \(X=4dx,\ Y=4d^2v\), in which \(Y^2=X^3-4dX^2+16d^3\). The usual cubic 2-descent identifies the 2-Kummer class with \(X-4d\theta\) in the norm-square classes of \(K^\times/K^{\times2}\). This follows from the exact sequence identifying \(E[2]\) with the norm-one subgroup of \(\operatorname{Res}_{K/\mathbf Q}\mu_2\) and the functions \(X-e_i\) at the roots of the monic cubic. The odd-degree norm has a section on \(\mu_2\). There is no rational 2-torsion, by irreducibility.

The points \(P=(-2,1)\) and \(Q=(-8,7)\) in \((x,v)\)-coordinates satisfy \(F(-2)=-47\) and \(F(-8)=-47\cdot7^2\). The three simple roots of \(F\bmod47\) are \(-2,-8,11\). At the three corresponding primes of \(K\), the valuation parities of \(4d(x-\theta)\) are \((0,1,1)\) for \(P\) and \((1,0,1)\) for \(Q\). Indeed just the factor reducing to \(x\) has valuation one in \(F(x)\), and \(d\) contributes one at all three primes. These vectors are independent. The rational torsion subgroup has odd order, so the points give rank at least two.

We bound the 2-Selmer group using the same descent. At odd primes away from 11 and 47, the monic cubic has unit discriminant. For integral local \(X\), any root reducing to \(X\) is simple in a degree-one local factor and the square norm forces its valuation even. All other local factors are units. Negative \(v_\ell(X)\) is even by the equation. At 11 the cubic discriminant has valuation one. There is a simple rational local root and a ramified quadratic factor. If an integral \(X\) reduced to the double root, the quadratic factor would have valuation one: after completing the square its two terms have valuations at least two and exactly one. The simple factor would be a unit, contradicting the square equation. At the simple root only the linear factor can have positive valuation, which is even. Negative \(v_{11}(X)\) again gives even valuations in all factors. These local descriptions apply to all local Kummer classes, since any class can be represented away from the finitely many excluded points with \(Y=0\) and infinity by local continuity. At the unique degree-one prime above 2 the norm-square condition gives even valuation.

Thus the only possible nonzero valuation parities of a 2-Selmer class are the three above 47, with sum zero. Classes with all valuations even are represented by units because \(h_K=1\). The norm-positive units modulo squares have dimension one, since the unit rank is one and \(-1\) has negative norm. This proves \(\dim_{\mathbf F_2}\operatorname{Sel}_2(E/\mathbf Q)\le3\).

The sign of \(A\) is \(+1\): the Mellin integral for \(L(A,1)\) is strictly positive since \(f(it)>0\) for \(t>0\). For \(\chi=(\cdot/47)\) the quadratic twist sign is again \(+1\) since \(\chi(-11)=1\), with the conductor 11 prime to 47. Dokchitser–Dokchitser, Theorem 4.19 (= Theorem 1.4), applies to every elliptic curve over \(\mathbf Q\) and every prime; its proof explicitly cites Monsky for \(p=2\). It therefore makes the usual \(2^\infty\)-Selmer corank even. It lies between the Mordell–Weil rank and the 2-Selmer dimension, so both the corank and the Mordell–Weil rank are two.

[Dokchitser–Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics **172** (2010), Theorem 1.4](https://annals.math.princeton.edu/2010/172-1/p11)

## 2. The original coefficient and its fixed quadratic-character projection

Take a sufficiently large good \(p\) split in \(\mathbf Q(\sqrt{-47})\). Because \(E\) is then locally the same twist class as \(A\), its reduction has a point of order five. For such large \(p\), Hasse's bound implies \(p\nmid\#E(\mathbf F_p)\): the possible positive multiple of \(p\) below \(2p\) is not a multiple of five. Serre's open image theorem gives full image on \(T_pE\) at all sufficiently large primes, and the fixed conductor, Tamagawa numbers and period denominators exclude only finitely many. More generally the same reasoning below applies to all sufficiently large nonanomalous \(p\).

Let \(j\ge1\), and let \(q\nmid 11\cdot47p\) be prime with \(p^j\mid q-1\) and \(E(\mathbf F_q)[p]\) zero or cyclic of order \(p\). Write \(k(n)=\operatorname{ind}_g(n)\bmod p^j\) for a generator of \(\mathbf F_q^\times\). The original Ota coefficient is
\[
 B=\sum_{1\le a<q}m_E^+(a/q){k(a)\choose2}\pmod{p^j}.
\]
Ota's Theorem 5.17 for the whole usual Selmer corank \(r_p\) gives \(\theta_q(E)\in I^{\min(r_p,p)}\). The plus symbol suffices because the projection to \(C_{p^j}\) kills complex conjugation, cancelling all minus terms. In \(\mathbf Z_p[C_{p^j}]/I^3\), the pure quadratic coefficient takes values in \(\mathbf Z/p^j\), as proved in the prescribed-ends note. As \(r_p\ge2\), the constant and linear coefficients vanish. Consequently \(B\ne0\) implies \(r_p=2\), and the usual Kummer sequence gives
\[
                      B\ne0\ \Longrightarrow\
                      \#\Sha(E/\mathbf Q)[p^\infty]<\infty.           \tag{1}
\]
For each eligible \(p,j\) there are positive-density choices of \(q\): in the compositum of \(\mathbf Q(\mu_{p^{j+1}})\) and \(\mathbf Q(E[p])\), prescribe cyclotomic action \(1+p^j\bmod p^{j+1}\) and \(\operatorname{diag}(2,2^{-1})\) on \(E[p]\). The intersection is \(\mathbf Q(\mu_p)\) by the full image and perfectness of \(\mathrm{SL}_2(\mathbf F_p)\). Chebotarev now gives \(v_p(q-1)=j\) and \(E(\mathbf F_q)[p]=0\).

[Ota, *Kato's Euler system and the Mazur–Tate refined conjecture of BSD type*, Amer. J. Math. **140** (2018)](https://doi.org/10.1353/ajm.2018.0012) · [The cyclic coefficient at every \(p\)-power depth](2026-12-07-prescribed-ends-of-the-tame-quadratic-coefficient.md)

Set \(M=47q\) and write \(m(r)=m^-_A(r)\) in the fixed imaginary-period normalization at level 11. In particular \(m(-r)=-m(r)\), \(m(r+1)=m(r)\), \(m(0)=m(\infty)=0\). There is a fixed \(C\in\mathbf Q^\times\), independent of \(p,q,j\), with
\[
 B=C\chi(q)
 \sum_{\substack{1\le n<M\\(n,M)=1}}\chi(n)m(n/M){k(n)\choose2}
 \pmod{p^j}.                                                        \tag{2}
\]
To see this, the additive Fourier expansion of the fixed quadratic twist gives
\(\mathcal F_{f\otimes\chi}(z)=\tau(\chi)^{-1}\sum_{b\bmod47}\chi(b)\mathcal F_f(z+b/47)\), where \(\mathcal F_f\) is the primitive of \(2\pi i f(z)dz\) vanishing at infinity. This identity holds in the upper half-plane by the finite Gauss sum and at a rational cusp by passing to the constant limiting value. Since \(\tau(\chi)\) is purely imaginary, taking the real component on the twist selects the imaginary component of the level-eleven primitive. Dividing by the Néron periods gives a fixed nonzero period factor \(C\). It is rational: choose a rational cusp with nonzero real modular symbol of the twist, and both that symbol and the character sum of the normalized minus symbols are rational. Exclude the finitely many primes where \(C\) is not a unit. The variables \(n=47a+qb\bmod 47q\) enumerate precisely all units. They satisfy \(\chi(b)=\chi(q)\chi(n)\) and \(k(n)=k(a)+k(47)\). Shifting the lower argument of the binomial by this constant does not affect the full expression, by the zero constant and linear moments already proved for \(E\). In the quotient of \((\mathbf Z/47)^\times\) by its squares this is the unique odd character.

## 3. The single level-eleven Manin table

For \(g\in\mathrm{SL}_2(\mathbf Z)\) let \(h(s/t)=m(g\infty)-m(g0)\), where \((s,t)\) is its bottom row modulo 11. This is well-defined on \(\mathbf P^1(\mathbf F_{11})\), by invariance of the differential. The minus sign under complex conjugation and the two Manin relations give
\[
 h(-z)=-h(z),\qquad h(1/z)=h(z),\qquad
 h(z)+h(-1/(1+z))+h(-(1+z)/z)=0.
\]
Here \(h(0)=h(\infty)=0\). Taking \(z=0,1\) in the last relation shows \(h(1)=h(2)=0\), using \(h(5)=h(1/5)=h(-2)\). The table is consequently
\[
 h(3)=h(4)=c_{11},\qquad h(7)=h(8)=-c_{11},
 \qquad h(z)=0\ \text{at every other slope}.                       \tag{3}
\]
The fixed period \(c_{11}\) is nonzero. Otherwise every unimodular path would have zero minus period, hence every rational cusp path would by Manin's continued fraction algorithm. This contradicts the nonzero imaginary period of the holomorphic differential on the compact genus-one curve. The two cusps of \(X_0(11)\) are real, so the minus component has no nonzero cuspidal boundary over \(\mathbf Q\).

For positive coprime integers \(s,t\) define two rational weights using ratios in \(\mathbf P^1(\mathbf F_{11})\):
\[
 \begin{split}
 3\Delta(s,t)&=h\!\left(\frac{s}{s-t}\right)
                  +h\!\left(\frac{s+t}{s}\right),\\
 3\Xi(s,t)&=h\!\left(\frac{s+t}{s}\right)
                  -h\!\left(\frac{s+t}{t}\right).
 \end{split}                                                        \tag{4}
\]
There is no \(0/0\) in (4). If \(11\mid st\) both weights vanish. On units the first expression is \(h(1-t/s)+h(1+t/s)\) by inversion invariance, and both weights depend only on \(t/s\bmod11\).

## 4. Full sum over adjacent Farey fractions

Take all \(s,t,u,v\ge1\) with
\[
                    us+vt=M,\qquad (s,t)=(u,v)=1 .                  \tag{5}
\]
For each \(\ell=47,q\), put
\[
 R_\ell=
 \begin{cases}
  -u/t\bmod\ell,&\ell\nmid t,\\
   v/s\bmod\ell,&\ell\mid t .
 \end{cases}                                                        \tag{6}
\]
Both branches are units by (5) and \(\ell\mid M\). The complete coefficient is
\[
 \boxed{\quad B=C\chi(q)\!
 \sum_{\text{(5)}}\big(\Delta(s,t)+\mathbf1_{u=v=1}\Xi(s,t)\big)
          \chi(R_{47}){k(R_q)\choose2}\pmod{p^j}.\quad}             \tag{7}
\]
In particular (7) includes the contributions with nonunit denominators in one or both residue fields.

Here is a proof. Each ordered pair \(s,t\) in (5) has a unique pair of Farey neighbors \(r/s<r'/t\) in \([0,1]\) with \(sr'-tr=1\). For \(s=t=1\) these are \(0/1,1/1\); otherwise the determinant equation and these bounds determine the pair. For a fixed \(n/M\) between 0 and 1 in lowest terms, the vertical path from infinity crosses precisely those nonvertical Farey edges whose open intervals contain \(n/M\). The consecutive crossed edges occur along the nested mediant intervals, beginning with \(0/1,1/1\) and ending at the two parents of \(n/M\). This can also be seen directly: every mediant triangle splits its interval into the intervals from its mediant to its two endpoints; the unique subinterval containing the terminal fraction supplies the next edge. If \(n/M\) is strictly inside an interval, unimodularity gives unique positive integers \(u,v\) with
\[
             (n,M)=u(r,s)+v(r',t).
\]
The numerator and denominator are coprime exactly when \(u,v\) are coprime. The interval is the last one exactly when the terminal fraction is its mediant, or \(u=v=1\). Conversely each tuple (5) gives exactly one such edge and fraction. The determinant identities \(nt-Mr'=-u,\ ns-Mr=v\) prove (6).

For a Farey triangle with three vertices \(v_i\) use the potential \(\frac13\sum_i m(v_i)\). The starting triangle \((\infty,0,1)\) has potential zero. Write the columns \(L=(r,s), R=(r',t)\) for an edge. We use a column also to denote its cusp. Across the edge, the old third vertex \(L-R\) is replaced by the mediant \(L+R\). The change of potential is
\(\frac13(m(L+R)-m(L-R))\). Compute the difference along \(L-R,L,L+R\). For columns \(U,V\) of determinant \(\pm1\) we have \(m(V)-m(U)=h(-\det(U,V)v_2/u_2)\), by taking the matrix with second column \(U\) and first column \(-\det(U,V)V\). The two differences now give precisely \(\Delta(s,t)\). At the last triangle the correction from the triangle potential to \(m(L+R)\) is \(\frac13(2m(L+R)-m(L)-m(R))=\Xi(s,t)\), by the same determinant rule. Telescoping proves the two weights for each \(n\). Multiplication by \(\chi(n)\binom{k(n)}2\), and then (2), prove (7).

## 5. Divisor sums and the exceptional divisibility cases

Write \(m_1=us,\ m_2=vt=M-m_1\). On \((m_1,M)=1\) one has \((m_2,M)=1\). Both gcd conditions of (5) hold automatically, since each gcd divides \(M\). The main weight \(\Delta(s,t)\) has a finite expansion \(\sum_\lambda d_\lambda\lambda(t)\lambda^{-1}(s)\) over characters modulo 11 extended by zero on multiples of 11. The coefficients are fixed by (3)–(4); one can take them in \(\mathbf Q(\mu_{10})\). For this interior part, \(\chi(R_{47})=-\chi(u)\chi(t)\) and \(k(R_q)=k(u)-k(t)\). For \(p>5\), write \([T^2]\) for coefficient extraction in the truncated ring \(T^3=0\). The contribution of the \(\Delta\)-term in this unit range to the sum on the right of (7), before \(C\chi(q)\), is exactly
\[
 -[T^2]\sum_{\substack{m_1+m_2=M\\(m_1,M)=1}}\ \sum_\lambda d_\lambda
 \left(\sum_{us=m_1}\chi(u)\lambda^{-1}(s)(1+T)^{k(u)}\right)
 \left(\sum_{vt=m_2}\chi(t)\lambda(t)(1+T)^{-k(t)}\right).         \tag{8}
\]
The formula can be interpreted in the integers of a \(p\)-adic coefficient extension modulo \(p^j\); the total returns to the original coefficients. The negative exponent and the choice of representatives modulo \(p^j\) cause no ambiguity through degree two. This is an additive convolution of divisor sums carrying the actual discrete logarithm of the variable prime.

For each \(\ell\mid\gcd(m_1,M)\) the second product \(m_2\) is also divisible by \(\ell\). The two gcd conditions of (5) allow exactly the following alternatives: \(\ell\mid u,t\) and \(\ell\nmid s,v\), or \(\ell\mid s,v\) and \(\ell\nmid u,t\). In the first case use \(v/s\) in (6); in the second use \(-u/t\). The alternatives for 47 and \(q\) are imposed independently when both occur. In fact \(0<m_1<M=47q\) excludes both primes dividing \(m_1\) simultaneously. If \(q\mid m_1\), then \(m_1=aq,\ m_2=(47-a)q\) with \(1\le a\le46\). If \(47\mid m_1\), then \(m_1=47a,\ m_2=47(q-a)\) with \(1\le a<q\). The endpoint term of (7) separately has \(s+t=M,\ (s,t)=1\), which makes both \(s,t\) units at 47 and \(q\). Thus (6) gives the endpoint coefficient with \(R_\ell=-1/t\) at both primes. These descriptions and (7) retain all divisibility cases without extending a logarithm by a spurious value at zero.

The fixed character expansions and the four nonzero slopes compute the full original coefficient. They leave a genuine varying-prime log in (8), as well as the displayed exceptional and endpoint terms. The norm relation and the passage to the genus-one model do not evaluate their sum for infinitely many \(p\).

## 6. Keeping density-one conditions on the large prime factor

Let \(\mathcal A\) be any set of relative density zero among the primes and \(0<\theta<1\) be fixed. Then
\[
 \#\{q\le X : q\ \text{prime},\ 
       P^+(q-1)>q^\theta,\ P^+(q-1)\in\mathcal A\}
                       =o(X/\log X).                                 \tag{9}
\]
Indeed discard \(q\le X^{1/2}\). Write \(p=P^+(q-1)\). If \(X^{\theta/2}<p\le X^{1-\epsilon}\) with \(\epsilon>0\) fixed and small, Brun–Titchmarsh bounds the count by
\[
 \ll_\epsilon \frac{X}{\log X}
       \sum_{\substack{X^{\theta/2}<p\le X^{1-\epsilon}\\p\in\mathcal A}}1/p
        =o_\epsilon(X/\log X).
\]
The last sum is \(o(1)\) by partial summation from \(\pi_{\mathcal A}(t)=o(t/\log t)\), since its endpoints are fixed powers of \(X\). If \(p>X^{1-\epsilon}\), write \(q=kp+1\) with even \(k\le X^\epsilon\). The dimension-two upper-bound sieve on \(n,kn+1\), \(n\le X/k\), bounds the number at each \(k\) by
\(\ll (k/\varphi(k))X/(k\log^2(X/k))\) with an absolute constant. The singular product is uniformly \(\ll k/\varphi(k)\): at an odd prime dividing \(k\) the number of prohibited residues drops from two to one, and the extra factor \((\ell-1)/(\ell-2)\) differs from \(\ell/(\ell-1)\) by a convergent product. This is the usual uniform two-linear-forms upper bound. As \(\sum_{k\le Y}1/\varphi(k)\ll 1+\log Y\), the limsup of this last count divided by \(X/\log X\) is \(O(\epsilon/(1-\epsilon)^2)\). The stated sum over \(k\) follows by expanding \(k/\varphi(k)=\sum_{e\mid k}\mu^2(e)/\varphi(e)\) and using convergence of \(\sum_e\mu^2(e)/(e\varphi(e))\). Letting \(\epsilon\) decrease to zero proves (9).

For a fixed non-CM curve the anomalous primes \(p\) with \(a_p=1\) have relative density zero. For instance, at every sufficiently large fixed auxiliary prime \(\ell\), Chebotarev bounds their upper density by the proportion of trace-one matrices in \(\mathrm{GL}_2(\mathbf F_\ell)\), which is \(O(1/\ell)\) because the full matrix algebra has only \(\ell^3\) matrices of trace one. Let \(\ell\) tend to infinity. For large \(p\), anomalous reduction is exactly the excluded condition \(p\mid\#E(\mathbf F_p)\), by Hasse. Baker–Harman's proof, §7 (7.1), gives a positive lower proportion of primes \(q\) with \(P^+(q-1)>q^{0.677}\), explicitly recorded in Kurlberg–Pomerance, Lemma 19. Equation (9) therefore retains a positive lower proportion with nonanomalous \(p\). On these pairs \(v_p(q-1)=1\), and \(p>\sqrt q+1\) eventually excludes full \(E(\mathbf F_q)[p]\) by Hasse. This supplies the local hypotheses of (1) and (7) for this same level-eleven twist at a large prime factor, without imposing a positive-density residue class on that factor. It does not determine the residue in (7).

[Baker–Harman, *Shifted primes without large prime factors*, §7](https://doi.org/10.4064/aa-83-4-331-361) · [Kurlberg–Pomerance, *On the periods of the linear congruential and power generators*, Lemma 19](https://www.impan.pl/shop/en/publication/transaction/download/product/82225) · [Ford, *Sieve methods*, Theorem 2.5 on linear forms](https://ford126.web.illinois.edu/sieve2023.pdf)

## 7. One fixed bad prime removes the endpoint and absorbs both exceptional axes

There is a second expression for the same \(B\) in which the endpoint vanishes term by term. It expresses the complete coefficient through four Fourier indices of products of divisor series. For \(A\), the reduction at 11 is multiplicative and split, because its only bad prime is 11 and its global sign is \(+1\). As \(\chi(11)=-1\), \(E\) has nonsplit multiplicative reduction at 11, so \(a_{11}(E)=-1\). Ota's original norm relation (Proposition 2.3(1)), which also holds when the added prime divides the conductor, gives
\[
 \pi_{11q/q}\theta_{11q}(E)=(-1-\mathrm{Fr}_{11})\theta_q(E).
\]
Consequently its quadratic coefficient after projection to \(C_{p^j}\) is \(-2B\), and its constant and linear entries are zero. Apply the same 47-twist identity as in (2), now with the original denominator \(11q\) and the level-eleven denominator
\(M_*=11\cdot47q\). Equation (2) holds with \(-2B,\chi(11q),M_*\) in place of \(B,\chi(q),M\). Its proof uses all units modulo \(11q\) on the twist side and all units modulo \(M_*\) on the other.

The Farey identity still applies at \(M_*\). For the endpoint \(s+t=M_*\) and \((s,t)=1\), both are units modulo 11, so formula (4) gives \(\Xi(s,t)=0\). The interior crossing weight vanishes if \(11\mid st\). When \(11\nmid st\), the equation \(us+vt=M_*\) and \((u,v)=1\) force \(11\nmid uv\) as well. Conversely, after restricting all four variables to 11-units, the remaining gcd conditions need only be imposed at 47 and \(q\). The extension of the first weight in (4) by zero is even as a function of \(t/s\), since \(3\Delta=h(1-t/s)+h(1+t/s)\). It has mean zero: interchanging \(s,t\) negates \(\Delta\), by the Manin relations (or direct substitution of (3)). Hence in its character expansion only even nonprincipal characters \(\lambda\bmod11\), all of order five, can contribute.

We now give an explicit formula that includes all possibilities at 47 and \(q\). Work through degree two in \(R=(\mathbf Z/p^j)[T]/(T^3)\), extended by \(\mu_{10}\) and the fixed period denominators as needed. Put \(\nu_{47}=\chi\) and \(\nu_q(x)=(1+T)^{k(x)}\) on units. Both each character and its inverse are extended by zero at nonunits of their own modulus. In particular the notation \(\nu_\ell^{-1}(0)\) denotes this zero extension. For any quadruple of positive integers solving \(us+vt=M_*\), the following factor imposes the gcd conditions at \(\ell\) and gives the correct local character of \(n\) when they hold:
\[
 \frac{1+\mathbf1_{\ell\mid us}}2
 \left(\nu_\ell(-u)\nu_\ell^{-1}(t)
                   +\nu_\ell(v)\nu_\ell^{-1}(s)\right),\qquad \ell=47,q.
 \tag{10}
\]
If \(\ell\nmid us\), all four factors \(u,s,v,t\) are units there and the two evaluations agree because \(-u/t=v/s\bmod\ell\). If \(\ell\mid us\), then \(\ell\mid vt\). When both gcd conditions hold, exactly one of the displayed evaluations is nonzero, with its value given by (6). When either gcd fails, both evaluations vanish. This proves (10) in every case.

For each \(\lambda\) and each choice of one of the two summands in parentheses for both primes, construct four completely multiplicative functions \(a,b,c,e\) as follows. Start each with the principal character modulo 11, zero on multiples of 11. Multiply \(b\) by \(\lambda^{-1}\) and \(e\) by \(\lambda\). At a prime \(\ell\) where the first summand is chosen, multiply \(a\) by \(\nu_\ell\), \(e\) by \(\nu_\ell^{-1}\), and record the scalar \(\nu_\ell(-1)\). At a prime where the second is chosen multiply \(c\) by \(\nu_\ell\) and \(b\) by \(\nu_\ell^{-1}\). Let \(\varepsilon\) be the product of the recorded scalars. Set
\[
 F(z)=\sum_{n\ge1}\sum_{us=n}a(u)b(s)z^n,\qquad
 G(z)=\sum_{n\ge1}\sum_{vt=n}c(v)e(t)z^n,\qquad
 \rho_\ell=(a(\ell)+b(\ell))(c(\ell)+e(\ell)).
\]
Here \(z\) is a formal Fourier variable. Exactly one of \(a(\ell),b(\ell)\) and exactly one of \(c(\ell),e(\ell)\) is zero. The other is a unit. Thus if \(A_n=[z^n]F,\ B_n=[z^n]G\), then for all positive \(n\),
\[
       A_{\ell n}=(a(\ell)+b(\ell))A_n,\qquad
       B_{\ell n}=(c(\ell)+e(\ell))B_n .
\]
For squarefree \(d'\mid47q\) put \(\rho_{d'}=\prod_{\ell\mid d'}\rho_\ell\). The full result is
\[
 \boxed{\ -2 B=\frac{C\chi(11q)}4 [T^2]
  \sum_{\lambda,\ {\rm choices}}d_\lambda\,\varepsilon
             \sum_{d'\mid47q}\rho_{d'}[z^{M_*/d'}]F(z)G(z)
            \pmod {p^j}.\ }                                         \tag{11}
\]
Indeed expanding the two factors \(1+\mathbf1_{\ell\mid us}\) in (10) gives the conditions \(d'\mid m_1=us\). Since \(d'\mid M_*\), we also have \(d'\mid m_2=vt\). The displayed coefficient recursions convert the corresponding complete additive convolution into \(\rho_{d'}[z^{M_*/d'}]FG\). All constants in (11) come from (2), the original bad-prime norm relation, and the two halves in (10).

The Fourier indices in (11) are \(517q,11q,517,11\). For any fixed nontrivial complex character of \(C_{p^j}\) substituted for the group character underlying \(\nu_q\), the series \(F,G\) are 11-depleted weight-one Dirichlet Eisenstein series in their positive-coefficient normalization. In each pair of divisor characters their parity product is odd, because precisely one factor carries the odd character at 47, while \(\lambda\) and the \(q\)-character are even. The standard Eisenstein coefficients in weight one are the Dirichlet divisor convolutions written above. Depletion at 11 removes all coefficients of indices divisible by 11 and the constant term, so no Eisenstein constant term has been discarded from the product in (11). The finite-ring identity (11) is proved by (10) and divisor algebra directly, without an integral specialization of characterwise period factors.

The two terms with indices \(517,11\) use only finitely many divisor inputs. The other two indices and the character at \(q\) still vary. No nonzero evaluation of (11) for infinitely many distinct \(p\) follows from the two fixed indices.

## 8. The entire combination lies on the single level-eleven cuspidal line

There is an exact description at every Fourier index, including those divisible by \(11,47,q\). It also specifies what depends on \(q\) after passage to the fixed line. Work first in the characteristic-zero group ring of \(C=C_{p^j}\), replacing the truncated character \((1+T)^{k(x)}\) on \(q\)-units by the group element \(\sigma^{k(x)}\). Call \(\mathcal H_n\) the following group-ring coefficient: take one quarter of the double sum over the characters and directions in (11), replace each index \(M_*/d'\) by \(nM_*/d'\), and omit \(C\chi(11q)\) and coefficient extraction in \(T\). Then
\[
                    \mathcal H_n=a_n(A)\mathcal H_1\qquad(n\ge1).
 \tag{12}
\]
Thus the \(q\)-dependent group-ring series \(\sum_n\mathcal H_n z^n\) is precisely the fixed newform \(f\) multiplied by \(\mathcal H_1\). The original \(B\) reads a degree-two coefficient of that multiplier. We give a direct calculation that avoids inverses of finite group orders or characterwise normalization of a trace operator.

Fix a nontrivial complex character \(\tau\) of \(C\), viewed as a primitive Dirichlet character modulo \(q\). The character \(\eta=\chi\tau\) is primitive odd of conductor \(f_0=47q\). For \(m\) a multiple of this conductor let
\[
             P_m(\eta)=\sum_{x\bmod m,\ (x,m)=1}\eta(x)m_A^-(x/m).
\]
At index \(nM_*\), the derivation of (10)–(11) gives exactly the crossing sum with primitive conditions at \(11,47,q\), leaving possible common divisors at primes dividing \(n\) away from \(11f_0\). In particular the identity \(1_{\ell\mid us}\) used for (11) needs only \(\ell\mid nM_*\), and remains valid at arbitrary multiplicity. Let \(d_1=(s,t)\) and \(d_2=(u,v)\) for a remaining term. These integers are prime to \(11f_0\), and their product divides \(n\). On dividing the two pairs by their respective gcd, the positive variables become primitive pairs at denominator \(nM_*/(d_1d_2)\). The crossing weight depends on \(t/s\bmod11\), so is unchanged. The two residue evaluations (6) scale by \(d_2/d_1\). Conversely every such reduced primitive tuple lifts uniquely for those two gcd values. The denominator after reduction is still a multiple of 11, so the endpoint term vanishes. Hence
\[
 \tau(\mathcal H_n)=
 \sum_{\substack{d_1d_2\mid n\\(d_1d_2,11f_0)=1}}
 \bar\eta(d_1)\eta(d_2)P_{11f_0 n/(d_1d_2)}(\eta).                 \tag{13}
\]

Here is the required evaluation of the auxiliary primitive sums. For any primitive odd Dirichlet character \(\eta\) of conductor \(f_0\), and every integer \(h\ge1\), let \(\epsilon_{11}\) be the principal character modulo 11 and let \(*\) denote ordinary Dirichlet convolution. With \(\mathbf a(m)=a_m(A)\) one has
\[
 P_{f_0h}(\eta)=P_{f_0}(\eta)\ D_\eta(h),\qquad
 D_\eta=(\mu\eta)*(\mu\epsilon_{11}\bar\eta)*\mathbf a .            \tag{14}
\]
Indeed, with the usual extension of \(\eta\) by zero, inclusion-exclusion at primes not dividing \(f_0\) and the primitive Gauss sum give
\[
 \sum_{x\bmod f_0h,\ (x,f_0h)=1}\eta(x)e^{2\pi i kx/(f_0h)}
 =\tau_{\rm G}(\eta)
   \sum_{\substack{b\mid h\\(b,f_0)=1}}
   \mu(b)\eta(b)\frac hb\,\mathbf1_{h/b\mid k}\,
       \bar\eta\!\left(k/(h/b)\right).
\]
The last factor is taken only where the indicator is one. Insert this identity in the Mellin integral of \(f\) at the rational cusps \(x/(f_0h)\). For the odd character precisely the minus component survives. In the half-plane of absolute convergence, for a divisor \(l=h/b\) the resulting series is \(l^{1-s}\sum_{m\ge1}a_{lm}(A)\bar\eta(m)m^{-s}\) times the factors already displayed. Hecke multiplicativity in weight two, including the principal nebentype at the bad prime, gives
\[
 a_{lm}(A)=\sum_{e\mid(l,m)}\mu(e)\epsilon_{11}(e)e\,
                     a_{l/e}(A)a_{m/e}(A).
\]
This follows also by Möbius inversion of the Hecke product formula. Substituting \(m=em'\) leaves \(L(A,\bar\eta,s)\) times the finite sum with terms \(\mu(e)\epsilon_{11}(e)\bar\eta(e)e^{1-s}a_{l/e}(A)\). Continue the Mellin identity to \(s=1\); the cusp integrals converge there, and the powers \(l^{1-s},e^{1-s}\) become one. The common Gauss and period factors are exactly those at \(h=1\), proving (14) without dividing by a central \(L\)-value.

All functions in \(D_\eta\) are multiplicative. At a prime \(\ell\nmid11f_0\), the two gcd sums in (13) convolve \(D_\eta\) with \(\bar\eta*\eta\) locally. These cancel the two local Möbius factors in (14), leaving \(\mathbf a\). At \(\ell\mid f_0\) both Möbius-character factors are trivial Euler factors, and no gcd sum is taken, again leaving \(\mathbf a\). At 11, if \(11^e\parallel n\), the exponent in the primitive sum is \(e+1\), with no gcd correction. Since \(a_{11^k}(A)=a_{11}(A)^k=1\) and \(\epsilon_{11}(11)=0\), one has \(D_\eta(11^{e+1})=(1-\eta(11))a_{11^e}(A)\). This proves the stronger characterwise equality
\[
        \tau(\mathcal H_n)
              =(1-\eta(11))P_{47q}(\eta)\,a_n(A) .                  \tag{15}
\]

For the trivial character of \(C\), the terms of (13) remain the same finite primitive sums with the quadratic character \(\chi\) on the numerators that are units. Use (14) with its actual conductor \(47\), taking \(q\) as an imprimitive auxiliary factor. The base value \(P_{47}(\chi)\) is proportional by the primitive Gauss formula to \(L(A,\chi,1)=L(E,1)\), which is zero because \(E\) has positive rank and analytic rank zero implies Mordell–Weil rank zero. Thus every primitive sum in (13) vanishes in this specialization. Equality (12) follows for all characters, whence in the characteristic-zero group ring itself. Its coefficients away from the fixed denominators can be reduced to the ring of (11).

In particular no extra weight-two Eisenstein coefficient is hidden in (11). Equation (15) displays the scalar on the only cuspidal line. For each nontrivial \(\tau\) it is proportional to the original central value \(L(A,\overline{\chi\tau},1)\), with its Gauss sum, period and displayed bad-prime factor. Knowing that the line is fixed does not show nonvanishing to second order in the group character at infinitely many distinct \(p\).
