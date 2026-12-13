# R3023 — The fixed weight-two system at every squarefree conductor and the exact new-prime residue of an entire old angular moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-fixed-weight-two-system-at-every-squarefree-conductor-and-the-exact-new-prime-residue-of-an-entire-old-angular-moment.md)。以下保留全部证明正文。

# The fixed weight-two system at every squarefree conductor and the exact new-prime residue of an entire old angular moment

Keep the original undepleted weight-one Artin and Eisenstein tables on $B,C$, with the same compatible real origins as in [the one-prime fixed-slope theorem](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md). For a nonempty set $S$ of distinct good split primes put $d_S=\prod_{v\in S}v$ and use the complete ring class group
$$
                   D_S=\left(\prod_{v\in S}\mathbf F_v^\times\right)/
                                           \mu_3^{\rm diag}.
$$
Each prime is given a fixed split orientation. Write $b_i^S,c_i^S$ for the first-edge tables, with weight-one Hecke normalization at every new prime. For a fixed $\alpha\in\mathcal O_K\setminus\{0\}$ prime to the conductors let $t_S(\alpha)$ be the image of $\alpha/\bar\alpha$ and put
$$
                T_S(\alpha)=d_S\sum_{i\in D_S}
                     b_i^S c^S_{i+t_S(\alpha)}.
$$
We set $T_\varnothing(\alpha)=0$. At each good split $v=\mathfrak v\bar{\mathfrak v}$ put
$$
 h_v=\frac{\psi_B(\mathfrak v)\psi_C(\mathfrak v)
             +\psi_B(\bar{\mathfrak v})\psi_C(\bar{\mathfrak v})}{v}.
$$
It is a rational number of complex absolute value at most two, and $v h_v$ is a unit at $v$. Indeed the two numerator terms are conjugate and the two CM characters have the same Lie type; at either prime above $v$ one term has valuation two and the other zero.

For the fixed $\alpha$ there is one weight-two spectrum with coefficients $k_\nu$, independent of $S$, such that
$$
                  T_S(\alpha)=
               \sum_\nu k_\nu\prod_{v\in S}\big(a_v(f_\nu)-h_v\big),
             \qquad \sum_\nu k_\nu=0 .                                  \tag{1}
$$
This gives an exact characteristic-zero identity on every squarefree support with the diagonal unit marking. For a fresh split $q$, if the prior value is nonzero and a $q$-unit at both embeddings, then outside the fixed and previous denominators the new value has valuation $-1$ at both places over $q$. In general at each such place one has the exact residue
$$
                      qT_{S\cup\{q\}}(\alpha)
                         \equiv -(q h_q)T_S(\alpha)\pmod{\mathfrak q}.    \tag{2}
$$
Thus a nonzero prior value survives at every sufficiently large new prime. This applies inductively on arbitrarily long supports. Below the prior value is also allowed to be the **complete original rational first moment** at any fixed old conductor.

## A common diagonal marking and the two horizontal lines

The [two-prime marked calculation](../notes/2026-12-13-simultaneous-unit-pairs-at-prescribed-positions-in-the-full-two-conductor-sum-with-its-exact-conditional-primary-law.md) uses the same old isogeny simultaneously at its two primes and gives the congruence $-4$ at an involution prime. We retain this marking for all $S$. For every tuple of descending lines on the first base, the compatible lines on the second base at slope $t_S(\alpha)$ are the images under the same map $u\alpha$ followed by the fixed real CM identification, with the same $u\in\mu_6/\{\pm1\}$ at every place. There are three choices in total, since the quotient is by the diagonal subgroup. The sextic twisting discrepancy between the two CM bases also has one common diagonal unit ratio and hence disappears. The old weighted divisors expand into the same fixed list of products of two weight-one sections and CM evaluations as in the one-prime proof. With all new primes unmarked, this list is still counted three times in accordance with the kernel at nonempty support. Its total value is zero, since the old Artin toric value vanishes and the two empty old sums factor. This explains the empty value in (1).

At each new $v$ the product of the two weight-one Hecke denominators, times the compensating $v$ in the correlation, leaves $1/v$, the weight-two Hecke normalization. Summing over all lines at a subset of places thus applies the corresponding commuting weight-two Hecke operators at fixed old level. Restricting to descending lines removes the two horizontal CM ideals. We record how a horizontal ideal acts if lines at any number of other primes are already present. Translate the old toric sum by that ideal before making the other coprime isogenies. On each of the old weight-one tests the scalar, with transported differential, is respectively $\psi_B(\mathfrak v)$ or $\psi_C(\mathfrak v)$; replacing $\mathfrak v$ by its conjugate conjugates the scalars. This is exactly the horizontal ideal action in [the missing-character operators](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md). Equivalently it follows by a change of ideal variable in the old torus sum, including its finite character and the type-one differential factor. At the other new primes the same ideal translates both direction arrays by the same remaining ring class label. Their possible sextic twist difference is a diagonal unit; the simultaneous translation changes no difference class in the correlation. The fixed old slope commutes with this CM ideal. The two removed contributions therefore multiply the remaining correlation by $h_v$. The argument applies as well when some of the remaining places have all lines allowed, by quotient commutation before summing.

Expand the restrictions to descending lines by inclusion and exclusion, or equivalently expand every new all-line sum into its horizontal and descending parts. The full all-line term for a subset $U$ has weight-two value $\sum_\nu k_\nu\prod_{u\in U}a_u(f_\nu)$ by the common old eigenform decomposition. Each omitted horizontal prime contributes its scalar $h_v$ independently of the other choices. This proves (1) including $\sum k_\nu=0$. For a new $q$ rewrite it as
$$
 T_{S\cup\{q\}}(\alpha)=
       \sum_\nu k_\nu\prod_{v\in S}(a_v(f_\nu)-h_v)a_q(f_\nu)
                       -h_q T_S(\alpha).                                \tag{3}
$$
At $q$ outside all prior primes and fixed denominators the first term is integral, by integrality of the good eigenvalues. This proves (2). With fixed $S$ the first term is $O_{S,\alpha}(\sqrt q)$ at infinity.

## The full old first moment as an isolated conductor residue

Fix a good split prime $r$. Choose one lift $\alpha_x\in\mathcal O_K$ prime to $r$ of each complete angular class $x\in D_r$, by split Chinese remaindering. These lifts are fixed before any comparison prime is chosen. Let $w_x\in K$ be arbitrary fixed weights and write
$$
           J=\sum_x w_x T_{\{r\}}(\alpha_x),\qquad
           J(q)=\sum_x w_x T_{\{r,q\}}(\alpha_x).
$$
This sums **every** original $r$ label. At the comparison prime it uses its marked lift $t_q(\alpha_x)$. One may also use sums and differences of finitely many such fixed lifts per label. In particular take the signed integer-index weights and the factor $d\gamma/n$ of [the complete rational denominator test](../notes/2026-12-13-one-rational-mixed-trace-with-no-conductor-denominator-and-the-exact-linear-index-of-every-regular-order-prime.md). To use its prime-to-six quotient, pull these weights back to $D_r$, since summing the full correlation over the projection kernel gives the corresponding quotient correlation. This choice gives precisely its original $J_r$. For any such weights there is a fixed finite cuspidal weight-two Hecke trace $A_r(q)$ with
$$
                      J(q)=A_r(q)-h_qJ.                                  \tag{4}
$$
For $q$ outside fixed denominators, $qJ(q)\equiv-(q h_q)J\bmod\mathfrak q$. This congruence holds for each place above $q$. When $J$ is the rational test and is nonzero, $J(q)$ has an actual pole of exact order one at every sufficiently large split $q$ at both places. If the rational test equals zero then $J(q)$ is integral there. In (4) changing the lifts with the same old weights changes only the fixed holomorphic weight-two trace; the entire polar term is independent of every such choice. For several fresh primes the same argument applied to (1) shows that the coefficient of their full horizontal product is $(-1)^{|U|}J$ in the expansion by the fresh Hecke eigenvalues. Successive reduction as in (2) recovers the prior value at each step. A moving conductor pole in (4) tests the old characteristic-zero value, which may be a nonzero integer even when its denominator at a chosen order prime is trivial.

There is also an exact order-prime comparison of two regular marked evaluations. Fix the old weighted sum and a large $p$ avoiding its fixed spectral denominators for now. Suppose a split auxiliary Frobenius $g$ has cyclotomic multiplier one modulo $p^b$, has no eigenvalue $\pm1$ on $A,B,C$ modulo $p$, and gives a unit horizontal scalar $h(g)$ on $B,C$. Here at $g\in G_K$, $h(g)$ is the sum of the products of the two Lie characters and of their two conjugates, divided by the common cyclotomic multiplier. Suppose also the joint Tate image of the required modular Jacobians and these curves contains $-I$ over the fixed old field. Choose comparison primes $q_+,q_-$ with respective images $g,-g$ to precision $p^b$ and the same fixed old restriction. The angular labels of a finite set of old slopes may be fixed equally in both cases whenever the Kummer prescriptions are compatible, as in [the common homothety comparison](../notes/2026-12-13-a-single-true-mixed-cm-slope-is-a-unit-at-positive-density-study-primes-with-arbitrary-prescribed-angular-labels-and-depth.md). The holomorphic traces in (4) are opposite while the product defining $h$ is unchanged. Consequently
$$
                       J(q_+)+J(q_-)\equiv -2h(g)J\pmod{p^b}.           \tag{5}
$$
If the rational weights or spectral constants have $p$-denominator of order at most $c$, the same statement with modulus $p^b$ results by choosing both residual images to precision $p^{b+c}$, interpreted in the common fractional lattice. This recovers the entire old moment, with its denominator, in two regular sections; it does not identify an individual section with the full projection in the new conductor.

For existence on a positive-density family of study primes for fixed data, start from any good split witness $q_0$ outside the levels, and normalize its Frobenius by a common scalar $q_0^{-1/2}$ on the joint Tate representation as in the common homothety comparison. Choose $p$ splitting in the fixed field giving the required root of $q_0$ and also the required fixed-order root of $-1$ to put $-I$ in the image over the old field. The nonregularity exclusions are finite by $a_{q_0}(W)^2\ne4q_0$. The horizontal numerator at $q_0$ is nonzero and so is a unit outside a finite set; its normalized value is unchanged by the common scalar. The two Frobenius classes then each have positive density at every prescribed precision. The argument controls the genuine common-level Hecke contribution and the polar term separately. It leaves open whether $J_r$ has a denominator at infinitely many distinct regular order primes as $r$ varies.
