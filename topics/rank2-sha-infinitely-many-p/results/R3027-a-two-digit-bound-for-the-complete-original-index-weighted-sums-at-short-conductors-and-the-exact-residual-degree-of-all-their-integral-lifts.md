# R3027 — A two-digit bound for the complete original index-weighted sums at short conductors and the exact residual degree of all their integral lifts

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-two-digit-bound-for-the-complete-original-index-weighted-sums-at-short-conductors-and-the-exact-residual-degree-of-all-their-integral-lifts.md)。以下保留全部证明正文。

# A two-digit bound for the complete original index-weighted sums at short conductors and the exact residual degree of all their integral lifts

Use the short retained split conductors $q\asymp X$, $p=P^+(q-1)>X^\beta$, $2/3<\beta<0.6759$, of [the two-curve conductor estimate](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md). Project the original undepleted weight-one Artin and Eisenstein first-edge tables to the actual order-$p$ quotient. At this quotient put
$$
                   T_i=q\sum_{l\in\mathbf F_p} b_l c_{l+i}.
$$
This is projection of the complete mixed correlation, hence includes every original full-group label over its class. Use a fixed integer to clear the old denominators throughout. Write $O$ for the completed integers at either chosen prime over $p$ in $K=\mathbf Q(\sqrt{-3})$, $k=O/p$ and $I=(\sigma-1)$ in $k[C_p]$. A generator is arbitrary. Put $v_I(f)=j$ if $f\in I^j\setminus I^{j+1}$. Then
$$
        1\le j=v_I(\bar T)
        \le\frac{(p-1)(\log q-\log\log q+O_\beta(1))}{4\log p}
                <3(p-1)/8                                                   \tag{1}
$$
for sufficiently large pairs. In particular this is a nonzero element of the **projected** ring.

For every $a\in\mathbf F_p$ take the complete ordinary integer-index weighted sum
$$
                    W_a=\sum_{i=0}^{p-1}i\,T_{a+i}\ \in K.              \tag{2}
$$
All $W_a$ give the same original linear coefficient in $O/p$, up to generator orientation and the fixed unit of the mixed trace. For every retained pair and either chosen completion there is an origin at which
$$
                            v_p(W_a)\le1.                                 \tag{3}
$$
More precisely, if the original coefficient is nonzero modulo $p$ every $W_a$ is a unit. Otherwise every $W_a$ is divisible by $p$, the integral vector $(W_a/p)_a$ has reduction of exact $I$-order $j-1$, and at least $j$ of the $W_a$ have valuation exactly one. This uses the unchanged genuine table, with all index weights taken as the explicit representatives in (2). It holds for every choice of generator and concerns the entire sum, rather than one sampled coefficient.

There is also a version with the rational real-sign coordinate that detects the original primary. Let $\epsilon$ be the fixed sign $\bar T_i=\epsilon T_{-i}$ under complex conjugation, and choose $d\gamma$ as in [the rational linear denominator criterion](../notes/2026-12-13-one-rational-mixed-trace-with-no-conductor-denominator-and-the-exact-linear-index-of-every-regular-order-prime.md). It multiplies $T_i-T_{-i}$ into rational integers. Take a fixed generator $\alpha$ of a nonreal split prime ideal of $K$, and let $t$ be the class of $\alpha/\bar\alpha$ in the order-$p$ quotient. Outside $o(X/\log X)$ pairs $t\ne0$. Of the two fixed tables
$$
                      T_i,\qquad
        T'_i=T_i+\sqrt{-3}\,(T_{i+t}-T_{i-t})                           \tag{4}
$$
there is one, say $S_i$, for which the full rational sums
$$
             W_a^{\mathrm{rat}}=
                  d\gamma\sum_{i=0}^{p-1}i(S_{a+i}-S_{-a-i})            \tag{5}
$$
are $p$-units at every origin if the order-$p$ detection succeeds. If it fails, at least $j$ origins give exact valuation one, in fact at least $j+1$ if $j$ is even. The two choices in (4) have identical first-moment residues and satisfy the same real-sign reflection. Formula (5) uses one choice for all origins and generators at a given pair. These statements give complete weighted sums nonzero modulo $p^2$ on the short family. A lift at this same order whose valuation is one is compatible with vanishing of the intrinsic first coefficient of the order-$p$ ring.

## The residual order of the actual projected mixed table

At the study place the Eisenstein table is a group-ring unit by its unit augmentation. The Artin-to-Eisenstein ratio is a fixed unit times a translate of the true zero-augmentation point quotient $\Theta$, by [the integral comparison](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md). With the orientation in the definition of $T$, its group-ring element is $q$ times the index-inverted Artin table times the Eisenstein table. Thus over unramified coefficients it is a translate and a unit times the corresponding inversion of $\Theta$. Reduction to $k[C_p]$ and extension to any larger residue field give the same $I$-order since the coefficients of $T$ already belong to $K$. The primitive valuation bound and its identification below $p-1$ with residual augmentation order are [the Artin–Schreier degree and order-prime comparison](../notes/2026-12-13-one-artin-cm-value-its-full-artin-schreier-degree-and-the-exact-order-prime-index-of-the-original-point-quotient.md). Explicitly for a trace-zero integral array the primitive specialization of the augmentation ideal identifies its reduction with $\lambda O[\mu_p]/\lambda^p$ for $\lambda=\zeta_p-1$. This proves (1), including $j\ge1$. Every $T_i$ is integral at $p$ and $\sum T_i=0$ exactly.

## The difference equation at all origins

Moving the representative interval one position around the cyclic index gives
$$
                         W_{a+1}-W_a=pT_a .
$$
Indeed all the old weights drop by one except the one crossing the endpoint, and their common extra term sums to zero by augmentation. Modulo $p$ this also proves independence of the origin. In the zero-residue case take $L_a=W_a/p$. On the array $L=\sum \bar L_a[\sigma^a]$, the forward difference is multiplication by $\sigma^{-1}-1$, a generator of $I$ up to a unit. The difference is $\bar T$ and has exact $I$-order $j<p$. Since $k[C_p]=k[X]/X^p$, this forces $v_I(L)=j-1$. Finally a nonzero vector of order $s$ in this ring has at least $s+1$ nonzero coordinates. Otherwise its first $s$ augmentation coefficients give the homogeneous system with columns $\binom{a}{l}$, $0\le l<s$, on at most $s$ distinct indices; the square subsystem of the necessary size has invertible Vandermonde determinant over $k$. Taking $s=j-1$ proves (3) and the count of origins. The fixed old clearing is a unit at every retained large $p$.

## Ensuring the rational first-moment line

Write $R^*$ for index inversion only, with coefficients held fixed. If $R$ has exact $I$-order $j$, the leading coefficients of $R$ and $R^*$ differ by $(-1)^j$. When $j$ is odd the original odd part $T-T^*$ already has exact order $j$. When $j$ is even this part starts in degree at least $j+1$. The difference between the odd parts of the two tables in (4) is, up to the sign of the shift convention,
$$
                  \sqrt{-3}\,(\sigma^t-\sigma^{-t})(T+T^*).
$$
If $t\ne0$ this has exact order $j+1$, since its two factors have orders $1$ and $j$, and $j+1<p$ by (1). Thus at least one odd part has order exactly $j+1$ in that case. To check the exceptional set, put $m=(q-1)/p\ll X^{1-\beta}$. If $t=0$ then a prime above $q$ divides the nonzero algebraic integer $\alpha^m-\bar\alpha^m$. Its log norm is $O_\alpha(m)$. Summing over the possible $m$ gives $O_\alpha(X^{2-2\beta})=o(X/\log X)$ exceptions.

For the chosen table let $s$ be this exact order of its odd part. The difference of (5) at consecutive origins is $p\,d\gamma(S_a-S_{-a})$. Its residue modulo $p$ equals twice the linear coefficient of the original table times a fixed unit: index inversion negates that coefficient, the translation difference in (4) leaves it unchanged by zero augmentation, and changing the representatives by an origin has the same property. Apply the difference-equation argument to the cleared rational odd array. Under failure the vector $(W_a^{\mathrm{rat}}/p)_a$ has exact $I$-order $s-1$, so at least $s$ entries are units. All sums in (5) are ordinary integers by the reflection and conductor-integrality theorem cited above.

Although every summand of (2) and (5) comes from the true projected table, the valuation-one alternative depends on the chosen representatives after division by $p$. Passing to an actual quotient of order $p^2$ would impose a new intrinsic first-moment congruence. The two-digit bound at order $p$ alone leaves open the existence of infinitely many distinct study primes with finite usual primary.
