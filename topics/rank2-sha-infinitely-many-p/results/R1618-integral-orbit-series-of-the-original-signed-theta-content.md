# R1618 — The integral orbit series of the original signed theta content

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-integral-orbit-series-and-the-inert-sign-of-the-original-theta-content.md)。以下保留全部证明正文。

# The integral orbit series and the inert sign of the original theta content

For the original degree-ninety marked theta section of the coefficient-225 curve, let \(v_n\) denote its \(n\)-th derivative divided by the explicit inert factorial content. Retain a fixed set of good rational primes complementary to the finite exceptional set \(S\), omitting \(2,3\) and retaining \(89\). For each \(N\ge1\) use the positive, \(S\)-free integer \(B_N=\gcd_{j\ge1}|v_{Nj}|\) away from \(S\) and put \(\beta_N=\chi(B_N)B_N\), where \(\chi\) is the quadratic character of \(\mathbf Q(\sqrt{-3})\). The finiteness of this gcd and its exact angular interpolants are proved in [the signed-content formula](../notes/2026-12-10-a-single-signed-content-sequence-its-congruence-between-study-primes-and-the-support-of-the-taylor-quotient-minors.md).

## All prime powers simultaneously

For every prime \(q\), every positive integer \(D\) prime to \(q\), and every \(a\ge1\), one has
$$
                 \beta_{Dq^a}\equiv\beta_{Dq^{a-1}}\pmod {q^a}.       \tag{1}
$$
This includes the first powers before the eventual linear valuation formula becomes exact. To see this, first suppose \(q\notin S\). Put \(Q=q-\chi(q)\) and \(g=(D,Q)\). For each \(i\bmod Q\) divisible by \(g\), the actual germ from the signed-content formula satisfies
$$
                      L_{q,i}(z)-L_{q,i}(0)\in qz\,\mathcal O
                                  \qquad(z\in\mathbf Z_q).             \tag{2}
$$
At a split prime this follows by integrating the unit character times \(\exp(z\log\langle x\rangle)-1\) over the true unit measure. At an inert prime the series \(M_i(X)\) in the corrected Newton formula has every nonconstant coefficient in \(q\mathcal O\). Indeed the terms with falling factorial degree \(l\ge1\) have coefficient valuation at least \(l-\lfloor(i+l(q+1))/(5(q-1))\rfloor\ge1\) for the retained primes. Its nonconstant part is therefore \(q\) times an integral restricted series. Evaluate its difference at \((z-i)/Q,-i/Q\) to obtain (2).

Write \(b=v_q B_{Dq^{a-1}}\). The local gcd formula is a minimum on \(q^{a-1}\mathbf Z_q\) over the same list of germs used on \(q^a\mathbf Z_q\). If \(b<a\), (2) shows that some constant already attains the minimum and the minimum is unchanged on the smaller disk. If \(b\ge a\), both integers in (1) vanish modulo \(q^a\). In the unchanged case any prime \(\ell\ne q\) whose exponent increases must satisfy \(\ell\equiv\chi(\ell)\pmod {q^a}\): otherwise the two tame gcds at \(\ell\) are equal, with the same wild depth. Hence the ratio of the two signed integers is \(1\bmod q^a\). This also proves (1) for \(q\in S\), where there is never a \(q\)-part in the gcd.

For each integer \(k\ge1\) define
$$
 a_{n,k}=\frac1n\sum_{d\mid n}\mu(n/d)\beta_d^k,\qquad
 Z_k(T)=\exp\left(\sum_{n\ge1}\frac{\beta_n^k}nT^n\right).
$$
Then \(a_{n,k}\in\mathbf Z\) for **all** \(n,k\), and
$$
                  Z_k(T)=\prod_{n\ge1}(1-T^n)^{-a_{n,k}}
                           \ \in\ 1+T\mathbf Z[[T]].                  \tag{3}
$$
For \(q^a\parallel n\), pair the terms with \(q\)-exponents \(a,a-1\) in the numerator of \(a_{n,k}\). Each difference is divisible by \(q^a\) by (1). This works simultaneously at every divisor of \(n\). The formal logarithm of the Euler product then proves (3). In particular the signed integer \(\beta_n^k\) is the difference of the fixed-point counts of the \(n\)-th iterates of two fixed permutations with finitely many fixed points at every iterate: use \(\max(0,\pm a_{m,k})\) cycles of size \(m\) in the two systems. The integers in this assertion come from the same arithmetic gcd at every index.

## The native inert sign and finite spectra

For every odd \(k\ge1\) the sequence \(\beta_n^k\) has no constant-coefficient linear recurrence, even on the tail of any progression \(n=dt\) with fixed \(d\ge1\). Consequently \(Z_k\) is not rational, and the Hankel matrix of the signed counts has unbounded rank on every such tail.

Indeed set \(q=89\). The certified simple native zero at this inert prime and the signed-content formula give, for every \(D\) divisible by \(90\), the nonzero limit
$$
                   \lim_{a\longrightarrow\infty}(-q)^{-a}\beta_{Dq^a}
                            \ \in\mathbf Q_q^\times.                  \tag{4}
$$
If \(q\mid D\), absorb its fixed power into the index and the nonzero constant.

If the progression sequence satisfied an eventual recurrence over characteristic zero, its rational values give a recurrence over \(\mathbf Q\) by linear algebra. Its generating function has reduced denominator with constant term one. Every reciprocal pole \(\alpha\) is an algebraic integer: at every finite place the integer coefficients give convergence throughout the open unit disk and a reduced rational function has no pole there. The terms for large \(t\) thus take the form \(\sum_\alpha P_\alpha(t)\alpha^t\) with \(P_\alpha\) algebraic polynomials. Work in one fixed \(89\)-adic splitting field. Choose \(c\) divisible by \(90\) and the residual orders of all the unit roots. On \(t=cq^a\), each nonunit term is negligible even after division by any fixed power of \(q^a\). For the unit roots, after increasing \(a\) to remove any \(q\)-power torsion, the sum is the value at \(X=q^a\) of the single germ
$$
                     H(X)=\sum_{|\alpha|_q=1}
                         P_\alpha(cX)\exp(X\log(\alpha^c)).
$$
If \(H\) vanishes identically the sequence has valuation growing faster than every multiple of \(a\), contrary to (4) with \(D=dc\). Otherwise its order \(j\) gives valuation \(ja+O(1)\). Equation (4) forces \(j=k\), and the germ then gives a single nonzero limit of \(q^{-ak}\beta_{dcq^a}^k\). For odd \(k\), (4) gives opposite limits on the even and odd subsequences. This contradiction proves the assertion. A rational \(Z_k\) would give the rational logarithmic derivative \(TZ_k'/Z_k=\sum\beta_n^kT^n\), which is already excluded.

For even powers the sign in (4) disappears. The integral orbit series (3) still records all native slopes, including those at the as yet undetermined primes. A proof that further native slopes equal one is needed to pass from this simultaneous integrality to infinitely many finite usual primary groups.


## 补证：The exact Cayley divisor and the single theta denominator

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-cayley-fixed-divisor-and-the-exact-strong-divisibility-law-of-the-single-theta-denominators.md)。以下保留全部证明正文。

# The Cayley fixed divisor and the exact strong divisibility law of the single theta denominators

Let \(h_n\) be the \(n\)-th Néron derivative of the genuine degree-ninety section \(C=\sigma^{90}P_{225}(x^3)\). Use the integer \(v_n=h_n/D(n)\) of [the inert factorial-content theorem](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). Keep its fixed exceptional set \(S\), put \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and write \(\chi\) for its quadratic character. The valuation statements below involve every prime \(q\notin S\) simultaneously. In particular \(q>13\).

## A fixed torus and an ordinary polynomial fixed divisor

For every \(N\ge1\) form the integer polynomial
$$
 P_N(X)=(X^2+3)^N\,\frac{(X+\delta)^N-(X-\delta)^N}{2\delta}.
$$
Let \(W_N\) be the positive gcd of all its integer values, stripped of the \(S\)-parts. It is computed already by the \(3N\) values \(P_N(0),\ldots,P_N(3N-1)\): the degree is \(3N-1\) and the successive differences at zero give the coefficients in the integer-valued binomial basis. Then
$$
 W_N=\prod_{\substack{q\notin S\\q-\chi(q)\mid N}}q^{1+v_qN}.       \tag{1}
$$
Indeed for \(q\nmid x^2+3\) the phase \(u(x)=(x+\delta)/(x-\delta)\) is on the fixed norm-one torus. Its reduction parametrizes all points of the order-\(Q=q-\chi(q)\) norm-one group except \(1\). The inverse is \(x=\delta(u+1)/(u-1)\). In the split case this parametrization omits the two poles \(x=\pm\delta\); there the polynomial has valuation at least \(N\) by its norm factor. If \(Q\nmid N\), use the residue of a generator of the cyclic group to get valuation zero. If \(Q\mid N\), every unit evaluation has valuation at least \(1+v_qN\) since \(u(x)^Q\equiv1\bmod q\). There is a generator residue and a lift \(x\bmod q^2\) at which \(u(x)^Q-1\) has valuation exactly one. In fact \(u'(x)/u(x)=-2\delta/(x^2+3)\) is a unit there and \(Q\) is a unit, so at most one of the \(q\) lifts can have higher valuation. At a split prime the two components of \(u^Q-1\) have the same valuation, since they are related by inversion. Lifting the exponent gives valuation \(1+v_qN\) at the chosen integer lift. This is at most \(N\), completing the proof at the poles as well.

## One original coefficient reads every native derivative

Use \(L_{q,0}(z)\) from [the actual angular tube](../notes/2026-12-10-a-single-signed-content-sequence-its-congruence-between-study-primes-and-the-support-of-the-taylor-quotient-minors.md), with the variable \(z\) equal to the weight index. Write
$$
                    s_q=v_q\big(L'_{q,0}(0)/q\big)
                             \in\mathbf Z_{\ge0}\cup\{\infty\}.        \tag{2}
$$
At a split prime this is the unit-moment germ of the original section. At an inert prime it is \(M_{q,0}(z/Q)\), with the original curvature correction. The native comparison identifies \(s_q<\infty\) with finiteness of the entire usual \(q\)-primary group. For all \(Q\mid N\) one has \(v_q(v_N)=v_qL_{q,0}(N)\), including infinite valuation for zero.

Both germs admit
$$
                L_{q,0}(z)=A_qz+q^2z^2 H_q(z),\qquad
          A_q=L'_{q,0}(0)\in q\mathcal O,\quad
                        H_q\in\mathcal O\langle z\rangle .             \tag{3}
$$
Their constant term vanishes. In the split case the Taylor coefficient of degree \(l\) comes from the unit integral of \(\log^l\langle x\rangle/l!\), of valuation at least \(l-v_q(l!)\), which is at least two for \(l\ge2\). In the inert case the \(l\)-th falling-factorial summand for \(M_{q,0}\) has all coefficients of valuation at least \(l-\lfloor l(q+1)/(5(q-1))\rfloor\). This lower bound is at least two for every \(l\ge2\), and tends to infinity. The index-one term is linear and is divisible by \(q\). Scaling the variable by \(1/Q\) costs no valuation. The valuations of finite \(A_q\) are integers; equivalently their eventual native-tube valuations differ from the integer valuations of \(v_N\) by the integer \(v_qN\).

For a rational number use its positive reduced denominator, with \(\operatorname{den}(0)=1\). Define
$$
       d_N=\operatorname{den}(v_N/W_N^2)
            =\frac{W_N^2}{\gcd(W_N^2,|v_N|)} .
$$
This uses one original rational integer and one polynomial fixed divisor, both at the *same* index. Its exact factorization is
$$
       \boxed{\displaystyle
       d_N=\prod_{\substack{q\notin S\\Q=q-\chi(q)\mid N}}
                      q^{\,\max(0,\,1+v_qN-s_q)}.}                   \tag{4}
$$
Take \(q\) in (1), put \(b=v_qN\), and compare (3) at \(N\) to the threshold \(2(b+1)\). If \(b+v_qA_q<2(b+1)\), the linear term has uniquely smallest valuation. Otherwise both terms reach the threshold. Thus the exact truncated valuation is \(\min(2(b+1),b+v_qA_q)\), proving (4) without prescribing any lifts or auxiliary character. It also proves \(W_N\mid v_N\). For the global tail gcd \(B_N=\gcd_{j\ge1}|v_{Nj}|\) away from \(S\), one likewise has \(W_N\mid B_N\) and
$$
                    \operatorname{den}(B_N/W_N^2)=d_N .
$$
Indeed at every multiple \(Nj\) both lower bounds in the truncation are at least the bounds at \(N\); the single index \(j=1\) attains their minimum when it is below the threshold.

## Strong divisibility and the counting limit

Each \(q\) with \(s_q<\infty\) has exact ranks of apparition
$$
                q^e\mid d_N\quad\Longleftrightarrow\quad
                (q-\chi(q))\,q^{s_q+e-1}\mid N
                          \qquad(e\ge1).                              \tag{5}
$$
If \(s_q=\infty\) then \(q\) occurs at no index. Thus \(\gcd(d_m,d_n)=d_{\gcd(m,n)}\). In particular the smallest index where \(q\) occurs reads its normalized derivative valuation, and \(\operatorname{lcm}_{N\le X}d_N\) has logarithm exactly
$$
 \sum_{\substack{q\notin S,\ s_q<\infty\\Q=q-\chi(q)\le X}}
        \max\!\left(0,1+\left\lfloor\frac{\log(X/Q)}{\log q}\right\rfloor-s_q\right)
               \log q.                                               \tag{6}
$$
Consequently the limit in the extended nonnegative reals exists and satisfies
$$
       \lim_{X\to\infty}
          \frac{\log\operatorname{lcm}_{1\le N\le X} d_N}{\log X}
           =\#\{q\notin S:\Sha(E_{225}/\mathbf Q)[q^\infty]
                                      \text{ is finite}\}.             \tag{7}
$$
For each fixed prime in this set its summand divided by \(\log X\) tends to one. If the set is finite this gives the equality; otherwise every finite subcollection gives its own cardinality as a lower bound on the liminf. Formula (7) requires no uniform bound on the first index of apparition.

There is also an integral orbit series after removing the common torus contribution once. Set \(E_N=B_N/W_N\) and \(\epsilon_N=\chi(E_N)E_N\). For every prime \(q\), \(q\nmid D\), and \(a\ge1\), one has \(\epsilon_{Dq^a}\equiv\epsilon_{Dq^{a-1}}\bmod q^a\). At a retained prime \(q\) with \(Q\nmid D\) there is no \(q\)-part to remove, so the proof for [the original integral orbit series](../notes/2026-12-10-the-integral-orbit-series-and-the-inert-sign-of-the-original-theta-content.md) applies at \(q\). For \(Q\mid D\) put \(\widetilde L(z)=L_{q,0}(z)/(qz)\), which by (3) has all nonconstant coefficients divisible by \(q\). At depth \(b\) the valuation of \(E_{Dq^b}\) is the minimum of \(v_q(x\widetilde L(q^b x))\) over \(x\in\mathbf Z_q\). At depths \(a-1,a\), truncating this valuation at \(a\) gives precisely \(\min(a,v_q\widetilde L(0))\): the factor following \(x\) is constant modulo \(q^a\), and \(x=1\) suffices. Thus either both \(q\)-parts reach \(q^a\) or their valuations are equal. Away from \(q\), an exponent of \(W\) or \(B\) can change only at \(\ell\equiv\chi(\ell)\bmod q^a\). Such a signed prime is \(1\bmod q^a\), also when its exponent in a ratio is negative. This argument works for \(q\in S\) as well, since then \(E\) has no \(q\)-part. Möbius inversion now gives \(\exp(\sum_{N\ge1}\epsilon_N T^N/N)\in1+T\mathbf Z[[T]]\).

The explicit torus family accounts for the universal simple order at every study prime. Formula (4) leaves only the normalized first derivative in the remaining denominator. Showing superpolynomial growth of the lcm in (7) would therefore suffice for the original infinitude assertion; that growth remains unproved.
