# R2860 — Actual norms through every wild ring-class depth and the complete local CM sphere with a study-unit original Brandt reading

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-actual-norms-through-every-wild-ring-class-depth-and-the-complete-local-cm-sphere-with-a-study-unit-original-brandt-reading.md)。以下保留全部证明正文。

# Actual norms through every wild ring-class depth and the complete local CM sphere with a study-unit original Brandt reading

Let $B:y^2=x^3+2025$, $K=\mathbf Q(\sqrt{-3})$, and let $f_+(e)=f(v_+(e))$ be the fixed cubic Brandt marking on the midpoint set $\mathcal E$ at the switched inert prime $l$. Use the second CM field $D$, ramified at $l$, and the neat compact Shimura curve $X$ of [the ramified CM divisor construction](../notes/2026-12-12-a-fixed-rational-function-with-ramified-cm-divisor-for-the-cubic-brandt-table-and-two-exact-imaginary-quadratic-norms.md). This note takes actual norms through all moving wild layers at once. It also removes the moving tame layer using the full local sphere. A fixed auxiliary character of $D$ from another prime supplies a simultaneous global norm from the original angular compositum.

Choose a large good $p$ split in $K$ and inert in $D$. The starting $D$-CM orders are maximal at $p$; fixed choices exclude only finitely many $p$. The value $a_p=a_p(B)$ is a $p$-adic unit. All original $K$-packet fields used in evaluations are unramified at $p$. Use the notation of [the simultaneous global norm construction](../notes/2026-12-12-one-global-norm-from-an-entire-original-angular-compositum-for-a-study-unit-multiple-of-the-cubic-brandt-reading.md) for a finite set $R$ of good split original angle primes, inert in $D$, excluding $p$. The additional original angular $p$-extension $A/K$ can be any finite abelian extension unramified outside $R$ on which complex conjugation acts by inversion. Write $T$ for a good Hecke correspondence killing geometric Picard groups and the supersingular divisor modules at $R$, with positive eigenvalue $h$ after the fixed normalization of the marked valuation. For fixed $R,D$ and old data choose a fixed $T$ and exclude the finitely many primes dividing $h$. At an individual allowed $p\nmid l+1$ one can use the study-unit correspondence constructed there. Degree bounds depend on $T$.

## A sector norm to the fixed tame stage for every ordinary study prime

For $k\ge1$ take auxiliary conductor $p^{k+1}$ locally in $D$; write $C_k$ for the order-$p^k$ wild subgroup over conductor $p$. For odd $p$ this is cyclic by the logarithm in the unramified quadratic local field modulo rational local units. At each midpoint we may choose a $D$-CM lift with maximal order at $p$. The full local torus acts transitively on each sphere in the $p$-tree. On the sphere of radius $k+1$, the $C_k$-orbits are the sets of endpoints specified by the first oriented edge. Indeed forgetting all but the first edge on primitive lines modulo $p^{k+1}$ has kernel of order $p^k$ acting freely. The inertia survives after adjoining all original fields unramified at $p$.

Let $S_k(x\mid z)$ be the multiplicity vector of endpoints of the $p^k$ nonbacktracking paths of length $k$ from $x$ with one fixed incoming edge, from $z$, excluded from the first step. All paths are initially in the local tree, then projected to the finite Hecke graph. Define $U_0=1$, $U_1=Y$, $U_j=YU_{j-1}-pU_{j-2}$ for $j\ge2$. The elementary oriented-edge identity is
$$
           S_k(x\mid z)-S_k(x\mid z')
                        =U_{k-1}(T_p)([z']-[z]).                      \tag{1}
$$
Indeed the vector of nonbacktracking continuations is $S_0(x\mid z)=[x]$, $S_1(x\mid z)=T_p[x]-[z]$, and $S_{j+1}=T_pS_j-pS_{j-1}$ for $j\ge1$. In applying $T_p$ to $S_j$, each earlier path occurs from backtracking in exactly $p$ ways, including when $j=1$. Subtract the two recurrences, with difference at $0$ equal to zero and at $1$ equal to $[z']-[z]$. The projection allows parallel edges and repeated vertices.

Choose a shared continuation at $x$ after excluding either of the two specified incoming edges, and continue it to length $k$ without backtracking. Start at the two available lifts over $z,z'$ respectively, pass through $x$, and follow that same projected continuation. This gives $D$-CM endpoints $Q,Q'$ with identical marked midpoint. Their two true $C_k$-orbit sums project to the two sides of the difference in (1). If $\mathcal N_k=\sum_{\sigma\in C_k}\sigma$, we have
$$
     \operatorname{sp}(Q-Q')=0,\qquad
     \operatorname{sp}((\mathcal N_k-p^k)(Q-Q'))
                  =U_{k-1}(T_p)([z']-[z]).
$$
As proved in [the integral last-augmentation construction](../notes/2026-12-12-the-exact-integral-last-augmentation-filtration-on-the-cubic-brandt-reading-and-a-linear-degree-realization-of-its-last-primitive-step.md), $f_+$ is a sum of these neighbor differences with integral coefficient sum in absolute value bounded by $|\mathcal E|\|f_+\|_1$, uniformly in $p$. We therefore obtain a genuine horizontal endpoint divisor $J_k$ of uniformly bounded degree such that
$$
     \operatorname{sp}J_k=0,\qquad
     \operatorname{sp}\mathcal N_kJ_k=U_{k-1}(a_p)f_+.
$$
Its associated function $G_k$ with divisor $TJ_k$ has bounded geometric degree independent of $p,k$ when $T$ is fixed. Use the same fixed square and sign convention as in the preceding construction. For any original pair $P_1,P_2$ on one component, put $z_k=G_k(P_1)/G_k(P_2)$. With $C_k$ acting on its coefficient field put
$$
                  H_k=N_{C_k}(z_k),\qquad
                  u_k=H_k/z_k^{p^k}.
$$
Then $v_l(z_k)=0$ and
$$
        v_l(H_k)=v_l(u_k)=h U_{k-1}(a_p)(f(v_{P_1})-f(v_{P_2})).
                                                                    \tag{2}
$$
The first quantity lies in the fixed tame-stage field for this $p$, independently of $k$. It is an actual norm from the full $p^k$ wild extension of that field. Since $U_{k-1}(a_p)\equiv a_p^{k-1}\bmod p$, the multiplier is a $p$-unit at every depth. One also has $N_{C_k}(u_k)=1$ and the Kummer class of $u_k$ modulo $p^k$ descends from $H_k$. For the additional extension $A$, the supersingular annihilator and the CM support criterion make $z_k$ an everywhere local norm over the top field as in the simultaneous norm construction. For a generator $\sigma$ of $C_k$ lifted to fix $A$, the operator $\mathcal N_k-p^k$ lies in $(\sigma-1)\mathbf Z[C_k]$. Its value on $z_k$ is consequently one actual global norm from the full original $A$ over this top field, by the norm-torus knot-group argument there.

## A full-sphere norm to an old field independent of the study prime and depth

Now also fix a good auxiliary prime $w$ different from all old primes, inert in both $D$ and $K$. Such primes exist by Chebotarev since these two quadratic fields are distinct. Starting with fixed lifts at all the $l$-midpoints, choose $w$ outside their conductors. In particular all original split ring-class angles under consideration are unramified at $w$. Use the $D$-ring class extension of local conductor $w^2$ once, with fixed last generator $\delta$ of order $w$. The integral sibling construction supplies a fixed $D$-CM divisor $J$ so that
$$
                        \operatorname{sp}((\delta-1)J)=f_+.            \tag{3}
$$
Use the fixed old ring class and level data needed for $J$, and a fixed old field containing this $w$ layer. They are independent of $p$ and all moving $p$-levels. Allow any sufficiently large ordinary $p$ also inert in $D$, unramified in these fixed data. At $p$ all points in $J$ have maximal local order. For each point in $J$ choose one CM endpoint of a nonbacktracking path of length $a\ge2$ at $p$ from that point; use its original multiplicity to form the new divisor $J_a$. Its degree is bounded by that of $J$. The choice may vary with $a$.

Let $C$ be the entire local $D$-torus quotient
$$
          \mathcal O_{D_p}^\times/
          \mathbf Z_p^\times(1+p^a\mathcal O_{D_p}),
             \qquad |C|=(p+1)p^{a-1}.
$$
We use projective good correspondences with central units in the level, as in the defining tree description; cyclic sublattices are counted up to homothety. We may choose $D$ with units $\{\pm1\}$, which also follows for the stated ramification at an odd $l$ and $D\ne K$. Consequently the full local quotient survives in the global ring class group over the old $p$-maximal level: the idelic ring class sequence quotients these local units only by rational local units and global units already scalar here. Its image is inertia at $p$. After adjoining the original fields and any allowed $A$ unramified at $p$ its order is unchanged. The last generator at $w$ also acts at level $p^a$, using its idelic unit at $w$ with trivial $p$-coordinate. The local conductor kernels at the two distinct primes inject as a product by the same units calculation; the corresponding old and original bases unramified at the respective moving primes preserve these actions. In particular $\delta$ commutes with $C$ and can be lifted to act identically on the original point fields and on $A$. If needed one starts from the common away-$p,w$ ring class modulus and adjoins the two local increases, so the two actions are defined before taking the compositum with the original fields.

Define the polynomials
$$
 B_0(Y)=1,\quad B_1(Y)=Y,\quad B_2(Y)=Y^2-(p+1),\quad
 B_j(Y)=Y B_{j-1}(Y)-p B_{j-2}(Y)\quad(j\ge3).
$$
There is an identity of actual horizontal divisors on $X$,
$$
             \mathcal N_C J_a=B_a(T_p)J,\qquad
             \mathcal N_C(\delta-1)J_a=B_a(T_p)(\delta-1)J.            \tag{4}
$$
Indeed the local units permute the entire sphere of primitive lines simply transitively, with their indicated stabilizer. Thus the trace of a single chosen endpoint lists the full cyclic $p^a$-Hecke correspondence applied to its starting CM point, including geometric multiplicities. The formula for the operator on the sphere counts backtracks: there are $p+1$ in a path of length two returning to the root, and subsequently each shorter positive-length path has $p$ backwards extensions. The action away from $p$ is unchanged, so the proof takes place on the actual CM point set before projecting to $\mathcal E$.

Let $M_0$ be the fixed old field (including the auxiliary $w$ character) composed with the chosen original packet coordinates. For fixed original packet it is independent of $p,a$ outside the indicated exceptional set. Let $M_a$ be its compositum with the $D$-ring class extension to local conductor $p^a$; then $\operatorname{Gal}(M_a/M_0)=C$. One can choose $G_a$ of bounded geometric degree with $\operatorname{div}G_a=TJ_a$, and a fixed $F_*$ with $\operatorname{div}F_*=T(\delta-1)J$, by principality and descent. Use the fixed normalization of the reading at $l$. For the same pair of original points define
$$
                  y_a=G_a(P_1)/G_a(P_2),\qquad
                  H_a=N_{M_a/M_0}(\delta y_a/y_a).
$$
In fact $H_a$ is the ratio at $P_1,P_2$ of the $B_a(T_p)$-correspondence applied multiplicatively to the single fixed function $F_*$. This follows from (4) and compatibility of divisor and correspondence pullback/norm, since locally constant factors cancel on the pair. Both sides are independent of the selected endpoints after taking this norm. In particular $H_a\in M_0^\times$ and one has exactly
$$
                  v_l(H_a)=h B_a(a_p)(f(v_{P_1})-f(v_{P_2})).         \tag{5}
$$
Modulo $p$, $B_a(a_p)\equiv a_p^{a-2}(a_p^2-1)$ for every $a\ge2$. Thus all depths simultaneously give $p$-unit multipliers when $a_p\not\equiv\pm1\bmod p$. For this CM curve the exceptional ordinary primes with $a_p\equiv\pm1\bmod p$ number $O(\sqrt X)$ up to $X$: for large $p$ Hasse's bound forces $a_p=\pm1$, and its quadratic CM Frobenius gives $4p=a_p^2+3d^2$ for some integer $d$. This removes density zero from the split-in-$K$, inert-in-$D$ set of density $1/4$. The formula also identifies exactly why the full spherical transfer at depth at least two loses its residue at those exceptional primes. Formula (2) at the fixed tame stage includes them.

The element $H_a$ even belongs to
$$
                      N_{M_a A/M_0}((M_a A)^\times).                  \tag{6}
$$
To verify this with possibly noncyclic $A$, apply the simultaneous norm argument at the top field to $y_a$. At each place over $r\in R$ it is a principal unit, because $T$ kills the whole geometric supersingular divisor module there and the original $K$-points reduce to ordinary points. At other primes split in $K$ it is a unit in an unramified extension; at primes nonsplit in $K$ the original odd anticyclotomic extension splits. Thus it is an everywhere local norm from $M_a A/M_a$. The automorphism $\delta$ centralizes its Galois group, being the identity on $A$. By Tate duality for the knot group, or its explicit dual in $H^3(\operatorname{Gal}(M_a A/M_a),\mathbf Z)$, it acts as the identity on the local-global norm obstruction. Hence $\delta y_a/y_a$ is already a global norm at the top. Transitivity of field norms gives (6). In particular its descent to $M_0$ uses all the original angle fields and all the study-prime layers at once. The upper degrees of the functions representing $y_a$ and $\delta y_a/y_a$ are independent of $p,a$ for fixed old data and $T$. No bounded degree of an element witnessing (6) over $M_a A$ is asserted.

Every $H_a$ in (5) comes from the same old function by the indicated good correspondence; the norm source grows with $a$. These are different elements of the fixed target field in general. Existence of one fixed nontrivial element imposing the original angular derivative for infinitely many study primes would require a further comparison. The exact norm identities above do not give this nonvanishing.
