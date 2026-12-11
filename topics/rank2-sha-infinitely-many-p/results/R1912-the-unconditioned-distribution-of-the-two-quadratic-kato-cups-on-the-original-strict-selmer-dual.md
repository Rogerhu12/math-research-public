# R1912 — The unconditioned distribution of the two quadratic Kato cups on the original strict Selmer dual

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-unconditioned-distribution-of-the-two-quadratic-kato-cups-on-the-original-strict-selmer-dual.md)。以下保留全部证明正文。

# The unconditioned distribution of the two quadratic Kato cups on the original strict Selmer dual

Let $E:y^2=x^3+225$ and retain the two fixed negative quadratic characters $\chi_i$, their imaginary fields $F_i$, and the genuine rank-zero Kato columns of [the single-site horizontal construction](../notes/2026-12-11-two-imaginary-quadratic-rank-zero-columns-and-genuine-one-place-reflection-rays-for-the-entire-horizontal-modulus.md). Write $K=\mathbf Q(\sqrt{-3})$ and $L=KF_1F_2$. Let $p$ be a sufficiently large good study prime, nonanomalous for the three curves, $b=p^a$, $R=\mathbf Z/b$, $T=E[b]$. All excluded fixed primes can be put into the integer $W$ of that construction.

Take the rational primes $q$ inert in all three quadratic fields and $q\equiv-1\bmod b$. At $q$ let $X_i=z_i\cup\eta_i$ be the two original classes in $H^2(G_{\mathbf Q,S_0\cup\{q\}},T)$, using the twisted Kato class and the unique primitive quadratic ray line. Here $S_0$ consists of infinity, $p$ and the fixed bad and smoothing primes. Use compatible local bases and write $s_i$ for the local value of $X_i$. Put $X=s_2X_1-s_1X_2$. Its zero event is intrinsic: scaling either ray generator scales the crossed difference by the product of the two scaling units, and changing the common local basis scales it by a unit.

Write $Y_a$ for the strictly locally zero subgroup of $H^1(G_{\mathbf Q,S_0},T)$ and $l$ for its unramified evaluation at $q$ in the plus line, identified with $R$. The precise conditional and unconditional probabilities are
$$
 \Pr(X=0\mid l,s_1,s_2)=\frac{1}{|p^t(\ker l)^\vee|},
 \qquad t=\min(a,v_p(s_1),v_p(s_2)),                                  \tag{1}
$$
$$
  P_a=p^{-2a}+(1-p^{-2})
     \sum_{j=0}^{a-1}p^{-2j}
       \underset{l\in\operatorname{Hom}(Y_a,R)}{\operatorname{avg}}
                      \frac1{|p^j(\ker l)^\vee|}.                       \tag{2}
$$
Here the dual is the additive dual and the probabilities are Chebotarev densities relative only to the reflection and congruence conditions. There is no condition on the two readings or on the splitting of unit radicals. Numerical first-order readings in (1) use a mark. Formula (2) gives their invariant average over rational primes.

## The exact strict dual and its short-order elements

The class $X$ lies in the *locally zero* subgroup of $H^2$ for $S=S_0\cup\{q\}$. Global duality identifies the dual of this subgroup with the locally zero subgroup of $H^1(G_{\mathbf Q,S},T)$, using the Weil pairing. Local triviality at $q$ allows descent of its cohomology class to the old ramification set, and its finite local evaluation must then vanish. Thus the precise dual is $Y'=\ker(l:Y_a\to R)$. One uses neither all of $H^2$ nor all of the usual Selmer group here.

For an element $y$ of $Y'$ of order $b'=p^j$ use its class $y'$ with coefficients $T'=E[b']$. The lift at this smaller order is unique at the old strict group. Indeed $E[p](\mathbf Q)=0$, and at the old finite and study places there is no local $p$-torsion. The finite coefficient exact sequences identify $Y_a[b']$ with $Y_j$ by inclusion. At the real place the positive-degree local groups vanish. At the newly added prime $q$ the local $H^0$ need not vanish. The smaller-order assertion still holds on the finite local evaluation: the action of $g=\operatorname{Fr}_q$ has $g^2=1$ modulo $b$, and the unramified quotients at $b'$ and $b$ are the compatible plus lines. The inclusion of $T'$ sends the smaller plus line injectively into the larger one. Hence $l(y)=0$ also gives zero localization of $y'$ at $q$. The identity $e_b(P,\iota Q)=e_{b'}(P\bmod b',Q)$ for $Q\in T'$ gives the correct smaller-order root-of-unity target.

## Old local primitives with zero valuation

For each $i$ and each such smaller-order strict class, take a continuous primitive
$$
                 d h_{i,y'}=z_i\bmod b'\ \cup_e\ y',
        \qquad h_{i,y'}\in C^1(G_{\mathbf Q,S_0},\mu_{b'}(\chi_i)).
$$
The right side is locally zero. The locally zero $H^2$ of this coefficient over $\mathbf Q$ injects into the corresponding group over $F_i$ by quadratic restriction. Over $F_i$ the Kummer sequence and the Brauer local-global injection put that group in a quotient of the $S_{0,F_i}$-class group modulo $b'$, which vanishes. Thus the primitive exists on the old ramification set.

At each old or study place choose $g_{v,y'}$ with $d g_{v,y'}=y'|_v$. The local cochain $h_{i,y'}+z_i\cup_e g_{v,y'}$ is closed by the cochain differential rule. On restricting to $F_i$ its Kummer valuation at every place over $S_0$ is defined modulo $b'$. One may normalize the global primitive so that **all these valuations are zero simultaneously**. The valuation map from the $S_{0,F_i}$-units to the free divisor module at these finite places has cokernel killed by the fixed class number. It is therefore onto modulo $b'$, also in the sign projector of $\chi_i$. At an unsplit place the valuation of a sign class already vanishes. Add the correcting sign-projected Kummer cocycle by quadratic descent. The remaining ordinary-unit ambiguity of this sign is zero modulo $b'$, since $F_i$ is imaginary quadratic. In more detail an $S$-unit with valuations multiples of $b'$ is an ordinary unit times a $b'$th power when the class number is prime to $b'$. At infinity there is no $p$-primary correction. This normalization can be made for each of a finite set of cyclic generators. No compatible arbitrary choice of primitives across different generators or exponents is needed for duality.

The ray character $\eta_i$ is unramified at every old and study place. Its local pairing with a Kummer unit is zero. This proves that the normalized old and study terms vanish even when the ray character itself is nonzero unramified at a split study place.

At $q$ the two quadratic characters agree and the two normalized tame characters give the same local class: the unramified $H^1$ of their sign coefficient is zero since $g$ acts by $-1$. Suppose $t<a$ and choose $u_i\in R$ such that $s_i=p^t u_i$. The two cups with coefficients $u_2,-u_1$ still have equal local values before subtraction because $u_2s_1-u_1s_2=0$ in $R$. Put $X'=u_2X_1-u_1X_2$, so $X=p^t X'$. On evaluating on $y'$ the compact local formula is, up to the common sign, the sum of the local invariants of $(h_{i,y'}+z_i\cup_e g_{v,y'})\cup\eta_i$ with coefficients $u_2,-u_1$. This follows from associativity of the compact cup product and $d h_{i,y'}=z_i\cup_e y'$; exchanging the two degree-one factors introduces the same sign in both terms. Only $q$ remains after the normalization just proved. Restrict there to the unramified quadratic field. The value on the square Frobenius of each unramified primitive is its finite coordinate paired with the normalized tame generator. Restriction multiplies the local invariant by $2$. The terms involving $g_{q,y'}$ cancel, since the finite readings of $u_2z_1-u_1z_2$ at this place vanish in the common local twist. In compatible bases the remaining reading is therefore
$$
        \pm\big(u_2 h_{1,y'}(\gamma^2)-u_1 h_{2,y'}(\gamma^2)\big)/2
                                                                            \tag{3}
$$
in the additive copy of $\mu_{b'}$, with $\gamma$ the marked rational Frobenius. A simultaneous change of normalization of the tame generator only multiplies (3) by a unit.

## First-order independence and the central variation

Over $L(E[b])$ the two distinct sign characters of $\operatorname{Gal}(L/K)$ separate the two Kato translations from one another and from the old $Y_a$ translations. Each column gives the full $T$ as in the single-site construction, by reduction and Nakayama. For the old module, the full finite-order evaluation from [the strict dual calculation](../notes/2026-12-11-the-fixed-strict-selmer-dual-detected-by-differences-of-the-two-cubic-robert-cups.md) applies after this prime-to-$p$ base change over $K(E[b])$. To recall its duality argument, CM scalar closure on the translations identifies the annihilator of their image with the cohomology classes that restrict to zero on the division field. The central Cartan scalar $2$ and prime-to-$p$ descent give zero annihilator. Finite duality over $\mathcal O_K/p^a$ then gives the whole dual. Over $K$ the old group is the $\mathcal O_K/p^a$ span of its rational strict part: it splits as $Y_a\oplus\sqrt{-3}\,Y_a$ by the two conjugation projectors. Hence any additive prescription on $Y_a$ extends on this span. Enlarging the original fixed old set by the twist conductors leaves this argument intact, since at those newly included good places the local $p$-torsion vanishes for all sufficiently large $p$.

Fix the joint marking of $\gamma$ as complex conjugation on $L(E[b])$. Every reflection with the stated cyclotomic determinant has such a marking: the two CM axes, or the unramified quadratic coefficient line, satisfy Hilbert 90 for the norm-one ratio. An arbitrary first-order translation multiplying $\gamma$ changes its square evaluations by $v+cv$ on $Y_a$ and $v-cv$ on each twist. Division by $2$ converts each square reading to the rational unramified coordinate. This proves that $l$ is uniform on its whole additive dual and $s_1,s_2$ are independent uniform scalars in $R$, also independent of $l$.

Fix these first-order data. If $t<a$, at least one of the coefficients $u_2,-u_1$ is a unit. Choose a translation $d$ in that single twist column, trivial on the other column and the strict group, such that after multiplication by its coefficient the reading is a fixed primitive vector $B^-$ of the minus line. Choose another translation $v$, trivial on both twist columns, with arbitrary readings on the strict group. The commutator $w=[d,v]$ fixes the entire first-order extension. Applied to each $h_{i,y'}$, the commutator formula from its defining differential gives the alternating Weil product of the two first-order readings. For the weighted sum in (3) the change at $w$ is exactly $\pm e_{b'}(B^-\bmod b',v(y'))$. In the square of $w\gamma$ the second contribution comes from $\gamma w\gamma^{-1}$. It is equal to the first: the output coefficient $\mu_{b'}(\chi_i)$ has action $(-1)(-1)=1$ at $\gamma$, and $w$ has zero first-order readings, so the affine cross terms vanish. The factor $2$ cancels the denominator in (3).

To realize an arbitrary functional on $Y'$, first extend it to $Y_a$ by finite additive duality (equivalently, extend a character with values in $\mathbf Q_p/\mathbf Z_p$ and use the exponent $b$). Assign $v$ this functional times a plus-line vector Weil-dual to $B^-$. For an element of order $b'$ the assigned value lies in the subgroup killed by $b'$ and gives exactly the preceding $b'$-level reading; it is not necessary to choose distinct $v$ at distinct depths. Thus every functional is realized by one commutator translation on the fixed first-order fiber. All the groups can be taken in a finite Galois quotient by using finitely many generators and primitives; their cochain differential gives the usual upper triangular group law. Translation permutes the fiber, proving uniformity of $X'$ on $(Y')^\vee$. Hence $X=p^tX'$ is uniform on its stated subgroup. At $t=a$ it is identically zero. This proves (1). The counts of the independent pair of scalars give mass $(1-p^{-2})p^{-2j}$ at $t=j<a$ and $p^{-2a}$ at $t=a$, proving (2). Zero is invariant under all choices of conjugate marks. Counting conjugate elements in the finite Galois quotient consequently gives the stated prime densities with no choice of a preferred prime above each $q$.

## The entire first layer and all-depth consequences

Writing $r=\dim_{\mathbf F_p}Y_1$, one obtains
$$
 P_1=p^{-2}+(1-p^{-2})\frac{1+(p^r-1)p}{p^{2r}}.                       \tag{4}
$$
The term $p^{-2}$ comes from simultaneous vanishing of both actual readings. It cannot be discarded in the unconditional reflection population.

Let $s=1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. The old strict group at infinite depth has the form $(\mathbf Q_p/\mathbf Z_p)^s\oplus C$ with $C$ finite, as in the original reflection calculation. If the usual primary group is finite, the $t=0$ term of (2) alone has positive lower limit by the one-column strict-dual average there. If the usual primary group is infinite, its corank is even by the rational parity result for the original even-sign curve, hence $s\ge3$. For every $l$ its kernel on the free $R^s$ inside $Y_a$ contains a free direct summand of that free module of rank $s-1$. Dualizing restriction onto this subgroup yields
$$
 |p^j(\ker l)^\vee|\ge p^{(s-1)(a-j)} .
$$
It follows that $P_1<2/p^2$ in the infinite case and
$$
 p^{-2a}\ \le\ P_a\ \le\big(1+a(1-p^{-2})\big)p^{-2a}.
$$
For $s>3$ the factor on the right improves to $1+(1-p^{-2})/(p^{s-3}-1)$ by summing the geometric series. These bounds concern the actual locally zero class of the crossed cups on the full reflection population at each fixed study prime. An estimate uniform in moving study factors of one horizontal integer, or an independent positive lower bound for their zero events, is still needed to infer infinitely many finite usual primary groups.