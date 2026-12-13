# R3029 — The primitive differential of each ordinary optimal quotient costs at most one digit at the study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-primitive-differential-of-each-ordinary-optimal-quotient-costs-at-most-one-digit-at-the-study-prime.md)。以下保留全部证明正文。

# The primitive differential of each ordinary optimal quotient costs at most one digit at the study prime

Use the two actual forms $f_D^+$ of the [ordinary modular logarithm](../notes/2026-12-13-one-fixed-ordinary-modular-logarithm-for-the-entire-inverse-weight-diagonal-and-the-exact-gauss-cost-at-every-wild-depth.md) and its reference, $D=B,C$. Take the **optimal** newform quotient $q:J_1(Np)\to A_D$ at its primitive level, with $p\nmid N$. The prime is sufficiently large on the old split ray. Write $\eta_D$ for the differential on $A_D$ with pullback $f_D^+(Q)\,dQ/Q$ at the specified multiplicative Tate cusp. Work over the integers $\mathcal O$ of the tame cyclotomic extension of a sufficiently large unramified field at $p$, including the old markings. Use the Néron lattice **after this base change**. On the indicated coefficient line of invariant differentials it satisfies
$$
       \omega_{\mathcal A_D,\mathrm{line}}=\mathcal O p^{k_D}\eta_D,
                          \qquad k_D\in\{0,1\}.                        \tag{1}
$$
The reduction of the map from the multiplicative Tate submodule of the nontrivial-diamond ordinary source to the corresponding rank-one submodule of the target is zero modulo $p$ exactly in the second case. Equivalently the line in the dual quotient coming from the dual of the connected target specializes to zero on $p$-torsion in the dual ordinary source precisely in that case.

The cost here is for the fixed ordinary quotient used for **every** wild conductor. It is separate from the fractional Gauss correction of the other, nonordinary, newform. We do not presume multiplicity one modulo $p$ or that connected kernels automatically give smooth maps at ramification index $p-1$.

## Integral ordinary source

We give details of the integral models used for this assertion. If necessary take $N$ larger by an auxiliary fixed prime-to-$p$ level, so it is at least $4$, and precede $q$ by the pushforward from that cover. This leaves its Tate map surjective: the old push-pull is multiplication by the fixed cover degree prime to $p$. At the selected cusp one can use the same parameter, or one of fixed prime-to-$p$ width. All changes of the old multiplicative generator there are by units on the differential. Forgetting this extra old level commutes with $U_p$ and the new diamonds. Below $J$ denotes the resulting source Jacobian.

We use the following results of Cais, with $r=1$ and the convention for Hecke operators giving the usual action on cotangents.

* In [The geometry of Hida families II, §3.1](https://arxiv.org/pdf/1407.5709), see (3.1.7), Proposition 3.1.9 and Proposition 3.1.13. The good quotient $B_1$ has cotangent space consisting at this level of the characters nontrivial on the new tame diamonds. It acquires good reduction over the cyclotomic extension. At this first level its comparison with the nontrivial-diamond summand is integral at $p$: the projector complementary to the average over $\mathbf F_p^\times$ has denominator dividing $p-1$. The quotient by the connected complementary subvariety and the image of the numerator of the projector are isogenous with compositions equal to multiplication by $p-1$. This follows by factoring the numerator through the connected quotient and restricting the quotient map to its image. Thus on the indicated summand both Tate and Néron lattices agree.
* On this good factor take the ordinary idempotent for $U_p$ in the completed endomorphism algebra. Its $p$-divisible group $\mathscr G$ is ordinary. This is [ibid.](https://arxiv.org/pdf/1407.5709) Proposition 3.1.11, Definition 3.1.14 and Corollary 3.1.21, using Proposition 3.1.9 to interchange the adjoint and usual conventions by the Atkin–Lehner isomorphism over the field containing the old and new roots. This isomorphism extends on the good models. In particular the connected subgroup is of multiplicative type and the quotient is étale.
* In [The geometry of Hida families I, Proposition 3.3.3, (3.3.4a)](https://arxiv.org/pdf/1407.5707), the ordinary dualizing differentials on the regular model are precisely the ordinary forms integral at the cusp $\infty$. These are the ordinary Néron cotangents: for the proper regular model with geometrically reduced special fiber the relative connected Picard is the identity component of the Néron model by the Picard–Néron comparison, and its Lie algebra is $H^1(\mathcal O_X)$ with dual $H^0(\omega_{X/\mathcal O})$. Here one can first use the model over the cyclotomic integers and then extend unramified. The multiplicative marking version and the point-generator version are identified over this base by the chosen root of unity. In particular the normalized form on the indicated line generates the full intersection with this cotangent lattice by its integral coefficients and leading coefficient one.

The character at the new diamonds is $\omega^{-1}$ and the $U_p$-eigenvalue is the unit $\bar\pi/\omega(\bar\pi)$ on the selected line. The diamond values generate the coefficient field $\mathbf Q(\mu_{p-1})$, split at $p$, by the [elliptic quotient computation](../notes/2026-12-13-the-two-minimal-elliptic-quotient-fields-of-the-original-ordinary-newforms-and-the-integral-cm-lattice-at-every-prime.md). Thus the corresponding integral coefficient projector on the target is available already among the new diamonds. Its factor $\mathscr H$ on the good $p$-divisible group has height two, dimension one and is ordinary, also seen from the [CM splitting](../notes/2026-12-13-a-fixed-degree-three-depletion-splits-both-genuine-ordinary-modular-quotients-into-cm-elliptic-powers-with-uniformly-bounded-isogeny-exponent.md). The ordinary source maps onto this target on Tate modules. Indeed the optimal quotient has connected kernel in characteristic zero, giving surjectivity before projection; the target projector and $U_p$ on this factor show that the map factors through the source projectors. On good models this is an actual map of $p$-divisible groups by extension of the homomorphisms and application of integral idempotents.

## Why the residue can lose at most one power

Write $T,T'$ for the integral Tate modules of $\mathscr G,\mathscr H$, and $M,M'$ for their multiplicative submodules. Thus $T/M$ is unramified over the tame base and $M'$ is a rank-one cyclotomic twist of an unramified lattice there. Let $I$ be inertia over that base. For the surjection $q_*:T\to T'$ one has
$$
                (I-1)T'\subset q_*M\subset M'.
$$
Indeed any lift in $T$ of a given vector in $T'$ has inertia differences in $M$. Restricting to $M'$ on the left gives $pM'\subset q_*M$, since the cyclotomic character on $I$ has image $1+p\mathbf Z_p$. It follows that $q_*M=p^kM'$ with $k=0$ or $1$. Over the completed unramified extension the multiplicative groups are products of $\mu_{p^\infty}$, with map given by the same integral matrix as on Tate modules. The pulled-back primitive cotangent therefore has content exactly $p^k$ on the source. There are no further differentials coming from the étale quotient. The cusp comparison proves (1), and reduction of that matrix proves the stated tests, using Cartier duality for the étale dual of a multiplicative group.

There is a further restriction on the one-digit case. If $k=1$ then
$$
                 T/M\longrightarrow T'/pT'
$$
is surjective, so the two-dimensional residual quotient must be unramified even before tame extension whenever the étale quotient of the source is unramified there. In any event, as a module for the operators acting on the ordinary source and mapping equivariantly to scalars on the target slot, the reduction of $T/M$ must have a quotient of dimension at least two at the specified residual eigenvalues. This also follows directly by reducing $q_*M\subset pM'$. We have not used a claim of cyclicity for this exceptional residual system.

For example, in the [top-orbit comparison](../notes/2026-12-13-the-anticyclotomic-local-field-whose-entire-tame-logarithm-lattice-is-generated-by-one-top-heegner-orbit.md) replace each eigen-differential by $p^{k_D}\eta_D$ and denote the logarithms by $L^{\rm int}_{D,b}$. After the same scalar extension the reference orbit then gives precisely $p^{k_C}\mathcal J_b$, and the target gives
$$
       R_O L^{\rm int}_{B,b}
           = p^{k_B}(U_A/U_C)(T_b)\mathcal J_b .
$$
Both costs are fixed for every depth and each can be tested on one finite multiplicative torsion group. In particular in the full lattice $\mathcal J_b$ the quotient of $T_b\mathcal J_b$ by $T_b^2\mathcal J_b+R_O L^{\rm int}_{B,b}$ has length $\min(b,t_p+k_B)$. Its boundedness as $b$ varies is still equivalent to finiteness of the entire original usual primary. Infinitude of study primes with that boundedness is open.
