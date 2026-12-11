# Arbitrary Selmer heights for every exceptional pair via the different of a single cyclic path

Let $(E,p)$ be a sufficiently large actual non-CM exceptional pair. Keep $K_m,V_l,S_l(m),\mathcal C_m,Q_{t,m},h_0(m),h_1(m)$ and the receiving prime $t$ of [the arbitrary-height theorem](R2119-the-same-residual-classes-lift-to-arbitrarily-high-selmer-levels-after-restriction.md). Thus $t$ is admissible with infinite-order projective $p$-adic Frobenius. Write $s=p^{m-1}$, $n=p+1$ and $[K_m:\mathbf Q]=2n a_m$. There is no good-twist hypothesis here.

**Theorem.** Assertions (1)–(3) of the arbitrary-height theorem, including its rank conclusion, hold with
$$
                                 j\ge8m+2l+6                               \tag{1}
$$
in place of its height threshold. In particular for a single $U_m\subset S_1(m)$,
$$
 \begin{split}
    \operatorname{codim}U_m &\le h_0(m)+h_1(m)+O_t(s^2),\\
    \dim(U_m\cap\mathcal C_m)&\ge (n-4)a_m-h_0(m)-O_t(s^2),\\
    \operatorname{res}_{j/m}U_m&\subset
                             \operatorname{im}(S_{l+1}(j)\to S_1(j))
                                 \qquad(l\ge1,\ j\text{ as in (1)}).
 \end{split}                                                              \tag{2}
$$
Consequently one of the following holds.

* Some $K_m$ has an infinite everywhere unramified pro-$p$ extension split at every place over $p$.
* For every sufficiently large $m$ and all $j,l$ as in (1), the localized Mordell–Weil rank plus the number of independent cyclic groups of order $p^{l+1}$ in the localized Tate–Shafarevich group at $K_j$ is at least
$$
                              (n-4)a_m-O_t(s^2).                            \tag{3}
$$

The tower in the first alternative is over the projective field itself. In the second alternative both the multiplicity and exponent in the Tate–Shafarevich term can be taken large at the same time. For instance use $l=m$ and $j=10m+6$. We give a further consequence for the nondivisible classes in §3.

## 1. Exact different of a cyclic path after tame enlargement

Fix a compatible sequence of $p$-places and write $F_i$ for the corresponding completions of $K_i$. Choose a fixed finite Galois extension $D_1/\mathbf Q_p$ of prime-to-$p$ degree, with ramification index $p^2-1$, containing the local $E[p]$ field, a field of good supersingular reduction for $E$, and $\mathbf Q_p(p^{1/n})$. This is possible by §1 of [the cyclic derivative calculation](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md). Indeed the tame good-model index divides $n$ and the order of the residual image divides $2(p^2-1)$, with tame inertia cyclic of order dividing $p^2-1$ in the nonsplit normalizer. For elements outside the Cartan this follows by squaring to a scalar. The splitting field of $X^{p^2-1}-p$ with suitable prime-to-$p$ unramified enlargement suffices. Equivalently take the compositum of these tame Galois fields, using that tame ramification indices combine by least common multiple.

Use $v(p)=1$ and the formal parameter on the good model of $E$. A nonzero $p$-torsion parameter has valuation $1/(p^2-1)$ by the same calculation. Let $P_i$ generate a compatible sequence of cyclic $p^i$-subgroups, with $pP_{i+1}=P_i$. Write $\xi_i$ for its parameter,
$$
                  D_i=D_1(P_i),\qquad B_i=D_1(\langle P_i\rangle).
$$
The second field is the field of definition of the subgroup. For every $i$ we have
$$
                 v(\xi_i)=\frac{1}{(p^2-1)p^{2(i-1)}} .
$$
Indeed the multiplication series has unit coefficient in degree $p^2$ and all lower coefficients divisible by $p$ on this model, by the Hasse estimate in the cyclic derivative calculation. The valuation follows by iteration. Thus $D_i/D_1$ is totally ramified of degree $p^{2(i-1)}$ and $\xi_i$ is a uniformizer. The valuation forces at least that ramification index and the number of points mapping to $P_1$ gives the matching degree upper bound.

Each $D_{i+1}/D_i$ has different of absolute valuation one. The ring is generated over the lower integers by the uniformizer, and the other conjugates of $\xi_{i+1}$ are the parameters obtained by adding each nonzero $p$-torsion point. The valuation of each ordinary difference is the valuation of the corresponding formal difference since their ratio is a unit. Summing the $p^2-1$ valuations in the derivative of the minimal polynomial proves the assertion.

The conjugates of $P_i$ over $B_i$ are exactly $u P_i$ for $u\in(\mathbf Z/p^i)^\times$ with $u\equiv1\bmod p$. All of them occur already among the conjugates over $D_1$ by the preceding degree count, and these conjugations preserve the subgroup. For $v_p(u-1)=b<i$, the parameter difference has valuation $1/((p^2-1)p^{2(i-b-1)})$. Hence the different of $D_i/B_i$, again computed on the uniformizer, has absolute valuation
$$
                    \sum_{d=0}^{i-2}\frac{(p-1)p^d}{(p^2-1)p^{2d}}
                       <\frac{p}{p^2-1} .
$$
Transitivity gives the exact value
$$
                   v(\mathfrak D_{B_i/D_1})
                              = i-1-\frac{p}{p^2-1}(1-p^{1-i}).           \tag{4}
$$

## 2. Taking the norm in two stages

Put $F_i'=F_i D_1$. The degree $[F_i':D_1]$ divides $p^{3(i-1)}$ by the projective principal group, and $[F_j':F_m']=[F_j:F_m]$ by disjointness of the intervening $p$-extension from the prime-to-$p$ enlargement. At the fixed levels $m,j$ insert
$$
                            F_m'\subset B=F_m' B_j\subset F_j'.
$$
We have $[B:F_m']\le p^{j-m}$, since the cyclic subgroup through $m$ is already defined and every step has at most $p$ continuations. Thus the absolute index of $B$ is at most $(p^2-1)p^{j+2m-3}$.

The different of $F_m'/D_1$ has absolute valuation at most $3(m-1)+1$. Indeed for a finite extension of local fields with ramification index $e$ the bound in this normalization is $v_p(e)+1$. After the unramified part take the derivative of an Eisenstein polynomial of a uniformizer. The terms have distinct valuations modulo $e$ in integer normalization, so the first bound comes from the leading derivative term alone. By (4) and transitivity through both $B_j$ and $F_m'$ we obtain
$$
                v(\mathfrak D_{B/F_m'})\ge j-3m,\qquad
                   \operatorname{Tr}_{B/F_m'}\mathcal O_B
                                             \subset p^{j-3m}\mathcal O_{F_m'} .
$$

Take the formal norm first from $F_j'$ to $B$. It suffices to bound the norm of an arbitrary point over $B$ in the height-two formal factor of the receiver. As in §1 of the arbitrary-height theorem, the parameter valuation under multiplication by $p$ increases at least according to $x\mapsto\min(p^2 x,x+1/n)$. With the index bound for $B$ the valuation reaches $1/n$ after at most $\lceil(j+2m-2)/2\rceil$ iterations and exceeds $1/(p-1)$ one iteration later. Hence the logarithm of the second norm has valuation at least
$$
                      j-3m-\lceil(j+2m-2)/2\rceil-1\ \ge\ l+1
$$
under (1), by the trace bound. The same injective range and torsion argument as there proves that corestriction of local Kummer classes at height $l$ lands in images of local torsion. Descent from $F_m'$ to $F_m$ uses the norm by a degree prime to $p$ and disjointness as above.

For the original $F_i$ before enlargement, $\mu_p$ is absent and the number of places above $p$ is $O(s^2)$ at level $m$, by §2 of [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md). The proofs of §§2–4 of the arbitrary-height theorem therefore give (2) with the stated rank consequence. Only the proof of the norm bound required replacement.

## 3. Alternatives and nondivisible classes

Use the marked tower criterion in [the split tower calculation](R2119-an-infinite-ordinary-tower-split-at-the-coefficient-prime-in-the-original-division-field.md), with its reference to Hajir–Maire, §2. For the totally imaginary field $K_m$ take all its $p$-places as the required splitting set. In the absence of the first alternative the bound there gives
$$
                     h_0(m)<2+2\sqrt{n a_m+O(s^2)+1}=O(s^{3/2}).
$$
This proves (3).

For a further consequence, suppose also that none of the $L_m=K_m(\zeta_p)$ has such an infinite unramified pro-$p$ extension split above $p$. The same criterion gives $h_1(m)=O(s^{3/2})$, since these fields have bounded relative degrees. The first inequality in (2) then costs only $O_t(s^2)$ on passing to any quotient image of additive Selmer classes. In particular for the relative density-one set of fixed receivers from [the all-receivers estimate](R2119-all-admissible-receivers-in-the-single-factor-estimates.md) the image of $U_m\cap\mathcal C_m$ in $Q_{t,m}$ satisfies
$$
     \limsup_m\frac{\dim\operatorname{im}(U_m\cap\mathcal C_m\to Q_{t,m})}
                         {[K_m:\mathbf Q]}
                               \ \ge\ \frac{k}{|N|}-\frac{866}{p+1}.
$$
The class-tower assumptions here may be replaced directly by $h_0(m)+h_1(m)=o(a_m)$. The classes counted have all the lifting properties (2), including the same choice of lower classes for every $l$.
