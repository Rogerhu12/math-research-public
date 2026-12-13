# R3038 — The prescribed halfway conjugate has zero entire usual Sha and is the full local point lattice through every wild layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-prescribed-halfway-conjugate-has-zero-entire-usual-sha-and-is-the-full-local-point-lattice-through-every-wild-layer.md)。以下保留全部证明正文。

# The prescribed halfway conjugate has zero entire usual Sha and is the full local point lattice through every wild layer

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and take a sufficiently large prime
$$
                  p\equiv1\bmod12,\qquad L(A^{(p)},1)\ne0.              \tag{1}
$$
This includes the [fixed Chebotarev set of density $1/32$](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md). Put $n=p-1$, $k=1+n/2$, let $\psi=\psi_A$ in the connected embedding at $\pi$, and put $\kappa=\psi/\bar\psi$, $\theta=[\kappa\bmod p]$, $\rho=\kappa/\theta$. Use
$$
 L_b=K(\kappa\bmod p^b),\quad \operatorname{Gal}(L_b/K)=\Delta\times\Gamma_b,
 \quad K_b=L_b^\Delta,\quad F=K(\sqrt p),\quad H=\ker(\theta^{n/2})\subset\Delta .
$$
Thus $|\Gamma_b|=p^{b-1}$ and $F=L_1^H$. Consider the specified connected CM coefficient and field-action exponent $k$ in $A(L_b)$, equivalently the coefficient $\Phi_k=\psi\theta^{-k}$ over $K_b$. For **every** $b$ its whole usual $p$-primary Tate–Shafarevich group is zero. Its full completed Mordell–Weil lattice maps isomorphically, by localization at $\pi$, onto the entire local coefficient lattice. Both are free of rank one over $\mathbf Z_p[\Gamma_b]$, with surjective norms and a compatible sequence of generators.

The two complete $\Delta$-characters extending $\theta|H$ are exactly $\theta$ and $\theta^k$. Therefore passing to this index-two subgroup adds an entire regular global point lattice with integrally invertible localization, and adds **zero** usual Sha in the connected slot. At the same time, on the unprojected original curve restriction gives actual isomorphisms
$$
 \operatorname{Sel}_{p^j}(A/K_b)\ \simeq\ \operatorname{Sel}_{p^j}(A/K_bF),
 \qquad
 \Sha(A/K_b)[p^\infty]\ \simeq\ \Sha(A/K_bF)[p^\infty]                 \tag{2}
$$
for every $b,j$. The two conclusions concern different projections and fields.

## The ramified twist has zero usual group at the study prime itself

Write $B=A^{(p)}$ and $\chi=\theta^{n/2}$. The quadratic symbol of $x/\bar x$ at the split prime equals the quadratic symbol of its norm. Thus $\chi$ is the restriction of the quadratic character of $\sqrt p$. By [the precise half-index unit formula](../notes/2026-12-12-one-half-index-hermite-unit-is-equivalent-to-the-nonzero-quadratic-twist-central-value.md), (1) implies
$$
                      v_p\big(\sqrt p\,L(B,1)/\Omega_A^+\big)=0.
$$
The treatment of the additive study prime is important. Apply the [rank-zero CM BSD theorem of Burungale–Flach, Theorem 1.1](https://arxiv.org/abs/2206.09874) over $K$. The full CM torsion field over $K$ is abelian, and $L(B/K,s)=L(B/\mathbf Q,s)^2$ because induction of the CM character has the quadratic self-twist by $K$. At either place over $p$ the equation $y^2=x^3+225p^3$ has discriminant valuation six and is minimal. Its differential transports under the twisting isomorphism by the period scaling $1/\sqrt p$. At places over $2,3,5$ the possible changes to minimal differentials have bounded support there. Over $K$ the complex CM period area for $\psi$ is a fixed nonzero algebraic rational factor times $(\Omega_A^+)^2$ in the BSD normalization, including the fixed field discriminant. This also follows directly from the fixed CM period lattice homothetic to $\mathcal O_K$. For $B$ it is divided by $p$ up to factors supported on the fixed bad primes. The potentially good additive Tamagawa factors are prime to large $p$ (their orders are at most four); at the other places the curves have good reduction. There is no $p$-torsion over $K$: on each of the two CM lines the ramified quadratic twist gives nontrivial inertia at a place above $p$. Thus the rank-zero formula gives
$$
                           \operatorname{Sel}_{p}(B/K)=0.                \tag{3}
$$
This is the same bad-prime BSD mechanism used for the different fixed curve of [the quadratic shift in the Gaussian division tower](../notes/2026-12-12-a-quadratic-shift-vanishes-in-the-original-wild-division-tower-at-a-positive-density-of-study-primes.md).

For either residual CM line of $B$ the inertia exponents at the two places over $p$ are $n/2$ and $1+n/2$ in some order. They differ from both zero and one, so the line and its Cartier dual have no invariants. These properties persist in the totally ramified $p$-extensions in $K_b$. The finite local Kummer condition for a line is full at its connected place and zero at the other place. Indeed the isogeny on the local compact Lie group has zero $p$-kernel, and its derivative has valuation one or zero in the two embeddings over $\mathbf Q_p$. Over a degree-$e$ finite extension its cokernel accordingly has size $p^e$ or one. The local cohomology has dimension $e$ for either residual line by the Euler characteristic. At the old bad places the nontrivial prime-to-$p$ inertia character of $\psi$ or $\bar\psi$ persists. There is no local cohomology there by the local Euler characteristic and the absence of invariants for the line and its dual. All other finite conditions are unramified away from $p$.

Global inflation–restriction and these local conditions identify the invariants of the usual residual group for $B/K_b$ with the usual residual group over $K$. At $p$ restriction detects a zero condition by the absence of upper invariants. Away from $p$ the relative extensions are unramified and inertia is unchanged. A nonzero finite $\mathbf F_p$-space with an action by a finite $p$-group has nonzero invariants. Thus $\operatorname{Sel}_p(B/K_b)=0$ for every $b$. There is no global $p$-torsion in these layers. The Kummer sequence gives rank zero, vanishing of the entire usual primary and of all finite-coefficient Selmer groups for $B/K_b$. Now (2) follows by the two idempotents for the prime-to-$p$ quadratic extension. Restriction and norm identify the invariant local Kummer conditions, and the anti-invariant ones are the corresponding conditions for $B$ under the twisting isomorphism. This applies to the usual Kummer sequences, hence to their Sha quotients as well.

## The exchanged residual condition and an integral isomorphism

The actual halfway representation satisfies
$$
                \Phi_k=\psi\theta^{-1}\chi=\bar\psi\chi\,\rho,
                    \qquad \Phi_k\bmod p=\bar\psi\chi\bmod p.           \tag{4}
$$
The left side has the Hodge type of $\psi$ and the right-hand residual line also comes from the conjugate coefficient of $B$, of the opposite Hodge type. Thus the full and zero conditions at the two $p$-places interchange, with the full one at $\pi$ for $\Phi_k$. More explicitly, one can realize the finite-order $\theta^{-k}$ twist by the tame projector of the actual curve over $L_b$. The local finite space on its connected side is full and on its opposite side zero by the formal group dimension and local duality. There are no residual local invariants upstairs either: on the projective extension the two original coefficients coincide modulo $p$ with the unramified unit-root character, nontrivial by good reduction and the rational three-torsion on $A$. Taking the prime-to-$p$ tame projector identifies these conditions with those of (4) over $K_b$. Away from $p$ the residual conditions agree: they are unramified at good primes and the old local groups vanish.

The subgroup strict at both $p$-places in the residual Selmer group for $\Phi_k/K_b$ is contained in the zero residual group for the indicated slot of $B/K_b$. Consequently
$$
 \operatorname{Sel}_p(\Phi_k/K_b)\hookrightarrow
                          H^1(K_{b,\pi},\mathbf F_p(\Phi_k)).            \tag{5}
$$
The local space has dimension $p^{b-1}$ by the local Euler characteristic and total ramification. On the other hand $k$ is coprime to $p-1$ since $4\mid p-1$, and $k\equiv1\bmod6$. The [all-faithful analytic rank calculation](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md) gives exactly one point dimension in the connected $\theta^k$ CM slot for every wild character, and zero in its other CM slot. The global completed point lattice $M_{b,k}$ therefore has rank $p^{b-1}$. No $p$-torsion occurs on the projective fields, by the common diagonal scalar. Its residual Kummer injection fills both sides of (5). The usual Sha has zero $p$-torsion and hence zero entire primary.

Put $T_k=\mathbf Z_p(\Phi_k)$. The full local lattice at the connected place can be written $H^1(K_{b,\pi},T_k)$. Its reduction is exactly the local space in (5), since the dual residual invariants vanish and hence $H^2(K_{b,\pi},T_k)=0$. It is free over $\mathbf Z_p$ since the residual line has no invariants, and has the same rank as $M_{b,k}$. The localization map reduces to the isomorphism just proved, making it an integral isomorphism. In particular this proves the local point comparison for *all* global points in the prescribed halfway component.

For any two layers local corestriction on the residual first cohomology is surjective, by local duality and injectivity of the dual restriction from the absence of residual invariants in the larger field. It is also surjective integrally by Nakayama. Lift a basis vector from the bottom local residual group by corestriction. Its $\Gamma_b$-norm is nonzero in the upper group: that norm is restriction of corestriction and restriction is injective. The norm spans the socle of $\mathbf F_p[\Gamma_b]$ and the local dimension is $|\Gamma_b|$, so this lift generates a free residual regular orbit. Nakayama and equality of integral ranks give freeness over $\mathbf Z_p[\Gamma_b]$. Surjectivity of norms allows the bases to be chosen compatibly at successively higher levels. The equivariant localization isomorphisms transport these bases and norms to the actual completed Mordell–Weil groups.

On the connected $\theta|H$ component the integral idempotent is the sum $e_\theta+e_{\theta^k}$, since $[\Delta:H]=2$. This proves the asserted decomposition of both the global points and the usual primary. For instance choose a compatible halfway global generator $Q_b$ and represent its class modulo $p^b$ by an actual point of $A(L_b)$. The relative integer first moment for $H\times\Gamma_b$ on this point is primitive modulo $p$: there it equals $|H|$ times the nonzero wild norm of its halfway component. It has exact order $p^b$ modulo $p^b$, including after localization at the connected place. All representatives give the same moment modulo $p^b$. Thus a genuine point system realizes the restricted first mark over a quadratic base throughout the tower.

This specifies the halfway coefficient at every prime in (1), in addition to the many unspecified faithful coefficients controlled by the height method. The generators here are actual completed point-lattice generators. Identifying a particular raw toric point as one of them requires a further index calculation. Also the complete original $\theta$ contribution over $K$ is still present in the index-two subgroup; (2) preserves it.
