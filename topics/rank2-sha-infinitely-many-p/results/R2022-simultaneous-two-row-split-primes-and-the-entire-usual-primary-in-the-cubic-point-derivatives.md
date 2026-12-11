# R2022 — Simultaneous two-row split primes and the entire usual primary in the cubic point derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-two-row-split-primes-and-the-entire-usual-primary-in-the-cubic-point-derivatives.md)。以下保留全部证明正文。

# Simultaneous two-row split primes and the entire usual primary in the cubic point derivatives

Use $A:y^2=x^3+225,\ B:y^2=x^3+2025,\ C:y^2=x^3+25$ and $K=\mathbf Q(\sqrt{-3})$. Keep the fixed exclusions of [R2016](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md) and [R2017](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md). The study prime $p$ can be inert or split in $K$. Let $h\ge1,\ H=\mathbf Z/p^h,\ \mathcal R=\mathcal O_K\otimes\mathbf Z_p$, and write
$$
  \mathcal S_h=\operatorname{Sel}_{p^h}(A/\mathbf Q),\qquad
     d=\dim_{\mathbf F_p}\mathcal S_1,\qquad
  1\le b_1\le\cdots\le b_d\le h
$$
for the corresponding cyclic lengths at depth $h$. As in [R1934](../notes/2026-12-11-the-full-primary-profile-on-one-block-and-the-exact-point-determinant-at-every-pair.md), $d$ is even and the lengths occur in equal pairs. The rank is two, the usual Selmer corank is even by the Dokchitser–Dokchitser parity theorem, and the finite quotient of the usual primary by its divisible subgroup is paired by Cassels–Tate. Set
$$
                c_j=\min\biggl(h,\sum_{i=1}^{d-j} b_i\biggr)
                               \qquad(0\le j\le d).
$$

Use finite sets $S$ of rational split primes with these requirements.
* At each $s\in S$, $\mathrm{Fr}_{\mathfrak s}$ fixes $A[p^h]$, the cubic multiplier $\delta_s$ of R2016 is nontrivial, and $v_p(s-1)=h$.
* For different $s,t\in S$ each of the two prime ideals above $s$ splits in both single-ideal ray $p$-extensions for $t$, and conversely.

There is no splitting requirement between the conjugate primes above the **same** $s$. Nor is there a Mordell–Weil determinant requirement on any one prime.

For chosen generators $\sigma_s$ of the ring class factors $G_s$, put $T_s=\sigma_s-1$. Use the full quotient $\Theta_S$ of R2016 in the free companion module. Let
$$
     T_S=\prod_{s\in S}T_s,\qquad m(S)=[T_S]\Theta_S\bmod p^h,\qquad
                  w(S)=v_{p,h}(m(S)\overline{m(S)}),
$$
where the bar conjugates the CM coefficients and $v_{p,h}$ is the valuation truncated at $h$. All group factors have order $p^h$, so coefficients through degree two separately in each variable exist modulo $p^h$.

**Theorem.** At every such set of $k$ primes with $1\le k\le d/2$,
$$
                                 w(S)\ge c_{2k}.                  \tag{1}
$$
There exists one ordered block of $d/2$ primes, avoiding any prescribed finite set, attaining equality at **every prefix** $S_k$ of length $k$. Each first coefficient here reads a complete mixed point derivative. More precisely, on the original $B$ point $U_S$ of R2016 one has
$$
 \left(\prod_{s\in S}\sum_{a=0}^{p^h-1}a\,\sigma_s^a\right) U_S
       \equiv (-1)^k m(S)\prod_{s\in S}(a_s(A)+1)\,Q\pmod{p^h} ,   \tag{2}
$$
where $Q=(-9,36)$ and the right side is restricted from $K$. The same point is obtained modulo $p^h$ by taking the full order-$(s-1)$ derivatives of the corresponding old sum divided by six. In particular for each $p$ the least number of such split letters giving a nonzero original $B$ derivative modulo $p$ is $d/2$.

## 1. Prescribing two residual rows at every letter

At a split letter we may prescribe the finite Frobenius values of an $\mathbf F_p$-basis of $\mathcal S_1$ arbitrarily in the two-dimensional space $A[p]$ at a chosen $\mathfrak s$. This is possible successively while imposing all the displayed requirements.

To prove this, for each prime ideal $\mathfrak t$ of the earlier letters choose a generator $z_{\mathfrak t}$, including both conjugate primes. Write $W$ for the compositum of their ray $p$-extensions. Put
$$
   F_0=K(A[p^{h+1}],\sqrt[3]{3},W),\qquad
   M=K(\mu_{p^h},z_{\mathfrak t}^{1/p^h}:\mathfrak t\text{ earlier}),\qquad
   F=F_0 M .
$$
Take conjugate generators for conjugate ideals, so the fields are Galois over $\mathbf Q$. The field $F_0$ is abelian over $K$. Each earlier ray factor ramifies totally at its own prime and is unramified at all others. The inertia subgroups generate their full product and the division and cubic fields are unramified at these primes. Thus $W$ is disjoint over $K$ from the division and cubic compositum. By the principal-ideal argument in R2017 prescribe a nontrivial cubic action and triviality on $W$, with the action on $A[p^{h+1}]$ given by the rational scalar $1+p^h$. Its determinant is $1+2p^h\bmod p^{h+1}$.

The Kummer kernel over $K(\mu_{p^h})$ in $M$ is acted upon by the cyclotomic character. Its entire group lies in the commutator subgroup over $K$, using an element of cyclotomic exponent two. Hence $F_0\cap M=K(\mu_{p^h})$. The preceding prescription can therefore be joined to the identity on $M$. At a prime realizing it the earlier ideals have generators that are $p^h$-th powers modulo both new primes, and $v_p(s-1)=h$. This gives the reverse splitting requirement. The condition on $W$ gives the forward one.

Restriction of the rational residual classes to $G_F$ is injective. First restrict to $K$ and then to $F_0$, using degree two and the abelian central scalar two on $A[p]$. To pass further to $F$, any lost homomorphism would factor through $\operatorname{Gal}(F/F_0)$. Conjugation by a lift of that scalar is the fourth power on this Kummer group and multiplication by two on $A[p]$, which forbids such a nonzero equivariant homomorphism. As in [R1996, Sections 6–7](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md), absolute irreducibility over $\mathbf Q$ then gives the full joint translation space. Adjusting the lift on the Kummer fields of the classes gives any prescribed two rows. Chebotarev in the resulting finite Galois quotient gives the required new letter.

## 2. The two sets of axes

Write $G_S=\prod G_s$ and $N_s=\sum_{g\in G_s}g$. The projections in (2) of R2016 at these letters simplify to multiplication by
$$
                            \frac{a_s(C)+1}{a_s(A)+1}.
$$
Indeed $\rho_s=1$ on the lower quotient. The numerator is zero modulo $p^h$ and the denominator is a unit by the assumed Frobenius and cubic multiplier. Thus $\Theta_S$ modulo $p^h$ has zero projection omitting any variable, and is divisible by $T_S$. This gives (2) since the derivative at $s$ times $T_s$ is $p^h-N_s$, and the full norm of $U'_S$ is the displayed product times $Q$. Grouping the full exponents modulo $p^h$ proves the assertion for the unshortened derivatives. The coefficient $m(S)$ and the mixed point derivative detect one another since $Q,\sqrt{-3}\,Q$ are independent modulo $p$ and there is no ring class $p$-torsion. The conjugation argument of Section 1 of R2017 works simultaneously on every line. The old map is unchanged, each conjugate line is obtained by an auxiliary torus translation, and the norm of $U'_S$ is a nonzero rational multiple of $Q$. Hence
$$
                       (-1)^k\overline{m(S)}=b\,m(S)
$$
with the fixed CM unit $b$ of that argument, using the zero lower projections. This identifies the two truncated valuations when $p$ splits.

Take the integral Robert arrays $Z_A^-,Z_C^-$ of R2017 now for the product of all $2k$ prime ideals projected to the product of the ring class quotients. Their coefficients are integral over one CM completion at $p$, with a common unramified extension allowed. At a character nontrivial at every split letter, the same comparison as Section 2 of R2017 applies by (3) of R2016. Both primes of every letter ramify in this character. The smoothing, old and study factors are the same units, with Artin labels now read in the product. The augmentation of $Z_C^-$ remains a unit, since both deleted Euler factors at every $s$ are units. Hence on these characters
$$
           \Theta_S\Theta_S^\dagger=\mathcal U\,Z_A^-/Z_C^-       \tag{3}
$$
for a group ring unit $\mathcal U$, with the consistent orientation. Only full support is used here.

Apply $\prod_s(1-N_s/p^h)$ in characteristic zero. Equality (3) now holds at every character after this projection of both sides. Every nonempty correction on either side is integral and zero modulo $p^h$. In fact the projection forgetting any subset $J$ of variables in the left product multiplies the lower product by the product of the squared norm ratios displayed above, divisible by $p^{2h|J|}$. On the right the omitted prime ideals in $Z_A^-$ contribute two Euler factors per omitted letter, each divisible by $p^h$ because their Frobenius in every remaining ray field is trivial. All other factors project to units. Norm insertion divides by just $p^{h|J|}$. This proves (3) modulo $p^h$ in the **whole** group ring. It does not assert integral equality at omitted-character positions before reduction.

The left side in (3) modulo $p^h$ is divisible by $T_S^2$, hence so is $Z_A^-$. Taking the coefficient at $T_S^2$ gives
$$
                        w(S)=v_{p,h}([T_S^2]Z_A^-).              \tag{4}
$$
Only the unit augmentation affects that coefficient, by the vanishing of the cyclic relations through degree two in each variable.

## 3. Control of all lower terms

On the full $2k$ independent ray groups let $I$ be any subset of the prime ideals. Use (6) of R2017, the corrected Robert system and the study functional there. The study evaluation at $I$ has valuation at least $c_{|I|}$. To see this, the usual group over $K$ on the chosen CM component is the scalar extension of $\mathcal S_h$. Its strict kernel at $I$ lies in the modified group. The finite coordinates have one free target row per ideal over the coefficient ring. The image has length at most the sum of the $|I|$ largest cyclic lengths. Indeed on every $p^{j-1}/p^j$ layer of the image its dimension is bounded by both $|I|$ and the number of $b_i\ge j$, by the elementary divisor theorem. Summing proves the bound. This works also for non-conjugation-stable $I$.

The same lower bound holds for the raw study evaluations, by triangularity of the correction formula of [Burns–Sakamoto–Sano, *On the theory of higher rank Euler, Kolyvagin and Stark systems, II* (2018 preprint), §6.3 and Theorem 6.12](https://arxiv.org/pdf/1805.08448) as used in Section 4 of R2017. More precisely the raw full evaluation agrees with the corrected one up to generator units modulo $p^{c_{2k-1}}$. All proper subsets have at least this valuation.

To pass to (4), for every letter substitute $X_s=T_s,\ Y_s=(1+T_s)^{-1}-1$ in the two full ray variables. A contribution using a pure axis at $s$ takes the coefficient at $X_s^2$, or those at $Y_s,Y_s^2$, after setting the other variable to zero. The norm omitting that other prime ideal introduces an Euler multiplier with zero constant term modulo $p^h$ and depending only on the remaining variable of this same letter. Here the splitting between distinct letters is essential. The corresponding remaining variable therefore needs degree at most one in the lower array. A degree-zero term there is zero modulo $p^h$, by omitting also the remaining ideal of this letter. Its Frobenius at every other letter is trivial and its own Euler multiplier vanishes. For multiple pure axes apply this calculation simultaneously, since the multipliers have disjoint variables. All surviving pure-axis contributions are multiples of raw evaluations on proper subsets, so they vanish modulo $p^{c_{2k-1}}$. The term using $X_sY_s$ everywhere contributes $(-1)^k$ times the raw full evaluation.

The corrected evaluation has valuation equal to the truncated length of the group with transverse conditions at all $2k$ prime ideals. Equivalently this is the rational modified group $\mathcal S_h(S)$, with a two-dimensional transverse summand at each rational $s$, computed over $H$. In fact the two ray fields at a given letter are conjugate. Conjugation and CM scalar extension identify the full modified group over $K$ with the scalar extension of its rational invariants, as for the usual group. The rational place is identified with either of the split completions after the choice of $\mathfrak s$. This proves (1). Moreover if the length of the rational modified group truncated at $h$ equals $c_{2k}$, then equality holds in (1). For $c_{2k}<h$ use $c_{2k-1}>c_{2k}$. For $c_{2k}=h$ the bound suffices.

## 4. Aligning the two rows of each split letter

At a rational $s$ in this construction $A[p^h]$ is locally trivial, so the local cohomology is the sum of the finite and transverse free summands of rank two. The transverse summand uses the single-ideal ray field at $\mathfrak s$. In local coordinates it is the tensor of $A[p^h]$ with the scalar character line from that totally ramified cyclic quotient. The finite summand uses the unramified character line. Both are isotropic for the local Tate pairing by the alternating cup product of scalar characters, and the two are perfectly paired. Use dual coordinate bases and denote the rows by $f,s'$, respectively.

First choose an auxiliary block $U$ of $d/2$ letters with finite residual evaluation an isomorphism on $\mathcal S_1$, using Section 1. As in Sections 1–2 of R1934, the group with transverse conditions at all of $U$ vanishes. At depth one any relaxed class has zero singular projections by global reciprocity against the usual group. The transverse conditions then kill the whole group. At higher depths the subgroup killed by $p$ is zero by pullback to the residual conditions. At the designated places both summands are compatible with the inclusions by the full local ray definition, and elsewhere use the map to local Weil–Châtelet cohomology. There is no global $p$-torsion.

Let $S$ be a second block disjoint from $U$ and use the group relaxed at $U\cup S$, usual elsewhere. Its coordinates $(f_U,s'_S)$ are free by Poitou–Tate for the self-dual zero group with transverse conditions at $U$ and usual conditions elsewhere. The remaining coordinates $(s'_U,f_S)$ are given by an alternating matrix
$$
                         \begin{pmatrix}
                              J & P\\ -P^t & D
                         \end{pmatrix}.                           \tag{5}
$$
Indeed the two local summands pair symmetrically with one another and the total sum of local pairings is zero. The kernel of (5) is $\mathcal S_h(S)$, and $\ker J=\mathcal S_h$, independently of $S$, as is seen by setting $s'_S=0$. These are precisely the graph and kernel arguments of R1934 with two coordinates per new rational place.

Change bases on the $U$ coordinates in dual pairs, bringing $J$ to its alternating Smith form with entries in increasing order of valuation. This uses ordinary congruence operations over $H$: pivot at an off-diagonal entry of smallest valuation, which divides every entry, clear its cross terms by adding multiples of the two pivot vectors and continue. A zero remainder can be grouped in zero pairs. The Smith valuations are $b_1,\ldots,b_d$ since $J$ has size $d$ and kernel $\mathcal S_h$. In particular $J=0\bmod p$. The reduction of the $U$-relaxed module is parametrized by $f_U$ at depth one and is exactly $\mathcal S_1$. The reduction map onto it from depth $h$ is surjective, since all $f_U$-coordinates lift in the free module relaxed at $U$. Consequently $-P^t\bmod p$ reads precisely the chosen residual finite evaluations on this basis of $\mathcal S_1$.

Now use Section 1 to choose the first split letter of $S$ with its two rows picking the last pair of the Smith basis, the next with its two rows picking the penultimate pair, and so on. Each prescription only needs the residual rows. We may use any fixed local coordinates for these prescriptions and dual coordinates for the singular rows. In (5) the first $k$ pairs of columns of $P$ are thereby matched modulo $p$ to the last $2k$ coordinates of $J$ by an invertible signed permutation, and zero on the other coordinates. The matrix for the prefix is obtained by restricting to these pairs, since setting the remaining $s'_S$ coordinates to zero restores the usual conditions there.

Expand its determinant. Each term uses at least $d-2k$ entries of $J$ in distinct rows. Terms using more than this minimum vanish if $c_{2k}=h$, and otherwise have valuation strictly greater than $c_{2k}$, since all $b_i\ge1$. At the minimum, the unique sets of rows and columns of $J$ that can contribute at the least valuation are the first $d-2k$ of each. All other choices have an extra factor of $p$ in a cross minor of $P$, even in case of tied Smith lengths. The corresponding term is the determinant of that leading part of $J$ times the square of a unit cross minor, up to sign. It has exactly the required truncated valuation $c_{2k}$, with empty determinant one. This proves the simultaneous prefix claim by Section 3.

The least $k$ with a unit is $d/2$. As $h$ grows, the least $k$ for which the minima remain bounded is half the usual Selmer corank. The stabilized sums above that threshold recover the finite cyclic lengths in equal pairs by differences. Subtracting the two divisible Mordell–Weil copies recovers the whole usual primary group. This gives one family of complete point derivatives for every study prime. It does not prove that the first-letter minimum stays bounded for infinitely many different study primes.
