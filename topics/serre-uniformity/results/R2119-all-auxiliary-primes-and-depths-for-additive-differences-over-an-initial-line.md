# All auxiliary primes and all depths for additive differences over an initial line

Use any sufficiently large actual exceptional pair with the admissible auxiliary prime $r$, simple sibling inputs, fields $H_m$ and normalized derivative spaces $B_m$ of [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md). Use a common translating element $\tau$ as there and set $T=\tau-1$. At every vertex $v$ of distance $m\ge2$ over an initial line $x$ take the additive last derivative $\lambda_v$ in the normalization from one common generator $P_x$ and pairing root. Thus the point used on the predecessor maps to $P_x$ by the composite dual. Use the canonical additive descents over $H_m$.

**Theorem.** For every $m\ge2$, the image of $TB_m$ in the fundamental residual cohomology over $H_m$ satisfies the local Kummer condition at every place away from $p$. Equivalently this holds for all differences $\lambda_v-\lambda_{v'}$ with the same initial line. Thus the only remaining local condition on these descents is the one at $p$. In particular [the global bad second-level theorem](R2119-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-second-level.md) and [its transverse rank alternative](R2119-a-transverse-rank-alternative-from-the-second-field-selmer-classes.md) hold for **every** admissible auxiliary prime, dropping the extra Frobenius condition there.

## 1. A relative cocycle for the derivative

Write $\Gamma=\operatorname{Gal}(H_{m+1}/H_m)$, a subgroup of the $m$-th projective congruence layer. For $g\in\Gamma$ let $b_x(g)$ be its terminal translation on the $p$-frame of any $v$ above $x$. In the transported normalization this is independent of the intervening choices. It is $\ell_x(A_g)=\det(P_x,A_gP_x)$ for the leading matrix $A_g$, by the basis computation in §1 of maximal fixed-distance rank. This follows on each path by dividing the lower left entry by $p^m$. The functional is surjective since the indicated power of the common translating element gives a nonzero translation on every subtree. Choose $\sigma\in\Gamma$ with $b_x(\sigma)=1$, and write
$$
        \Delta=\sigma-1,\qquad N_\sigma=\sum_{i=0}^{p-1}\sigma^i .
$$
For a fixed sibling difference let $X_v$ be an actual centered marked point at $v$ in the completed summand. Only the order-$p$ translation action matters, so $gX_v=\sigma^{b_x(g)}X_v$ and $N_\sigma X_v=0$ by the integral unipotent trace. Put
$$
       Y_v=\Delta^{p-2}X_v,\qquad
       U_v=\frac{\Delta^{p-1}-N_\sigma}{p}X_v
              =-\sum_{i=1}^{p-1}\frac{\binom pi}{p}\Delta^{i-1}X_v .
$$
This is an integral polynomial, $\Delta Y_v=pU_v$, and $N_\sigma U_v=0$. Consequently
$$
                      U_{g,v}=\sum_{i=0}^{b_x(g)-1}\sigma^i U_v
$$
is a $\Gamma$-cocycle, with the upper bound interpreted using a representative between $0$ and $p-1$ and the empty sum for zero. We have $(g-1)Y_v=pU_{g,v}$.

The full residual class of the descended derivative has relative Weil–Châtelet cocycle $-U_{g,v}$. Indeed choose $Z_v$ with $p Z_v=Y_v$ over the algebraic closure. For $\alpha\in G_{H_m}$ with image $g$, the expression
$$
                            (\alpha-1)Z_v-U_{g,v}
$$
is $p$-torsion and defines a cocycle, restricting to the Kummer class of $Y_v$. These operations can be made in geometric points tensored with $\mathbf Z_p$, applying the fundamental idempotent. Tensoring is flat and preserves $p$-torsion, and the $p$-division may be made term by term in any finite presentation of the element. The cohomology class is independent of the division choice. This constructs a map on sibling inputs, equivariant for the independent projective auxiliary group. It coincides with the canonical pointed descent after mapping to $M$. The restriction kernel on full residual cohomology is inflated from $\Gamma$ on $M^{G_{H_{m+1}}}=C$, and has trivial auxiliary action. The absence of $\mu_p$ and the simplicity and nontriviality of the sibling types are as in [the adjoint calculation](R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives.md), §1. The stated relative cocycle follows by forgetting the division coboundary. For a finite relative group, its cohomology commutes with flat tensoring, and on the $p$-primary relative cohomology this computation detects the original class.

## 2. Ordinary reduction at the auxiliary prime

Suppose first that $E$ is ordinary at $r$. The extension $H_{m+1}/H_m$ at $r$ is unramified since $E$ has good reduction there and the auxiliary field is fixed. For an unramified local extension $L/F$ of this type with group $D$, reduction to the component group gives an injection
$$
                 H^1(D,J_r(L))\longrightarrow H^1(D,\Phi(k_L)).
                                                                            \tag{1}
$$
Indeed on the formal kernel multiplication by $p$ is invertible, and $D$ is a $p$-group. On the connected smooth special group the first cohomology vanishes by Lang's theorem and inflation-restriction. Hensel lifting and Lang's theorem also give surjectivity onto the residue-field points of the component group. The same argument applies after tensoring with $\mathbf Z_p$.

For a fixed ordinary elliptic source with a marked $r$-line in residue characteristic $r$, the component of the Abel image depends only on whether the line has connected or étale reduction. In this statement one fixes a common base point for Abel images, and one may compare different ordinary sources as well as different $p$-markings. We justify the assertion directly on smooth charts to avoid assumptions on the coarse model at elliptic points.

Over the local integer ring after unramified enlargement use the smooth full $p$-level curve with a fixed pairing. Its ordinary noncuspidal special locus is geometrically connected, since the complete fixed-pairing curve has smooth geometrically connected special fiber by [Cais–Conrad, Theorem 2.2](https://virtualmath1.stanford.edu/~conrad/papers/J5final.pdf#page=4). For an ordinary point of this fine chart the identity component of the special $r$-torsion lifts uniquely over the strict henselian local ring as an open and closed finite flat subgroup of rank $r$. Indeed the defining idempotent lifts in the finite locally free $r$-torsion algebra. The group relations follow by the same uniqueness of the lifted open and closed subsets on the source of each group operation. This construction spreads to an étale neighborhood, and defines the connected branch of the marked $r$-line. Any actual line with connected reduction is this subgroup, by containment in the open and closed piece and equality of ranks on the special fiber. The other branch is parametrized by starting at the quotient and taking the dual of its connected isogeny. Over an ordinary special field the dual of an étale isogeny of order $r$ is connected. Transport the $p$-marking by this isogeny. Every desired nonsplit-normalizer marking occurs on the fixed-pairing chart because the nonsplit torus has all determinants.

The generic maps on these étale neighborhoods, composed with the Abel map, extend to the Néron model by smoothness. A common base point may be any one of the marked points over the local field of comparison. On the connected branch the component label on the special locus descends through the étale neighborhoods, since the connected lift is unique over each strict henselization. The same holds for the dual branch. Thus each gives a locally constant label on the single connected ordinary special locus and hence a constant one. Actual sections through that locus give these labels, by the same uniqueness and the Néron mapping property. Unramified enlargement suffices to choose the prime-to-$r$ frames, and equality in geometric components implies equality on the original residue points. Differences remove the base point and applying the Hecke idempotent preserves equality.

All the $r$-endpoints in a fixed sibling comparison remain ordinary. The paths may first be taken on the original elliptic curve, then transported through the $p$-chain. Good models extend through finite flat quotients, and the $p$-isogenies give isomorphisms on $r$-torsion. Thus each last line keeps its connected or étale type, independently of the $p$-chain. We have proved that the reductions to $\Phi(k_L)$ of all $\sigma^i X_v$ agree for the same sibling input and all leaves $v$ over $x$. Even if $\sigma$ is not in the local decomposition group, its translated point is simply another marking of the same endpoint.

In §1 the same polynomial and the same $b_x(g)$ are used for both leaves. Therefore $U_{g,v}-U_{g,v'}$ has zero component for each $g\in D$. Equation (1) proves vanishing of the local relative Weil–Châtelet class of the difference. This argument does not require a choice of the auxiliary Frobenius digit.

## 3. Supersingular reduction at the auxiliary prime

In this case the pointed formula gives a direct check. We may adjoin the scalar frame and all auxiliary $r$-power points used in the formula. These extensions have prime-to-$p$ degree since the missing initial scalar action has order dividing $p-1$ and $p\nmid r(r^2-1)$. The required generator at each later step is unique on its line by the specified dual condition. All the elliptic curves along the paths have good supersingular reduction after this base change.

In [the pointed unit](R2119-a-one-dimensional-rational-unit-test-on-the-pointed-auxiliary-curve.md), formula (2), each nonzero $r$-torsion point $U$ reduces to the identity and hence has $v_r(x(U))<0$ in an integral good equation. The pointed $p$-torsion parameter $P'$ and each $[a]P'$ for $a\in\mathbf F_p^\times$ have integral coordinates since they have nonzero reduction. Thus
$$
                         x([a]P')-x(U)=-x(U)(1+o(1)).
$$
The last factor is a $p$-th power by Hensel since $p\ne r$. The remaining class, including the discriminant factor, is independent of $a$ and is killed by $e_2$. Each normalized derivative itself is therefore zero as a local additive class, by [the pointed identity](R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md), §§2–3, and prime-to-$p$ restriction. To see the identity at the descent field, use the universal descended formula at the predecessor, as in §1 of [the finite comparison](R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs.md).

## 4. Other places at every distance

At a finite prime $\ell\ne p,r$ where the original elliptic curve is potentially good, the argument of §1 of the global second-level calculation works at every $m$. After a prime-to-$p$ extension there is good reduction and the pointed ratios are units, giving unramified characters. At a true denominator prime make a quadratic extension if needed for split Tate reduction. Over the projective field this already makes the full $p^m$-torsion rational. Indeed the Tate representation on $p^m$-torsion has trivial quotient, so any scalar acting on it is the identity. The valuation of the Tate parameter $q$ is therefore divisible by $p^m$. This remains true after the initial auxiliary path, which changes the valuation at each step by a factor $r$ or $1/r$. We may adjoin full auxiliary data at prime-to-$p$ cost.

If the initial $p$-line is multiplicative, the first quotient raises $q$ to $q^p$. In the remaining $m-2$ steps to the predecessor the valuation loses at most $m-2$ factors of $p$, so it remains a multiple of $p^3$. Each valuation of a pointed unit is then divisible by $p$ by the Tate formula of §2 of the pointed unit test, whose denominators divide $pr$ when expressed relative to the parameter valuation.

If the initial line is nonmultiplicative, all outward steps are nonmultiplicative since the reverse kernel after each is multiplicative. The successive Tate parameters satisfy $q_i^p=q_{i-1}$, and the dual maps send $z$ to $z^p$. Thus the component index of the designated generator on each predecessor is the one of the original $P_x$ modulo $p$ for all choices of the outward path. Indeed raising $\zeta_p^b q_i^{a/p}$ to the $p$-th power gives $q_{i-1}^{a/p}$. The valuations of the predecessor parameters are equal, and the transported $r$-lines retain their multiplicative or nonmultiplicative types. In the same Tate formula every pointed valuation therefore agrees for the two leaves, also after each diamond operation. The ratios give unramified characters. This proves the required Kummer condition by good reduction of the fundamental supporting factor away from $p,r$. Archimedean places have no odd-primary obstruction.

The $\tau$-orbits over each initial line are the entire sets of leaves by maximal fixed-distance rank. The differences proved finite away from $p$ span $TB_m$. The two cited second-level conclusions now follow because the auxiliary Frobenius hypothesis was used only to check the local condition at $r$.
