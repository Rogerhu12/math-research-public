# R2242 — The third Smith exponent of one actual semilocal Heegner logarithm, and the spectra of its cyclic projections

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-third-smith-exponent-of-one-actual-semilocal-heegner-logarithm-and-the-spectra-of-its-cyclic-projections.md)。以下保留全部证明正文。

# The third Smith exponent of one actual semilocal Heegner logarithm, and the spectra of its cyclic projections

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and $p$ be sufficiently large and split in $F$ and in the CM field of $E$. Put $\delta=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. Fix any thickness $b$ and let $D/F$ and $P\in E(D)$ be the actual two-generator field and Heegner trace of the [binary moment theorem](../notes/2026-12-12-arbitrary-simultaneous-quadratic-blocks-and-two-actual-tame-generators-for-the-whole-divisible-group.md) at this thickness. The places above $p$ split completely in $D$. Fix one place $v\mid p$ of $F$ and an embedding $D\hookrightarrow\mathbf Q_p$ above it. Normalize the elliptic logarithm $\lambda:E(\mathbf Q_p)^\wedge_p\longrightarrow\mathbf Z_p$ by a basis of its image. In $R=\mathbf Z_p[G]$, $G=\operatorname{Gal}(D/F)$, form the single element
$$
                     h=\sum_{g\in G}\lambda(gP)\,g^{-1}.
$$
Let $e_1\ge e_2\ge\cdots$ be the valuations of the **nonzero** Smith entries of multiplication by $h$ on $R$, padding with zero valuations if necessary. Then
$$
                        \#\{i:e_i\ge b\}\ \ge\ \delta+1.            \tag{1}
$$
In particular if $e_3<b$ for one such field at the thickness it actually realizes, the original usual primary at $p$ is finite. This uses the evenness of $\delta$. The field and the required thickness are coupled. Passing to a greater test thickness without retaining the original marks need not satisfy (1).

There is a test using only depth-$b$ local coordinates of the actual point. Put $A_j=\log_p|\ker(h:R/p^jR\to R/p^jR)|$ and $A_0=0$. If $k_0$ is the dimension of the characteristic-zero kernel on $\mathbf Q_p[G]$, then
$$
                    \delta+1\ \le\ A_b-A_{b-1}-k_0 .               \tag{2}
$$
Any certified lower bound for $k_0$ may be substituted to obtain a weaker upper bound for $\delta$. In the fields above $k_0\ge1$: the full trace of $P$ to $F$ is torsion. Consequently $A_b-A_{b-1}\le3$ already suffices. This criterion uses every conjugate of the same chosen Heegner point and only one place of $F$. Existing scalar calculations on [individual capitulating cyclic axes](../notes/2026-12-11-full-local-logarithms-on-each-capitulating-trace-lattice-and-one-tame-prime-detecting-them-integrally.md) use different fields and different point generators.

## An injective logarithm on the whole rational orbit

Write $M=E(D)\otimes\mathbf Z_p$, $V=\mathbf Q_p[G]P$ and $L=M\cap V$. For the chosen primes $E(\mathbf Q_p)^\wedge_p$ is free of rank one. Indeed $E$ has a rational point of order three, so $3\mid \# E(\mathbf F_p)$ for good $p>3$. For large $p$, the Hasse interval contains only $p$ among the positive multiples of $p$, and $3\nmid p$. Thus $E(\mathbf F_p)[p]=0$. The formal logarithm is an isomorphism on the first formal group over $\mathbf Q_p$ for $p>3$. This proves the claim about $\lambda$ and also $E(D)[p]=0$ by the embedding at the split place. A different basis multiplies $h$ by a unit. A different embedding above $v$ multiplies it by a group element.

Extend $\lambda$ equivariantly to the full semilocal map
$$
                 \Lambda: M\longrightarrow R,\qquad
                 Q\longmapsto\sum_{g\in G}\lambda(gQ)g^{-1}.
$$
This map is injective on $L$. To see this, $V$ is a quotient of the regular representation of the abelian $p$-group $G$. Each rational character orbit in this regular representation remains irreducible over $\mathbf Q_p$, because $\mathbf Q(\zeta_{p^j})$ has a single completion above $p$, of full degree. The multiplicity is one. For any active orbit choose its rational projector. A nonzero integer multiple of its value on $P$ is a genuine nontorsion point in $E(D)$. Such a point remains nontorsion on embedding its coordinates in $\mathbf Q_p$, and hence has nonzero elliptic logarithm there. The semilocal map is therefore nonzero, and injective, on each active irreducible. The distinct simple images are disjoint. This proof works equally for any elliptic curve and split local place where the indicated normalized local logarithm is an isomorphism. It is a linear assertion on the single multiplicity-free rational orbit.

It follows that $\Lambda(V)=\mathbf Q_p[G]h$. Put $J=R\cap\mathbf Q_p[G]h$. There is a sequence of finite groups
$$
    0\ \longrightarrow L/RP\ \longrightarrow J/Rh\
                \longrightarrow J/\Lambda(L)\ \longrightarrow 0,     \tag{3}
$$
and $J/Rh$ is exactly the torsion subgroup of $R/Rh$. This keeps the possible saturation of the global orbit explicit.

## Original classes in the logarithm quotient

The following argument applies to any $s$ independent original finite Selmer classes of order $p^b$ with Kummer restrictions represented by members of $L$. Work over $F$; positive classes restricted from $\mathbf Q$ retain their orders and independence since $[F:\mathbf Q]=2$. Restriction of $H^1(F,E[p^b])$ to $D$ is injective by $E(D)[p]=0$. Thus a represented class uniquely determines $Q\bmod p^bL$ in $L/p^bL$: its representative is unique modulo $p^bM$, and $L$ is saturated in $M$. This assignment respects addition on the represented subgroup.

At $v$, localization of these $s$ classes takes values in the cyclic group $E(\mathbf Q_p)/p^b$. Its kernel contains $(\mathbf Z/p^b)^{s-1}$: diagonalize the single row over $\mathbf Z/p^b$, including a possibly nonunit entry. For such a locally zero mark, $\Lambda(Q)\in p^bR$ since all embeddings in the sum induce the same place $v$ on $F$ and the given global class was restricted from $F$. The homomorphism on the strict kernel
$$
                \alpha\longmapsto \Lambda(Q)/p^b+\Lambda(L)
                               \quad\in J/\Lambda(L)                 \tag{4}
$$
is well defined and injective. A zero value in (4) would give $Q\in p^bL$ by injectivity on $V$, hence zero restricted Kummer class and zero original mark. So $J/\Lambda(L)$ already has at least $s-1$ Smith exponents at least $b$. Its finite cover $J/Rh$ has at least as many by the elementary divisors of a quotient of a finite abelian $p$-group. In particular
$$
       v_p| (R/Rh)_{\rm tors}|\ \ge\
                         v_p[L:RP]+(s-1)b .                         \tag{5}
$$

The binary moment theorem supplies $s=\delta+2$ independent positive marks. Their genuine integral point representatives are binomial moments divided by $p^w$, with $w$ half the length of the reduced original primary. These representatives are in $L$, including when they need not lie in $RP$. Thus (4) keeps the entire thickness $b$ after that division, proving (1). The [whole-mark orbit](../notes/2026-12-12-one-actual-tame-heegner-orbit-for-all-original-marks-and-conductor-independent-complete-trace-operators.md) on its possibly larger field includes the additional independent negative rational point line at the same thickness. There (4) gives at least $\delta+2$ exponents $\ge b$ at the single chosen place; the local source is still just one cyclic group. For the full trace to $F$, the norm relations at the auxiliary conductors give the conductor-one trace times its Hecke factors. The conductor-one Heegner trace over $F$ is torsion by the classical Gross–Zagier formula, since $L(E/F,s)=L(E/\mathbf Q,s)L(E^F/\mathbf Q,s)$ has order at least two at the center. The binary field trace gives the same full trace by transitivity. Hence the trivial character of $h$ is zero in both settings. Finally, Smith normal form gives $A_j=jk_0+\sum_i\min(j,e_i)$, proving (2).

For the [full positive finite group on a bicyclic field](../notes/2026-12-12-all-positive-finite-marks-in-one-bicyclic-heegner-orbit-by-the-smith-filtration.md) the same proof keeps the entire list of reduced elementary divisors. Write $T/T_{\rm div}=\bigoplus_i\mathbf Z/p^{u_i}$, with repetitions, for $T=\Sha(E/\mathbf Q)[p^\infty]$. For every $1\le j\le b$ on the **same field** and the **same point** at precision $b$ one obtains
$
 \#\{i:e_i\ge j\}\ \ge\ 
         \delta+1+\#\{i:u_i\ge j\},\qquad
 \ell(J/Rh)\ \ge\ \ell(L/RP)+(\delta+1)b+\sum_i\min(b,u_i).        \tag{7}
$
Indeed each finite group of represented exponent dividing $p^b$ maps at this one place to a cyclic group, and (4) applies to its kernel at the common precision $b$. If the original group has $m_j$ elementary divisors of order at least $p^j$, it contains $(\mathbf Z/p^j)^{m_j}$; the cyclic localization has in this subgroup a kernel containing $(\mathbf Z/p^j)^{m_j-1}$. The finite Kummer group at precision $b$ has elementary divisors given by $\delta+2$ full factors and the reduced factors truncated at $b$. One way to see this is to identify finite Selmer with the $p^b$-torsion of the infinite Selmer group, using $E(\mathbf Q)[p]=0$; the Mordell–Weil divisible subgroup splits off from it. This gives (7) by summing over $j$. Formula (3) adds the **whole** independent saturation length $\ell(L/RP)$ to the strict local cost, including any sharper arithmetic determination of that global length.

## Automatic large Smith entries when every nontrivial character occurs

There is an important restriction on the prospective upper test. For $G=C_{p^B}^2$ write $I$ for its augmentation ideal and $q=p^B$. If all nontrivial characters occur and the trivial one is absent, then $J=I$, and for every $1\le k<p$ the group $I/Rh$ has **at least $k$ elementary divisors of order at least $q$**, for every such $h\in I$. In particular a full-spectrum two-generator orbit always has $e_3\ge B$ for $p\ge5$, even when the original primary is finite. Thus the third-exponent test by itself cannot succeed on the full-spectrum choice.

Indeed with $X=\sigma-1,Y=\tau-1$, modulo $(X,Y)^{k+1}$ the first group relation is $qX$ times an integral unit with constant one. For $1\le j\le k<p$ one has $\binom qj/q=\binom{q-1}{j-1}/j\in\mathbf Z_p$. The other relation gives $qY$ times an integral unit. Thus $I/I^{k+1}$ is free over $\mathbf Z/q$ on the monomials of degrees $1,\ldots,k$, of total number $\binom{k+2}{2}-1$. Multiples of $h$ in this group require at most $\binom{k+1}{2}$ generators, using the monomials of degrees zero through $k-1$. The elementary divisor theorem gives at least $k$ full cyclic factors of order $q$ in $I/(I^{k+1}+Rh)$. The surjection from the finite $I/Rh$ proves the claim. More generally $I/Rh$ can have free rank $k_0-1$; these free factors can supply at most $k_0-1$ of the $k$ full directions in the finite quotient. This separates a forced low augmentation contribution from the arithmetic strictly local classes in (4).

## Filtering by the actual cyclic conductor spectrum

The following complementary degree constraint costs only the character layers actually present on the point. Let $D/F$ be any abelian $p$-extension with a point $P$ as above, and let $U=\langle u\rangle\subset G$ be cyclic with cyclic quotient $\bar G=G/U$. For the geometric character support of $V$ put
$$
 \begin{split}
 I_U&=\{i\ge1:\ \chi(u)\text{ has exact order }p^i
                                      \text{ for some active }\chi\},\\
 J_U&=\{j\ge1:\ \text{an active }\chi\text{ is trivial on }U
                     \text{ and has exact order }p^j\text{ on }\bar G\}.
 \end{split}
$$
The support here can be read from the nonzero characteristic-zero character orbits of $h$, by the semilocal injectivity just proved. For independent original usual marks of orders $p^{a_l}$ realized by $L$, one has
$$
                    \sum_l (a_l-|I_U|)_+\ \le\ |J_U|.               \tag{6}
$$
If $V^G=0$, (6) holds for independent original **finite-coefficient Selmer marks** of these orders inside one common finite coefficient module, using their actual orders in that module. Here the original coefficient restriction is assumed injective, as it is above.

Indeed the integral operator
$$
                      C_U=\prod_{i\in I_U}\Phi_{p^i}(u)
$$
kills the entire part of $V$ nontrivial on $U$ and multiplies its $U$-fixed part by $p^{|I_U|}$. Consequently $C_UP$ is a point in the completed fixed point lattice, and $C_U L$ lies in the saturated rational orbit of $C_UP$ over $D^U$. The invariants of the completed Mordell–Weil lattice equal the completion of $E(D^U)$, by flat base change on the finite group of operators. For any original coefficient mark $\alpha$ and its point representative $Q$, $C_U Q$ represents $p^{|I_U|}\alpha$ on restriction: each group element fixes the original restricted class. The coefficient identity already holds over $D^U$ by injectivity of further restriction to $D$.

For a cyclic group, the [one-orbit cohomology bound](../notes/2026-12-12-two-independent-original-classes-from-one-abelian-point-orbit-cost-the-product-of-their-orders.md) on the saturated point lattice is precisely bounded in length by the number of its active nontrivial rational character orbits. This follows from the determinant of $\sigma-1$ on the trace-zero lattice, each $\mathbf Q_p(\zeta_{p^j})$ contributing one. Here this number is $|J_U|$. It bounds the whole marked original usual subgroup by the point-lattice cocycle construction. If the rational trivial part vanishes, it also bounds the represented coefficient subgroup itself: $Q\bmod p^nL$ maps injectively to $(V/L)^G=H^1(G,L)$ via $Q/p^n$, at a common coefficient precision $n$. This argument works over the cyclic quotient for the filtered marks, whose orders are $p^{(a_l-|I_U|)_+}$. This proves (6).

For $G=C_{p^B}^2$ and $s$ independent full-depth marks of order $p^b$ in the trace-zero orbit one gets $s(b-|I_U|)_+\le |J_U|$ on every primitive cyclic direction $U$. Missing entire conductor layers can therefore be used without charging the lost powers in an unfiltered full trace. When the available actual spectrum is large these inequalities allow the two-generator fields of the binary theorem. A bound on the third integral Smith exponent in (1) for infinitely many study primes, or a sufficiently strong actual spectral omission in (6), remains to be proved.
