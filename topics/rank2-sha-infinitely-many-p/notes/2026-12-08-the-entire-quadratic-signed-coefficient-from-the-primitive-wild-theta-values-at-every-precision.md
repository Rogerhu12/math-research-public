# Recovering the quadratic signed coefficient from the actual primitive wild theta values at every precision

Keep the two original supersingular pairs and all normalizations of [the wild torus and Iwasawa comparison, (1)–(10)](2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). At a sufficiently large inert \(p\), for a character of odd exponent \(a=2j-1\) (order \(p^a\), Hecke conductor \(p^{2j}\)) write \(\zeta=\xi(\gamma)\) and
\[
              B(\zeta)=\left(\frac{\Theta_C(\xi)}{\Theta_R(\xi)}\right)^2 .
\]
The individual terms are computed with their actual norm stratum and the same degree-360 frame, including all \(p^{j-1}\) wild translates after the compact \(\mu_{p+1}\)-average. They are algebraic and nonnegative in the physical complex embedding, by the common real structure. The rank-zero denominator is nonzero. The preceding comparison supplies a single integral series
\[
  F(T)=U_p(T)^{-1}\mathscr L_C(T)/\mathscr L_R(T)\in T^2\mathcal O[[T]]
       ,\qquad F(\zeta-1)=B(\zeta).
\]
Here \(\mathcal O\) is unramified, \(U_p,\mathscr L_R\) are integral units, and rank two implies the factor \(T^2\). Writing \(H(T)=F(T)/T^2\) gives an unambiguous normalization of its zero value even when the real theta ratios were fixed by a noncanonical scalar: this choice multiplies the whole series by one fixed unit. In particular \(H(0)\ne0\) suffices for finiteness of the whole usual \(p\)-primary group, and testing its nonzero reduction modulo a sufficiently high \(p^m\) is equivalent to this nonvanishing.

### An interpolation formula with error in \(p^m\)

For \(i\ge1\) put \(C_i(X)=\prod_{b=1}^i\Phi_{p^{2b}}(X)\), \(C_0=1\). For each \(j\ge1\) choose a primitive \(p^{2j-1}\)-th root \(\zeta_j\) and form
\[
 b_j=p^{1-j}\operatorname{Tr}_j\!
        \left(C_{j-1}(\zeta_j)
                    \frac{B(\zeta_j)}{2-\zeta_j-\zeta_j^{-1}}\right),
 \qquad   S_m=\sum_{j=1}^m b_j .                                     \tag{1}
\]
Here \(\operatorname{Tr}_j\) is the full trace from the cyclotomic extension of the unramified coefficient field; it sums all primitive powers of this root, retaining the physical \(p\)-adic embedding. This is also an algebraic finite sum of the specified theta values. The higher \(C_i\) are not removed as spurious Euler factors. One has
\[
            H(0)-S_m\in p^m\mathcal O,\qquad
            b_j\in p^{j-1}\mathcal O,\qquad H(0)=\sum_{j\ge1}b_j.    \tag{2}
\]
Hence a single exact finite sum (1) with \(v_p(S_m)<m\) gives the quadratic signed coefficient's precise valuation and the finite-group conclusion. This can apply when the first sum vanishes modulo \(p\). The first sum by itself is a nonnegative real trace. Its reduction is nonzero precisely when the first coefficient of the original integral angular quotient is a unit. In fact if \(g_1\) is a unit, each of the terms \(B(\zeta_1)/(2-\zeta_1-\zeta_1^{-1})\) is a unit by (2) of the wild comparison; all residues agree by total ramification, and the number of terms is \(p-1\). If \(g_1\) is a nonunit, all these terms belong to the maximal ideal before taking trace. The integral trace then belongs to \(p\mathcal O\).

To prove the formula let \(P_m(X)=\prod_{j=1}^m\Phi_{p^{2j-1}}(X)\). The translate \(P_m(1+T)\) is distinguished. Division in \(\mathcal O[[T]]\) gives a polynomial \(R_m(X)\in\mathcal O[X]\) of degree less than \(\deg P_m\) with \(H(\zeta-1)=R_m(\zeta)\) for all of its roots. The remainder is integral even though distinct cyclotomic factors need not be comaximal over \(\mathcal O\). Evaluation at zero yields \(H(0)-R_m(1)\in P_m(1)\mathcal O=p^m\mathcal O\). Over the cyclotomic extension the ordinary Lagrange weights at 1 are \(P_m(1)/((1-\zeta)P_m'(\zeta))\). At an exact-order \(p^{2j-1}\) root all the larger factors take value \(p\), and differentiating the one vanishing factor yields \(p^{2j-1}\zeta^{-1}/(\zeta^{p^{2j-2}}-1)\). Canceling the smaller odd factors from \((\zeta^{p^{2j-2}}-1)/(\zeta-1)\) leaves the exact weight
\[
                    -p^{1-j}\zeta\, C_{j-1}(\zeta).                 \tag{3}
\]
Its product with \(H(\zeta-1)=B(\zeta)/(\zeta-1)^2\) is the summand in (1). This proves \(R_m(1)=S_m\). Successive comparisons prove the separate divisibility in (2), with \(j=1\) covered by integrality. In particular the trace data determine the *entire quadratic coefficient* up to \(p^m\) without a bound on a Taylor tail of the signed function or an interpolation of a square root away from the finite strata. Uniqueness of the bounded \(F\) with these values also follows since a nonzero bounded integral series has only finitely many zeros in the open disk by Weierstrass preparation.

### Positive kernels and their precision cost

There is a positive real variant in arbitrarily many of the first layers. For \(1\le r\le m\) set \(d_j=\min(j-1,m-r)\). Then
\[
 H(0)\equiv\sum_{j=1}^m p^{\,1-j-d_j}
  \operatorname{Tr}_j\!\left(C_{j-1}(\zeta_j)C_{d_j}(\zeta_j^{-1})
                       \frac{B(\zeta_j)}{2-\zeta_j-\zeta_j^{-1}}\right)
                                                        \pmod {p^r}. \tag{4}
\]
To see this apply the integral division proof before (3) to \(H(T)C_{m-r}((1+T)^{-1})\). Its value at zero is \(p^{m-r}H(0)\). On the \(j\)-th layer the factors with \(b\ge j\) specialize to \(p\). Dividing the resulting congruence by \(p^{m-r}\) gives (4). The first \(m-r+1\) traces have the real nonnegative weights \(|C_{j-1}(\zeta)|^2/(2-\zeta-\zeta^{-1})\). For \(r=1\) all layers of (4) are positive weighted sums of squares, with equality to the original coefficient **modulo \(p\)**. For exact \(p^r\) precision the remaining \(r-1\) layers keep the unsquared factors displayed in (4). This computation explains the precision lost when replacing (1) by nonnegative weights. It gives no inference from positive real size alone to a nonzero residue.

### The other parity and the original finite local classes

One can also include all primitive orders, with the *same* \(F\), replacing \(P_m(X)\) by \((X^{p^m}-1)/(X-1)\). This time the Lagrange weight at **every** root equals \(-\zeta\). Define \(V(\xi)=F(\xi(\gamma)-1)\). The result for every \(m\ge1\) is
\[
 H(0)\equiv\sum_{n=1}^m
    \operatorname{Tr}_{\operatorname{ord}\zeta=p^n}
                   \frac{V(\xi)}{2-\zeta-\zeta^{-1}}
                                                       \pmod {p^m}. \tag{5}
\]
The trace is again over all primitive powers, with no averaging denominator. For odd \(n\), \(V(\xi)=B(\zeta)\) is the actual positive-parity squared theta ratio of (1). For even \(n\), in the notation of [Burungale–Kobayashi–Ota, Theorem 3.16(a), (3.17)](https://doi.org/10.1017/S147474802300021X) its actual value is
\[
 U_p(\zeta-1)^{-1}
 \frac{\delta_{\xi^{-1},C}(v_{-,C})\,\lambda_C(\operatorname{loc}_p z_{C,\xi^{-1}})}
      {\delta_{\xi^{-1},R}(v_{-,R})\,\lambda_R(\operatorname{loc}_p z_{R,\xi^{-1}})} .
                                                                         \tag{6}
\]
The two signed bases in (6) are the dual mates in the normalized local pairing \((v_+,v_-)_{\Lambda}=1\). The \(\lambda_i\) are the finite Bloch–Kato logarithms in their own invariant-differential frames, and \(z_{i,\xi^{-1}}\) are the indicated specializations of the original global elliptic-unit classes. The denominator in (6) cannot vanish, because it is \(\mathscr L_R(\xi)\), the value of the integral reference unit. Formula (6) keeps the same analytic \(U_p\) used to specify \(F\) on the odd layers; one cannot renormalize one negative-parity layer by an independent constant. In particular no rank-one comparison up to an unknown \(p\)-adic multiple is inserted. The classes may be expressed in localized Mordell–Weil eigenspaces under the hypotheses of the cited work; identifying an individual coefficient in this basis is unnecessary for (5). Formula (5) shows, for example, that double divisibility at the origin forces actual cancellation of the primitive order-\(p\) algebraic positive trace against the primitive order-\(p^2\) logarithmic trace modulo \(p^2\). Formula (1) eliminates all these even layers while preserving the error in (2).

Thus the normalizers, old rows and signed local classes in the finite test are the ones for \(C\) itself. Establishing \(v_p(S_m)<m\) for some depth at infinitely many primes on a fixed curve requires additional arithmetic control.