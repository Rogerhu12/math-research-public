# R2440 — One ordinary coordinate detects the full original period after prime-to-p base change and the degree loss at arbitrary places

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-ordinary-coordinate-detects-the-full-original-period-after-prime-to-p-base-change-and-the-degree-loss-at-arbitrary-places.md)。以下保留全部证明正文。

# One ordinary coordinate detects the full original period after prime-to-p base change and the degree loss at arbitrary places

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $p$ sufficiently large of either type, $m\ge1$, $F=K(E[p^m])$. Fix an original $y\in\operatorname{Sel}_{p^m}(E/\mathbf Q)$ whose usual class $x$ has order $p^a$. Let $L/K$ be any finite extension, $n=[L:K]$, $v=v_p(n)$ and $D=FL$. The degree of the normal closure is unrestricted.

At an ordinary prime choose either coefficient summand $i$ of $E[p^m]$ over $K$. Let $J_i/D$ be cut out by this coordinate of the Kummer evaluations of all $E(L)$. Write $p^b$ for the exponent of the evaluation of $y_i$ on $G_{J_i}$. Then
$$
                               \max(0,a-v)\le b\le a.
$$
In particular if $p\nmid n$, the full original order survives on this one-coordinate splitting condition for **every** usual class, including a possible exceptional direction for simultaneous vanishing in both coordinates. Among primes of $L$ split in $J_i$ the exact relative density at which $y_i$ has this maximal surviving order is $1-p^{-1}$ for $b>0$. Primes of absolute residue degree one have prime-ideal density one in $L$. At the indicated successful places the local original reduction cannot be realized modulo $p^m$ by any $E(L)$-point.

At an inert prime let $J=D([p^m]^{-1}E(L))$ and let $p^b$ be the exponent of the original evaluation on $G_J$. For $1\le j\le m$ let $T_j$ be the subfield of $F_j=K(E[p^j])$ fixed by $(\mathbf Z/p^j)^\times$. Put $t=0$ if $T_1\not\subset L$, and otherwise let $t$ be the largest $j\le m$ with $T_j\subset L$. Then
$$
              \max(0,a-v-t)\le b\le a,\qquad t\le v+1 .
$$
When $b>0$, the relative density of primes of $L$ of maximal surviving order among those split in $J$ is $1-p^{-s}$, where $s$ is the number of elementary divisors of the evaluation image having exponent $p^b$, hence $s=1$ or $2$. If $T_1\not\subset L$ and $p\nmid n$ the full original order survives. For a prime-to-$p$ Galois field stable over $\mathbf Q$, [R2436](../notes/2026-12-12-one-projective-cm-field-at-the-first-layer-controls-the-ambiguity-from-all-prime-to-p-point-fields.md) also gives full order for large inert $p$ when $T_1\subset L$, using the exchanged point-rank theorem.

## The trace from a nonnormal point field

Over $K$ the original usual class keeps its order since $[K:\mathbf Q]=2$. At split $p$ its two projected usual components have equal order by rational conjugation, so each order is $p^a$.

For either one CM summand or the full coefficient $V$, take $c\in H^1(L,V)$ vanishing on $G_{FL}$. Then $\operatorname{cor}_{L/K}c=0$. Indeed restrict the transfer to $G_F$. The double-coset formula is a sum of transfers from $G_{F gL}$ of the restrictions of the corresponding conjugates of $c$. Each vanishes, since $F/K$ is Galois and $c$ vanishes on $G_{FL}$. Restriction from $H^1(K,V)$ to $G_F$ is injective by the central scalar $-1$ in $\operatorname{Gal}(F/K)$ on the chosen coefficient. Corestriction commutes with the point Kummer map via the point trace. Thus if over $G_D$ a multiple $r y$ equals an actual $L$-point Kummer evaluation, then $rn x=0$ in the appropriate usual component over $K$. This proof permits nonnormal $L$.

## A single ordinary coordinate

Let $R=\mathbf Z/p^m$, let $V_i$ be the chosen free rank-one $R$-module, and let $U_i$ be the corresponding direct summand of $E(L)/p^mE(L)$ under $\mathcal O_K/p^m$. Write $Z_i\subset\operatorname{Hom}_R(U_i,V_i)$ for the image of the point evaluations on $G_D$. If $r y_i$ vanishes on $G_{J_i}$, its evaluation on $G_D$ gives an $R$-linear map $Z_i\to V_i$. Extend it to the ambient module by self-injectivity of $R$; equivalently, a homomorphism from the ideal $(p^j)$ to $R$ extends to its free cover $R$ since the image of $p^j$ is divisible by $p^j$. By double duality over $R$ and the rank-one coefficient, every such extension is evaluation at a point of $U_i$. This is a projected actual $L$-point Kummer class. The trace calculation gives $rn x_i=0$. Taking $r=p^b$ proves the lower bound. The upper bound holds because $p^a y_i$ already comes from a projected $K$-point.

## Two additive maps at an inert prime

Now let $O=\mathcal O_K/p^m$, unramified quadratic over $R$, with its automorphism $\sigma$. Identify $V=E[p^m]$ with $O$ by a basis. Write $U=E(L)/p^mE(L)$, with its actual $O$-action. Its evaluations on $G_D$ are $O$-linear in the point since the CM endomorphisms are defined over $L$. They form an additive subgroup $Z$ of $U^*=\operatorname{Hom}_O(U,O)$. No $O$-stability of $Z$ is needed.

If $r y$ vanishes on $G_J$, the induced additive map $Z\to V$ extends $R$-linearly to $U^*$ by self-injectivity of $R$ and freeness of $V$. Every such extension has the form
$$
                              f\longmapsto f(P)+\sigma(f(Q))
$$
for $P,Q\in U$. Indeed choose $c\in O$ with $c-\sigma(c)$ a unit. For an $R$-linear map $A:U^*\to O$ its $O$-linear part is $f\mapsto (A(cf)-\sigma(c)A(f))/(c-\sigma(c))$, and the remainder is $\sigma$-semilinear. This follows from the quadratic equation of $c$ and $O=R[c]$. Composing the remainder with $\sigma$ gives an $O$-linear map. Duality on cyclic summands of the finite principal ideal ring $O$ represents both maps by genuine point classes. Thus over $G_D$ the evaluation of $r y$ equals $\kappa(P)+\sigma\kappa(Q)$.

The image of $\operatorname{Gal}(D/L)$ on $V$ is the subgroup of the CM units fixing $F\cap L$, since $F/K$ is Galois. If $t<m$, it contains $u$ with $v_p(u-\sigma u)=t$, taking $v_p(0)=m$ in the residue ring. Indeed its image modulo $p^j$ consists of rational scalars precisely when $T_j\subset L$. Conjugate the evaluation identity by a lift of $u$ in $G_L$. Both marked points are fixed, and the original evaluation on $G_D$ is equivariant. Subtraction gives $(u-\sigma u)\sigma\kappa(Q)=0$ there. Thus $p^t r y$ is an actual $L$-point evaluation on $G_D$. For $t=m$ this assertion is automatic. Transfer gives $p^t r n x=0$. Finally $[T_j:K]=(p+1)p^{j-1}$ by full CM inertia, as in [R2416](../notes/2026-12-12-both-ordinary-and-supersingular-primes-in-one-quadratic-different-and-the-full-unramified-affine-field-tree-over-unramified-coefficients.md), proving $t\le v+1$.

## The places that detect the period

The fields $J_i$ and $J$ are Galois over $L$. The original class restricted to their absolute Galois groups is a homomorphism to the finite coefficient. Its kernel gives a field normal over $L$ by equivariance. Conditional on complete splitting in the indicated point field, Chebotarev makes translation uniform on conjugacy-stable order conditions. For a cyclic group of exponent $p^b>1$ the maximal-order probability is $1-p^{-1}$; for a subgroup of $(\mathbf Z/p^m)^2$ the analogous formula is $1-p^{-s}$. At a good prime of residue degree one, unramified Kummer identifies translation order with the order in the local reduction quotient since the full division field is split. All marked points have zero chosen coordinate. A nonzero detected coordinate therefore separates the original reduction from all actual point reductions at this place.

For $L/\mathbf Q$ Galois, a successful degree-one prime of $L$ gives a rational prime at which no $E(L)$-point realizes the original reduction at **any** place of $L$: conjugate a proposed realizing point and place to the tested place and use rationality of $y$. Such rational primes have positive density if $b>0$, by applying Chebotarev to the union of the rational conjugates of the indicated conditions. For nonnormal $L$ the conclusion concerns the indicated degree-one prime. The bound uses $[L:K]$ itself.

Consequently, if the reductions at every designated degree-one place of $L_a$ of a tower of original classes of orders $p^a$ admit representatives from $E(L_a)$, then $v_p([L_a:K])\ge a$ in the ordinary case. At inert $p$ the elementary lower bound is $\lceil(a-1)/2\rceil$, strengthened to $a$ if the first projective field is absent. These bounds measure point-field degree at a fixed study prime. They give no upper bound on the number of study primes of positive usual corank.
