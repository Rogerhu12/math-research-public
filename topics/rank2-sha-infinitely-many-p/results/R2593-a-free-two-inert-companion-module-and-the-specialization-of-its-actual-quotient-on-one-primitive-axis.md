# R2593 — A free two-inert companion module and the specialization of its actual quotient on one primitive axis

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-free-two-inert-companion-module-and-the-specialization-of-its-actual-quotient-on-one-primitive-axis.md)。以下保留全部证明正文。

# A free two-inert companion module and the specialization of its actual quotient on one primitive axis

Use $K=\mathbf Q(\sqrt{-3})$ and
$$
 A:y^2=x^3+225,\qquad B:y^2=x^3+2025,\qquad C:y^2=x^3+25.
$$
We use both marked maps, from $C$ and from $A$, with the normalizations of [the exchanged source](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md) and [the signed formula](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md), in particular the division by six and the fixed normalization giving $Q=(-9,36)$ on $B$. Here **both** auxiliary places are inert. In contrast to [the split quotient](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md), the relevant free module is over the quotient by both norms.

Let $p$ be sufficiently large of either type. Let $q,\ell$ be distinct primes congruent to $-1\bmod120$, $p\mid q+1$, $p^b\mid\ell+1$, $b\ge1$. Use their cyclic angular quotients $G_q,G_\ell$ of orders $p,p^b$ over $K$, with generators $\sigma,\tau$ induced by the full generators. Denote the two fields by $F_q,F_\ell$, their compositum by $F$, their group norms by $N_q,N_\ell$. Put
$$
  \mathcal O=\mathcal O_K\otimes\mathbf Z_p,\quad
  S=\mathcal O[G_q]/N_q=\mathcal O[\zeta_p],\quad X=\sigma-1,
 \quad R=S[G_\ell]/N_\ell,\quad Y=\tau-1 .
$$
All freeness assertions are componentwise when $\mathcal O$ splits. Take the **sums** over kernels of the quotients in the marked points. Write $T_A,T_C$ for the resulting original and exchanged single traces at $q$, on $A,C$ respectively, and $U,U'$ for the original and exchanged double traces on $B$ at $q,\ell$. Thus the letters omitted by a quotient are summed over even when the size of the kernel is divisible by $p$. All the indicated point norms at a used letter are zero by the inert Hecke relation.

Assume
* $Q$ has nonzero reduction in $B(\mathbf F_q)/p$;
* the residual exchanged class $x_q$ of Section 3 of the exchanged source has nonzero localization at $\ell$.

The first assumption gives $x_q\ne0$ by its singular value. This is the actual class of the descended derivative of $W'_{C,q}$, with the fixed normalization. Given $q$, the second assumption is possible at every $b$ by the simultaneous Frobenius argument below.

**Theorem.** In the completed point lattice,
$$
 \ker N_q\cap\ker N_\ell\ \subset B(F)\otimes\mathbf Z_p
        \quad\text{is freely generated over }R\text{ by }U'.
 \qquad U=\Theta U',\quad \Theta\in R .                          \tag{1}
$$
For $D=A,C$, let $f_{\ell,D}(T_D)$ be the array of finite Kummer evaluations at arithmetic $\ell^2$-Frobenius of all $G_q$ translates of $T_D$ at a chosen place, with coefficients $D[p^b]$. Use the ordering in which multiplication of the point by $\sigma$ acts by multiplication by $\sigma$ on the array, i.e. coefficient $g$ evaluates $g^{-1}T_D$. The arrays have sum zero. Identify the augmentation ideal in the array variable with $S/p^b$ by multiplication by $X$, after choosing a CM generator for the torsion. Write $\tilde f_{\ell,D}$ for the coordinates under this identification. In compatible bases the two actual finite-to-singular transports $J_A,J_C$ to $B[p^b]$ conjugate the CM coefficients and keep the group variable. Then
$$
 J_A\tilde f_{\ell,A}(T_A)=
       \Theta(X,0)\,J_C\tilde f_{\ell,C}(T_C)
                   \quad\text{over }S/p^b .                       \tag{2}
$$
Here $R/YR=S/p^b$ and the rightmost factor is a unit on each slot. In particular (2) measures divisibility by the uniformizer $X$ up to and including the full cutoff $b(p-1)$.

## A compact kernel calculation

For $D=A,B,C$ use one CM component of the compact complex with transverse conditions in [the integral local calculation](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md) and [the alternating presentation](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md). Only the complex and duality are used here. The same proof applies to $B,C$: the auxiliary Frobenius over $K$ is the same $-v$ at an inert $v$, old inertia acts nontrivially at the bad places, and at the study places these angular extensions are unramified. The residual local invariants at the study places vanish for all sufficiently large $p$: for split $p$ use the nonanomaly of the three curves in the [ordinary comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md), for inert $p$ use supersingular inertia. The parity argument for the size starts at the residual dimension of the particular curve and changes parity at each transverse replacement.

Over $S$ or $R$ the degree-one cohomology identifies with the corresponding simultaneous norm kernel in the compact usual Selmer group over the indicated field. To check this, embed each norm quotient into the full permutation module by multiplication by the generator difference, with cokernel the trivial module by augmentation. Each sequence is split as a sequence of coefficient lattices over the unramified integers. On global degree one we get an injection onto the kernel of the projection because the quotient representation has no global invariants. With two factors apply this first with the second norm quotient retained and then with the first permutation module retained. The bottom injections for the smaller fields show that the image is precisely the intersection of the two kernels. There are no residual global invariants even over the compositum by the $p$-group invariant argument. Projection is corestriction, equivalent to the norm since restriction is injective. At a conductor place the quotient by the transverse local complex has no degree-one cohomology since its differential is the regular element $X$ or $Y$ up to associates. All compact classes there satisfy the rational finite condition: at these good places away from $p$ the rational local cohomology of the permutation representation vanishes by the Frobenius weights and local duality. At the other places the finite conditions are the inverse images of the rational ones and respect this embedding by rational splitting. In particular at the study places this follows from the free unramified-twist finite and singular rows. This proves the identification, including the point sublattices. The quotient of the compact usual Selmer group by completed points is a Tate module and is torsion free over $\mathbf Z_p$.

For $B$ the initial residual space is generated by $Q$ in each slot, by the signed formula. The transverse change at $q$ kills it: a nonzero finite localization rules out a new singular class by duality, and strictness kills the old line. The next change at $\ell$ gives dimension one, by parity and the one-dimensional local quotient. The minimal matrix over $R$ is therefore alternating of size one, hence zero. The compact double kernel is free of rank one in each slot.

## Primitivity and the specialization

The class of $D_q D_\ell W'_{B,q\ell}$ modulo $p$, using the full derivatives, has singular value at $\ell$ given by the transported finite localization of $x_q$. This is the pointwise computation in Section 3 of the exchanged source, applied to the $q$ derivative before descent. The value is nonzero in each CM slot. In fact $x_q$ is in a rational sign by that computation, and conjugation exchanges the split components. Thus the derivative does not vanish on restriction to the ring class field, by absence of $p$-torsion. It is the same modulo $p$ as applying the two quotient derivatives to $U'$, since the exponent of each lift agrees modulo $p$ with that of its image. On the double norm kernel these operators reduce, up to units, to $X^{p-2}Y^{p^b-2}$, by expansion of the finite geometric sums in characteristic $p$. This monomial kills the maximal ideal modulo $p$ in each component of $R$. Hence $U'$ generates the compact free module on each slot. This also proves (1) for points and makes $\Theta$ unique.

Now apply the $\ell$ derivative alone modulo $p^b$. For the quotient derivative $D=\sum_{a=0}^{p^b-1}a\tau^a$, the identity $YD=p^b-N_\ell$ shows that $DU=\Theta(X,0)DU'$ modulo $p^b$. The derivatives descend uniquely as Kummer classes over $F_q$ by absence of $p$-torsion, and the equality descends with them. At every place above $\ell$ the completion of $F_q$ is $K_\ell$, since the inert rational uniformizer has trivial ring class symbol. The singular evaluations of these descended classes are the respective transports of the finite arrays in (2).

For clarity, one can compute before folding the $\ell$ variable: the full derivative reduces to $D$ on the sum over the kernel modulo $p^b$. Its singular evaluation subtracts $[(\ell+1)/p^b]$ times the reduction of the upper point, while the lower finite evaluation is $-[(\ell+1)/p^b]$ times the reduction of the lower point since Frobenius squared is $[-\ell]$. Relative Frobenius of the fresh isogeny and the cubic factors inside the old sums identify these by $J_A,J_C$, as in Section 1 of the signed formula and Section 3 of the exchanged source. The transports are the same at every translate since the auxiliary units fix the old cubic extension. This computation uses no cancellation of $(\ell+1)/p^b$ in the coefficient ring. Removing the common $X$ by the isomorphism of the norm quotient with the augmentation ideal proves (2). Modulo $p$, the $q$ derivative of $T_C$ is a unit times $X^{p-2}T_C$, so its nonzero finite value is exactly the unit test on $\tilde f_{\ell,C}$.

Finally, to choose $\ell$, one can require simultaneously nonzero finite evaluations of $x_q$ and of any one fixed nonzero rational residual class on $A$ unramified outside a fixed finite set. Use the finite fields of the cocycles over the joint torsion and old marking field, as in [the two-source Chebotarev calculation](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md), Section 6. The restrictions remain nonzero by the central scalar and the distinct simple modules are independent. Adding $\mu_{p^b}$ keeps them nonzero since the additional abelian kernel has trivial conjugation action, whereas the vector modules have no trivial quotient. Vary a lift of complex conjugation by these translations to make both squared values nonzero, retaining $\ell\equiv-1\bmod120p^b$ and the prescribed old place. An anti-invariant class over $K$ can first be multiplied by $\sqrt{-3}$ to make it invariant. This supplies the asserted probes. The original primary group is not assumed finite.
