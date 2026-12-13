# R2826 — Arbitrary splitting intervals for the complete usual group in a pure torsion field at additive extra depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-arbitrary-splitting-intervals-for-the-complete-usual-group-in-a-pure-torsion-field-at-additive-extra-depth.md)。以下保留全部证明正文。

# Arbitrary splitting intervals for the complete usual group in a pure torsion field at additive extra depth

Let $E:y^2=x^3+5x^2-12x$ be the fixed rank-two non-CM curve of R2733. Fix any sufficiently large prime $p$. Put $F_b=\mathbf Q(E[p^b])$, $n=p^m$, $R=\mathbf Z/n$ with $b\ge m\ge1$, and $A_m=\Sha(E/\mathbf Q)[p^m]$ for the complete usual truncation. For a good prime $\ell\ne p$ set
$$
     N_\ell=\#E(\mathbf F_\ell),\qquad t_\ell=v_p(N_\ell),
                     \qquad u_\ell=v_p(\ell-1).
$$
The ordinary ideal class group of $F_b$, divided by every prime above $p$, all bad primes, and **all** good $\ell\ne p$ with $t_\ell\le b-m$, admits a quotient
$$
                       (R\oplus A_m)^2 .                             \tag{1}
$$
In particular, to split the entire interval of rational primes through any prescribed $Y\ge2$ in this class extension it suffices to take
$$
                     b=m+\lfloor\log_p(2Y+4)\rfloor.                 \tag{2}
$$
There is no auxiliary conductor, point-division extension, restriction on the density of the study primes, or local divisibility assumption on a rational point. For fixed $p,Y$ the extra depth in (2) is constant as $m$ increases. Even $b=m$ already removes every $\ell$ with $p\nmid N_\ell$.

There is a simultaneous nonabelian result. Write $B$ for the strict subgroup of the ordinary marks specified below. If $B=\bigoplus_i\mathbf Z/p^{a_i}$ in elementary coordinates, put
$$
                 W_B=\bigoplus_{i\le j}\mu_{p^{\min(a_i,a_j)}} .
$$
Over $F_b$ there is an everywhere unramified class-at-most-two extension, with $p$ and all old bad primes completely split, translation quotient $\operatorname{Hom}(B,E[n])$ and central commutator group $W_B/L$ for a cyclic $L$. It splits at every good $\ell\ne p$ satisfying
$$
          b-m\ \ge\ \max\{2t_\ell,\ t_\ell+u_\ell\}.                \tag{3}
$$
Thus $b=m+2\lfloor\log_p(2Y+4)\rfloor$ suffices for the full interval in this nonabelian extension as well. In particular these statements apply at every large $p$ for which one seeks to exclude an extra usual direction.

## The strict marks and the pure torsion field

As in R2814, choose the two primitive rational basis points and lift one generator for each cyclic factor of $A_m$ at its own precision $p^{a}$. Include these classes in $\operatorname{Sel}_n(E/\mathbf Q)$ through the inclusions of coefficients. Their span $S$ is isomorphic to $R^2\oplus A_m$. Indeed the generators have the required orders, and the images of their socle generators at precision $p$ are independent by projecting to $\Sha[p]$ and then using independence of the two rational points. The map on residual global cohomology into level $m$ is injective since $E(\mathbf Q)[p]=0$.

Let $B=\ker(S\to E(\mathbf Q_p)/n)$ with the ordinary local Kummer condition. The local target is cyclic since $E(\mathbf Q_p)[p]=0$: at large good $p$ the reduction order is even and strictly less than $2p$. Hence $B$ dominates in elementary divisor type the module $R\oplus A_m$. One verification is to dualize: $B^\vee$ is a quotient of $S^\vee$ by a cyclic subgroup, and at every exponent threshold this removes at most one factor. All finite elementary divisor assertions here are independent of the choices of lifts.

The translation image over the **larger** $F_b$ for the entire $S$ is $\operatorname{Hom}(S,E[n])$. The full image on $E[p^b]$ contains a central scalar acting nontrivially on $E[p]$, so the independent residual classes stay independent by inflation-restriction and the scalar lemma. The residual translation image surjects onto a full product of $E[p]$ by absolute irreducibility and scalar endomorphisms, and Nakayama gives the full product of the original mixed-precision modules. Restriction of the evaluations from $S$ to $B$ is surjective on homomorphisms, since each map to a cyclic factor of $E[n]\simeq R^2$ extends from a subgroup of an exponent-$n$ module (extend to $\mathbf Q/\mathbf Z$, then use the exponent). Therefore the extension cut out by the restriction of $B$ to $F_b$ is abelian with group $\operatorname{Hom}(B,E[n])$, which surjects onto (1).

These classes restrict to zero over every completion of $F_b$ above $p$ since they were strict over $\mathbf Q_p$ and the coefficients are trivialized. At the finitely many bad primes the large-$p$ local Kummer groups vanish, giving the same result. Elsewhere good reduction away from $p$ makes all cocycles unramified. It remains to compute their values at the indicated primes.

## The exact linear denominator

Take arithmetic Frobenius $F$ on $T_pE$ at a good $\ell\ne p$. Choose an unramified representative of a mark and lift its value at Frobenius to any $v\in T_pE$. If $f$ is the residue degree in $F_b$, then $F^f\equiv1\bmod p^b$ and the value of the restricted cocycle at this local Frobenius is the reduction modulo $p^m$ of
$$
          (1+F+\cdots+F^{f-1})v=(F^f-1)(F-1)^{-1}v.
$$
Here $F-1$ is invertible over $\mathbf Q_p$ and its inverse has denominator dividing $N_\ell=\det(1-F)$. Consequently the displayed vector vanishes at precision $m$ if $t_\ell\le b-m$, proving (1). In fact $t_\ell$ can be replaced by the valuation of the largest elementary divisor of $F-1$. Since $N_\ell\le\ell+1+2\sqrt\ell\le2Y+4$ for every $\ell\le Y$, (2) follows. The argument controls all places over the same rational prime.

## The full mixed-precision center

Choose an elementary basis of $B$. A mark of order $p^{a_i}$ comes from a unique global class at its own precision: the exact sequences of torsion coefficients and the absence of rational residual invariants identify the image from that precision with the subgroup killed by $p^{a_i}$. The lifted class is usual since it has the same locally trivial Weil-Châtelet image. It is strict at $p$ since $E(\mathbf Q_p)[p]=0$ gives the corresponding local injection. The classes at their own precisions have full joint translation over $F_b$ by the preceding evaluation calculation.

Use the mixed-precision version of the rational Heisenberg construction of R2802. The translation group is the product of the $E[p^{a_i}]$. In the $ii$ central coordinate use the Weil pairing at depth $a_i$. In an $ij$ coordinate reduce both inputs to the smaller of the two depths by multiplication by the appropriate power of $p$, then use the sum of the two cross pairings. The group law adds one half of the resulting alternating bilinear form. The simultaneous center is $W_B$. Its rational Galois action is the cyclotomic scalar at the respective depths. In each diagonal coordinate the embedding obstruction vanishes for a usual mark. In a mixed coordinate it is the obstruction of the sum of the two reduced marks minus their individual obstructions, so it also vanishes. This is the odd theta-group calculation of R2802. The resulting lift over $F_b$ has the full group: commutators of pure translations in two symplectic directions generate each separate central line, also at different depths.

One can make the lift unramified at the good primes away from $p$ and cohomologically trivial over the old bad completions by the central rational twists of R2802, independently at their respective precisions. At $p$ the entire translation tuple is strictly trivial in local cohomology. After a local coboundary the lift is a central Kummer vector. Further rational twists by powers of $p$ erase its valuation entries without introducing a local class at the old bad primes. The remaining local central classes are all powers of one generator of the local unit quotient at the largest precision, reduced to the lower precisions. On restriction to $F_b$ the corresponding simultaneous image is cyclic. All primes above $p$ give the same subgroup $L$ because rational conjugation acts on the center by a common cyclotomic scalar. Taking the quotient by $L$ gives all the claimed local conditions at $p$ and the old bad primes, and leaves the entire translation quotient intact.

## Bounding the denominators for a mixed Frobenius

For one mark at a precision at most $m$, a rational one-mark Heisenberg element with affine coordinates $(v,z,g)$ has the faithful matrix realization
$$
        \begin{pmatrix}
           \det(g)&v^tJg/2&z\\
           0&g&v\\
           0&0&1
        \end{pmatrix},
$$
in a symplectic basis with Weil matrix $J$. The half-pairing in the product is exactly the contribution to the top right entry. At an unramified $\ell$ lift the Frobenius matrix to $\mathbf Z_p$ using the genuine $F$, top left $\ell$, and arbitrary integral lifts of the off-diagonal entries. It suffices to analyze the general shape
$$
           H=\begin{pmatrix}\ell&w&c\\0&F&v\\0&0&1\end{pmatrix}.
$$
Over $\mathbf Q_p$ put
$$
 s=(1-F)^{-1}v,\quad t=w(F-\ell)^{-1},\quad
 z=-(ws+c)/(\ell-1),\quad
 P=\begin{pmatrix}1&t&z\\0&1&s\\0&0&1\end{pmatrix}.
$$
Direct multiplication gives $HP=P\,\operatorname{diag}(\ell,F,1)$. Both $s$ and $t$ have denominator dividing $p^{t_\ell}$ since $\det(F-\ell I)=\ell N_\ell$. The denominator of $z$ divides $p^{t_\ell+u_\ell}$. At the residue degree $f$ above, both $F^f-1$ and $\ell^f-1$ are divisible by $p^b$. The off-diagonal entries of $H^f$ are
$$
          t(F^f-\ell^f),\qquad (1-F^f)s,\qquad
           (1-\ell^f)z+t(\ell^f-F^f)s ,
$$
with scalar multiples of the identity understood. They all vanish modulo $p^m$ under (3). Thus the full one-mark lift, including its center, splits on that local subgroup.

To check the simultaneous lift, apply the same calculation to each diagonal label and to the sum of each pair at its common smaller precision. The one-mark projection for that sum has central coordinate the two reduced diagonal coordinates plus the mixed coordinate, by the defining half-pairing law. Vanishing for the diagonals and for the pair sums therefore kills every mixed coordinate. This proves (3) for the full group before taking the central quotient at $p$.

R1095 gives an exact recovery from a single ordinary class group for a different CM curve at inert primes. R1541 constructs marked strict central layers of a CM character. R2802 treats simultaneous usual rational marks on their joint field; R2814 and R2822 obtain marked bounds on known point fields. The inputs here are the full rational strict evaluation over an arbitrarily deeper **pure** torsion field and the actual linear and two-step Frobenius denominators there. They impose arbitrary finite splitting intervals with a specified additive increase in depth. To settle the original problem one still needs an independent upper bound for these marked class-group quotients or another horizontal input.

## Sources

- [R2802, the rational Heisenberg lift and its local corrections](../notes/2026-12-13-a-marked-unramified-cyclotomic-square-for-all-rational-usual-selmer-classes-on-their-joint-division-field.md).
- [R2814, mixed-precision full translation for the original usual truncation](../notes/2026-12-13-one-known-division-point-bounds-every-elementary-divisor-of-the-usual-primary-group-at-all-large-primes.md).
- [R2822, the preceding almost-quadratic splitting intervals on known point fields](../notes/2026-12-13-almost-quadratic-intervals-of-completely-split-rational-primes-for-the-whole-usual-group-on-known-point-fields.md).
- J. Garnek, [On class numbers of division fields of abelian varieties](https://www.numdam.org/articles/10.5802/jtnb.1077/), for comparison with lower bounds from Mordell-Weil translations.
