# A norm-one tame projection on the second division table of both original curves

**Proved intermediate result.** The projection retains the exact original quadratic part. The determinant estimate still does not prove the required infinitude.

Let \(p\equiv3\bmod4\) be sufficiently large, \(q=p^2,\ m=q-1,\ K=\mathbf Q_{p^2}\), and \(k=\mathbf F_q\). Use \(d=137,219\), \(\tau=-x/y\), and \(b_d=\partial^2\log f_d\) for the complete original smoothed, odd, twelfth-power Robert function on \(E_d\). Write \(H=(\mathbf F_q,+)\) for the second wild division group, \(\Delta=\mu_m\) for its tame factor, and \(I\) for the augmentation ideal in \(k[H]\). The integral arrays, including their lower division orbit, are
\[
 B_{d,\delta}(h)=D_0p^{-2}\sum_{0\ne T\in E_d[p^2]}\tau(T)b_d([\delta h]T),\qquad
 c_{d,r}=\sum_{\delta\in\Delta}\omega(\delta)^r B_{d,\delta}.
\]
The Gaussian integer \(D_0>0\) is fixed for both rows. We use the group-ring convention \([h^{-1}]\) for the coefficient at \(h\). The [second-level theorem](R105-the-original-gaussian-group-matrix-at-the-second-division-level.md) gives \(\bar c_{d,1}\in I^{\min(D_d,p)}\), where \(D_d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)\ge2\). At each complex wild frequency some original \(B_{d,\delta}\) has nonzero transform.

**A trace through a subgroup of order \(p\).** Use the strict original division coordinates \([-p]T_2=T_1,\ t_1^m=p\), the wild field \(F=K(T_2)^\Delta\), and \(e_r=m^{-1}\sum_{\delta}\omega(\delta)^{-r}[\delta]\). For \(1\le r<m\) put
\[
 A_r=t_1^{-r}e_r\tau(T_2),\qquad Y_r=t_1^r e_{-r}b_d(T_2).
\]
These lie in \(F\). The normalized \(F\)-valuation of \(A_r\) is at least \(-r\), since the strict series for its tame numerator begins in degree at least \(r\). Fix a nontrivial wild character \(\nu\) with kernel \(J\), and let \(F'=F^J\). The nonconstant Fourier component of \(c_{d,r}\) is \(m^2D_0p^{-2}\) times the product of the complementary resolvents of \(A_r,Y_r\). This follows on reindexing the two tame translates on the primitive orbit \(\Delta H T_2\). The lower orbit is independent of \(h\) and drops out at \(\nu\). Each resolvent factors through the trace from \(F\) to \(F'\). The different of \(F/F'\) has exponent \(2(p-1)\). Thus, with \(v_{F'}(p)=p\),
\[
 v_{F'}(\operatorname{Tr}_J A_r)\ \ge\ a_r=
           \left\lfloor(2p-2-r)/p\right\rfloor .                                      \tag{1}
\]

For the second factor the subgroup trace retains the original two differentiations. Before the tame projection, \(J\) translates \(T_2\) by a subgroup \(C\subset E_d[p]\) of order \(p\). Its elements are \(-[\xi]T_1\) for the \(\xi\) in the corresponding \(\mathbf F_p\)-line. After replacing \(T_2\) by \([\delta]T_2\), the subgroup is \([\delta]C\). Pass to a finite extension over which the kernel points and old marks are rational. The closure of \(C\) is a finite flat subgroup of the good elliptic scheme and \(\phi:E_d\to E_d/C\) is the quotient isogeny. In integral Néron frames \(\phi^*\omega'=a_C\omega\). Its reduction is inseparable of degree \(p\), since the special fiber is supersingular. On the formal group its order-\(p\) Weierstrass polynomial has the \(p\) kernel parameters for roots and its other factor is a unit. At the origin this gives
\[
 v_p(a_C)=\sum_{S\in C\setminus0}v_p(\tau(S))=(p-1)/m=1/(p+1).
\]
This holds for every tame conjugate. Over the generic fiber the sum of the actual translates equals
\[
 \sum_{S\in C}b_d(P+S)=a_C^2(\partial')^2\log(\operatorname{Nm}_\phi f_d)(\phi(P)).
\]
The horizontal divisor of the norm is supported on images of the fixed nonzero prime-to-\(p\) divisor marks of \(f_d\). For all sufficiently large \(p\) these avoid the origin also after reduction, since the special isogeny is radicial. A vertical multiple of the special fiber can be removed by a scalar before differentiation. The norm is then a unit on the formal neighborhood of the origin, so both logarithmic differentiations are integral there. Apply this at the tame translates of \(T_2\), all of which reduce to the origin. Tame averaging costs no \(p\). We obtain
\[
 v_{F'}(\operatorname{Tr}_J Y_r)\ \ge\ b_r=
             \left\lceil pr/m+2p/(p+1)\right\rceil .                                  \tag{2}
\]

**Resolvents and the quadratic part.** In \(F'/K\) choose the uniformizer \(s'=\operatorname{Tr}_J A_1\) from the second-level theorem. All its nontrivial resolvents have \(v_p=1\). If \(\sigma\) generates \(H/J\), its first ramification break is one. In the expansion of \(\sigma(s')-s'\) the coefficient of \((s')^2\) is a unit. Induction on \(j<p\) gives \(v_{F'}((\sigma-1)^j s')=1+j\): on the graded term of degree \(j+1\) the next difference has leading coefficient \(j+1\) times that unit, with the successive coefficients accumulating \(j!\). These \(p\) elements form a \(K\)-basis with distinct valuations modulo \(p\). For \(v_{F'}(B)\ge a\) its coefficients in this basis have \(v_p\ge\lceil(a-j-1)/p\rceil\). Put \(\pi=\zeta_p-1\) and use \(v_\pi(p)=p-1\). Since each difference multiplies a resolvent by \(\nu(\sigma)^{\pm1}-1\), its resolvent of \(B\) has valuation at least
\[
 W(a)=(p-1)\big(1+\lfloor(a-1)/p\rfloor\big)+((a-1)\bmod p).
\]
Indeed this is the minimum of \((p-1)(1+\lceil(a-j-1)/p\rceil)+j\) for \(0\le j<p\). Thus the complete lower bound supplied at every nontrivial \(\nu\) is \(W(a_r)+W(b_r)-2(p-1)\), with (1) and (2) valid also on the boundary.

Write \(r=r_0+pr_1,\ 0\le r_i<p\). For \(2\le r_0\le p-2,\ 1\le r_1\le p-3\) the bounds are \(a_r=1-r_1,\ b_r=r_1+3\). In (2) the expression before rounding up is \(r_1+2+(pr_0+r_1-2p+2)/m\). The two resolvent bounds are \(p-r_1,\ p+r_1+1\), whence
\[
                     \bar c_{d,r}\in I^3.                                             \tag{3}
\]
To see the last implication integrally, write \(c_{d,r}\in\mathcal O_K[H]\) as a polynomial in \(X=[h_1]-1,Y=[h_2]-1\), of degree \(<p\) in each variable. Every nontrivial character sends \(X,Y\) to \((1+\pi)^u-1,(1+\pi)^v-1\) for \((u,v)\ne(0,0)\) in \(\mathbf F_p^2\). A first nonzero reduced homogeneous term of degree \(j<3\) is nonzero on one of these directions, and its valuation there is \(j\). Terms divisible by \(p\) have valuation at least \(p-1>2\). This contradicts the lower bound three. This argument controls the original convolution element in both wild variables. Formula (3) imposes no global hypothesis on either curve.

**Two norm-one cosets.** Let \(U=\ker(N:k^\times\to\mathbf F_p^\times)\) with its Teichmüller lifts. For \(a\in\Delta\), choose Gaussian \(w_u\equiv u\bmod p\). Write \(2a\) for the product with the Teichmüller lift of \(2\). Use
\[
                 A_{d,a}=\sum_{u\in U} w_u(2B_{d,au}-B_{d,2au}).
\]
Finite tame Fourier inversion shows that its reduction is \(|U|/m\) times the sum of \(\bar a^{-r}(2-2^{-r})\bar c_{d,r}\) over \(r\equiv1\bmod(p+1)\), where \(\bar a\) denotes residue. The digit pairs in this sum are exactly \(r_0=r_1+1,\ 0\le r_1\le p-2\). All interior pairs satisfy (3). The upper endpoint is \(r=m-p\), for which \(2-2^p=0\) in \(k\). The lower endpoint is \(r=1\), with multiplier \(3/2\). Consequently
\[
       \bar A_{d,a}\equiv (3|U|/2m)\bar a^{-1}\bar c_{d,1}\pmod{I^3}.                 \tag{4}
\]
This isolates the original quadratic part, including when it vanishes, using \(2(p+1)\) actual angular slices. It does not assert equality in the full group algebra.

**Positive Gram without adding a second positive operator.** We use the common four-line Radon columns of [the saturated input construction](R105-supplement-saturated-four-line-radon-inputs-and-the-height-twelve-bound.md), of number \(s=p-2\), squared norm \(O(p^2)\), total sum zero, and independent degree-\((p-3)\) initial forms. For each \(d\) produce one Gaussian convolution \(c_d\) as follows. Take \(a\) uniformly on \(\Delta\). Independently round each real and imaginary coordinate of \(w_u\) between adjacent integral representatives differing by \(p\), with mean zero. Conditional on \(a\), cross terms of distinct \(u\) then have expectation zero. Each \(au\) and each \(2au\) is uniformly distributed for random \(a\). Thus
\[
 \mathbf E\|A_{d,a}\|_2^2\ \ll\ p^2\frac{|U|}{|\Delta|}\sum_\delta\|B_{d,\delta}\|_2^2
 \ \ll_d\ p^9(\log p)^3,                                                            \tag{5}
\]
by the full-grid bound of the [positive middle Gram theorem](R105-a-positive-middle-gram-matrix-for-both-original-curves.md).

Fix generators \(h_1,h_2\) of \(H\) and \(L=\lceil4\log_2 p\rceil<p-1\). With independent real signs, shared by the two original curves, add to \(A_{d,a}\) the sum
\[
              \sum_{\delta,i,\ 0\le j<L}
                 \epsilon_{\delta i j}\,h_i^j(h_i-1)^3 B_{d,\delta}.
\]
It belongs to the integral augmentation ideal cubed, so (4) is unchanged. Its expected squared norm is \(O(L)\sum_\delta\|B_{d,\delta}\|_2^2\). For every nontrivial complex wild \(\nu\) choose an \(i\) with \(\nu(h_i)\) primitive and a \(\delta\) with \(\widehat B_{d,\delta}(\nu)\ne0\), using the original character-zero statement above. Conditional on all other signs, the \(2^L\) sums at this frequency are distinct, since the first \(L\) powers of a primitive \(p\)-th root are linearly independent over \(\mathbf Q\). The probability that some nontrivial frequency vanishes for either curve is at most \(2(q-1)2^{-L}\). The resulting \(M(c_d)\) is injective on the complex augmentation space whenever these vanishings are avoided.

Independently apply a uniform \(g\in\mathrm{GL}_2(\mathbf F_p)\) to the column matrix \(V\). For any zero-mean column \(v\) and fixed convolution \(c\),
\[
 \mathbf E_g\|M(c)gv\|_2^2
       =\|v\|_2^2\big(q\|c\|_2^2-|\operatorname{aug}c|^2\big)/(q-1).
\]
This is additive Parseval with the transitive action on nonzero frequencies. Equations (5) and the sign bound give a common event of positive probability, by Markov's inequality for the sum of both traces and the preceding union bound, on which both
\[
          G_d=(M(c_d)gV)^*(M(c_d)gV)
\]
are positive definite Gaussian Hermitian matrices with positive integer determinant satisfying
\[
        \log\det G_d\le(p-2)\big(11\log p+3\log\log p+O_{137,219}(1)\big).             \tag{6}
\]
One may select a tuple from the finite choices by testing both Gram matrices. In \(I^2/I^3\) their two convolution inputs have precisely the nonzero common multiple in (4) of the original inputs. If \(D_d\ge4\), (4) puts the input in \(I^3\). The Gram entries then all vanish modulo \(p\), since the tested columns land in \(I^p\) and \(I^{2p-1}=0\). If the actual original quadratic term is nonzero, its multiplication on degree \(p-3\) has image of dimension \(p-2\) in degree \(p-1\); the latter has a nondegenerate socle Hermitian pairing and dimension \(p\). Thus \(G_d\bmod p\) has rank at least \(p-4\), as in the earlier Gram theorem. These conclusions hold separately for both curves with common choices. The determinant upper bound still exceeds the \(p^{p-2}\) divisibility forced by original badness.


The common choices also give a positive-definite sum \(G_{137}+G_{219}\), with a positive integer determinant and the same upper bound (6) up to its fixed constant. Simultaneous original badness makes every entry of that sum divisible by \(p\). Equation (4) preserves the original quadratic part only: neither the full original \(I^4\) containment nor the previous same-column congruence modulo \(p^2\) is asserted for this new two-coset input.
