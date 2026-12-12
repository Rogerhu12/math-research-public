# R2412 — One actual quadratic relative different sees even arbitrarily sparse finiteness primes of the original CM curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-actual-quadratic-relative-different-sees-even-arbitrarily-sparse-finiteness-primes-of-the-original-cm-curve.md)。以下保留全部证明正文。

# One actual quadratic relative different sees even arbitrarily sparse finiteness primes of the original CM curve

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and one orientation $\pi_p$ at all sufficiently large good split $p$. Set $s_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. For a finite nonempty set $P$ of these primes let $M_P$ be the least-degree common point field of all the permanent depth-one nodes, as in [R2404](../notes/2026-12-12-the-minimum-common-point-field-of-all-permanent-cm-paths-and-an-exact-horizontal-root-discriminant-ratio.md). There is a fixed finite Galois extension $K'/K$ independent of $P$. Write $M=K'M_P$ and $D=\max P$. There are number fields $H/M$ of degree $D$ and $Y/H$ of degree two satisfying the exact identity
$$
                4D\log\frac{\operatorname{rd}(Y)}
                                  {\operatorname{rd}(H)}
                                    =\sum_{p\in P}\frac{\log p}{p^{s_p}}. \tag{1}
$$
Here $Y$ is obtained by adjoining the square root of a specified element of the original quadratic CM field. The auxiliary degree $D$ is the least one realizing the indicated local weights at every distinguished completion. An alternative realization takes just the actual conjugate old CM point field of degree $p$ at each $p$, with no approximation construction.

For $P=P_X$ consisting of all sufficiently large split study primes up to $X$, (1) implies
$$
         \left(\frac{\operatorname{rd}(Y)}{\operatorname{rd}(H)}\right)^{4D}
                       \asymp \prod_{\substack{p\in P_X\\s_p=0}}p .        \tag{2}
$$
The quotient by the product on the right is between $1$ and an absolute constant. Thus unboundedness of the expression on the left is equivalent to infinitude of the primes in this split family where the *whole* usual primary group is finite. There is no lower density or divergent prime harmonic sum in this equivalence. The earlier pure ray root-discriminant quotient of [R2408](../notes/2026-12-12-a-pure-mixed-ray-extension-of-the-permanent-point-field-with-exact-unit-residues-and-relative-root-discriminant.md) detected divergence of the more restrictive sum $\sum_{s_p=0}(\log p)/p$.

## A fixed quadratic base change at the dyadic places

The field $K$ has class number one. Write $\alpha_p\mathcal O_K=\pi_p$ for a generator of the chosen prime ideal. At each dyadic completion $K_v$ the quotient $K_v^\times/K_v^{\times2}$ is finite and its cosets are open. Choose finitely many global elements of $K^\times$ representing all these local classes, by weak approximation. Adjoin their square roots to $K$ to obtain a single finite Galois field $K'$. At every dyadic completion of $K'$ every element of $K^\times$ is now a square. Exclude its finitely many ramified rational primes and study primes at most $[K':K]$. For each remaining $p$ the extension $K'(\sqrt{\alpha_p})/K'$ is ramified precisely at the places above $\pi_p$ and is tamely quadratic there. At an odd prime not dividing $\alpha_p$ the quadratic algebra is unramified, and the dyadic place is locally split.

As in R2404, the joint affine normal closures of the point fields are disjoint from $K'$: their translation groups have study-prime orders, any common quotient kills those groups, and the separate connected inertias generate the remaining product of linear fields. In particular $[M:K']=\prod_{p\in P}p^{1+s_p}$. Let $\mathcal V_p(M)$ consist of the places above $\pi_p$ of ramification index one over $K$. There is one degree-one local factor in the single $p$-point field and all its remaining factors at $\pi_p$ have tame ramification index $p-1$. The other study fields and $K'$ are unramified there. This gives
$$
           \sum_{w\in\mathcal V_p(M)}[\kappa(w):\mathbf F_p]
                              =\frac{[M:\mathbf Q]}{2p^{1+s_p}}.         \tag{3}
$$
All other places of $M$ above $\pi_p$ have even ramification index. The quadratic extension by $\sqrt{\alpha_p}$ over $M$ therefore ramifies precisely at the places in (3). For a nondyadic local field, an element with even valuation gives a split or unramified quadratic algebra; odd valuation gives a ramified quadratic extension of different exponent one. The same support statement at $\pi_p$ holds for $\alpha=\prod_{q\in P}\alpha_q$.

## The actual opposite CM point field gives the weight $p$

At each $p$ choose as $T_p'$ the conjugate old point field at residual level: it is the conjugate over $\mathbf Q$ of the old permanent degree-$p$ node of R2372 for the chosen orientation. Its normal closure over $K$ has opposite residual linear character and one old strict translation line. It is unramified at $\pi_p$, since its linear character is unramified there and the old strict cocycle is locally a coboundary. Set $N_p=MT_p'$. Then $[N_p:M]=p$.

For this degree assertion one can adjoin the two residual linear slots first. Their Galois groups are independent by the separate study inertias. Over the linear base the joint translation image projects onto the entire chosen-orientation strict dual and onto the nonzero opposite old line: restriction is injective in each case by the central scalar $-1$. The two projections split independently by the action of the scalar $(-1,1)$ and the invertibility of two. At the other study primes the derived groups have prime-to-$p$ order, and the argument of R2404 separates the remaining linear fields by inertia. Adjoining the fixed $K'$ does not change the product, by the same degree and inertia argument used for $M$. Equivalently this is the two-orientation evaluation calculation in [R2392](../notes/2026-12-12-exact-rational-prime-support-and-reduction-order-cost-for-detecting-every-strict-cm-class.md). Thus adding the opposite old affine point contributes its full point-field degree.

The extension $N_p/M$ is unramified at every $w\in\mathcal V_p(M)$. Its residue degrees there sum to $p$. Hence $N_p(\sqrt{\alpha_p})/N_p$ is genuinely quadratic, with different exponent one at all primes over these places and no other ramification. Equations (3) and the discriminant norm formula give
$$
  \frac1{[M:\mathbf Q]}\log N_{N_p/\mathbf Q}
                \mathfrak d\big(N_p(\sqrt{\alpha_p})/N_p\big)
                              =\frac{\log p}{2p^{s_p}}.                 \tag{4}
$$
Here and below $\mathfrak d(Y/H)$ denotes the relative discriminant ideal in the base field, the norm of the relative different. Taking the product of these actual ideals' absolute norms gives the same sum as in (1), with the factor in (4). The extra factor of $p$ relative to R2408 is supplied by the degree of the opposite old point field, which has no ramification at the chosen study place.

## One quadratic extension suffices for the entire set

We give a second construction combining the relative discriminants in (4) into one. Take one number field $H_0/K$ of degree $D$ with the following prescribed local algebra at every $\pi_p$:
$$
          H_0\otimes_K K_{\pi_p}
                \simeq K_{\pi_p}^{\,p}\ \times\
                         V_p^{\,(D-p)/2},                              \tag{5}
$$
where $V_p/K_{\pi_p}$ is any ramified quadratic extension. Both $D$ and $p$ are odd. For existence choose a separable monic degree-$D$ polynomial representing each prescribed local algebra, choosing distinct local defining polynomials also for repeated factors. The set of coefficient vectors defining the same local algebra contains a neighborhood of this vector by Hensel's lemma and Krasner's lemma. At one additional odd place of $K$ outside the ramification of $M$ choose an Eisenstein degree-$D$ polynomial. Weak approximation on coefficients gives a single monic polynomial having all these local properties. The Eisenstein condition proves irreducibility over $K$, and it stays Eisenstein at a place of $M$ above the auxiliary place since the latter is unramified. Consequently $H=MH_0$ has degree $D$ over $M$.

Put $Y=H(\sqrt{\alpha})$ for $\alpha=\prod_{p\in P}\alpha_p$. Above $w\in\mathcal V_p(M)$ the local extension $M_w/K_{\pi_p}$ is unramified. The first $p$ factors of (5) remain copies of $M_w$, while each remaining factor stays ramified quadratic over $M_w$. Thus exactly the first $p$ factors have odd valuation of $\alpha$, and each contributes once to the relative discriminant. At every other place of $M$ above $\pi_p$ the valuation of $\alpha$ is already even and remains even in $H$. All dyadic places are split for the quadratic class and all other finite places give unramified quadratic algebras. The odd valuations at the displayed factors ensure $Y$ is a field of degree two. Extra ramification introduced in constructing $H_0$ has no effect on this relative discriminant. Formula (3) gives
$$
         \log N_{H/\mathbf Q}\mathfrak d(Y/H)
                        =\frac{[M:\mathbf Q]}2
                                      \sum_{p\in P}\frac{\log p}{p^{s_p}}.
$$
Since $\log(\operatorname{rd}(Y)/\operatorname{rd}(H))$ is the left side divided by $2[H:\mathbf Q]$, this is (1).

More generally for a degree-$D'$ base change at $w$ the weight contributed by the quadratic different is the sum of the residue degrees of the factors of odd ramification index. It is at most $D'$ and congruent to $D'$ modulo $2$, since the sum of all ramification indices times residue degrees is $D'$. To realize the prescribed weight $p$ for every $p\in P$ at those places requires $D'\ge\max P$; (5) attains the minimum. This optimality concerns the stated local weights.

Finally $s_p$ is even. On $s_p>0$ the contribution to (1) is at most $(\log p)/p^2$, a summable series independent of the set $P$. On $s_p=0$ it is exactly $\log p$. Exponentiating proves (2) with a uniform constant, and establishes the equivalence for arbitrarily sparse sets of finiteness primes. A proof that the left side of (1) is unbounded has not been obtained.
