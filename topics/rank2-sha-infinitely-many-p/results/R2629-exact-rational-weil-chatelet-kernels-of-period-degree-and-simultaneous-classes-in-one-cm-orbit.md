# R2629 — Exact rational Weil–Châtelet kernels of period degree and simultaneous classes in one CM orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-rational-weil-chatelet-kernels-of-period-degree-and-simultaneous-classes-in-one-cm-orbit.md)。以下保留全部证明正文。

# Exact rational Weil–Châtelet kernels of period degree and simultaneous classes in one CM orbit

Take $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and any sufficiently large $p$, split or inert. Write $M_L=A(L)\otimes\mathbf Z_p$ and $T=\Sha(A/\mathbf Q)[p^\infty]$. Fix $n=p^m$, $m\ge1$. Use the single inert prime killing all finite rows at precision $n$ and the fixed split variables of [the common projection theorem](../notes/2026-12-12-one-inert-conductor-with-split-variables-realizes-every-primitive-finite-selmer-vector-at-both-study-types.md). In particular the full auxiliary product is chosen before any class.

For **every** $y\in\operatorname{Sel}_n(A/\mathbf Q)$ of order $n$, with usual image $\xi\in T[n]$, take the projection of that theorem to $F/K$ cyclic of order $n$. Write $D=F^{\langle c\rangle}$ for the degree-$n$ reflection field. Then
$$
 \begin{split}
 \ker\big(H^1(\mathbf Q,A)\to H^1(D,A)\big)&=\langle\xi\rangle,\\
 \operatorname{Tr}_{D/\mathbf Q} M_D/nM_{\mathbf Q}
                          &=\langle y\rangle\cap(M_{\mathbf Q}/nM_{\mathbf Q}).
 \end{split}                                                       \tag{1}
$$
Restriction of $y$ is represented by a trace-zero point in the saturated CM orbit. The formulas hold at every earlier step with the coefficient reductions. Thus **each** original usual class of order $n$ has a splitting field of degree exactly $n$ over $\mathbf Q$ with this exact kernel, and with point norm precisely $nM_{\mathbf Q}$. The field is a reflection field, generally nonnormal over $\mathbf Q$. This extends the period-degree phenomenon of [the second quadratic field construction](../notes/2026-12-12-every-usual-class-has-a-cyclic-splitting-field-of-its-period-and-an-exact-weil-chatelet-kernel.md) to the CM base and both study types using a common support.

More generally let $\xi_i$ generate a direct sum of cyclic groups of orders $p^{m_i}$, $1\le m_i\le m$. Using the same auxiliary product, the projections can be chosen jointly surjective onto $\prod_i C_{p^{m_i}}$. In the reflection field of the compositum, of degree $\prod_i p^{m_i}$ over $\mathbf Q$, all the classes vanish and have representatives from one saturated CM orbit. Over $K$ the representatives can even be taken in the saturated ordinary group orbit of a single point constructed in that CM span. We claim exactness of the individual kernels in (1), without a claim on the entire kernel of this compositum.

## The connecting map with actual points

Work first over $K$ with $\mathcal O=\mathcal O_K\otimes\mathbf Z_p$. Put $G=\langle\sigma\rangle$, $X=\sigma-1$, $N=\sum_{g\in G}g$, $R=\mathcal O[G]/N$, and $L=\ker(N:M_F\to M_K)$. There is no residual point torsion in $F$ by invariants for the $p$-group and the vanishing over $K$. By the common projection theorem $L=R Z$, free with $Z$ the generator corresponding to a vector of augmentation $y_K=\operatorname{res}_{K/\mathbf Q}y$. Here and below we take the two CM components together. In particular $L/XL$ is free of rank one over $\mathcal O/n$.

Let $\mathcal D=\sum_{j=0}^{n-1}j\sigma^j$. Then $\mathcal D X=n-N$. Embedding the norm-quotient complex in the full permutation complex by $X$ gives
$$
             \operatorname{Kum}_n(-\mathcal D Z)
                             =\operatorname{res}_{F/K} y_K .        \tag{2}
$$
Indeed on a lift of a coefficient vector, $-\mathcal D X$ modulo $n$ is multiplication by $N$, the map taking augmentation followed by restriction. This holds on global cochains by the permutation identification, and the degree-one augmentation is the specified finite class. Local conditions are respected since $y_q=0$. Restriction on these finite-coefficient classes is injective by absence of $A(F)[n]$.

The entire relative Weil–Châtelet group over $K$ is $H^1(G,A(F))$, identified with $L/XM_F$ by cyclic cohomology and completion since it is killed by $n$. The composite
$$
       L/XL\ \longrightarrow\ L/XM_F\ \longrightarrow H^1(K,A)
$$
sends $Z$ to $\xi_K$ up to a sign. In fact the division of $-\mathcal D Z$ by $n$ has Galois difference modulo torsion at $\sigma$ equal to $-Z$ since $X(-\mathcal D Z)=-nZ$. More explicitly one may choose an actual trace-zero representative of $Z$ modulo $nL$, because the integral trace-zero subgroup is dense in the completed one. The Kummer cocycle of $-\mathcal D Z$ on $G_F$ extends by (2). Subtracting the coboundary of a division point on the full absolute group gives a cocycle in $A$ trivial on $G_F$, whose value at $\sigma$ is $Z$ up to a torsion point fixed by $G_F$. This torsion ambiguity is zero since $A(F)[n]=0$. This proves the assertion and gives the full kernel $\mathcal O\xi_K$.

The map $L/XL\to\operatorname{Sel}_n(A/K)$ given by the augmentation is injective onto $\mathcal O y_K$. Indeed $y$ has order $n$ and the CM span of a rational class of this order is free over $\mathcal O/n$. To check injectivity write a coefficient as $a+\sqrt{-3} b$ and separate the two reflection signs. The preimage of the point group is $XM_F/XL$ by the preceding computation. For $Z'=XU$, $-\mathcal D Z'\equiv NU\bmod n$ in points. Thus the point intersection is exactly $NM_F/nM_K$, by (2) and finite restriction injectivity. Taking positive parts proves (1). Explicitly restriction to $K$ and to $F$ across the two quadratic extensions detects $p$-primary classes by corestriction. The positive part of $\mathcal O\xi_K$ is generated by $\xi_K$ alone. Averaging a point $U$ with its conjugate gives the norm from $D$ in the positive part, and the restriction of the group sum to $D$ gives the sum over its embeddings. The entire rational restriction kernel is killed by $n$ as well.

Averaging the representative in (2) gives the asserted point over $D$, since averaging uses a unit modulo $n$ and the trace-zero lattice is stable. The saturated CM orbit contains this lattice by the full-spectrum and rank assertions, and representatives modulo $n$ can be taken in actual points. Every class of order $n$ has a lift of order $n$ by the usual finite Kummer sequence. If $\xi$ has smaller order one can also obtain a lift of order $n$ by adding a point class when necessary. For exact order $n$ the point intersection in (1) is zero, and a splitting field of smaller degree is impossible by transfer.

## Simultaneous independent projections

Take lifts $y_i$ at their respective precisions of the independent $\xi_i$. Their residual reductions are linearly independent since their images in $T[p]$ are $p^{m_i-1}\xi_i$. They give independent vectors in the single residual transverse space $W$ of dimension $d=s+1$ where $s=\dim\operatorname{Sel}_p(A/\mathbf Q)$. Indeed the original classes have zero local value and the map into this space is the identity on their global cocycles. For the smaller precisions use the same split variables and the projected minimal complex. Its linear terms are unchanged modulo $p$.

In the projection proof the residual linear matrix on $W$ can be any alternating matrix having radical the line of $y_i\bmod p$. This is the freedom to choose the nonsingular form $J$ on the complement, since the correction $\gamma$ vanishes modulo $p$. These matrices $B_i$ can be chosen linearly independent. For $d\ge5$ the nonsingular alternating forms on a given quotient of dimension $d-1$ span the entire space of dimension $\binom{d-1}2$. For example extend any coordinate pair to a perfect matching and subtract two matching forms differing just by changing that unit coefficient. This dimension exceeds the number of previously chosen forms, as there are at most $s=d-1$ desired vectors. For $d=3$ distinct radical lines force independence for two forms and there are at most two. This proves the choice.

The mod-$p$ exponent rows $(1,x_i)$ map linearly to $B_i$ by the tangent map with the inert coordinate included. Thus the rows are independent. Nakayama gives joint surjectivity at the stated orders, proving the degree. Each individual cyclic trace comes from the same point traced first to the compositum. Indeed the individual rows factor through that compositum and trace is transitive. The individual saturated CM spans are contained in the saturated CM span there, and averaging recovers the representatives over the reflection field.

For the ordinary orbit assertion over $K$, choose actual trace-zero representatives $P_i$ as above in the individual cyclic fields and put $P=\sum P_i$ in the compositum. In the rational group algebra averaging over the kernel of the $i$-th projection sends $P$ to $P_i$, because it kills all other summands by independence and their norm zero. Thus all representatives lie in the saturated ordinary orbit of $P$. In particular for two classes the product degree is optimal even under this last single-orbit condition by [the two-class lower bound](../notes/2026-12-12-two-independent-original-classes-from-one-abelian-point-orbit-cost-the-product-of-their-orders.md), since restriction to $K$ preserves independence. No uniform bound on the sizes of the original usual groups follows from these splitting fields alone.
