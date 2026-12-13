# R3033 — No global denominators for the normalized Heegner tensors and an integral trace-compatible pair over the original coefficient integers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-no-global-denominators-for-the-normalized-heegner-tensors-and-an-integral-trace-compatible-pair-over-the-original-coefficient-integers.md)。以下保留全部证明正文。

# No global denominators for the normalized Heegner tensors and an integral trace-compatible pair over the original coefficient integers

Work on the strong old split ray for $E=E_1$, $A=E_{225}$, $C=E_{25}$ and $K=\mathbf Q(\sqrt{-3})$. Let $\Phi_D$ be the two tame inverse-weight holomorphic characters for $D=B,C$ of the [anticyclotomic tensor calculation](../notes/2026-12-13-the-exact-anticyclotomic-field-of-the-original-logarithm-tensors-and-integral-descent-of-points-by-one-diagonal-involution.md). Use the original coefficient embedding at $\pi$, and let $K_{b-1}/K$ be the anticyclotomic layer of order $n_b=p^{b-1}$. Write $M_{D,b}$ for the $\mathbf Z_p$ Mordell–Weil lattice of $\Phi_D$ over this layer, using the full CM order, with torsion removed. Let $s$ be the wild generator with connected-to-étale ratio $\gamma=1+p$, and put
$$
            R_b=\mathbf Z_p[\langle s\rangle],\quad
            T_b=s/\gamma-1,\quad V=U_A/U_C,\quad \lambda=\lambda(V).
$$
Use the [single top orbit](../notes/2026-12-13-a-single-top-tame-orbit-gives-the-exact-relative-heegner-logarithm-test-at-linear-height-in-the-depth.md) and denote by $v_{D,b}$ its exact point tensor in the holomorphic $E$-coordinate, with logarithm $L_{D,b}$. These are the original Hecke-normalized tensors, with **no** clearing multiplier. Extend coefficients to the integers $\mathcal O$ of a finite extension at the chosen prime containing the point coefficients, with uniformizer $\varpi$ and fraction field $L$. The extension can be common to all $b$ at the given $p$.

Then
$$
 \begin{aligned}
      v_{D,b}&\in \mathcal O\otimes M_{D,b} &&(D=B,C,\ b\ge1),\\
      \mathcal O[\langle s\rangle]v_{C,b}
                  &=\mathcal O\otimes M_{C,b} &&(b\ge1),\\
      v_{B,b}&\notin\varpi(\mathcal O\otimes M_{B,b})
                                             &&(n_b>\lambda).
 \end{aligned}                                                        \tag{1}
$$
In particular the joint saturation of the pair of single tensors at every $b\ge3$ is exactly $\mathcal O^2$. The two summands here have different old characters and their projectors are integral. Moreover one can choose **over $\mathbf Z_p$** norm-compatible points in the completed groups, with
$$
 \begin{gathered}
        R_b z_{C,b}=M_{C,b},\qquad
        \operatorname{loc} z_{B,b}=V(T_b)\operatorname{loc} z_{C,b},\\
        R_b z_{D,b}\otimes\mathcal O
                  =\mathcal O[\langle s\rangle]v_{D,b}.                 \tag{2}
 \end{gathered}
$$
Localization here and below is at $\pi$, in the common $E$-coordinate. These are statements of primitivity of specified global point tensors. They do not assert that a given eigen-differential is primitive on the entire Néron model.

## Identification of the integral local coordinate

Use the realization of $M_{D,b}$ on the elliptic curve $E$ over the old and tame extension by the finite twist $\Phi_D/\psi_E$. For clarity, tensoring a representation by a finite character $\kappa$ uses the $\kappa^{-1}$-summand of points after trivializing the twist. The degree of this extra extension over $K_{b-1}$ is prime to $p$, so the usual trace idempotent and restriction give this identification on integral lattices. Equivalently one may take the corresponding summand of the Weil restriction. The old field splits at the chosen place by the ray. At $\pi$ the tame twist is the inverse of the tame connected-to-étale character, so the point summand is $e$ for the direct Teichmüller character. The wild action on this model agrees with $s$: the extension with fixed prime-to-$p$ part acts trivially on the twisting factor. The two full local groups identify with the same
$$
         J_b=e\log_{\widehat E}\widehat E(\mathfrak m_{F_b^{\rm loc}}),
$$
where $F_b^{\rm loc}$ is the field of the ratio of the two CM characters modulo $p^b$. Indeed, at this totally ramified place the nontrivial tame summand kills reduction, and the formal logarithm has no kernel by the [local ratio-field calculation](../notes/2026-12-13-the-anticyclotomic-local-field-whose-entire-tame-logarithm-lattice-is-generated-by-one-top-heegner-orbit.md). This is also the local Kummer lattice of the point character. The unramified factor in the choice of the old identification is fixed with the common marking.

After faithful scalar extension, the local orbit of $v_{C,b}$ gives all of $J_b$, and
$$
      \operatorname{loc}v_{B,b}
                =\epsilon_p a\,V(T_b)\operatorname{loc}v_{C,b},         \tag{3}
$$
where $\epsilon_p a$ is the algebraic comparison unit. This follows from that same ratio-field calculation by identifying the local logarithms with the logarithms of the specified tensors. One may take the compositum of $L$ and the completed unramified field to check lattice inclusions and then descend by faithful flatness. In particular both localizations are integral at every depth. The [reference isomorphism](../notes/2026-12-13-an-integral-global-to-local-isomorphism-for-the-reference-point-character-on-the-entire-anticyclotomic-tower.md) says that $M_{C,b}\to J_b$ is an integral isomorphism and that these are free $R_b$-modules of rank one. This proves both reference assertions of (1).

## A bounded strict residual group kills every putative denominator

The [global trace and saturation calculation](../notes/2026-12-13-stable-joint-global-divisibility-of-the-two-true-heegner-rows-and-nearly-full-division-fields-of-two-actual-points.md) gives a uniform denominator for the two rows at a fixed $p$, with
$$
            \operatorname{Tr}_{b/b-1} v_{D,b}=\alpha v_{D,b-1},
                           \qquad \alpha=\bar\pi/\omega(\bar\pi).
$$
The [primitive differential bound](../notes/2026-12-13-the-primitive-differential-of-each-ordinary-optimal-quotient-costs-at-most-one-digit-at-the-study-prime.md) also explains why the integral differential comparison is independent of the depth. We shall need only boundedness of the denominator, and the unit trace relation.

Choose the least $k\ge0$ for which $\varpi^k v_{B,b}$ is globally integral for every $b$. If $k>0$ these points give residual Kummer classes $c_b$ after reduction modulo $\varpi$. They are strict at both $p$-places: at $\pi$ this follows from (3), and at $\bar\pi$ the local finite condition for this CM type is zero. By the [interchange of local conditions](../notes/2026-12-13-the-exact-interchange-of-the-two-original-selmer-conditions-at-every-inverse-weight-wild-character.md) their residual coefficient is $A[\bar\pi]$ with the residue field extended. The old conditions agree and are unramified. Strictness puts all these classes in the *original* residual Selmer group over $K_{b-1}$, regardless of which of the two $p$-places is active.

Over $K_\infty$ this last group has dimension at most $2\lambda$ after reduction, measured over the residual scalar field. Indeed the [original dual computation](../notes/2026-12-13-normalizing-the-actual-rank-zero-block-costs-no-primary-order-and-the-original-selmer-dual-is-integrally-free-over-the-integers.md) identifies the dual of the full $\bar\pi$-primary group with a free $\mathbf Z_p$-module of rank $2\lambda$. The residual classes inject into its $p$-torsion on the discrete side by vanishing of $H^0(K_\infty,A[\bar\pi^\infty])$, since nontrivial prime-to-$p$ residual inertia survives. Restriction of the finite-layer residual cohomology to $K_\infty$ is likewise injective. Each residual Kummer map used here is injective on the point lattice modulo the uniformizer by the same absence of torsion. These assertions commute with scalar extension from $\mathbf F_p$.

Fix $i$ and take $b>i$. Restricting $\operatorname{cor}_{b/i} c_b$ back up is the action of the relative norm. On the residual representation of the wild cyclic group it is
$$
             \sum_{j=0}^{n_b/n_i-1}s^{j n_i}
                          =(s-1)^{n_b-n_i}.
$$
The wild action is unipotent on the bounded residual space, and the residual change of twist is trivial on this group. Thus the norm is zero once $n_b-n_i\ge2\lambda$. By injectivity and the trace identity, $\alpha^{b-i}c_i=0$. Since $\alpha$ is a unit, all $c_i$ vanish, contradicting minimality of $k$. This proves integrality without any assumption on the original usual primary. This argument also works for any bounded-denominator trace-compatible family with integral localizations in these same two groups.

Modulo $\varpi$ the operator $V(T_b)$ has image of dimension $\max(0,n_b-\lambda)$ on the free reference module, by $T_b\equiv s-1$ and the [unit-content result](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md). Hence the target is primitive whenever $n_b>\lambda$, proving (1). The threshold includes $b\ge3$ by the [two-orbit degree bound](../notes/2026-12-13-two-forbidden-intervals-for-the-full-original-katz-lambda-from-the-first-two-pure-wild-orbits.md).

## Returning to the original coefficient ring

Choose successive free reference generators $z_{C,b}$ with trace $z_{C,b-1}$. This is possible by the reference trace surjectivity and locality of the group rings: relative trace of a generator generates the lower module and any unit correction lifts. Localization for $B$ is an isomorphism after tensoring with $\mathbf Q_p$. In fact (3) has nonzero evaluation on every character by [actual inverse-point nonvanishing](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md). Its translates span the local space, and the global coefficient rank is $n_b$ by the simple-zero theorem on those same character components.

Write $v_{C,b}=r_b z_{C,b}$ with $r_b$ a unit of $\mathcal O[\langle s\rangle]$. Then $(\epsilon_p a\,r_b)^{-1}v_{B,b}$ is integral, and its localization is the rational vector $V(T_b)\operatorname{loc}z_{C,b}$ by (3) and $V\in\mathbf Z_p[[T]]$. Injectivity over the fraction field and descent of integral lattices show that this vector comes from $z_{B,b}\in M_{B,b}$. The local formula commutes with trace, so injectivity proves exact trace compatibility globally. This proves (2).

In particular the reference is genuinely generated by the indicated points on the whole tower, and the target has no hidden common denominator. It remains to rule out $V(T)\in T^2\mathbf Z_p[[T]]$ for infinitely many different study primes.
