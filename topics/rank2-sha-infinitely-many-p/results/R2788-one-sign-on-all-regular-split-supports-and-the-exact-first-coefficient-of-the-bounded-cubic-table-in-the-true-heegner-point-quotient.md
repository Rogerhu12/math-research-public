# R2788 — One sign on all regular split supports and the exact first coefficient of the bounded cubic table in the true Heegner point quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-sign-on-all-regular-split-supports-and-the-exact-first-coefficient-of-the-bounded-cubic-table-in-the-true-heegner-point-quotient.md)。以下保留全部证明正文。

# One sign on all regular split supports and the exact first coefficient of the bounded cubic table in the true Heegner point quotient

Keep the fixed $K,A,B,C$, bounded cubic table $T_B$, unweighted rank-zero table $T_C$, two Heegner traces $U,U'$, and algebraic constant $d\in K^\times$ of [the prime-order operator identity](../notes/2026-12-12-a-fixed-scalar-and-one-translate-identify-the-bounded-cubic-brandt-table-with-the-two-actual-heegner-traces-on-every-prime-order-orbit.md). Fix the same root $d$ once and for all. Take any sufficiently large $p$. A good rational split prime $v$ is regular here if $p\mid v-1$ and $p$ divides none of $\#A(\mathbf F_v),\#B(\mathbf F_v),\#C(\mathbf F_v)$. Take a finite set $S$ of distinct such primes and any nontrivial cyclic $p$-quotient at each, forming $G_S=\prod_{v\in S}G_v$. The common point field has group $G_S$ over $K$.

There is **one sign** $e_p\in\{1,-1\}$ for every such support and all depths. There is a translate $h_S\in G_S$ with
$$
              T_{B,S}=e_p d[h_S]W_S T_{C,S}\Theta_S\quad\text{in }K[G_S],
                  \qquad U_S=\Theta_S U'_S .                         \tag{1}
$$
The explicit rational group-ring unit $W_S$ given below is integral and invertible at $p$ and is one at every fully ramified character. In particular for **one** $v$ of any allowed $p$-power depth there is an exact identification on the whole cyclic group without any factor $W_{\{v\}}$. All coefficients of $T_{C,\{v\}}\Theta_{\{v\}}$ lie in one fixed fractional lattice and have absolute value $O((v-1)/|G_v|)$ at both embeddings. The same fixed multiple as in the prime-order identity gives the corresponding equality of actual $B$-points, including torsion.

If $X$ is the chosen generator difference and $|G_v|=p^a$, the translate disappears from the first coefficient because $\Theta_{\{v\}}$ has zero augmentation. Thus on **every** eligible $v,a$ there is the signed equality
$$
    [X]T_{B,\{v\}}= e_p d\,T_{C,\varnothing}\,(a_v(C)-2)
                      [X]\Theta_{\{v\}}\pmod {p^a}.                  \tag{2}
$$
It compares a fixed bounded cubic table with the actual common-target Heegner point quotient. The allowed sign is independent of auxiliary primes even when every original first coefficient vanishes.

## Four Hecke factors and their missing-character correction

On a set of regular places the two residual control arguments and the nonzero rational norm of $U'_S$ give freeness on all of $G_S$ just as for the prime-order identity. Indeed the residual invariants of the $B$ group are the two rational CM coordinates; the two independent norm images inject two regular representations by their socles. The two generators of the dual by Nakayama bound the dimension by $2|G_S|$. The corresponding $C$ group is zero. The unwanted $A$ projection on the original source is zero because the product of split degrees is $1\bmod3$. Hence the [two-source Fourier comparison](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md) holds on every fully ramified character, with the same constant $D_0$. This applies to all the product quotients under consideration, by summing over the kernel in each original ring class group.

Define $\delta=\psi_A(\mathfrak v)/\psi_C(\mathfrak v)\in\mu_3$ and let $z=[\rho_v]$ be arithmetic Frobenius of the marked prime in the other angular directions, embedded with trivial own coordinate. Use compatible angular generators and the compatible system of old maps and downward paths under deletion. The old weight for $T_B$ is $\delta^2=\psi_A/\psi_B$ at $\mathfrak v$. Put
$$
\begin{split}
 H_B &=a_v(B)-\delta^2 z-\delta z^{-1},&
 H_0 &=a_v(C)-z-z^{-1},\\
 H_1 &=a_v(C)-\delta z-\delta^2 z^{-1},&
 H_2 &=a_v(A)-\delta^2z-\delta z^{-1}.
\end{split}
$$
Their roles under deletion are respectively $T_B\mapsto H_BT_B$, $T_C\mapsto H_0T_C$, and $\Theta\mapsto(H_1/H_2)\Theta$. Each is invariant under simultaneous coefficient conjugation and inversion of labels. Each is a $p$-adic group-ring unit: with $v=1\bmod p$ a zero residual augmentation would give an eigenvalue one for one of the three regular curves, by $\psi_A=\delta\psi_C$, $\psi_B=\delta^2\psi_C$. A group-ring unit at every factor over $p$ is invertible in $K[G_{S-\{v\}}]$ as well, by its nonzero determinant there.

Define $R_v=H_B H_2/(H_0H_1)$. In the whole lower group ring over the integers at $p$,
$$
                              R_v=1\bmod(v-1).
$$
To see this put $x=\psi_C(\mathfrak v)$, so $\bar x=x^{-1}\bmod(v-1)$. In the Laurent polynomial variable $z$ the two factors $H_B,H_2$ have roots $(x,\delta^2/x),(\delta^2x,1/x)$ and $H_0,H_1$ have roots $(x,1/x),(\delta^2x,\delta^2/x)$. These statements mean the explicit Laurent factorizations of $w+w^{-1}-t-t^{-1}=(w-t)(wt-1)/(wt)$ and thus hold over the quotient ring as well. The two products have the same highest coefficient $\delta$ on $z^2$. Multiplication proves the congruence before substituting the group element $z$. With $N_v=\sum_{g\in G_v}[g]$, take
$$
        W_S=\prod_{v\in S}\left(1+N_v\,\frac{R_v-1}{|G_v|}\right).   \tag{3}
$$
Each factor is integral and self-conjugate under $\dagger$. It gives $R_v$ at characters trivial on $G_v$ and one otherwise; it is a unit because its augmentation is a unit. In particular deleting $v$ sends $W_S$ to $R_v W_{S-\{v\}}$, with the other Frobenius labels projected.

For every fully ramified character the exact equality of the two norms of $T_B$ and $T_C\Theta$ up to the constant $\kappa=d\bar d$ is the calculation of the prime-order identity; the local factors $\prod_{v\in S}v$ still cancel. For an arbitrary character, delete the missing letters in any order. The ratio of the two side operators at each deletion is exactly $R_v$, evaluated at the remaining character. Thus
$$
 T_{B,S}T_{B,S}^\dagger
     =\kappa W_S^2 (T_{C,S}\Theta_S)(T_{C,S}\Theta_S)^\dagger.        \tag{4}
$$
No division by a toric value is needed; zero values satisfy the same identity. The reflections of both point maps and both tables hold on the product, since each new reflected line differs by a torus unit in its local split group. The scalars on the point maps are the fixed $b,1$ as before. Taking the unique square root in $G_S$ of the resulting group translate, choose $g_S\in G_S$ so that
$$
 F_S=d^{-1}[g_S]^{-1}W_S^{-1}T_{B,S},\qquad
 L_S=T_{C,S}\Theta_S,\qquad F_S^2=L_S^2 .                            \tag{5}
$$
All these data are integral over either selected local coefficient ring $O$ above $p$, after the fixed old exclusions.

## The sign on the entire product algebra

Fix $S,G_S$ and put $R=O[G_S]$, a complete local finite free $O$-algebra with maximal ideal $\mathfrak m$ and finite residue field $k$. For increasing $n$ append a fixed number of fresh split angular variables of orders $p^n$. They can be chosen regular for all three curves with first alternating tangents spanning the forms on the original residual group: use the [angular tangent proof](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md) at usual conditions, fixing $A$ Frobenius scalar $-1$ there. The $B,C$ eigenvalues are then minus cubic roots of unity, hence are nonanomalous as well. Use at most a basis-size number of directions, and take a subsequence with fixed number and constant residual tangent data. The zero-dimensional case requires no nonzero tangent. The global original group here already contains the rational point plane.

Lift (5) for the enlarged supports coefficientwise to $R[[Y_1,\ldots,Y_j]]$, taking arbitrary integral representatives of the group-ring variables in the standard generator differences. The enlarged equality of squares is exact modulo the cyclic relations. Compact coefficient extraction, with all finitely many matrices and invertible units from the [bounded Brandt–Pfaffian comparison](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md) included if necessary, gives limiting series $F,L$ with $F^2=L^2$: the relations $(1+Y_i)^{p^n}-1$ tend to zero. Their reductions modulo $\mathfrak m$ satisfy $\bar F\ne0$. In fact projecting off $S$ multiplies the table on the fresh variables by Hecke units. On these variables the bounded table generates the original angular Pfaffian ideal. Its residual term of degree half the residual dimension is nonzero because the alternating tangent matrix spans all alternating forms and so has nonzero Pfaffian polynomial. Multiplication by the units in (5) preserves this order. This argument requires no single residue-field line with nonsingular first tangent.

Over the domain $k[[Y_1,\ldots,Y_j]]$ one has $\bar F=\pm\bar L$. Since $p$ is odd, one of $F+L,F-L$ has nonzero residue. Any series with nonzero residue is a non-zero-divisor in $R[[Y_1,\ldots,Y_j]]$. Indeed if a nonzero series were annihilated, take the smallest $\mathfrak m$-adic order of one of its coefficients. Its initial coefficient series in the finite-dimensional vector space $\mathfrak m^i/\mathfrak m^{i+1}$ is nonzero and cannot be killed by a nonzero scalar series over $k$. Thus $F=L$ or $F=-L$ exactly.

At $Y=0$ let $J_n$ be the product of the successive deletion factors $H_0H_1/H_2$ for the fresh letters, projected to the surviving group. Each $J_n$ is a unit of $R$. By the exact deletion rules and (3), the two specialized sides before passage to the limit are
$$
      d^{-1}[\operatorname{pr}g_{S\cup T}]^{-1}J_n W_S^{-1}T_{B,S}
             \quad\hbox{and}\quad J_n L_S .
$$
When choosing the compact subsequence we can also fix the projected translate in the finite $G_S$ and make $J_n$ tend to a unit of $R$. Cancelling this common specialization proves (1) with a single sign and translate for the entire $G_S$, even when $G_S$ has many inequivalent primitive-character factors. As all entries belong to $K[G_S]$, an equality obtained at one completion gives that same rational group-ring equality.

When $L_S\ne0$ the sign in (1) is unique. Indeed evaluating an equality with opposite signs at a nonzero character factor would make $-1$ a root of unity of odd $p$-power order. For two supports or depths realizing nonzero elements, take their union with the deeper orders at common primes. Deleting letters multiplies the two normalized operators by the same units, absorbing any discrepancy in the translate; passage to a smaller nontrivial quotient projects the Frobenius and norm-idempotent factors in (3). Thus the larger data have both nonzero projections and both signs agree. The case where $L_S=0$ imposes no sign condition; nonzero instances at each sufficiently large $p$ also follow using a spanning fresh set as above. This proves the simultaneous assertion. When $S=\{v\}$ the sole missing branch is the trivial character, where $\Theta$ is zero, so $W_S T_C\Theta=T_C\Theta$ identically. The coefficient bound, actual point identity after a fixed multiple, and (2) follow. Whether these signed first coefficients are nonzero to some precision for infinitely many study primes remains open.
