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
