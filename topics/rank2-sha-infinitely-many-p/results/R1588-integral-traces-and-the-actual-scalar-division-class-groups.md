# R1588 — Integral traces and the actual scalar division class groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-integral-traces-of-the-original-mordell-weil-points-in-the-prime-89-ring-class-fields.md)。以下保留全部证明正文。

# Integral traces of the original Mordell–Weil points in the prime-89 ring class fields

Let $E/\mathbf Q$ be $y^2=x^3+225$, let $K=\mathbf Q(\sqrt{-3})$, and put $\ell=89$, $O=\mathcal O_K\otimes\mathbf Z_\ell$ and $k=O/\ell$. The two sets of rational primes $\mathcal Q_\pm$ and the basis $P_1,P_2$ in this note are precisely those in [the prime-89 division-field calculation](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md). That calculation uses the [exact certificate at 89](../notes/2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md). In particular $\Sha(E/K)[\ell^\infty]=0$, and the images of the two rational points form an $O$-basis of $E(K)\otimes\mathbf Z_\ell$. Write $w$ for the nonzero row of their localization over $\mathbf Q_\ell$ modulo $\ell$, defined up to a unit of $\mathbf F_\ell$.

Fix $q\in\mathcal Q_\epsilon$ and $\ell^a\mid q-\epsilon$, $a\ge1$. For $0\le b\le a$ let $D_b/K$ be the cyclic degree-$\ell^b$ subextension of the ring class field of conductor $q$. Write $G_b=\operatorname{Gal}(D_b/K)$, $D_0=K$, and use $N$ for the additive trace on elliptic-curve points. Choose complex conjugation $c$ and set $D_b^+=D_b^{\langle c\rangle}$. This last field has degree $\ell^b$ over $\mathbf Q$. All the extensions $D_b/K$ are totally ramified at each place above $q$, unramified elsewhere, and split completely at the old bad primes and at $\ell$.

We obtain for **both** signs and all levels
$$
                 \Sha(E/D_b)[89^\infty]
                     =\Sha(E/D_b^+)[89^\infty]=0.                 \tag{1}
$$
For inert $q$ the integral trace subgroup on the original two rational generators has the explicit description
$$
 \operatorname{Tr}_{D_a^+/\mathbf Q} E(D_a^+)
    =\{P\in E(\mathbf Q):[(q+1)/\ell^a]\bar P=0
                                  \text{ in }E(\mathbf F_q)\}.     \tag{2}
$$
Its quotient in $E(\mathbf Q)$ is cyclic of order $\ell^a$. Every primitive projective row modulo $\ell^a$ on these two generators whose reduction differs from $[w]$ occurs as the row cutting out (2), on a positive-density set of such $q$. We also determine the integral Mordell–Weil representation at $\ell$ and the old Kummer class of a generator of its first faithful constituent.

## The rational representation from the actual tame twists

Put $K_\ell=O[1/\ell]$. The rational $K_\ell[G_b]$-representations are
$$
  E(D_b)\otimes_{\mathcal O_K}K_\ell \ \simeq\
  \begin{cases}
      K_\ell^2\ \text{with trivial action}, &q\in\mathcal Q_+,\\
      K_\ell\oplus K_\ell[G_b],             &q\in\mathcal Q_-.
  \end{cases}                                                     \tag{3}
$$
Here and below the action of $\mathcal O_K$ is the original CM action. To verify (3), the faithful quotient at level $j\ge1$ is the CM abelian variety $A_j$ given by the kernel of the relative trace on $\operatorname{Res}_{D_j/K}E$ at the highest step. The trace kernel is connected, as one sees after splitting the restriction of scalars into copies of $E$. The coefficient DVR is $O[\zeta_{\ell^j}]$ with uniformizer $1-\zeta_{\ell^j}$. Its residual Selmer group over $K$ was computed in (5) of the division-field calculation: zero in the split case and a single $k$-line in the inert case. Kummer theory therefore gives an upper bound of zero or one, respectively, for the rank over this coefficient DVR. The same calculation gives zero global $\ell$-power torsion over $D_j$: the prime-to-$\ell$ residual CM Cartan remains nontrivial after an $\ell$-power extension. Hence $A_j(K)$ has no $\ell$-power torsion.

For the lower bound in the inert case we use the nontorsion point in the proof of (2) of the division-field calculation. For a faithful character $\theta$ at level $j$ the weight-two newform $f_\theta=\mathrm{AI}_K^{\mathbf Q}(\psi_{225}\theta)$ has a nontorsion point in its rational modular abelian variety, in the coefficient-field sense of [Burungale–Kobayashi–Ota, Appendix B, Theorem B.3](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/7F847A218FE1F6DBB390CC0279089C34). In fact Theorem B.3(b), p. 1456, supplies a point in the rational Mordell–Weil group itself when the central zero is simple. This puts a nonzero rational Mordell–Weil summand in $\operatorname{Res}_{K/\mathbf Q}A_j$. Indeed its Tate module contains $\mathrm{Ind}_{G_K}^{G_{\mathbf Q}}(\psi_\ell\theta)$ after extending scalars, by the faithful augmentation representation. The entire rational Tate module of the associated $\mathbf Q$-simple modular abelian variety occurs up to isogeny by Galois conjugacy, semisimplicity and the Tate isogeny theorem. Equivalently its nonzero rational homomorphism into the restriction of scalars has finite kernel. Thus $A_j(K)$ has positive rank. The cyclotomic field at $\ell$ is totally ramified over the unramified quadratic $K_\ell$, so the faithful character space for the cyclic group is simple over $K_\ell$, of dimension $\varphi(\ell^j)$. Its multiplicity is exactly one. Taking all $j\le b$ and the two old invariants proves (3).

## Local norms and global cyclic cohomology

For the whole extension $D_a/K$ write
$$
           B_v=E(K_v)/N E(D_{a,w}),\qquad v\mid q.
$$
There is just one $w$ above each such $v$. Reduction and total ramification give
$$
                 B_v=E(k_v)/[\ell^a]E(k_v).                       \tag{4}
$$
The reduction of a norm is an $\ell^a$-multiple. Conversely a point with such reduction is itself an $\ell^a$-multiple over $K_v$, by smooth lifting and invertibility of $\ell$ on the formal group at $q$. Its multiple is the trace of a point already defined over $K_v$. At any good unramified place of residual characteristic different from $\ell$ the norm from a completion is onto: on the reduction the finite-field norm on the connected elliptic curve is onto, and the formal subgroup is uniquely divisible by the relative degree. One direct proof of the finite-field assertion is to lift a given finite-field point $x$ to $y$ over the algebraic closure under $1+F+\cdots+F^{d-1}$. This polynomial in Frobenius is an isogeny since all complex Frobenius roots have absolute value $>1$; then $(F^d-1)y=(F-1)x=0$. The bad and $\ell$-adic places split completely. The infinite places of $K$ are complex. The same arguments hold over every intermediate $D_b$.

In the inert case $\operatorname{Fr}_q^2=[-q]$ on $E_{\mathbf F_{q^2}}$, so the single group (4) is free of rank one over $O/\ell^a$. In the split case write $\alpha,\bar\alpha$ for the Frobenius CM numbers and put
$$
                         t=\min(a,v_\ell(\alpha-1)).
$$
The two valuations agree, since $\ell$ is inert in $K$; the seed condition gives $t\ge1$. At each prime over $q$ the module in (4) is $O/\ell^t$, by the $\ell$-adic Tate module of the good reduction. The two rows of the seed calculation at split $q$ are independent over $k$. At inert $q$ the single row is nonzero. It follows by Nakayama and the original two generators that the simultaneous map
$$
                           E(K)\longrightarrow\bigoplus_{v\mid q} B_v    \tag{5}
$$
is onto for every $a$. In applying Nakayama one can first tensor with $\mathbf Z_\ell$ since the target is a finite $\ell$-group. In particular the original points also surject onto all relative local norm quotients at $q$ for the single steps $D_{b+1}/D_b$. Their residue fields at $q$ have stayed the same.

Here is the global cohomology argument. Let $F'/F$ be either $D_a/K$, or one of the single steps, and suppose $\Sha(E/F)[\ell^\infty]=0$. Write $G=\operatorname{Gal}(F'/F)$ and $M=E(F')$. Then
$$
                                H^1(G,M)=0.                           \tag{6}
$$
Indeed inflation embeds this finite-exponent subgroup in $H^1(F,E)$. At every place its local image annihilates the local norm subgroup for the local Tate pairing for $E$ and its canonical principal polarization; this is the restriction-corestriction identity for the perfect Tate pairing. Away from $q$ the corresponding local quotient is zero as above. At $q$ all the local pairings vanish as well: the sum of the local pairings against each global point is zero by global reciprocity, while (5) realizes every tuple in the finite product of local norm quotients. Hence the inflated class belongs to $\Sha(E/F)[\ell^\infty]$ and is zero. This proves (6).

For a cyclic group the order ratio $\#(M^G/NM)/\#H^1(G,M)$ is the Herbrand quotient. A finite module has quotient one by the cyclic two-term resolution; consequently finite-index changes of lattice and deletion of torsion leave the quotient unchanged. Only the $\ell$-adic rational representation matters here, since both groups are killed by $|G|$. A trivial copy of $O$ contributes $|G|^2$ and a regular copy $O[G]$ contributes one. In view of (3), for $D_a/K$ we obtain
$$
 [E(K):NE(D_a)]=
 \begin{cases}
             \ell^{4a},&q\in\mathcal Q_+,\\
             \ell^{2a},&q\in\mathcal Q_- .
 \end{cases}                                                        \tag{7}
$$
In the inert case the global norm subgroup is therefore exactly the kernel of (5). In the split case it is $[\ell^a]E(K)$: that subgroup is always contained in the norms and has index $\ell^{4a}$ since there is no rational $\ell$-torsion. Formula (4) gives the full defect of the local norm test at split $q$,
$$
 \#\frac{\{P\in E(K): P\text{ is a local norm everywhere}\}}{NE(D_a)}
                  =\ell^{4(a-t)}.                                   \tag{8}
$$
In particular this defect can enter the comparison for the entire extension even though the next single-step test has defect one.

## The full Tate–Shafarevich group at each level

We prove (1) by induction, starting at $F=K$. At $F=D_b$ suppose the $\ell$-primary group is zero and let $F'=D_{b+1}$. Apply (6). For split $q$, the restriction of (3) to $G=\operatorname{Gal}(F'/F)$ is still two trivial $K_\ell$-lines. For inert $q$ it is one trivial line and $\ell^b$ copies of the regular $K_\ell[G]$-module. The Herbrand quotient for the single step gives norm index $\ell^4$ or $\ell^2$, respectively. These are exactly the orders of the product of its relative local norm quotients by (4), now with exponent $\ell$, because $t\ge1$. The map from $E(F)$ onto that product is onto already on $E(K)$. Its induced map on the global norm quotient is thus injective.

For clarity, take $x\in\Sha(E/F')[\ell^\infty]^G$. Its Hochschild–Serre transgression lies in
$$
              H^2(G,E(F'))=E(F)/N E(F').
$$
Its localizations vanish by functoriality since $x$ is locally trivial. The injectivity just proved makes the transgression zero. The inflation-restriction sequence therefore gives a lift $y\in H^1(F,E)$ of $x$. One may keep its $\ell$-primary component, since $H^1(F,E)$ is torsion. Each localization of $y$ belongs to the relative local $H^1$; applying again the local annihilator argument with (5) shows that all are zero. The inductive hypothesis gives $y=0$, and hence $x=0$. If an $\ell$-primary group with action of a finite $\ell$-group is nonzero, its subgroup killed by $\ell$ has a nonzero invariant: take the finite-dimensional module spanned by the orbit of a nonzero vector and use nilpotence of the augmentation ideal over $\mathbf F_\ell$. This proves $\Sha(E/F')[\ell^\infty]=0$ without any prior finiteness assumption on that group. Restriction from $D_b^+$ to $D_b$ is injective on $\ell$-primary classes because the relative degree is two. This gives both assertions of (1).

## Rational traces, an integral orbit basis and the faithful Kummer class

Assume $q$ inert. For a rational $P$ the condition $\bar P\in[\ell^a]E(\mathbf F_{q^2})$ is equivalent to $\bar P\in[\ell^a]E(\mathbf F_q)$. Indeed taking trace on a division gives a rational division of $2\bar P$, and $2$ is invertible modulo $\ell^a$. The finite group $E(\mathbf F_q)$ has order $q+1$ and its $\ell$-primary part is cyclic. For the latter assertion, Frobenius has distinct eigenvalues $1,-1$ on $E[\ell]$, because its trace is zero and $q\equiv-1\bmod\ell$. In a cyclic $\ell$-group the $\ell^a$-multiples are precisely the elements killed by its order divided by $\ell^a$; the factor of $q+1$ prime to $\ell$ kills all other components. This proves the reduction test in (2).

If $P$ satisfies it, (7) produces $X\in E(D_a)$ with $N_{D_a/K}X=P$. Since $c$ fixes $P$ and normalizes $G_a$, $X+cX$ lies in $E(D_a^+)$ and its trace to $\mathbf Q$ is $2P$. The conjugates in this trace can be indexed by $G_a$, which acts simply transitively on the embeddings of $D_a^+$ over $\mathbf Q$. The trace of $P$ itself is $\ell^aP$. An integral linear combination gives a point of $E(D_a^+)$ with trace exactly $P$. The converse follows by tracing the same conjugates over $K$. The mod-$\ell$ rational reduction row at $q$ is nonzero by the seed condition (6) and its two rational columns. It therefore surjects onto the cyclic $\ell^a$-quotient in (2), by Nakayama. This proves the claimed index.

Choose a rational $R$ in (2) whose image modulo $\ell$ is nonzero, and a rational $P_0$ independent of it modulo $\ell$. Such a choice exists: the surjection from $\mathbf Z_\ell^2$ to the cyclic quotient is a primitive row modulo $\ell^a$, whose kernel reduces to one whole line modulo $\ell$. The two rational generator coefficients can be taken to be integers by reduction modulo $\ell^a$. Take $X\in E(D_a^+)$ with trace $R$. There is the following actual integral basis:
$$
             E(D_a)\otimes\mathbf Z_\ell
                           =O P_0\ \oplus\ O[G_a]X.                \tag{9}
$$
To see it, the map $E(K)/\ell\to E(D_a)/\ell$ is injective: the $\ell$-division in $D_a$ of a $K$-point is $G_a$-invariant since $E(D_a)[\ell]=0$. Take a generator $\sigma$ of $G_a$, and write $T=\sigma-1$. In $k[G_a]=k[T]/T^{\ell^a}$ the norm operator is $T^{\ell^a-1}$. It takes $X$ to the nonzero class of $R$. Every nonzero ideal of this truncated polynomial ring contains $T^{\ell^a-1}$, so the map $k[G_a]\to E(D_a)/\ell$ sending $1$ to $X$ is injective. The invariant line of this submodule is exactly $kR$. The two rational points $R,P_0$ are independent over $k$ by the original $O$-basis. Thus $P_0$ contributes one further dimension. The dimension from (3) is $\ell^a+1$, giving (9) by Nakayama and equality of ranks. This basis also specifies the semilinear involution $c$: it fixes $P_0,X$, conjugates the CM scalars and sends $\sigma^i X$ to $\sigma^{-i}X$. If the construction starts at the largest allowed $a$ for $q$, the elements $\operatorname{Tr}_{D_a/D_b}X$ give the same type of basis at every lower $b$, since their full trace is the same $R$.

At the first level the trace-zero point $Y=(\sigma-1)X$ in $A_1(K)$ has an explicit integral calibration. Its Kummer class for the uniformizer $\sigma-1$ is
$$
                 \delta_{\sigma-1}Y=-\delta_\ell R
                          \quad\text{in }H^1(K,E[\ell]).           \tag{10}
$$
Here $A_1[\sigma-1]$ is identified with diagonal $E[\ell]$ in the split product of the $\ell$ copies. Pick $Q\in E(\bar K)$ with $[\ell]Q=R$. Subtract diagonal $Q$ from the restriction-of-scalars point $X$. The difference has trace zero and maps under $\sigma-1$ to $Y$. Its Galois cocycle is the negative of the diagonal Kummer cocycle of $R$. Since $R$ is primitive modulo $\ell$, (10) generates the entire one-dimensional residual Selmer space computed in the seed. In fact (9) identifies $\ker N$ with $(\sigma-1)O[G_1]X$ after tensoring at $\ell$. Thus $Y$ generates the faithful Mordell–Weil module over $O[\zeta_\ell]$. Changing the uniformizer to $1-\sigma$ changes the sign in (10).

## Prescribing the trace row at arbitrary finite precision

Put $R_a=\mathbf Z/\ell^a$, $O_a=O/\ell^a$. Conditional on any fixed invertible rational progression within $q\equiv-1\bmod 6\ell^a$, every $H\in\mathbf P^1(R_a)$ whose reduction is different from $[w]$ occurs as the projective row of (2), with relative density
$$
                        \frac{\varphi(\ell^a)}{\ell^{2a}}.         \tag{11}
$$
For the proof use $N_a=K(E[\ell^a],\ell^{-a}P_1,\ell^{-a}P_2)$. The linear CM image over $K$ is $O_a^\times$. One can see its whole inertia image from the local formal CM group over the unramified quadratic $K_\ell$: it is a Lubin–Tate group for $-\ell$, since $[-\ell]$ reduces to the $\,\ell^2$-power Frobenius on this curve over $\mathbf F_{\ell^2}$ and has the required linear term. The CM module has rank one over $O$ and local Lubin–Tate reciprocity gives all units. Equivalently an unramified change of the local Frobenius convention leaves this inertia calculation unchanged. The joint Kummer translations over $K(E[\ell^a])$ fill $O_a^2$. They form an $O_a$-submodule, since the scalar units generate the ring additively. Their reduction modulo $\ell$ is full: otherwise a nonzero $k$-combination of the two old Kummer classes restricts to zero. Restriction to the full level-$a$ torsion field is still injective in degree one with $E[\ell]$ coefficients. The CM group is abelian with central $-1$ acting on $E[\ell]$, hence its $H^1$ is zero by the central-element identity. Independence of the original generators now gives surjectivity modulo $\ell$, then surjectivity over $O_a$ by Nakayama.

The affine linear image consequently contains all translations over each element of $O_a^\times\rtimes\langle c\rangle$. The abelian quotient kills all translations by $-1$ and kills the norm-one scalar group by conjugation. Indeed $b\mapsto b/\bar b$ on $O_a^\times$ has kernel $R_a^\times$ and image exactly the kernel of the surjective norm to $R_a^\times$. Norm surjectivity follows first on the finite residue field, then on principal units by the trace on successive layers. The maximal abelian subfield over $\mathbf Q$ is $K(\mu_{\ell^a})$, by the size of the quotient and the Weil pairing. It follows that refining to any fixed progression with the stated restrictions does not affect counting inside this fiber.

The linear Frobenius of an inert $q$ acts as $s:z\mapsto b\bar z$ on $O_a$; its determinant is $-N(b)=q=-1$ in $R_a$. Thus $s^2=1$, and the two direct summands for $s=\pm1$ have rank one over $R_a$ by their residual dimensions. For the squared Frobenius the two translations are $(1+s)v_i$ with the $v_i$ independently uniform in $O_a$. They are independently uniform in the fixed rank-one summand. After choosing a generator they give the row $h\in R_a^2$ on the original two rational points. The good-reduction Kummer identification at $q$ evaluates the unramified cocycle on this very squared Frobenius. Since it acts trivially on $E[\ell^a]$, its kernel on the rational points is exactly the $\ell^a$-divisibility condition in $\mathbf F_{q^2}$ used in (2). The generator affects the row by a single common unit. Conjugating the Frobenius likewise only changes this generator: conjugation transports both columns with the same linear isomorphism, and affine conjugation by a translation acts trivially on an element with identity linear part. There are $\varphi(\ell^a)$ vectors spanning each specified primitive row and $\ell^{2a}$ possible vectors. Applying Chebotarev proves (11). Summing over the admissible rows recovers $(\ell-1)/\ell$, as in the original seed.

In particular the fixed two rational points have integral trace lines at all finite $89$-power precisions in these varying fields. The full primary vanishing (1) concerns the prime $89$. The trace and Kummer equalities alone give no vanishing assertion for the primary group at the varying conductor $q$ over $\mathbf Q$.


## 补证：Two independent inert conductors and the actual mixed central values

完整补证原稿见 [来源笔记](../notes/2026-12-10-two-inert-conductors-with-independent-mordell-weil-reductions-and-the-mixed-central-values-of-the-original-cm-character.md)。以下保留全部证明正文。

# Two inert conductors with independent Mordell–Weil reductions and the mixed central values of the original CM character

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\ell=89$, $O=\mathcal O_{K,\ell}$ and $k=O/\ell\simeq\mathbf F_{\ell^2}$. Let $\psi$ be the Hecke character of $E/K$ of infinity type $(1,0)$ in the fixed CM marking. We use the *same two* rational generators $P_1,P_2$ as in the [single-conductor division-field theorem](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md). Write $w\in\mathbf P^1(\mathbf F_\ell)$ for their nonzero projective row of localization at $\ell$. For a prime $q\equiv-1\bmod6\ell$ the unramified Kummer values of the two rational points on the squared Frobenius at $q$ form an $\mathbf F_\ell$-row in a common one-dimensional $\mathbf F_\ell$-space. When it is nonzero, denote its projectivization by $h_q$. Then $q\in\mathcal Q_-$ means exactly that this row is nonzero and $h_q\ne w$.

Choose two distinct primes $q_1,q_2\in\mathcal Q_-$ such that
$$
                              h_{q_1}\ne h_{q_2}.                    \tag{1}
$$
This is a condition in the fixed joint division field of the two original points; explicitly its test is a nonzero two-by-two determinant over $\mathbf F_\ell$. For any fixed admissible $q_1$, the relative density of the permitted $q_2$ in every fixed invertible progression inside $-1\bmod6\ell$ is $(\ell-1)^2/\ell^2$. Indeed all $\ell^2$ vectors in $\mathbf F_\ell^2$ are equally likely before projectivizing, and we remove two distinct lines, including their common zero. This allows arbitrary fixed refinements specifying $q_i\equiv-1\bmod\ell^{a_i}$.

For $i=1,2$ let $D_i/K$ be the cyclic ring class subextension of conductor $q_i$ and degree $d_i=\ell^{a_i}$, where $a_i\ge1$ and $d_i\mid q_i+1$. Write $G_i=\operatorname{Gal}(D_i/K)$ and $F=D_1D_2$. The fields are linearly disjoint over $K$: every nontrivial subextension of $D_i/K$ is ramified at its own conductor and the other field is unramified there. The assertions below hold simultaneously for all allowed $a_i$.

For every pair of nontrivial characters $\chi_i$ of $G_i$, of any orders, one has
$$
                          L(\psi\chi_1\chi_2,1)\ne0.                  \tag{2}
$$
They are actual ring class characters on the two conductors, with all the original factors at $2,3,5$. The single nontrivial characters $\psi\chi_i$ have simple central zeros. We obtain the following integral conclusions as well:
$$
 E(F)\otimes\mathbf Z_\ell
         =O[G_1]X_1\ \oplus\ O[G_2]X_2,\qquad
              \Sha(E/F)[89^\infty]=0,                               \tag{3}
$$
where the $X_i$ are points in the reflection-fixed fields of $D_i$ whose respective traces $R_i$ are independent modulo $\ell$ on the original curve. Each indicated orbit is inflated from its own field. In particular (3) gives the whole lattice, including its index at the prime dividing both group orders. A fixed automorphic induction with the two prescribed CM factors then gives a Rankin $L$-function of order exactly one at every nontrivial $\chi_2$, and exactly three at its trivial specialization.

## Localization over the first conductor

Choose $X_i\in E(D_i)$ and $R_i=\operatorname{Tr}_{D_i/K}X_i\in E(\mathbf Q)$ by the [integral trace theorem](../notes/2026-12-10-integral-traces-of-the-original-mordell-weil-points-in-the-prime-89-ring-class-fields.md), equations (2) and (9). Each $X_i$ can be fixed by the chosen complex conjugation, and $\bar R_i$ is a nonzero vector on the line $\ker h_{q_i}$ in $E(\mathbf Q)/\ell$. Here the bar means reduction of a rational Mordell–Weil class modulo $\ell$. The original rational basis gives the corresponding $k$-basis over $K$. In particular the two $\bar R_i$ are independent over $k$ by (1).

All $d_1$ primes of $D_1$ over the unique $K$-prime at $q_2$ have the same residue field $\mathbf F_{q_2^2}$. Indeed this $K$-prime is fixed by conjugation, its Frobenius in $G_1$ equals its inverse by anticyclotomicity, and $|G_1|$ is odd. Consequently
$$
 E(D_1)/\ell\longrightarrow
       \bigoplus_{v\mid q_2} E(D_{1,v})/\ell                         \tag{4}
$$
is a $k[G_1]$-linear map with target free of rank one over $k[G_1]$. To give this last identification choose a basis for $E(K_{q_2})/\ell\simeq k$ and label places by the common $K_{q_2}$-identifications. The Galois action permutes the places regularly, with identity on the identified local points. The local module has the stated size because $\operatorname{Fr}_{q_2}^2=[-q_2]$ acts trivially on $E[\ell]$, and $q_2\ne\ell$.

Consider (4) on its submodule $k[G_1]\bar X_1$. It is multiplication by one group-ring element, up to the common choice of generator and labeling by inversion. Its augmentation is the sum of the localizations of $X_1$ at all these places, namely the localization of $R_1$ over $K_{q_2}$. In the chosen basis it is a nonzero multiple of $h_{q_2}(\bar R_1)$, which is nonzero by (1). A polynomial in $k[G_1]=k[T]/T^{d_1}$ is invertible if its augmentation is nonzero. Thus (4) is an isomorphism on this orbit module and, in particular, is onto. The kernel has dimension one over $k$ by the single-conductor integral basis. Modulo any $d_2$ the same reasoning, or Nakayama from (4), gives surjectivity onto the sum of the finite-field quotients of exponent $d_2$.

## The mixed finite Selmer spaces

Let $1\le j\le a_2$, let $D_{2,j}/K$ have degree $\ell^j$ in $D_2$, and let $A_j$ denote the kernel of the trace of $\operatorname{Res}_{D_{2,j}/K}E$ at the last degree-$\ell$ step. The construction base changes to $D_1$ by disjointness. The coefficient DVR is $O[\zeta_{\ell^j}]$, with uniformizer $\varpi_j=1-\zeta_{\ell^j}$ and residual Galois module $A_j[\varpi_j]=E[\ell]$. The $\varpi_j$-Selmer and local intersection calculations of [Mazur–Rubin, Theorem 3.4 and Propositions 4.1 and 5.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf) apply over $D_1$. In fact $\ell$ and all the bad places of $E$ split in $D_2/K$. At a good unramified place away from $\ell$ the norm is onto. At each $v\mid q_2$ the extension is totally ramified and reduction of a relative norm at the final degree-$\ell$ step is an $\ell$-multiple. A point of $E(D_{1,v})$ with such reduction is already an $\ell$-multiple locally, since the formal group is uniquely $\ell$-divisible. Thus the old finite condition and the new finite condition there have zero intersection in $H^1(D_{1,v},E[\ell])$.

The entire old Selmer group over $D_1$ is $E(D_1)/\ell$ by the single-conductor integral trace theorem, which proves $\Sha(E/D_1)[\ell^\infty]=0$. Its image at $q_2$ fills the whole sum of the old finite conditions by (4). Global reciprocity and local self-duality for the original principal polarization therefore put even the relaxed global localization at these places inside that same sum: it must annihilate the full original image. Intersecting with the new conditions gives exactly
$$
 \operatorname{Sel}_{\varpi_j}(A_j/D_1)
       =\ker\left(E(D_1)/\ell\longrightarrow
                    \bigoplus_{v\mid q_2} E(D_{1,v})/\ell\right),
       \qquad \dim_k=1.                                             \tag{5}
$$
In the converse inclusion the other local conditions have been kept unchanged. The $\ell$-torsion invariants of $E$ vanish over all the fields here, since they are $\ell$-extensions over $K$ and the full prime-to-$\ell$ residual scalar image persists. Thus the finite quotient in the $\varpi_j$-Kummer injection gives the usual rank bound with no torsion contribution.

The full line in (5) is already accounted for by $A_j(K)$. More precisely the single-prime calculation gives $O[\zeta_{\ell^j}]$-rank one to this group. Its points remain nontorsion over $D_1$, so the rank over $D_1$ is still one by (5). The discrete $\varpi_j^\infty$-Selmer group has corank one and zero finite quotient by the Mordell–Weil image: the finite Kummer-to-Selmer sequence at $\varpi_j$ leaves no $\varpi_j$-torsion in $\Sha(A_j/D_1)$. It follows in particular that the rational finite Selmer over $D_1$ is precisely generated after rationalization by the $K$-points. No integral decomposition with respect to $G_1$ is used in making this rank comparison.

Now extend characteristic-zero coefficients to a splitting field of $G_1\times G_2$ and of the CM type. For every faithful $\chi_2$ of $G_{2,j}$, the module for $\psi_\ell\chi_2$ is a direct summand of the rational Tate module of $A_j$ over $K$. The finite Selmer condition commutes with the sum, coefficient extension and finite restriction/induction. Each nontrivial $G_1$-isotypic summand of this rational finite Selmer over $D_1$ is zero by the preceding paragraph. By Shapiro this gives
$$
                    H^1_f(K,\psi_\ell\chi_1\chi_2)=0
                              \qquad(\chi_1\ne1).                   \tag{6}
$$
The inverse labeling of character summands leads to the same assertion since the whole set of nontrivial $\chi_1$ is included. The associated CM newform $\mathrm{AI}_K^{\mathbf Q}(\psi\chi_1\chi_2)$ has trivial nebentypus and good nonordinary reduction at the fixed prime $89$. Its rational finite Selmer is zero by (6) and Shapiro. Applying [Burungale–Tian, Theorem 3.1](https://annals.math.princeton.edu/2026/203-1/p01) proves (2). Running over $j$ treats imprimitive characters of $G_2$ in their exact order as well, always using their primitive Hecke $L$-function.

## Integral points and the whole group over the compositum

Equation (5) at each $j$ and the one-dimensional characteristic-zero rank over the coefficient field show that $E(D_1D_{2,j})$ gains exactly $\varphi(\ell^j)$ in $O$-rank relative to $D_1D_{2,j-1}$. All those directions are already represented by the $D_{2,j}$-points. Thus the final $O$-rank is $d_1+d_2$. For each $i$, the orbit module $k[G_i]\bar X_i$ remains regular inside $E(F)/\ell$: its top norm $\bar R_i$ survives there, since $E(K)/\ell\to E(F)/\ell$ is injective in the absence of $\ell$-torsion over $F$. If the two orbit modules had a common element, it would be invariant under both groups, because each is fixed by the other group. Each regular module has only its own norm line of invariants. Their norm lines are distinct, hence their intersection is zero. Their total dimension is already the full dimension; Nakayama and equality of ranks prove the integral equality in (3).

To prove its assertion about the *usual* Tate–Shafarevich group, go up the single steps $D_1D_{2,j+1}/D_1D_{2,j}$ starting at $D_1$. All $d_1$ places at $q_2$ remain totally ramified in these relative steps and their residue fields stay unchanged. At each of them the local norm quotient of a step is $O/\ell$ by reduction. Away from these places there are no local norm quotients (good unramified places, or split bad and $\ell$-adic places). The original $D_1$-points still map onto all the local norm quotients by (4). Suppose the $\ell$-primary Tate–Shafarevich group at the lower field is zero. Then the relative $H^1$ of its upper Mordell–Weil group is zero: its inflation restricts to local classes annihilating the local norm subgroups, and global reciprocity together with the displayed surjectivity kills all of those local classes. The inflation belongs to the vanishing lower primary group.

The rational representation restricted to the group of a single step is $d_1$ trivial $K_\ell$-lines and $\ell^j$ regular $K_\ell$-modules. This follows from the two summands of (3) at level $j+1$, or directly from (5). Its Herbrand quotient is therefore $\ell^{2d_1}$; finite modules and integral index changes do not affect this quotient. With the relative $H^1$ zero, the global norm index equals exactly the product of the local indices $\ell^{2d_1}$. Consequently the cyclic $H^2$, the global norm quotient, injects into the product of the local norm quotients. An invariant upper $\ell$-primary locally trivial class has transgression in that $H^2$ with all localizations zero, so lifts to $H^1$ of the lower field. This lift can be taken $\ell$-primary. The same reciprocity and surjectivity kill all its localizations. It is zero by the inductive hypothesis. Finally a nonzero $\ell$-primary group under a cyclic group of order $\ell$ has a nonzero invariant, by taking the finite-dimensional orbit span in its subgroup killed by $\ell$. The induction proves (3) at the entire level, without assuming finiteness in advance. The same vanishing holds on the subfield fixed by a chosen reflection by restriction and trace of relative degree two.

## A fixed Rankin pair with orders three and one

Fix $q_1$ and a nontrivial $\chi_1$ once and for all. There is a unique $\ell$-power character $\eta$ in its cyclic character group with $\eta^2=\chi_1$. Put $\pi=\mathrm{AI}_K^{\mathbf Q}(\psi\eta)$ and, as $q_2,\chi_2$ vary, put $\Omega=\eta\chi_2$. In the algebraic weight-two normalization the *primitive* factorization is
$$
 L(\pi_K\otimes\Omega,s)
     =L(\psi\chi_1\chi_2,s)\,L(\psi\chi_2^{-1},s).                \tag{7}
$$
Indeed $\pi_K$ consists of $\psi\eta$ and $\psi^c\eta^{-1}$; the second resulting Hecke $L$-function becomes the second one displayed by conjugating ideals of $K$. This identity is local at all places, including $q_1$ in the first surviving factor and $q_2$ when $\chi_2$ is nontrivial. If $\chi_2=1$, the first factor has a simple zero by the original one-prime result, while the original $E$ has exact analytic rank two by [the exact second derivative certificate and its radial period, R1544](https://github.com/Rogerhu12/math-research-public/commit/18207a2f37f64ec3e6dcfc4f5c30fd95352989e4). Thus (7) has order three. If $\chi_2\ne1$, (2) and the negative one-prime result show that it has order exactly one.

The automorphic representation and the $q_1$-component of the toric character in (7) are fixed before choosing $q_2$. The local character at $q_2$ varies with $\chi_2$. In particular its nontrivial ramified period requires the corresponding conductor-$q_2$ test vector when a Gross–Zagier formula is used. Formula (7) is a primitive $L$-function statement and does not identify that vector with the original spherical vector at $q_2$. The tame characters here have $89$-power order, prime to the varying $q_2$; their nontrivial character values do not approach the trivial character $q_2$-adically. Equations (2)–(7) give no inference of finiteness for the varying usual $q_2$-primary groups from (1) alone.


## 补证：Exact scalar quotients at all ordinary and inert division levels

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-scalar-quotient-of-the-bare-cm-division-class-groups-at-every-level-and-its-original-strict-division-field.md)。以下保留全部证明正文。

# The scalar quotient of the bare CM division class groups at every level and its original strict division field

Let $E:y^2=x^3+225$ over $\mathbf Q$, let $K=\mathbf Q(\sqrt{-3})$, and use the original CM action over $K$. For a rational prime $p>37$ choose a prime $\mathfrak p$ of $K$ above $p$. Write $O=\mathcal O_{K,\mathfrak p}^{\wedge}$, $M=O[1/p]$, $O_n=O/p^n$, and let $T$ be the $\mathfrak p$-component of the Tate module. In the inert case this is the entire rank-two $\mathbf Z_p$-module; in the ordinary case this chooses just one CM component. Fix an $O$-basis, with Galois scalar $\psi_p$. Define the finite fields and quotients
$$
 F_n=K(E[\mathfrak p^n]),\quad G_n=\operatorname{Gal}(F_n/K),\qquad
 C_n=O_n\otimes_{\mathbf Z_p[G_n],\,\psi_p}
                              (\operatorname{Cl}(F_n)\otimes\mathbf Z_p).
                                                                    \tag{1}
$$
The ideal class group here is the ordinary class group, with no ray conditions and no primes inverted. The tensor in (1) imposes the scalar action even when the group order has a $p$-part. For $n=1$ the relation between the class group component, parity and the residual Selmer rank is already given in [De–Majumdar–Mondal, Theorem B, with the earlier work of Rubin](https://arxiv.org/pdf/2412.13022). We retain all division levels and the actual norm maps. In particular, these quotients are the exact truncations of one module, and for $p=89$ the original saturated strict Mordell–Weil division point gives its entire class field at every level.

More precisely let $C=\varprojlim_n C_n$ for class norms. Put $t_p$ equal to the $O$-length of the cokernel of the map from $E(K)\otimes_{\mathcal O_K}O$ to the one-dimensional local finite lattice at $\mathfrak p$. Below we verify that this index is finite. For a discrete $p$-primary $O$-module write $A^*=\operatorname{Hom}_O(A,M/O)$, with the usual compact topology for groups of cofinite type. Then
$$
 C/p^n C=C_n,\qquad
 0\longrightarrow \Sha(E/K)[\mathfrak p^\infty]^*
     \longrightarrow C\longrightarrow O\oplus O/p^{t_p}
     \longrightarrow0.                                             \tag{2}
$$
The abstract identification of the last term uses bases for the two original point directions and the local lattice. As arithmetic consequences,
$$
 \operatorname{rank}_O C
       =1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty],
                                                                    \tag{3}
$$
and if this usual primary group is finite, then
$$
 \operatorname{length}_O C_n
       = n+t_p+\log_p\#\Sha(E/\mathbf Q)[p^\infty]
                               \qquad(n\ \text{sufficiently large}). \tag{4}
$$
For the inert prime $89$ the original certificate gives $t_{89}=0$, $C_n=O/89^n$ for all $n$, and an explicit single division torsor realizes the whole quotient. We describe its Frobenius test and its behavior under the two independent ring class base changes.

## Exact finite-level descent, including nonsemisimple levels

The inertia at $\mathfrak p$ maps onto $O_m^\times$ on $T/p^m$. In the inert case the CM formal group is Lubin–Tate over the unramified quadratic local field: the elliptic Frobenius at the good inert prime has square $[-p]$ and this endomorphism reduces to the $p^2$-power formal Frobenius. In the split case the connected $\mathfrak p$-divisible group is height one and its character on inertia is cyclotomic, by the unramifiedness of the étale factor and the Weil pairing. These give surjectivity at every $m$, since the indicated local inertia acts through the corresponding full Lubin–Tate or cyclotomic unit group. Thus $G_m=O_m^\times$ is abelian and $\mathfrak p$ has exactly one prime above it in $F_m$, totally ramified.

For $m\ge n$ let $V_n=T/p^n$. The element $-1\in G_m$ acts as $-1$ on $V_n$. It is central, and the standard central-element homotopy on group cohomology says its action is the identity on cohomology. Thus $H^i(G_m,V_n)=0$ for $i>0$, as $2$ is a unit. Inflation-restriction gives an isomorphism
$$
 H^1(K,V_n)\ \simeq\
        \operatorname{Hom}_{G_m}(G_{F_m}^{\mathrm{ab}},V_n).       \tag{5}
$$
All characters of profinite groups are continuous. The same assertion holds at $\mathfrak p$ because its local decomposition group is the full $G_m$.

Impose on the left the usual Kummer conditions and *zero* localization at $\mathfrak p$. On the right the condition is exactly to factor through $\operatorname{Cl}(F_m)$. At a good place away from $p$, the local finite condition is the unramified one; here $F_m/K$ is unramified. The equivalence follows either from smooth reduction and the finite-field Kummer sequence, or directly by restriction to the unchanged inertia. At $2,3,5$ both $E(K_v)[p]$ and the $p$-torsion of the local dual vanish. In fact $E$ has potentially good reduction, the additive component group has order at most four and the additive smooth part has residual characteristic $2,3$ or $5$. If it has good reduction over $K_v$ the reduction has order at most $(1+\sqrt{\#k_v})^2\le36$. The local Euler characteristic and Tate duality away from $p$ thus give $H^1(K_v,V_1)=0$ and then $H^1(K_v,V_n)=0$ by induction. These places need no class group quotient when descending a global character by (5). This remains true when $F_m/K$ ramifies at such a place: the descended class vanishes on the entire local Galois group, and the restriction of a strict class is consequently unramified over $F_m$.

At $\mathfrak p$ the unique prime ideal above it in $F_m$ is fixed by $G_m$. Its class is consequently annihilated by every equivariant map to $V_n$, on which $-1$ acts by negation. Hence an unramified character has zero local Frobenius there as well. The local version of (5) makes its descent zero at $\mathfrak p$. In the ordinary case one must also check the other prime $\bar{\mathfrak p}$ above $p$. The chosen CM representation and $F_m$ are unramified at that place. Its residual scalar Frobenius differs from $1$: the rational point $(0,15)$ has order three, so for split $p$ one has $a_p\equiv2\bmod3$. If $p$ divided $\#E(\mathbf F_p)$, the Hasse bound for $p>37$ would force $a_p=1$. Thus the residual étale eigenvalue, congruent to $a_p$ modulo $p$, is different from $1$. The unramified subgroup $V_n/(\operatorname{Fr}-1)V_n$ vanishes. The finite local Kummer condition for this étale $\mathfrak p$-component is also zero: the formal group is in the opposite component and the reduction has no $p$-torsion. This accounts for both places in the ordinary case. The complex places contribute nothing. By class field theory (5) therefore restricts to
$$
 \operatorname{Sel}^{\mathrm{str}}_{\mathfrak p^n}(E/K)
       \simeq \operatorname{Hom}_{G_m}(\operatorname{Cl}(F_m),V_n)
                               \qquad(m\ge n).                     \tag{6}
$$

Restriction from $F_n$ to $F_m$ on class field characters corresponds to the ideal norm. The two sides of (6) are the same global cohomology classes for every $m\ge n$. With the fixed CM basis, finite duality over $O_n$ therefore identifies the map
$$
      C_m/p^n C_m\ \xrightarrow{\ \mathrm{Norm}\ }\ C_n
                                                                    \tag{7}
$$
as an isomorphism. To see this without an assumption on a class group eigenspace, identify its dual with $\operatorname{Hom}_{O_n}(-,O_n)$ by tensor adjunction in (1). This dual detects isomorphisms of finite $O_n$-modules by their cyclic decompositions, and (6) identifies the dual of (7) with the identity. The finite system is surjective; taking inverse limits gives $C/p^nC=C_n$. Equivalently the finite duals in (6), embedded in $M/O$ using $p^{-n}$, give the direct limit, and its dual is $C$. The map from the class group to (1) itself is surjective on the underlying groups since the scalar units, all in the image of $G_n$, generate $O_n$ additively.

## The global strict group and its original point lattice

Let $A=T\otimes_O M/O$. There is no $\mathfrak p$-primary torsion over $K$ or $K_{\mathfrak p}$ by full local inertia. The Kummer sequences hence identify $\operatorname{Sel}^{\mathrm{str}}_{\mathfrak p^n}(E/K)$ with the subgroup killed by $p^n$ in the discrete strict Selmer group. In detail, each finite Kummer condition is the inverse image of the corresponding discrete finite condition. This follows from the local Kummer diagram, including possible finite local torsion. At the strict place the comparison of global and local $H^1$ is injective, by the preceding vanishing of local torsion. Thus (6)–(7) identify $C$ with the $O$-linear compact dual of the discrete strict group.

In the global finite Selmer group the point contribution is $(M/O)^2$ because the original points have $O$-rank two. The finite local contribution at $\mathfrak p$ is $M/O$, coming from a torsion-free rank-one $O$-lattice. In the inert case the good reduction has order $(p+1)^2$; in the ordinary case nonanomalous reduction was checked above. The formal logarithm on the maximal ideal of the unramified field identifies the local lattice with $pO$, up to the fixed integral differential. Every non-torsion global point has nonzero local logarithm after taking a multiple into the formal group: a zero logarithm here would make the point torsion. It follows that the image on lattices is $p^{t_p}$ times the local lattice (its group index is $(\#(O/p))^{t_p}$). On tensoring with $M/O$ the local map is onto. Smith reduction of the map of two lattices to one gives its discrete kernel $(M/O)\oplus O/p^{t_p}$. In particular the exact sequence for the full Selmer group restricts to
$$
 0\longrightarrow (M/O)\oplus O/p^{t_p}
 \longrightarrow\operatorname{Sel}^{\mathrm{str}}_{\mathfrak p^\infty}(E/K)
 \longrightarrow\Sha(E/K)[\mathfrak p^\infty]\longrightarrow0,     \tag{8}
$$
since every finite-localization image of a lift of a Tate–Shafarevich class can be subtracted using a global point in the divisible point contribution. Duality gives (2). All modules in (2) are finitely generated over $O$ because the usual Selmer groups are of cofinite type.

Over inert $p$ the two conjugation eigenspaces over $\mathbf Z_p$ correspond to the original rational curve and its $-3$ quadratic twist. The CM endomorphism $[\sqrt{-3}]$ identifies the two with unit degree at $p$. Thus the $O$-length of the killed-by-$p^n$ part of the usual group over $K$ is $\log_p\#\Sha(E/\mathbf Q)[p^n]$. At split $p$, conjugation interchanges the two CM components, and the plus part is the rational group by restriction and trace. Either one CM component then has the same $\mathbf Z_p$-structure as that rational group. These comparisons give (3). When the group is finite, split off the free $O$ in (2); the remaining extension has finite cardinality the product of the two finite cardinalities in the sequence. This proves (4).

At every $n$, writing $c_n=\operatorname{length}_O C_n$, one also has
$$
 n+\log_p\#\Sha(E/\mathbf Q)[p^n]\ \le c_n\
 \le n+\log_p\#\Sha(E/\mathbf Q)[p^n]+\min(n,t_p).                 \tag{9}
$$
Indeed the $O$-length of the full finite Selmer group is $2n+\log_p\#\Sha(E/\mathbf Q)[p^n]$. Its localization has length at most $n$, and at least $n-\min(n,t_p)$ from the actual points. Subtracting that length gives (9). In the first layer the full residual Selmer rank is even, by the usual $p$-parity theorem for elliptic curves over $\mathbf Q$ and the original sign $+1$, together with the alternating Cassels pairing on the finite quotient. Its difference from $c_1$ is zero or one. Thus $c_1\le2$ already gives $\Sha(E/\mathbf Q)[p^\infty]=0$, irrespective of the local point index. This first-level parity test is consistent with the previously cited relative class group theorem. At all levels the criterion for finiteness is the boundedness of $c_n-n$, and (4) determines the eventual constant including the integral point index.

## The entire detected class field at 89

Set $p=89$ and choose saturated rational generators $P_1,P_2$ as above. Let $u_i=\log_E(P_i)$ in the rational local line, with the extension of the formal logarithm by multiplication by the reduction order. Both lie in $89\mathbf Z_{89}$. The calculation with $3(-6,3)+(6,21)$ in the [prime-89 division-field theorem](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md) gives $\min_i v_{89}(u_i)=1$. Thus $t_{89}=0$. The exact [two original traces at 89](../notes/2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md) give $\Sha(E/\mathbf Q)[89^\infty]=0$. By (2), $C=O$ and $C_n=O_n$. A primitive generator of the strict point line is
$$
                         e=(u_2 P_1-u_1 P_2)/89 .                    \tag{10}
$$
This is a point of the completed global lattice, given modulo $89^n$ by taking integral lifts of both rational coefficients. Choose any such lift $e_n\in E(\mathbf Q)$. Inside the chosen algebraic closure let
$$
                       U_n=F_n([89^n]^{-1}e_n).
$$
One division point suffices, since $F_n$ contains the torsion; changing $e_n$ by an $89^n$-multiple leaves the field unchanged. Its Kummer character is strict at $89$ by (10), and is unramified elsewhere by (6). Its order as an element of the $O_n$-dual is $89^n$: the strict Selmer module here is the reduction of the saturated strict point line and the global rational $89$-primary torsion vanishes. Its image is an $O_n$-submodule of the free rank-one $V_n$ by scalar equivariance, so the exact order gives the entire $V_n$. Thus $U_n/F_n$ has degree $89^{2n}$ and realizes the *full* scalar class group quotient (1).

At any inert $q\equiv-1\bmod6\cdot89^n$, the $K$-prime at $q$ splits in $F_n$ since $\operatorname{Fr}_q^2=[-q]$. The marking of a prime over it determines the unramified Kummer row $h^{(n)}$ on $P_1,P_2$. The translation on a division of (10) is exactly the evaluation of this row at $(u_2/89,-u_1/89)$, taken modulo $89^n$. Its order in $U_n/F_n$ is $89^n$ if and only if its reduction modulo $89$ is nonzero. This is precisely
$$
                      h_{q,1}w_2-h_{q,2}w_1\ne0,                    \tag{11}
$$
where the residual row at $q$ is represented by coordinates and $w_i=\overline{u_i/89}$. In particular the one-prime ring class fields where (11) gives simple zeros for every nontrivial character and vanishing of the entire usual $89$-primary group are detected by maximal Frobenius order in the *same* unramified scalar class field. There is no additional independent random coordinate in this test.

The comparison with the [first global Robert derivative](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md) uses different base fields and different classes. At its permitted inert primes that construction works over the ray field $K(\mathfrak f p^{n+1})$ and evaluates two explicit smoothed-unit radicals for the selected class $Z_0=d e^*$, with $e^*$ the primitive strict point. Their joint field has degree $p^{2\max(n-v_p(d),0)}$ there. Equations (6) and (7) identify all unramified scalar characters over the bare division field $K(E[\mathfrak p^n])$ for either splitting type and every $p>37$. At $89$, (10) constructs that entire quotient from its primitive generator without choosing a smoothing or dividing a derivative. The Kummer restriction of a multiple of that generator can be compared after base change by multiplying its character by the same scalar.

## Integral base change to the two-conductor fields

Let $B$ be one of the inert ring class extensions in the [integral trace theorem](../notes/2026-12-10-integral-traces-of-the-original-mordell-weil-points-in-the-prime-89-ring-class-fields.md), or a compositum of two of them as in the [mixed central values theorem](../notes/2026-12-10-two-inert-conductors-with-independent-mordell-weil-reductions-and-the-mixed-central-values-of-the-original-cm-character.md). In the latter case write $G_i=\operatorname{Gal}(D_i/K)$, $B=D_1D_2$, and $R_i=\operatorname{Tr}_{D_i/K}X_i$. The integral calculation gives $E(B)\otimes\mathbf Z_{89}=O[G_1]X_1\oplus O[G_2]X_2$ and $\Sha(E/B)[89^\infty]=0$. Both $R_i$ have nonzero normalized local logarithm modulo 89: their nonzero reductions belong to $\ker h_{q_i}$, which differs from $\ker w$. The analogous one-conductor calculation gives $O[G_1]X_1$ and one further trivial $O$-line.

Each prime over 89 in $K$ splits completely in $B$. In the normalized local lattices, identified with one $O$ per place using the local logarithm divided by $89$, the localization of $O[G_i]X_i$ is exactly the space of all functions of the $G_i$-coordinate. Indeed it is convolution on that coordinate by the vector of normalized local logarithms of the conjugates of $X_i$. Its augmentation is the normalized logarithm of $R_i$, a unit. An element of $O[G_i]$ with unit augmentation is invertible: this holds over $k[G_i]$ by its cyclic nilpotent augmentation ideal and lifts to the finite $O$-algebra by Nakayama. Over the compositum the orbit functions are pulled back along the coordinate projections. The sum of the two coordinate spaces is saturated in the full space of integral functions on $G_1\times G_2$. Concretely it is cut out by the equations
$$
       f(g,h)-f(g,1)-f(1,h)+f(1,1)=0.
$$
It has rank $|G_1|+|G_2|-1$. Thus the kernel of the simultaneous localization of the actual Mordell–Weil lattice is a single saturated $O$-line. It is generated by (10): it lies in the kernel and remains primitive since $E(B)[89]=0$ implies $E(K)/89\to E(B)/89$ injective. Over the single conductor the regular orbit fills the entire local space and the same conclusion holds. On tensoring with $M/O$ there is no extra finite term from the image, by saturation. Consequently the strict group over $B$ is exactly $(M/O)e$.

Finally the finite-level class field descent (5)–(7) applies with $BF_m/B$ in place of $F_m/K$. The $\mathfrak p$-adic completions of $B$ at the split places are the original $K_{\mathfrak p}$, the old bad places split as well, and $E$ keeps good reduction over the conductor primes. At each $89$-adic prime of $B$ the local inertia is again all of $O_m^\times$. Its unique prime above it is fixed by this group, so all unramified scalar characters there are locally zero. Thus the full scalar quotient of $\operatorname{Cl}(BF_n)$ is again $O_n$, and its field is exactly $BU_n$. Indeed restriction of the Kummer class of (10) still has full order $89^n$ by its primitive strict lattice generator. In particular this class field is the base change of the one over $F_n$ even though the Mordell–Weil ranks in the two-conductor fields have grown and the research-curve character has been retained. No assertion about the other character quotients of these class groups is needed.

The class group in (1) varies with the study prime. Neither the fixed-89 calculation nor (2)–(9) proves that the rank in (3) is one for infinitely many distinct $p$.


## 补证：Three inert conductors and a true second-order Rankin family

完整补证原稿见 [来源笔记](../notes/2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md)。以下保留全部证明正文。

# Three inert conductors and a fixed Rankin function of exact order two through the trivial character

Put $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\ell=89$, $O=\mathcal O_{K,\ell}^{\wedge}$ and $k=O/\ell$. Let $\psi$ be the original algebraic CM character of $E$ of type $(1,0)$. We use the saturated rational basis $P_1,P_2$, the nonzero row $w$ of their normalized local logarithms at $\ell$, and the reductions $h_q$ in the [prime-89 division-field theorem](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md). For an inert rational prime $q\equiv-1\bmod6\ell$, $h_q$ is the unramified Kummer row of $P_1,P_2$ at the $K$-prime of $q$, up to a common nonzero scalar. If nonzero it specifies an $\mathbf F_\ell$-point of the projective line. With $V=E[\ell]$, the Kummer classes of these two points give the entire finite Selmer group over $K$, a two-dimensional $k$-space $M$. Their strict kernel at $\ell$ is the line $\ker w$.

Choose distinct primes $q_1,q_2\equiv-1\bmod6\ell$ for which $h_{q_1},h_{q_2},w$ are three distinct projective rows. For $i=1,2$ take cyclic subextensions $D_i/K$ of their ring class fields, with degrees $d_i=\ell^{a_i}\mid q_i+1$, $a_i\ge1$. Put $B=D_1D_2$, $G_i=\operatorname{Gal}(D_i/K)$. Write $D_3,G_3,d_3$ for the same data at a third prime. We prove the following.

1. For every such $q_3$ whose projective row is different from all three rows, and every choice of three nontrivial characters $\chi_i$ of $G_i$, the characteristic-zero finite Selmer group of $\psi_\ell\chi_1\chi_2\chi_3$ has dimension exactly one over its coefficient field.
2. There is a positive-density choice of these $q_3$, made simultaneously for all characters of $G_1,G_2$ and in any prescribed congruence $q_3\equiv-1\bmod6\ell^a$, such that
$$
 \operatorname{ord}_{s=1} L(\psi\chi_1\chi_2\chi_3,s)=1
 \quad\text{if}\quad
 \operatorname{ord}(\chi_1)=\operatorname{ord}(\chi_2)
                        >\operatorname{ord}(\chi_3)>1.               \tag{1}
$$
The same Frobenius conditions on $q_3$ work for all admitted first and second degrees with the given conductor primes. The conditions use a three-dimensional residual cohomology space **over $K$**, with ramification allowed at just the two fixed conductors in addition to the old primes and $\ell$.
3. Fix such a pair $\chi_1,\chi_2$ of equal order $\ell^b$, $b\ge2$, let $\eta$ be the unique odd-order square root of $\chi_1\chi_2$ in the $\ell$-primary character group, and set $\pi=\mathrm{AI}_{K/\mathbf Q}(\psi\eta)$. At every $q_3$ in (2), for all $\chi_3$ of order at most $\ell^{b-1}$, **including the trivial character**, one has
$$
                 \operatorname{ord}_{s=1}
                    L(\pi_K\otimes\eta\chi_3,s)=2.                   \tag{2}
$$
Thus the trivial specialization with the original rank-two factor lies in a single complete finite character group on which the primitive second complex derivative is everywhere nonzero. The length of that group can be prescribed in advance by choosing $b$ and primes with the corresponding congruences.

## The residual upper bound and all signed components

The [two-conductor theorem](../notes/2026-12-10-two-inert-conductors-with-independent-mordell-weil-reductions-and-the-mixed-central-values-of-the-original-cm-character.md) gives
$$
 \Sha(E/B)[\ell^\infty]=0,\qquad
 E(B)\otimes\mathbf Z_\ell
          =O[G_1]X_1\oplus O[G_2]X_2.
$$
The traces $R_i=\operatorname{Tr}_{D_i/K}X_i$ are independent original points modulo $\ell$, spanning the lines $\ker h_{q_i}$. At $q_3$ all $d_1d_2$ primes of $B$ have the same residue field as the unique prime of $K$: their Frobenius in each odd anticyclotomic $G_i$ equals its inverse, so is trivial. The finite local $V$-condition is a $k$-line, since $\operatorname{Fr}_{q_3}^2=[-q_3]$ acts trivially on $V$. Identify the sum of those lines with functions on $G_1\times G_2$. Localization of $k[G_i]\bar X_i$ gives **all** functions of the $i$-th coordinate. Its matrix on that coordinate is group-ring multiplication with augmentation $h_{q_3}(\bar R_i)\ne0$, hence is invertible over the local ring $k[G_i]$. The total image has dimension $d_1+d_2-1$, the two coordinate spaces meeting in the constants. The old kernel has dimension one.

Take $1\le j\le a_3$ and let $A_j$ be the last-step trace-kernel twist for the degree-$\ell^j$ cyclic subfield of $D_3$ as in [Mazur–Rubin, §§3–5](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf). It has coefficient DVR $O[\zeta_{\ell^j}]$ over the CM field, uniformizer $\varpi_j=1-\zeta_{\ell^j}$, and $A_j[\varpi_j]=V$. Over $B$, at every $v\mid q_3$, the finite condition of the twist intersects the old finite condition in zero, by the totally ramified local norm calculation in the two-conductor theorem. All other finite conditions agree. In particular the $\ell$-adic and old bad places split in $D_3/K$.

Let $d=d_1d_2$. By finite Poitou–Tate duality the image of the relaxed group modulo the old finite condition at $q_3$ has dimension at most $d-(d_1+d_2-1)$: its local pairing with the old finite Selmer image vanishes. This dimension is taken over $k$; the usual $\mathbf F_\ell$-Tate pairing is perfect and the CM action is adjoint under conjugation, giving the same annihilator dimensions after division by two. For a class in the twisted Selmer group mapping to zero in this quotient its localization at $q_3$ is zero by transversality. These classes belong to the one-dimensional old kernel. Thus
$$
 \dim_k\operatorname{Sel}_{\varpi_j}(A_j/B)
                    \ \le\ 1+(d_1-1)(d_2-1).                        \tag{3}
$$
There are no $\varpi_j$-torsion invariants, since the prime-to-$\ell$ residual scalars persist in the $\ell$-extension. Rational finite Selmer dimension is bounded by (3).

For each faithful $\chi_3$ of the chosen layer, that rational dimension is the sum of the dimensions of $H^1_f(K,\psi_\ell\chi_1\chi_2\chi_3)$ over all $\chi_1,\chi_2$, by coefficient extension and Shapiro. This uses one fixed embedding of $O[\zeta_{\ell^j}]$ and hence one fixed $\chi_3$ at a time. The corresponding self-dual weight-two CM modular forms over $\mathbf Q$ have trivial central character. Their signs are negative when both $\chi_1,\chi_2$ are nontrivial or when both are trivial. Indeed at one ramified good inert conductor the single twist changes the global sign of the original curve from $+$ to $-$, by the one-prime theorem. A character from either other conductor is trivial on the local field there: it is unramified and its Frobenius in an odd ring class quotient is trivial. The same holds at the old bad primes and at $\ell$; all remaining new local factors are unramified at places where the original data were unramified. Thus the three local sign changes multiply, with the count restricted to the nontrivial characters. Equivalently one can use the conductor-one local Gauss factor with the common rational additive character and take the ratios against the original one-prime signs.

By [Nekovář, Theorem C (Theorem 8.7)](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf), for these weight-two forms at the odd coefficient prime the rational finite Selmer dimensions have these sign parities. Shapiro gives the indicated CM Selmer group for each form. The negative-sign components therefore contribute at least $1+(d_1-1)(d_2-1)$ to (3), already its full bound. Every one has dimension one and every remaining component has dimension zero. The finite $\varpi_j$-Selmer dimension equals the rational corank. Equivalently the discrete Selmer group of $A_j/B$ is divisible, since its killed-by-$\varpi_j$ group is the actual residual Selmer group by Kummer comparison. This proves the first assertion. A one-dimensional Selmer space here can still have zero localization at $\ell$; the next calculation treats that issue.

## The relaxed group in the mixed cyclic quotients

Let $\chi_1,\chi_2$ have equal exact order $d_0=\ell^b$ and let $C$ be the fixed field of $\ker(\chi_1\chi_2)$ in $B$. Its Galois group $G$ over $K$ is cyclic of order $d_0$. Both $q_1,q_2$ are totally ramified in $C/K$, and $\ell$ splits completely. Write $u=\sigma-1$ for a generator $\sigma$ of $G$ and $\mathcal R=k[G]=k[u]/u^{d_0}$.

Over $C$ the integral point lattice is still the original one, and $\Sha(E/C)[\ell^\infty]=0$. Indeed $H=\operatorname{Gal}(B/C)$ projects onto each $G_i$, and hence the invariants of the displayed orbit lattices are generated by $R_1,R_2$, which form a basis of the original lattice. The restriction of each orbit lattice to $H$ is a permutation lattice. By Shapiro its $H^1$ is zero, since any homomorphism from a finite stabilizer to the additive lattice $O$ is zero. This computes the $\ell$-part of $H^1(H,E(B))$ by flatness of $\mathbf Z_\ell$ and finiteness of $H$. Restriction to $B$ is consequently injective on the usual $\ell$-primary Tate–Shafarevich group of $C$ and the assertion follows.

Let $\mathcal V_C$ be $H^1(C,V)$ with the finite local conditions except that all conditions above $\ell$ are relaxed. The finite Selmer subgroup is $M$ by the preceding paragraph. Its local finite image at the $d_0$ split places over $\ell$ is one nonzero constant line, by the actual row $w$. Poitou–Tate identifies $\mathcal V_C/M$ with the annihilator of this line in the sum of the singular local quotients, using the self-duality of the finite conditions. With local summands labeled by $G$, the annihilator is the augmentation ideal of $\mathcal R$. Hence
$$
 0\longrightarrow M\longrightarrow\mathcal V_C
      \longrightarrow u\mathcal R\longrightarrow0.                  \tag{4}
$$

Denote by $W$ the residual group over $K$ with the three conditions at $\ell,q_1,q_2$ relaxed and all others finite. The total finite local group at these three places has dimension three. The image of $M$ has dimension two since $h_{q_1},h_{q_2}$ are independent. The same Poitou–Tate sequence gives $\dim_k W=3$. We claim that restriction identifies
$$
                        W=\mathcal V_C^G.                            \tag{5}
$$
On full global cohomology inflation–restriction is an isomorphism onto the invariants because $V^{G_C}=0$. Outside $\ell,q_1,q_2$ a finite condition descends: the bad places split, and at the remaining good places away from $\ell$ the unramified extension preserves inertia. At $q_i$ the residual representation is trivial over the local field and the wild inertia is pro-$q_i$. Restriction to the tamely totally ramified extension of local degree $\ell^b$ kills the entire restriction to inertia of every class with values in $V$: the generator of its pro-$\ell$ quotient is raised to a multiple of $\ell$. Thus no condition at $q_i$ survives downstairs. All places of $C$ above $\ell$ were relaxed. This proves (5).

Lift a generator of $u\mathcal R$ by $z\in\mathcal V_C$. If $u^{d_0-1}z$ were nonzero in $M$, its cyclic module would have length $d_0$ and meet $M$ in a single line. A complementary line of $M$ would then give just two invariant lines in $\mathcal V_C$. Equation (5) excludes this. Consequently (4) splits over $\mathcal R$, with summands $M$ and a single cyclic module of length $d_0-1$. The canonical line
$$
              \mathcal L_C=u^{d_0-2}\mathcal V_C\ \subset\ W         \tag{6}
$$
is independent of the lift, the splitting and the generator. It meets $M$ in zero, since it maps nontrivially to the socle of $u\mathcal R$. It is preserved by reflection $c$, which sends $u$ to $(1+u)^{-1}-1$.

There are at most $\ell-1$ different lines (6), independently of $a_1,a_2$. For a cyclic intermediate field $C_0\subset C$ of degree $d'=\ell^{b'}\ge\ell$ the two ramified inertia groups still surject onto its group. Restriction $\mathcal V_{C_0}\to\mathcal V_C$ is injective and is the identity on $M$. The induced map modulo $M$ is injective: a class whose image comes from an element of $M$ was already that same element by injectivity before quotienting. Its image in the length-$d_0-1$ cyclic quotient is the unique submodule of length $d'-1$. In the splitting just proved, a generator of the shorter module therefore restricts to a unit times $u^{d_0-d'}z$ plus an element of $M$. Multiplication by $u^{d'-2}$ kills the latter and gives the same line (6). Thus (6) only depends on the bottom degree-$\ell$ subfield. Such mixed quotients of $G_1\times G_2$ correspond to the projective slopes with both coordinates nonzero in $\mathbf F_\ell^2$, of which there are $\ell-1$.

## One Frobenius condition for all the cyclic quotients

In an $\ell$-torsion basis with $c$ acting by the nontrivial automorphism of $k/\mathbf F_\ell$, the $c$-equivariant $k$-linear maps $W\to V$ identify with $\mathbf F_\ell$-linear forms on $W^c$. In fact the action on $W$ is semilinear over $k$ and has square one; ordinary quadratic descent gives $W=W^c\otimes_{\mathbf F_\ell}k$, and likewise for $V$ and each stable subspace. The points $P_1,P_2$ give the designated basis of $M^c$. Fix any nonzero prescribed row on $M^c$ whose projectivization differs from $h_{q_1},h_{q_2},w$. Extending this row to $W^c$ offers exactly $\ell$ choices. For each (6) exactly one choice vanishes on the line, because its fixed basis element is outside $M^c$. There are at most $\ell-1$ excluded choices. Thus there is an extension $\lambda$ nonzero on **all** these lines, with the original row on $M$.

We realize $\lambda$ using a rational prime. Over $K(V)$ the simultaneous restrictions of the classes in $W$ cut out a finite elementary extension with Galois group the whole $\operatorname{Hom}_k(W,V)$. Indeed the restricted evaluations are injective on $W$, since $\operatorname{Gal}(K(V)/K)=k^\times$ has order prime to $\ell$. The image is additive and stable under every $k^\times$ scalar on $V$. If it were a proper $k$-subspace of this dual, it would annihilate a nonzero element of $W$, contradicting that injectivity. The extension $N$ so obtained is Galois over $\mathbf Q$, because $W$ and all its local conditions are stable under $c$. In $\operatorname{Gal}(N/\mathbf Q)$ take the element $(\lambda/2)c$, using the actual complex conjugation lift of order two. Its square is the translation $\lambda$ by equivariance.

This condition is compatible with $q_3\equiv-1\bmod 6\ell^a$ at any prescribed finite level $a$. All translations lie in the commutator subgroup (conjugation by a lift of the scalar $-1$ negates them). Hence the intersection of $N$ with any cyclotomic field is fixed by every translation, and the displayed element restricts to actual complex conjugation on that intersection. Chebotarev in the compositum now supplies a positive-density set of primes and, with a marking, the specified element as Frobenius. Its restriction gives an inert prime $q_3$ and its **square** gives precisely the evaluation of all the $K$-classes in $W$. Marking conjugations preserve the rank conclusions. Primes dividing a conductor or the old level are discarded.

For such a $q_3$, consider localization of $\mathcal V_C$ at all primes of $C$ above $q_3$. The prime splits completely over $K$, and every class being localized is unramified there. Its image in the sum of the old finite lines has dimension **at least $d_0-1$**. Indeed on the socle (6) the localization is nonzero: by (5) these classes descend to $W$, where the evaluation is $\lambda$. The localization map is $\mathcal R$-linear, and a map from a cyclic module of length $d_0-1$ that is nonzero on its socle has zero kernel. This proves the bound on the whole orbit of places. It requires the additional cohomology class in $W/M$ as well as the two point coordinates.

## The strict kernel of the third twist

Use the twist $A_j$ now over $C$ and impose the strict condition at each prime above $\ell$. Its reduction has dimension at most one:
$$
              \dim_k\operatorname{Sel}^{\mathrm{str}}_{\varpi_j}
                               (A_j/C)\le1.                          \tag{7}
$$
For the original representation the local conditions dual to strictness at $\ell$ are the fully relaxed ones. Global reciprocity hence sends the new strict classes modulo the old finite conditions at $q_3$ into the annihilator of the image of $\mathcal V_C$ just computed. The singular target has dimension $d_0$ and this annihilator has dimension at most one. A class in the kernel of this map is finite for the old condition and the new condition at $q_3$, so is locally zero there. It then belongs to the original strict line $\ker w\subset M$ over $C$, since the old finite Selmer group over $C$ is $M$. Its localization at $q_3$ is injective on that line, as $h_{q_3}\ne w$. This proves (7), with all old conditions retained.

The bound passes to the rational strict Selmer over $C$. Globally and at each $\ell$-adic place there is no residual torsion: the $\ell$-adic places split and the full residual scalar inertia remains there. Thus the comparison from $\varpi_j$-cohomology into the discrete $\varpi_j^\infty$-cohomology is injective globally and at the strict places. At the other places the finite Kummer condition is the inverse image of the divisible finite condition, by the local Kummer sequence. These comparisons identify the residual strict group with the killed-by-$\varpi_j$ group of the discrete strict Selmer and give the rational bound.

Fix the coefficient embedding corresponding to $\chi_3$ of exact order $\ell^j$. By Shapiro over the mixed cyclic quotient, after scalar extension (7) bounds the **sum** of the strict dimensions of $\psi_\ell\xi'\chi_3$ for all characters $\xi'$ of $\operatorname{Gal}(C/K)$ by one. The stalks for faithful $\xi'$ occur in Galois packets over $K_\ell(\mu_{\ell^j})$: $\psi_\ell$ is defined over $K_\ell$ and $\chi_3$ over this stated field. For $b>j$, the packet of a character of exact order $\ell^b$ has size $\ell^{b-j}>1$, since $K_\ell/\mathbf Q_\ell$ is unramified and the cyclotomic extensions are totally ramified. The dimensions in such a packet are equal. Consequently every faithful component has **zero** strict Selmer. Take $\xi'=\chi_1\chi_2$ with its prescribed labeling.

We spell out the analytic implication to distinguish dimension one from the locally detectable line. The form of $\psi\xi'\chi_3$ is a primitive weight-two CM form with trivial nebentypus, good nonordinary at $89$, and its local factors at all original bad places are unchanged. Its global sign is negative. In the Tate module normalization its rational representation is symplectically self-dual with twist $(1)$. Vanishing of the strict Selmer makes global $H^1$ inject into the local group at $\ell$: away from $\ell$ the characteristic-zero local $H^1$ vanishes for the Tate module of its modular abelian variety, by finiteness of local $\ell$-primary torsion and local duality. Global $H^2$ vanishes by Poitou–Tate, since the dual strict group and the finite local $H^2$ vanish. The characteristic-zero cyclotomic main conjecture for this CM form, in [Burungale–Tian, Theorem 2.6 and the specialization in the proof of Theorem 3.1](https://annals.math.princeton.edu/2026/203-1/p01), then gives a nonzero specialized Beilinson–Kato class in the global line. Indeed at the augmentation the localized $H^2$ is zero by Nakayama, and the localized rank-one $H^1$ is generated up to a unit by the Kato class; base change in degree one gives the actual specialization. Its localization is nonzero and belongs to the finite line by Kato reciprocity and the negative sign. [Burungale–Kobayashi–Ota, Appendix B, Theorem B.3](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/7F847A218FE1F6DBB390CC0279089C34) identifies nonzero finite logarithm of this class with a nontorsion point and a simple central zero at this good nonordinary prime. This is the same comparison as in the one-conductor theorem, now applied after (7) and its Galois-packet argument. It proves (1). The inequality $b>j$ is used in this argument; finite Selmer dimension one alone was established even when the two depths are equal.

## The same primitive product at and away from the trivial character

For $\xi=\chi_1\chi_2$ as in (2) one has, including all ramified places,
$$
          L(\pi_K\otimes\eta\chi_3,s)
                =L(\psi\xi\chi_3,s)L(\psi\chi_3^{-1},s).             \tag{8}
$$
The two base-change characters of $\pi$ are $\psi\eta$ and $\psi^c\eta^{-1}$; conjugation of ideals in the second Euler product gives the displayed orientation. If $\chi_3$ is trivial, the first factor is nonzero at the center by the two-conductor theorem. The second is the original curve with its [proved nonzero second derivative](https://github.com/Rogerhu12/math-research-public/commit/18207a2f37f64ec3e6dcfc4f5c30fd95352989e4). If $\chi_3$ is nontrivial and has order less than $\ell^b$, both factors have simple zeros by (1) and the single-conductor theorem for the inverse character. In the latter case the second derivative of (8) is twice the product of the two first derivatives. In the trivial case it is $L(\psi\xi,1)L''(\psi,1)$. This proves (2). The first two primes with $b$ arbitrarily large can themselves be prescribed by the original division-field Chebotarev conditions and $q_i\equiv-1\bmod6\ell^b$.

Identity (8) is for the primitive complex $L$-function of a fixed $\pi$ as $\chi_3$ ranges. At a ramified character its toric test vector has the local conductor imposed by that character. The moving characters have order prime to $q_3$, so their values do not converge to the trivial character in the $q_3$-adic topology. No conclusion about the original usual $q_3$-primary group for infinitely many $q_3$ follows from this complex second derivative calculation alone.


## 补证：Prescribed traces from actual rank-one Heegner lines

完整补证原稿见 [来源笔记](../notes/2026-12-10-prescribed-rational-traces-of-the-rank-one-heegner-lines-and-the-rank-of-their-ordinary-local-trace-pairings.md)。以下保留全部证明正文。

# Prescribed rational traces of the rank-one Heegner lines and the rank of their ordinary local trace pairings

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $\ell=89$. Use the original Néron differential $\omega=dx/(2y)$ and the nonzero row $w$ of the normalized $\ell$-adic logarithms on $E(\mathbf Q)/\ell$ from the [prime-89 division-field calculation](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md). Choose two independent rational points $P_1,P_2$ forming a basis at $\ell$ and with $w(P_i)\ne0$ for both. These can be fixed before choosing any conductor. Such a basis is obtained from the original two generators by interchanging them or adding one to the other if one has zero value under $w$.

For arbitrary $a_1,a_2\ge1$, put $d_i=\ell^{a_i}$. We construct two distinct inert primes $q_i$ and points $X_i$ in the reflection-fixed fields of the cyclic degree-$d_i$ ring class extensions $D_i/K$ of conductor $q_i$ with all the following properties. The **actual traces** are
$$
                     \operatorname{Tr}_{D_i/K}X_i=P_i.               \tag{1}
$$
Each nontrivial character component of $X_i$ is a nonzero fixed algebraic multiple of the corresponding rank-one Heegner point component. The scalars are determined over number fields after fixing isogenies and Heegner points. One set of these data works for every study prime $p$.

For a good split prime $p$ prime to $6\ell q_1q_2$, choose a $K$-prime over it and a prolongation to the compositum $B=D_1D_2$. Its residue degrees in $D_i/K$ are denoted by $f_i$. Write $\log_p$ for the elliptic logarithm with differential $\omega$ under this marking. The following original-point determinant is nonzero whenever $f_1\ne f_2$:
$$
 \Delta_p= d_1\log_p X_1\,\log_p P_2-
                  d_2\log_p X_2\,\log_p P_1\ne0.                    \tag{2}
$$
After (1), its two trivial character terms cancel exactly. There is also a family of quadratic scalars **in $\mathbf Q_p$ itself**. If $f_1>f_2$, let $F$ denote the local arithmetic Frobenius and set $z=(F^{f_2}-1)\log_p X_1$. Then
$$
 \operatorname{rank}_{\mathbf Q_p}
 \left( \operatorname{Tr}_{B_v/\mathbf Q_p}
                   (z\,F^{i-j}z)\right)_{0\le i,j<f_1}=f_1-f_2.    \tag{3}
$$
For $f_2>f_1$ interchange the subscripts. The entries in (3) are traces of products of the nontrivial rank-one logarithms. The proof identifies every surviving Fourier mode. In particular if $a_1>a_2$, the relative density among split primes $p$ of the subset $f_1>d_2$ is $1-d_2/d_1$. On that subset (3) has rank at least $(\ell-1)d_2$. Both this lower bound and the density can be prescribed from below, with the curves, conductors and global points subsequently fixed as $p$ varies.

## Exact prescribed points and their global Heegner components

For each $i$ prescribe at $q_i$ a primitive row modulo $d_i$ whose kernel on the rational lattice is the line spanned by $P_i$ modulo $d_i$. Its residual row differs from $w$ because $w(P_i)\ne0$; the two residual rows differ since $P_1,P_2$ are independent modulo $\ell$. The [integral trace theorem, equations (2), (9) and its last section](../notes/2026-12-10-integral-traces-of-the-original-mordell-weil-points-in-the-prime-89-ring-class-fields.md) realizes these prescribed rows at inert $q_i\equiv-1\bmod6d_i$ on positive-density sets. It computes the image of the trace from the full group of points over the reflection-fixed field as the specified integral congruence subgroup of $E(\mathbf Q)$. In particular it supplies $X_i$ with (1), with equality of global points. The trace over $D_i/K$ is the same sum of orbit points as the trace from the reflection-fixed field to $\mathbf Q$.

Put $G_i=\operatorname{Gal}(D_i/K)$. The $G_i$-orbit of any such integral lift $X_i$ is linearly independent over $\mathcal O_K$ modulo torsion. In fact the reduction modulo $\ell$ of its norm is nonzero over $D_i$: the absence of residual torsion over this $\ell$-extension makes $E(K)/\ell\to E(D_i)/\ell$ injective. In $k[G_i]=k[u]/u^{d_i}$, $k=\mathbf F_{\ell^2}$, the norm spans the socle. A nonzero annihilator of the generator $\bar X_i$ would contain that norm. Its orbit is therefore regular modulo $\ell$, hence independent also over $K$. The same theorem gives a single copy over $K$ of each nontrivial character in the point space.

Here is an explicit interpretation of those character spaces by rank-one Heegner points. For the degree-$\ell^j$ intermediate field $D_{i,j}$, $1\le j\le a_i$, let $A_{i,j}/K$ be the connected kernel of the trace from $\operatorname{Res}_{D_{i,j}/K}E$ to $\operatorname{Res}_{D_{i,j-1}/K}E$. In the isogeny category it is the full exact-order-$\ell^j$ factor. Its dimension is $\varphi(\ell^j)$ and its CM algebra contains $K_j=K(\mu_{\ell^j})$, acting on its points. For a character $\theta$ of exact order $\ell^j$, the primitive form $f_\theta=\mathrm{AI}_{K/\mathbf Q}(\psi\theta)$ has analytic rank one by the prime-89 theorem. Here $\psi$ is the original character of $E$. The associated modular abelian variety over $\mathbf Q$, after base change to $K$, is isogenous to $A_{i,j}$.

To check this identification, the conjugates of $\psi\theta$ as a character on ideals, with the embedding of $K$ fixed, are $\psi\theta^a$ for $a\in(\mathbf Z/\ell^j)^\times$. A coefficient automorphism fixing the induced newform must either preserve its inducing character or interchange it with its conjugate on ideals; these are the only two choices by irreducibility of the induction. The two CM infinity types distinguish the choices. Thus on $K_j$ the stabilizer is the identity together with simultaneous conjugation on $K$ and on the roots of unity. Its real fixed field has degree $\varphi(\ell^j)$. After restriction to $K$ the rational Tate module of the modular variety has exactly the characters $\psi\theta^a,\psi^c\theta^{-a}$, in the common Tate normalization. These also give the Tate module of the relative trace kernel by induction and the cyclotomic idempotent. Comparison at a coefficient prime away from the conductors and the isogeny theorem give the asserted $K$-isogeny.

Choose once a non-torsion rational Heegner trace on the modular variety. For example the classical choice used in [Burungale–Kobayashi–Ota, Proposition 3.5 and the proof of Theorem A.6](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/7F847A218FE1F6DBB390CC0279089C34) uses an auxiliary imaginary quadratic field with nonvanishing quadratic companion. Its Heegner point has a non-torsion rational component by Gross–Zagier. The auxiliary field, the Heegner point and the $K$-isogeny can all be fixed in characteristic zero. Write $H_{i,j}$ for its image in $A_{i,j}(K)\otimes\mathbf Q$, identified with the trace-kernel point space inside $E(D_i)\otimes\mathbf Q$. Its $K_j$-line is the entire factor, of rank one by the integral orbit calculation. Thus there is a **single** $c_{i,j}\in K_j^\times$ for each $i,j$, with equality in the rationalized global point group
$$
                     d_i X_i=P_i+\sum_{j=1}^{a_i} c_{i,j} H_{i,j}.
                                                                    \tag{4}
$$
Indeed the trivial idempotent of $d_i X_i$ is (1), and its projection onto every exact-order factor is nonzero by regularity of the orbit. The multiplication by $c_{i,j}$ means the stated algebraic endomorphism of $A_{i,j}$; in split character coordinates it uses the corresponding conjugate of $c_{i,j}$. Clearing denominators of these finitely many point equalities and endomorphisms requires one fixed integer. No specialization of a $p$-adic period is used in (4). Distinct integral lifts or Heegner generators can change its coefficients; their nonvanishing and all the rank assertions hold for every such fixed choice.

The same conductors can be used in the [fixed Rankin family of order two](../notes/2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md). Choose $b$ with $2\le b\le\min(a_1,a_2)$ and characters $\chi_i$ of order $\ell^b$. The local rows imposed above meet that theorem's independence hypotheses. Consequently $\pi=\mathrm{AI}(\psi\sqrt{\chi_1\chi_2})$ is fixed, with its rank-two original factor at the trivial third character. Formula (4) involves the single-conductor forms $f_\theta$, while the two primitive factors at a nontrivial third character in the Rankin family carry respectively $\chi_1\chi_2\chi_3$ and $\chi_3^{-1}$. This distinction identifies exactly which Heegner lines have prescribed traces here.

## The ordinary local determinant and all trace correlations

The extension $B_v/\mathbf Q_p$ is unramified of degree $\max(f_1,f_2)$, since both degrees are powers of $\ell$ and $K_{\mathfrak p}=\mathbf Q_p$. The formal logarithm on $E(B_v)$, extended by multiplication into a formal neighborhood, commutes with its local Galois group and has torsion kernel. Substituting (4) in (2) cancels the product $\log_p P_1\log_p P_2$. In the remaining terms, one first interprets the CM cyclotomic endomorphisms on their point factors, and then uses the elliptic logarithm in the marked component over $D_i$. For $f_1>f_2$,
$$
       (F^{f_2}-1)\Delta_p
          =d_1\log_p P_2\,\log_p\big((F^{f_2}-1)X_1\big).          \tag{5}
$$
The second point on the right is non-torsion because $F^{f_2}$ acts nontrivially on the regular first orbit. The first point $P_2$ is non-torsion as well. This proves (2), with the same argument on the opposite ordering.

To compute the rank, let $f=f_1>f_2$ and let $S$ be the cyclic group generated by $F$. Every Fourier component of $\log_p X_1$ as an element of the regular scalar representation of $S$ on $B_v$ is nonzero. Indeed the $f$ global points $F^j X_1$, $0\le j<f$, are independent over $\operatorname{End}^0(E)=K$ by the regular orbit. Their logarithms at this marking are linearly independent over $\overline{\mathbf Q}$ in $\mathbf C_p$. For the latter assertion, apply the [algebraic-point $p$-adic analytic subgroup theorem, Theorem 2.2](https://arxiv.org/pdf/1502.00768) to their tuple in $E^f$. A nonzero algebraic linear relation would put the logarithm in a proper algebraic Lie hyperplane. The subgroup supplied by the theorem contains a positive multiple of the tuple. A proper connected abelian subvariety of $E^f$ containing this multiple would give a nonzero relation on its coordinates over $K$ by isogeny decomposition, contrary to their independence. One may first take a common multiple of the tuple into a small formal neighborhood. In particular a nonzero root-of-unity Fourier row cannot have zero sum.

It follows that $z=(F^{f_2}-1)\log_p X_1$ has nonzero Fourier component at precisely the $f-f_2$ characters $\chi$ of $S$ satisfying $\chi(F^{f_2})\ne1$. Its support is closed under inversion. The local trace pairing on $B_v$ is perfect over $\mathbf Q_p$ and $S$-invariant. Over a splitting field the regular representation contains each character exactly once; the trace pairs its line perfectly with the inverse character line and with no others. The $S$-orbit span of $z$ is the direct sum of its supported lines after scalar extension, and the restriction of the trace pairing to that span is therefore nondegenerate. The Gram matrix of the spanning orbit $F^i z$ has entries exactly (3). This proves its rank over $\mathbf Q_p$. In particular the calculation traces a product down to the original local field; the linear trace of $z$ is zero.

For the density assertion, both $D_i/K$ are cyclic and disjoint by their independent totally ramified conductor places. Chebotarev over $K$ makes $(F_1,F_2)$ uniform in $G_1\times G_2$. Degree-one primes dominate there, and the condition on orders is invariant under the simultaneous inversion giving the conjugate marking. Hence it gives the same relative density among split rational primes. If $a_1>a_2$, exactly $d_2$ of the $d_1$ elements of $G_1$ have order at most $d_2$. On the complementary subset $f_1\ge\ell d_2$ and $f_2\le d_2$, proving the assertions after (3). The fields are fixed first; no uniform Chebotarev error in growing degree is needed.

There is a precise boundary to the trace transfer. In (4) every pure nontrivial Heegner component has trace zero. The prescribed point occurs in the integral orbit lift, whose trace was fixed at (1). Over $\mathbf Q_p$ for $p\ne89$ the trivial idempotent already splits off. In particular (2) and (3) provide nonzero local functions on the original Mordell–Weil directions and these fixed Heegner orbits. Identifying one of these traced quadratic functions as the localization of a particular generalized Kato class or as the original Hamilton derivative would require a further reciprocity identity. Their exact ranks alone do not give a conclusion about infinitely many usual $p$-primary groups.
