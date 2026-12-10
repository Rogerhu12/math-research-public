# Prime divisors of the simultaneous cubic norm at the original two thresholds

R57 Supplement 330. Let \(d=137,219\) and use the original marked functions on \(E_d:y^2=x^3-d^2x\) of R319 and R321. Let \(p\equiv3\bmod4\) be a sufficiently large good study prime, put \(N=p^2-1\), \(m=N/2\), \(F=\mathbf Q(\mu_m)\), \(H=F^{\langle p\rangle}\), and \(n=[H:\mathbf Q]=\varphi(m)/2\). Here \(8\mid N\) and \(4\mid m\). Write \(X_2=N^{-1}\sum_{a\in\mathbf F_{p^2}^\times}\omega(a)^2(D_z^2B_a)([a]P_\star)\) in the notation in which \(B_a\) denotes the fixed complete marked function and \(P_\star=-\Omega_d/p\). The summation variable changes the division point only. Retain the actual unnormalized algebraic value \(A=(NX_2)^m\in H\), and put
\[
 T_d(e)=\mathrm N_{H/\mathbf Q}(A^2+p^{2e}),\qquad
 e_h=m-1+mh,\qquad B_d(h)=\frac{T_d(e_h)^2}{T_d(e_h-1)T_d(e_h+1)}.
\]
All quantities below are for the cubic position of that single original curve. In particular \(k_d\) denotes its original cubic valuation \(k_2\) in R321, with the normalization \(s_d(p)\le k_d\) for the usual residual Selmer dimension and \(k_d\ge2\). Use the two rational numbers
\[
             C_d=B_d(2)B_d(3),\qquad R=C_{137}C_{219}^{\,p}.
\]
Then \(R>0\), \(R\ne1\), and
\[
 v_p R=2\,\mathbf1_{\{k_{137}=2,3\}}+2p\,\mathbf1_{\{k_{219}=2,3\}}. \tag{1}
\]
Here an indicator denotes membership in the two-element set. If the right side is positive, the corresponding curve has trivial original \(p\)-primary group by R280. For every such \(p\), whether the right side is positive or zero, and any fixed finite set of primes \(S\), some rational prime \(\ell\notin S,\ \ell\nmid pN\) satisfies
\[
 \begin{split}
 v_\ell R&\ne0,\qquad {\rm ord}_m(\ell)\mid v_\ell R,\\
 \ell&\ \ge\ (2-o(1))\frac{\log p\,\log\log p}{\log\log\log p}. \tag{2}
 \end{split}
\]
The prime can divide either the numerator or the denominator in lowest terms. The same conclusion holds for each individual \(C_d\). There is also an exact formula below for the depth of \(R-1\) at the study prime when both indicators vanish.

## The full set of places at the study prime

R321 gives all the embeddings \(A_u\) of \(A\) in \(\mathbf Q_p\). Index them by the integers \(1\le u<m\), \((u,m)=1,\ u\equiv1\bmod4\). There is one such index in each pair \(u,pu\bmod m\). Their valuations are
\[
             v_u=v_p(A_u)=m-u+mh_u,\qquad h_1=k_d.
\]
These valuations are pairwise incongruent modulo \(m\) and each is \(-1\bmod4\). The elements are nonzero by absolute convergence at the cubic endpoint. Moreover \(F=H(i)\), since the order-two Frobenius \(p\bmod m\) acts on \(i\) by conjugation. Therefore
\[
                  T_d(e)=\mathrm N_{F/\mathbf Q}(A+i p^e)>0. \tag{3}
\]
This also establishes the divisibility by the residue degree in (2) for every prime \(\ell\nmid m\), directly on principal fractional ideals.

For any finite nonempty set \(J\) of distinct nonnegative integer levels, define \(C_d(J)=\prod_{h\in J} B_d(h)\). At a given \(u,h\) its factor is
\[
 {\cal R}(x)=\frac{(1+x)^2}{(1+p^2x)(1+p^{-2}x)},\qquad
                  x=A_u^2p^{-2e_h}.
\]
It is invariant under \(x\mapsto1/x\). In \(\mathbf Q_p\) the numerator \(1+x\) has valuation zero when \(v_u=e_h\), because \(-1\) is a nonsquare. The two denominator factors then have valuations 0 and \(-2\). Since \(v_u\equiv e_h\bmod4\), every remaining factor is a \(p\)-adic unit. The matched pair must have \(u=1,\ h=k_d\). Thus \(v_p C_d(J)=2\,\mathbf1_{\{k_d\in J\}}\).

When \(k_d\notin J\), let \(t_d(J)=\min_{h\in J,u}|v_u-e_h|\). This is a positive multiple of four. At distance \(b=|v_u-e_h|\) take \(x\) or \(1/x\) of positive valuation and write it \(p^{2b}a^2\) with \(a\in\mathbf Z_p^\times\). Then
\[
 \frac{{\cal R}(x)-1}{p^{2b-2}}\equiv-\bar a^2\bmod p
\]
by subtracting the denominator from the numerator. At the minimum distance there is at most one pair on each side. Indeed a common signed difference forces equal valuations modulo \(m\), hence the same \(u\), then the same \(h\). This argument includes a root midway between two levels. In the residue field \(\mathbf F_p\) the sum of one or two nonzero squares is nonzero. Expanding the finite product at 1 now gives the exact depth
\[
                  v_p\big(C_d(J)-1\big)=2t_d(J)-2. \tag{4}
\]
In particular each \(C_d(J)\) is distinct from 1. For \(J=\{2,3\}\) abbreviate \(t_d=t_d(J)\) in the unmatched case. When both indicators in (1) vanish, \(v_p(C_d-1)\equiv6\bmod8\). Raising the second \(C_d\) to the \(p\)-th power increases its depth by one, by the ordinary binomial expansion. The two depths now differ modulo 8, so
\[
                v_p(R-1)=\min(2t_{137}-2,\,2t_{219}-1). \tag{5}
\]
When one or both match, (1) gives \(v_p(R-1)=0\). In particular the nonzero logarithm \(\log R\) used below exists as a real number for every study prime.

## Absolute size at the two tested levels

Use the complete cubic Mellin calculation of R309 and R319 at every complex embedding. With \(f=8d\), Néron period \(\Omega_d\), and the unitary finite angular twist at that embedding it gives
\[
        |(NX_2)_u|=p^3\frac{2 f^2}{|\Omega_d|^3}
         \big|L_{fp}(\bar\psi_d^{\,3}(\omega^{2u}\circ\psi_d),3)\big| .
 \tag{6}
\]
In this absolute-value equation the old phase, including the Teichmüller factor at \(f\), has modulus one. In particular the finite Euler product uses the same removed factors at \(fp\) for every \(u\). The modulus of its Euler parameter at a good prime ideal \(\mathfrak l\) is \((N\mathfrak l)^{-3/2}\). The bounds \(\zeta_K(3/2)^{-1}\le|L_{fp}|\le\zeta_K(3/2)\) hold uniformly, since \((1+x)^{-1}\ge1-x\) for \(0<x<1\). For the lower constant one has \(\zeta_K(3/2)\le\zeta(3/2)^2<9\). Also \(|\Omega_d|\le7/\sqrt d\): the real period for \(E_1,dx/(2y)\) is \(\int_1^\infty dx/\sqrt{x^3-x}\), bounded by \(\sqrt2+4/\sqrt6\) on splitting at 2, and the indicated bound even allows a factor two. The twist change of variables gives the factor \(d^{-1/2}\). Consequently there are fixed \(b_d>a_d>1\) such that
\[
               a_d p^3\le|(NX_2)_u|\le b_d p^3 \tag{7}
\]
for every embedding and every sufficiently large study prime. The strict lower constant is important at \(h=2\).

For \(h=2\) we have \(e_h=3m-1\), hence \(|x|\ge p^2 a_d^{2m}\). Use the reciprocal in \({\cal R}\). For \(h=3\) we have \(e_h=4m-1\), giving \(|x|\le p^2(b_d/p)^{2m}\). Uniformly when \(p^2|y|\le1/2\), \(|{\cal R}(y)-1|\le 8p^2|y|\), by its displayed rational formula. Multiplying the \(2n\) factors, and using \(|\prod(1+z_i)-1|\le\exp(\sum |z_i|)-1\), gives constants \(c_d>0\) with \( |C_d-1|\le\exp(-c_dm)\). Hence
\[
                       0<|\log R|\le\exp(-c m) \tag{8}
\]
for a fixed \(c>0\) and large study primes. The extra exponent \(p\) costs only a factor \(p\) on real logarithms. The lower strict inequality follows from the study-place calculation.

There is an integer \(D_d>0\), independent of \(p\), making \(D_d NX_2\) integral. As in R319, on a fixed good-reduction model after a finite extension one clears the vertical poles of \(D_z^2 B_a\) by one integer. Away from the study place a nonzero \(p\)-division point retains exact order \(p\), avoiding the fixed old torsion divisors. At the study place all these points reduce to the origin, where the function is regular. Roots of unity are integral. Thus \(D_d^{2mn} T_d(e)\in\mathbf Z\) for \(e=e_2,e_3\) and their neighboring exponents. Formula (7) bounds the absolute value of this integer by \(\exp(O_d(mn\log p))\). In lowest terms, taking the finite product, the quotient, and the one \(p\)-th power yields
\[
 \log\max\{|\operatorname{num}(R)|,\operatorname{den}(R)\}
                \ll p mn\log p\ll p^5\log p. \tag{9}
\]
Thus \(\log(2+\max_\ell|v_\ell R|)\ll\log p\). The individual \(C_d\) obey the same estimates.

## A prime outside the varying conductor

Let \(Y\) be the largest prime outside \(S\) and \(pN\) occurring in \(R\), or take \(Y=2\) if the set is empty. Apply E. M. Matveev, *An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers II*, Izvestiya Math. 64 (2000), §2, Corollary 2.3 (2.6), p. 1219, to the real linear form \(\log R=\sum_{\ell\mid R}v_\ell R\log\ell\). Here \(\ell\mid R\) means a nonzero valuation. Take degree one and heights \(A_\ell=\log\ell\). The coefficient parameter may be the maximum absolute exponent by (1.4). The original explicit constant for \(s\) logarithms has logarithm \(O(s+\log(2+s))\). With (9) this gives
\[
 \log\big(-\log|\log R|\big)
   \le O(s+\log\log p) +\sum_{\ell\mid R}\log^+\log\ell. \tag{10}
\]
The primary source is https://doi.org/10.1070/IM2000v064n06ABEH000314 .

Only \(o(\log p)\) on the right of (10) can come from the conductor primes. In fact \(k=\omega(N)\ll\log p/\log\log p\), by the elementary lower bound \(k!\le N\). Also \(\sum_{\ell\mid N}\log(2\ell)\ll\log p\), so concavity gives \(\sum_{\ell\mid N}\log^+\log\ell\le k\log(O(\log p)/k)=o(\log p)\), with an immaterial bounded correction for \(\ell=2\). The additional prime \(p\) contributes \(O(\log\log p)\), and \(S\) is fixed. For the other terms the prime number theorem and \(\log^+\log\ell\le\log\log Y\) give, as \(Y\to\infty\),
\[
  2\log p+O(1)\ \le\ (1+o(1))Y\,\frac{\log\log Y}{\log Y}+o(\log p).
\]
The left side comes from \(m=(p^2-1)/2\) in (8); bounded \(Y\) would already give a contradiction. Substituting \(Y=(2-\epsilon)\log p\,\log\log p/\log\log\log p\) for any fixed \(\epsilon>0\) is impossible for all sufficiently large \(p\). This proves (2). The identical argument with (4) and (7) handles each \(C_d\) separately. All calculations admit the case where neither original cubic valuation is at most three. An independent restriction on that case is still required to obtain infinitely many study primes with finite original primary group.
