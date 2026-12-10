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
