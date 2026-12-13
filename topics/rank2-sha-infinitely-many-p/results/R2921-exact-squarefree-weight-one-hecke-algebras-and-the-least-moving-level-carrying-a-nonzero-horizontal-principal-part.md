# R2921 — Exact squarefree weight-one Hecke algebras and the least moving level carrying a nonzero horizontal principal part

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-squarefree-weight-one-hecke-algebras-and-the-least-moving-level-carrying-a-nonzero-horizontal-principal-part.md)。以下保留全部证明正文。

# Exact squarefree weight-one Hecke algebras and the least moving level carrying a nonzero horizontal principal part

Use the scalar Artin setting of [the one-prime Hecke quotient](../notes/2026-12-13-killing-the-inert-hecke-operators-leaves-exactly-one-cyclic-torsion-summand-of-order-the-full-p-part-of-q-minus-one.md). Fix any sufficiently large $p$ of either type, $n=p^a$ and $R=O/n$ for the unramified study ring of the old data. Let $S$ be a finite set of good split primes $q_i\equiv1\bmod n$ with $\Omega(\mathfrak q_i)=1$. Write $\pi_i$ for a generator of the marked prime and $l_i$ for the one-sided label on generators modulo $\mathfrak q_i$, with values in $\mathbf Z/n$. Assume mutual angular splitting:
$$
             l_i(\pi_j)=l_i(\bar\pi_j)\quad (i\ne j).                     \tag{1}
$$
Let $h_i(\mathfrak a)=l_i(\mathfrak a)-l_i(\bar{\mathfrak a})$ on ideals prime to $q_i$. The moving level is $\Gamma_0(\prod_{i\in S}q_i)$ with each prime occurring once. Use the original old level and character of $g=\theta(\Omega)$, localize away from the level and $p$ at its residual system, and impose $U_3=0$, $U_{q_i}=1$ and zero Hecke operator at every good inert prime away from $p$. Call the simultaneous kernel of these conditions on cuspidal weight-one sections $L_S$.

Then the away Hecke algebra on $L_S$ and its module are respectively
$$
             \mathcal T_S=R[z_i:i\in S]/(z_i^2:i\in S),\qquad
                     L_S=\mathcal T_S^\vee.                              \tag{2}
$$
The dual is the $R$-linear dual, free on a basis $D_J^S$, $J\subseteq S$, specified at indices prime to every $q_i$ by
$$
              \sum_{\mathfrak a}\Omega(\mathfrak a)
                     \prod_{i\in J}h_i(\mathfrak a)\ Q^{N\mathfrak a}.   \tag{3}
$$
Omit the old conductor. At all other indices remove every factor $q_i$ from the index before taking the coefficient. The action of $z_i$ deletes $i$ if present in $J$ and is zero otherwise.

## The full mixed forms already at exponent one

For each $i\in J$ choose independently either the marked prime or its conjugate, represented by a sign $\epsilon_i=+,-$. Use the one-sided weight-one series with inducing character $\Omega$ and factors $1+t_i l_i(\alpha)$ or $1+t_i l_i(\bar\alpha)$, respectively, on a generator $\alpha$, with $t_i^2=0$. Delete the chosen prime at each $i\in J$. These are integral sections with common diamond action: apply the group-ring series of [the one-sided construction](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md) with the individual orientations, sending the squared generator to $1+t_i$. The rational unit labels are identical for the two choices at each prime.

First take $S=J$. Form the sum over orientations with signs $\prod_i\epsilon_i$. Away from the $q_i$, this is exactly $\prod_i t_i$ times (3). At indices divisible by $q_j$, the retained local prime gives a common Euler root for every orientation. Its cubic factor is one, its own label is $l_j(\bar\pi_j)$ in the two respective coordinates, and every other label is independent of both choices by (1). The root therefore has constant term one and does not change the fully alternating coefficient, at any power of $q_j$. This proves the identity at all indices. By the expansion principle the entire alternating section is divisible by $\prod_i t_i$ in the sense that all smaller monomial coefficients vanish. The top coefficient has trivial diamonds, by the common diamond action with constant term one. It descends through the product of the odd diamond covers as in the one-prime calculation, since the cusp stabilizers at each squarefree letter have trivial image there. This gives $D_J^J$.

For $i\notin J$ the good eigenvalue at $q_i$ on this form is two: both cubic values are one and every angular change is zero by (1). This can also be seen by direct coefficient recursion in (3). Apply $1-V_{q_i}$ for all these other primes. The coefficients at $q_i^j$ relative to an index prime to $q_i$ change from $j+1$ to one. This gives $D_J^S$ as claimed, including the empty old line. All these forms have the specified inert zeros by induction from $K$ in the Fourier formula.

For each $i$ choose a good split prime $r_i$ of nontrivial cubic value where the $i$th angle of a fixed prime above it is one and all other angles are zero. The ray quotient onto these angular coordinates is surjective by Chinese remaindering; its order is prime to three. Thus Chebotarev gives the required primes. The operator
$$
          z_i=\frac{T_{r_i}-a_{r_i}(g)}
                    {\Omega(\mathfrak r_i)-\Omega^{-1}(\mathfrak r_i)}
$$
has the stated deletion action. Indeed at indices away from the level the ideal generating function with twist $\prod_j(1+t_j h_j(\mathfrak a))$ has the ordinary Hecke recursion with fixed determinant, and its $r_i$ trace is $a_{r_i}(g)+(\Omega(\mathfrak r_i)-\Omega^{-1}(\mathfrak r_i))t_i$. The $U$ relations supply the remaining indices. Applying products of deletions and taking the first Fourier coefficient gives the dual basis, proving independence.

## The upper bound without a dimension loss

The representation argument of the one-prime calculation works verbatim with this squarefree level: higher-weight doubling is at the same tame level, and at each $q_i$ the local conductor exponent is at most one with unramified central character. In particular the representation over the away algebra has inertia trace two at each $q_i$, is unramified at $p$, and is induced from $\Omega\lambda$ by the zero inert traces. Now $\lambda$ factors through the product of the anticyclotomic $p$-parts of the residue groups, by the same ray calculation with the product modulus. Write $1+x_i$ for its value on an inertia generator of the $i$th part. Each $x_i^2=0$. The away algebra, generated by traces, is contained in the span of the $2^{|S|}$ squarefree monomials in the $x_i$. As before $L_S$ embeds in its dual by the first coefficient and the $U$ relations, using Katz injectivity on the socle for missing $p$ indices. Both length bounds are attained by the independent forms and deletion operators just constructed. This proves (2), including the absence of any higher mixed relations.

## One horizontal principal part and the actual elementary lengths

Assume regularity for $A,B,C$. Use the same fixed horizontal old test as in [the integral principal-part description](../notes/2026-12-13-the-exact-denominator-of-a-bounded-horizontal-cm-principal-part-in-a-cyclic-integral-hecke-quotient.md) with all the chosen horizontal subgroups. At a first-power squarefree level this is still a bounded number of simple principal parts; the choices of subgroups are canonical over the fixed old field. Let $c(S)$ denote the minimum truncated valuation of this one functional on $L_S$, equal to $a$ if the functional vanishes. Its class in the Serre dual modulo the transposed relations, localized at the dual residual system, has additive order $p^{a-c(S)}$. This follows from the perfect pairing over $R$ and (2). 

For each $J\subseteq S$ take the cubic-marked downward table $T_J$ with the compatible reversal translate $T'_J$ of [the bare linear identity](../notes/2026-12-13-a-linear-identity-in-characteristic-zero-between-the-bare-horizontal-artin-theta-values-and-the-downward-brandt-table.md). Then
$$
            c(S)=\min_{J\subseteq S}\nu_a
                      \left([\prod_{i\in J} X_i]T'_J\right).             \tag{4}
$$
In fact each $D_J^S$ gives its own indicated valuation. For $S=J$ apply all $1-V_{q_i}$ once more, going to exponent two. By $U_{q_i}=1$ this removes every index divisible by the corresponding prime, giving the coefficient of $\prod X_i$ in the bare theta series. The horizontal value is multiplied by the product of the original $1-u_i$ with $u_i$ an oriented arithmetic root of $B$ divided by $q_i$, units of deletion by regularity. Indeed each quotient changes the fixed old torus variable by its finite CM action and carries all other subgroups to the corresponding canonical subgroups. This is the same computation as for a single prime. In the bare comparison every lower-face correction contains at least one norm element on a missing variable. Its linear coefficient $\binom n2$ vanishes modulo $n$, and the prefactor $(q_i-1)/n$ is integral. The remaining multipliers are units. For the additional primes of $S\setminus J$ the first degeneracies $1-V_{q_i}$ simply contribute more unit factors. The empty period is zero. This proves (4).

To extract a sharp minimum, restrict to the [class-two involution primes and elementary-length prescription](../notes/2026-12-13-all-elementary-lengths-from-squarefree-mixed-moments-with-every-single-axis-obstruction-zero.md) at depth $a$, with mutual splitting as in (1). These primes have scalar cubic action and are regular for all three curves. Write $2k=\dim\operatorname{Sel}_p(A/\mathbf Q)$. Use the increasing elementary lengths $e_1,\ldots,e_k$ of that prescription, one per alternating pair, including $1+\operatorname{corank}\Sha(A/\mathbf Q)[p^\infty]/2$ infinities. Put $E_j=\sum_{i\le j}e_i$, $E_0=0$. For $0\le h\le k$,
$$
                        \min_{|S|=2h} c(S)=\min(a,E_{k-h}).             \tag{5}
$$
The upper bound for $h>0$ comes from the full monomial in the prescription, simultaneously on all even prefixes of one list of $2k$ letters. For the lower bound, in the alternating presentation over the square-zero variables all linear matrices can be cleared on these primes, as proved there. Every term involving $d$ moving pairs then has degree at least $2d$, and the remaining constant pairs cost at least $E_{k-d}$. Multiplication by integral units or translations preserves the lower bound through the indicated degree. This also gives $\min(a,E_{k-h})$ as lower bound for every slot of any $(2h+1)$-letter level when $h<k$. The case $h=0$ includes the zero on the old line.

Consequently within this class of squarefree levels the least number of prime factors giving a unit functional is $2k$, and the least giving **any nonzero class at any precision** is $2+\operatorname{corank}\Sha(A/\mathbf Q)[p^\infty]$. In particular the entire primary is finite exactly when two factors suffice. All these assertions concern the simultaneous kernel defined without angular labels, and a single fixed-size CM input on the first-power levels. An independent bound of two for infinitely many study primes is still required.
