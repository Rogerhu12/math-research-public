# R2886 — A quadratic sign center for prescribed splitting of the entire usual group without extra marking depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-quadratic-sign-center-for-prescribed-splitting-of-the-entire-usual-group-without-extra-marking-depth.md)。以下保留全部证明正文。

# A quadratic sign center for prescribed splitting of the entire usual group without extra marking depth

Let $E:y^2=x^3+5x^2-12x$ be the fixed non-CM rank-two curve of R2854 and R2870, with rational two-torsion. Write $T=T_pE$, $R_m=\mathbf Z/p^m$, and $T_m=T/p^m$. Take $p$ sufficiently large. For any finite set $W$ of odd good primes $q\ne p$ assume

$$
 p\nmid \#E(\mathbf F_q),\qquad
 q\not\equiv1\pmod p\quad\text{or}\quad q\equiv1\pmod4.
 \tag{1}
$$

There is an imaginary quadratic field $H$ of class number prime to $p$ and a nested sequence of fields $L_b/H$ of degree $p^{2b}$ such that, for every $b\ge m\ge1$, the ordinary class group of $L_b$, modulo the classes of all primes above $p$, the odd bad primes, and $W$, surjects onto a finite group of type dominating

$$
 R_m\oplus\Sha(E/\mathbf Q)[p^m].                                      \tag{2}
$$

After quotienting by the primes above $2$ as well, it still surjects onto $\Sha(E/\mathbf Q)[p^m]$. The associated extensions of $L_b$ are everywhere unramified. The listed primes split completely **in those extensions over $L_b$**. All these statements hold with $b=m$. The auxiliary field and the marking can depend on $p,W$ but are common to all $m$. In particular take every odd good prime through $2p-4\sqrt p$, except $p$ itself. The even order of $E(\mathbf F_q)$ and Hasse's bound exclude divisibility by $p$ in this interval. The interval contains no odd prime $1\bmod p$. Thus the entire usual truncation occurs with all primes through this bound split at the original marking depth, in absolute degree $2p^{2m}$.

The quadratic center here is a sign twist of the constant coefficient. The input providing the unrestricted number of splitting tests is Wiles's theorem on class numbers. R2826 and R2866 allowed splitting intervals by increasing the torsion or point depth. R2870 used the constant center at original depth and imposed one extra splitting condition.

## The quadratic field and the local prescription

Let $S$ contain $p,\infty$, all bad primes, $W$, and all primes ramifying in $H$. Choose $H$ by Wiles, Theorem A. In its ramified set put $p$, all odd bad primes, and all $q\in W$ with $q\not\equiv1\bmod p$. In its inert set put the remaining members of $W$. Its imposed splitting set is empty. All the required primes are odd. At sufficiently large $p$ the fixed bad primes are different from $1\bmod p$ and the inert primes $1\bmod p$ satisfy $q\equiv1\bmod4$ by (1). The original Theorem A allows the coefficient prime itself and the compatibility check in its §2.1 explicitly treats that case. Write $\chi$ for the quadratic character of $H$. Every finite member of $S$ except possibly $2$ is nonsplit in $H$.

Put $Z_m=R_m(\chi)$, whose Cartier dual is $Z_m'=\mu_{p^m}\otimes\chi$. A global $Z_m'$-class is an anti-invariant Kummer class over $H$ unramified outside $S$. The $S$-class group has no $p$-torsion because $p\nmid h(H)$. Hence all such classes come from the anti-invariant part of the $S$-units modulo $p^m$. Their only possible nonzero valuations modulo $p^m$ are at primes above $2$ when $2$ splits. More precisely, a class with zero valuations there is zero. The valuation sequence has cokernel in the class group of $H$, of order prime to $p$, and the units of $H$ have order dividing six. This proves the assertion on valuations at every precision, including their detection modulo $p^m$.

At $2$ allow the local unramified subgroup $U_2=H^1_{\rm nr}(\mathbf Q_2,Z_m)$ and at all other finite members of $S$ allow no central correction. Then

$$
 H^2(G_{\mathbf Q,S},Z_m)\longrightarrow
                   \bigoplus_{v\in S} H^2(\mathbf Q_v,Z_m)
                    \quad\text{is injective},                          \tag{3}
$$
$$
 H^1(G_{\mathbf Q,S},Z_m)+U_2\longrightarrow
                   \bigoplus_{v\in S}H^1(\mathbf Q_v,Z_m)
                    \quad\text{is surjective},                         \tag{4}
$$

where the maps to the direct sums are localizations, with the extra $U_2$ inserted at its place. In (3), the dual fine kernel for $Z_m'$ is zero by valuation detection. For (4), the annihilator of the left side is the localized image of global dual classes whose local pairing with $U_2$ is zero, by Poitou–Tate. At a split $2$ the unramified character pairs with the valuation by local reciprocity, so this condition kills all remaining valuations. If $2$ is nonsplit there were no valuations to begin with, and in this case one can set $U_2=0$. The archimedean Tate terms vanish at odd $p$.

## The marking and the lifts

Take a primitive integral $x\in H^1(G_{\mathbf Q,S},T^*\otimes\chi)$, where the star denotes the linear dual. This exists by the global Euler characteristic, with one negative complex-conjugation eigenvalue, and no residual global invariants. The integral group is torsion-free and a primitive class remains nonzero mod $p$. At level $b$ put $F_b=H\mathbf Q(T_b)$, $D_b=T_b^*\otimes\chi$, and let $J_b$ be the origin-stabilizer field of the affine $D_b$ action of $x_b$. Use the same integral cocycle for all levels and put $L_b=HJ_b$.

Over $F_b$ the pure translation group is all of $D_b$. Indeed the Galois image of $F_b/\mathbf Q$ contains $(\lambda I,+1)$ for every scalar $\lambda\in R_b^\times$. When $H$ is a subfield of the torsion field its defining quadratic character factors through determinant, which is square on scalars. This uses the full $\operatorname{GL}_2(R_b)$ image for the fixed non-CM curve, whose commutator has determinant one and whose abelianization is determinant for $p\ge5$. Otherwise use linear disjointness. Such a nontrivial scalar kills the residual inflation group, so restriction of $x\bmod p$ to $G_{F_b}$ stays nonzero. Irreducibility and Nakayama give the full translation group. It follows that $[J_b:\mathbf Q]=p^{2b}$, and this odd degree gives $[L_b:\mathbf Q]=2p^{2b}$.

Let $B_m$ be the rational usual $p^m$-Selmer subgroup strict at $p$. For this fixed curve it has elementary-divisor type dominating (2), by R2826 or R2870. At each finite bad prime its classes are locally zero for large $p$ and there are no local $T_m$-invariants. At $p$ there are also no $T_m$-invariants: Hasse together with rational two-torsion excludes anomalous reduction at large $p$, and the formal group has no rational $p$-torsion there. Every $y\in B_m$ is locally zero at (1) and unramified at other good primes $q\ne p$.

Use the coefficient extension $0\to Z_m\to M_x\to T_m\to0$ with action

$$
       g(z,t)=(\chi(g)z+\langle x_m(g),gt\rangle,gt).                 \tag{5}
$$

Prescribe the zero local lift at the old odd primes, $p$, and $W$, and at $2$ prescribe a lift in the image of $U_2$. The only remaining finite $v\in S$ are new discriminant primes of $H$ of good reduction different from $p,2$. There $T_m$ is unramified and $\chi$ is ramified. Both $D_m$ and $Z_m$ have zero $H^0$ and $H^1$ locally. Indeed wild inertia is pro-$v$, its higher cohomology for these $p$-groups vanishes, and in tame inertia a prime-to-$p$ quadratic component acts by $-1$; tame inertia is abelian and its invariants and cohomology on these coefficients vanish. Inflation–restriction proves the claims. Thus $x_m$ is a local coboundary with a unique primitive there. Translation by this primitive identifies (5) locally with the split extension and produces a canonical lift of the actual unramified $y_v$ with zero central coordinate in this local splitting. This works even when $p\mid\#E(\mathbf F_v)$.

The local prescriptions and (3) first give a global lift. The local discrepancies are images of central degree-one classes, and (4) then gives a global lift satisfying all prescriptions. It is unique in global cohomology. In fact the difference is a global central class, since $H^0(\mathbf Q,T_m)=0$. At the strict old places and $W$ the local central map is injective because $H^0(\mathbf Q_v,T_m)=0$. At the new discriminant primes the local central $H^1$ already vanishes. The difference therefore restricts over $H$ to a character unramified everywhere, including the possible unramified component at $2$. It is zero since $p\nmid h(H)$; restriction to $H$ is injective by the quadratic index. Uniqueness makes the lift additive in $y$. It also gives the compatibility of lifts for compatible inputs at different precisions.

## Faithful projection and the ordinary class group

On $G_{L_b}$ both $x_m$ and $\chi-1$ vanish, so the central projection of the normalized lift is an ordinary character with values in $R_m$. At the strict places the entire local lift is a coboundary, which projects to zero at every prime of $L_b$ over that place. At $2$ the possible unramified correction remains unramified. At a new discriminant prime, compare the origin used over $L_b$ with the local splitting just constructed. On inertia over $L_b$ the linear actions and $x_m$ are trivial, and the old unramified $y$ is zero on inertia, so the change of splitting has zero effect there. All local inertia groups outside $S$ also act trivially. This proves the unramifiedness and the asserted splitting.

For injectivity, suppose the projected character is zero. For $g,h\in G_{F_b}$ the commutator belongs to $G_{L_b}$, since $x_b$ is additive on $G_{F_b}$. Evaluating the projected character on it gives

$$
       \langle x_m(g),y(h)\rangle-\langle x_m(h),y(g)\rangle=0 .
$$

The full first translation then forces $y|_{G_{F_b}}$ to factor through $x_m$ by an equivariant homomorphism $D_m\to T_m$. The scalar $(\lambda I,+1)$ acts by $\lambda^{-1}$ on the source and $\lambda$ on the target. Choose $\lambda$ with $\lambda^2-1$ a unit. This kills the homomorphism at precision $p^m$, and the same central scalar argument annihilates $H^1(\operatorname{Gal}(F_b/\mathbf Q),T_m)$. Thus $y=0$. Evaluation on the resulting faithful finite group of characters gives the claimed class group surjection. In fact the characters transform by the sign of $L_b/J_b$ because the origin splitting of (5) already exists over $J_b$.

At $2$ the possible local unramified central correction is unique, since $H^0(\mathbf Q_2,T_m)=0$, and belongs to a cyclic group of order dividing $p^m$. Its kernel in $B_m$ therefore retains type at least that of all the factors of (2) after deleting one largest factor, by the elementary-divisor interlacing for a cyclic quotient. On this kernel all primes over $2$ split as well. If $2$ is nonsplit in $H$ one can require its complete splitting for **all** of $B_m$ by taking $U_2=0$ from the outset.

In particular, if an independently chosen imaginary quadratic $H$ has $p\nmid h(H)$ and every rational prime in a finite testing set, including $2,p$ and the bad places, is nonsplit, the full argument with $U_2=0$ gives (2) with complete splitting at every tested place where $B_m$ is locally zero. For this version no residue restrictions (1) are required beyond local vanishing and injectivity of the local central map at the strict places. The latter holds, in particular, when the good tested places are silent as above. The construction controls the auxiliary quadratic class number. The class number of $L_b$ and the size of its quotient after splitting remain independent of that bound.

- A. Wiles, [On class groups of imaginary quadratic fields, Theorem A and §2.1](https://doi.org/10.1112/jlms/jdv031).
- [R2826, strict usual truncations and additive splitting depth](../notes/2026-12-13-arbitrary-splitting-intervals-for-the-complete-usual-group-in-a-pure-torsion-field-at-additive-extra-depth.md).
- [R2866, geometric point marking and the twisted cyclotomic center](../notes/2026-12-13-the-complete-usual-group-in-a-class-field-of-one-twisted-division-point-and-a-totally-real-abelian-field.md).
- [R2870, inverse translation marking and the constant center](../notes/2026-12-13-inverse-translation-markings-put-all-strict-usual-classes-in-one-ordinary-class-group-of-pure-prime-power-degree.md).
