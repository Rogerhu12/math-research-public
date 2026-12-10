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
