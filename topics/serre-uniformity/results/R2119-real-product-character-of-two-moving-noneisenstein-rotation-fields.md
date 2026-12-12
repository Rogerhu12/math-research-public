# Two independently moving Cartan fields and the real product of their signs

Let $E/\mathbf Q$ be non-CM, $J=j(E)\notin\mathbf Q^{\times3}$, $M=\mathbf Q(\sqrt{-3})$. For $i=1,2$ let $K_i$ be distinct actual nonsplit Cartan sign fields, both different from $M$, and let $P_i$ be any product of attained prime-power normalizer levels at distinct primes $p>37$ with field $K_i$. Write $P=P_1P_2$ and order the groups so $P_1\ge P_2>1$. Other levels or fields can occur on $E$. Set
$$
T=\prod_{q\ge5,\ 3\nmid v_qJ}q,\qquad V=\prod_{q\ge5,\ v_q(J-1728)>0\;\mathrm{odd}}q,\qquad D_i=|\operatorname{disc}K_i|.
$$
**Theorem (proved).** Choose any fixed $k>8/3$ with $k<3$ and $k\le(3/8-c)^{-1}$, where $c$ is the absolute saving in [the enhanced class-discriminant bound](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md). Then, for every $\epsilon>0$,
$$
 VT\gg_{\epsilon}P^{4(4+k)/(8+k)-\epsilon}.
$$
In particular the exponent exceeds $5/2$ by a fixed positive amount. The constants may be ineffective. This estimate applies independently of the denominator of $J$.

## A comparison for the real product character

Let $\chi'=\chi_{K_1}\chi_{K_2}$ and $D'=\operatorname{cond}\chi'$. It is an even nontrivial quadratic character, so $\xi=\chi'\circ N_{M/\mathbf Q}$ is nontrivial. Take either character $\gamma$ of $M(\sqrt[3]J)/M$. We have
$$
                 D'T\gg_\epsilon P_2^{4-\epsilon}.                 \tag{1}
$$
Here are the details of the substitution in [the original cubic partition theorem](R2119-the-original-cubic-partition-character-and-the-fourth-power-of-every-noneisenstein-same-field-level.md). Delete $6D'T$ from the Euler products. Over an inert rational prime of $M$ the anticyclotomic cubic character is trivial. At a split undeleted prime $q$ unramified in both fields with $\xi=-1$, exactly one field, say $K_i$, has negative sign. In the potentially good case away from the coefficients choose a degree-one good-model Frobenius as in that theorem. Its true integral trace is divisible by $P_i$ and has absolute value at most $2\sqrt q$. If $q$ itself is a coefficient, its degree-one good fibre is supersingular, so has trace zero directly. Thus for $q<P_2^2/16$ the ternary projective action on the even subgroup belongs to the Klein four and $\gamma=1$. At a true pole the negative sign forces $q=-1\bmod P_i$. The reciprocal sum of the possible exceptional prime ideals up to $Y\le P_2^2$ is $O((1+\log(2Y))/P_2)$, by adding the two progressions (each has at most two prime ideals per rational prime).

Only conductors $O(T^2),O((D')^2),O((D'T)^2)$ enter the primitive analytic estimates on $M$. For $Z=2D'T$ the fixed-field two-factor hyperbola theorem used in the cited result applies at $X=Z^{1/2+\eta}$ to $\zeta_M L_M(\xi\gamma)$ and $L_M(\xi)L_M(\gamma)$. At an undeleted split $q$ ramified in a $K_i$, both $K_i$ are ramified since $\chi'$ is unramified. Assume $\xi=-1$. The curve is potentially good since both fields are unramified at true poles, and the product of the two signs is $-1$ on every lift. At the common degree-one good-model Frobenius at least one of the two signs is therefore negative. Its true trace is divisible by the entire corresponding $P_i$. This proves the identical trace assertion, independently of which sign is negative on this lift. If $q$ is a true pole both $K_i$ are unramified. Consequently it suffices to delete $6D'T$ alone and no additional size hypothesis is needed.

For clarity, with this latter deletion each undeleted prime ideal of norm $<P_2^2/16$ outside the two exceptional progressions has $\{1,\xi\gamma\}=\{\xi,\gamma\}$. The left smooth coefficient sum has absolute value $\gg_{\eta,\tau}XZ^{-\tau}$ for arbitrarily small $\tau>0$, the right sum is $O_\eta(XZ^{-c(\eta)})$, and the possible difference in the short range is $O(X(1+\log(2X))^2/P_2)$ by comparison with the ideal divisor function. As in the original theorem this gives (1). Indeed when $X<P_2^2/16$, take $\tau$ small to contradict the two estimates as $Z$ grows. At bounded $Z$, a fixed witness for each possible pair of characters bounds $P_2$ as the exceptional progressions start at $P_2-1$ or later.

## Discriminants and optimization

At an odd prime $q\ge5$ the quadratic characters $\chi_1,\chi_2,\chi'$ have exactly zero or two ramified members. All ramification of $K_i$ outside six lies in $V$. The exponents at two and three are absolutely bounded. Hence
$$
                  D_1D_2D'\ll V^2.                                  \tag{2}
$$
The individual original cubic partition bounds give $D_iT\gg_\epsilon P_i^{4-\epsilon}$. In particular $VT\gg_\epsilon P_1^{4-\epsilon}$. If $h(K_2)>1$, the enhanced class-discriminant bound gives $D_2\gg P_2^k$. Multiplying (1), $D_1T\gg_\epsilon P_1^{4-\epsilon}$, and this class-discriminant bound, and applying (2), gives
$$
                   (VT)^2\gg_\epsilon P^{4-\epsilon}P_2^k.
$$
Thus the two lower exponents at $P_2=P^y$, $0\le y\le1/2$, are $4(1-y)$ and $2+ky/2$, up to arbitrary losses. Their maximum is at least $4(4+k)/(8+k)$ by their crossing at $y=4/(8+k)$.

If $h(K_2)=1$ and $h(K_1)>1$, then $D_2=O(1)$ by the class-number-one theorem, so $T\gg_\epsilon P_2^{4-\epsilon}$ and $V\gg P_1^k$. The two exponents are now $4(1-y)$ and $k(1-y)+4y$. The minimum of the maximum is $16/(8-k)$ for the stated range of $k$, which is strictly larger than the asserted bound. If both fields have class number one, choose a prime $q>3$ split in $K_1$ and inert in $K_2$ outside both discriminants. There is an absolute upper bound on the chosen $q$ since there are finitely many such pairs. If $P_1>4q^6$, the class-number-one principal ideal comparison on $K_1$ gives a degree-one good fibre of nonzero integral trace by [the class-number-one split calculation, §1](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md) (a true pole would force $q=1\bmod P_1$). At $q$ a coefficient with the other field gives supersingular trace zero, so cannot intervene. The sign at $K_2$ then forces $P_2\le2\sqrt q$. Thus $P_2$ is absolutely bounded in every case and the individual fourth-power bound on $P_1$ suffices.

## Enhanced form

If the class bound is available with an enhanced product $P_{2,\mathrm{enh}}$ at the smaller group, the proof instead gives $(VT)^2\gg_\epsilon P^{4-\epsilon}P_{2,\mathrm{enh}}^k$. In particular if $P_2^2$ divides every true pole order (including integral $J$), replace $k$ by $2k$ in the first crossing, with no change to the fourth-power comparisons, and obtain $4(4+2k)/(8+2k)>14/5$ for $h(K_2)>1$. If the smaller group has class number one and the larger group is enhanced at all levels, then $V\gg P_1^{2k}$ when $h(K_1)>1$. The elementary bound $VT\gg_\epsilon P_1^{2k}P_2^{4-\epsilon}$ gives an exponent at least $(2k+4)/2>14/3$. Two distinct class-number-one groups still have bounded smaller product as above.
