# R3119 — Over the actual tame division field the holomorphic CM point has no formal torsion ambiguity and an exact local division index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-over-the-actual-tame-division-field-the-holomorphic-cm-point-has-no-formal-torsion-ambiguity-and-an-exact-local-division-index.md)。以下保留全部证明正文。

# Over the actual tame division field the holomorphic CM point has no formal torsion ambiguity and an exact local division index

Use the unramified inverse weight and one-level point of [the single tame divisor formula](../notes/2026-12-13-one-tame-level-cm-divisor-with-a-unit-euler-factor-realizes-the-nonzero-inverse-weight-value-and-its-exact-valuation.md) for $A=E_{225}$. Fix the embedding of $K=\mathbf Q(\sqrt{-3})$ at the connected $\pi\mid p$. Require the old data to split at $p$ and use the strong old ray, so that the primitive generator $\pi$ gives the marked CM isogeny with trivial old phase. Choose the original common maximal-order CM model $P$ over $K$, with all old auxiliary points rational locally. Let
$$
                       L=\mathbf Q_p(P[\pi]).
$$
This is the actual field of the point generator. It is totally tamely ramified of degree $p-1$ and has residue field $\mathbf F_p$. The integral holomorphic CM model, its modular map and its primitive Néron eigen-differential are those of [the integral CM coordinate](../notes/2026-12-13-the-exact-deep-local-divisibility-of-the-tame-cm-point-after-its-unique-formal-torsion-correction.md), chosen over the split completion $\mathbf Q_p$. All eigenvalues in the finite tame coefficient field $K(\mu_{p-1})$ are in $\mathbf Q_p$ here.

The actual local class in the one-dimensional connected formal CM factor over $L$ has **no formal torsion ambiguity**. It is exactly divisible by
$$
                         p^{\,k_p+e_p},\qquad k_p=v_p(S_p),             \tag{1}
$$
in that factor over $L$, where $e_p\ge0$ is the integral modular comparison index for the specified map. Its successive divisions exist uniquely and its last division is primitive in the whole local formal group, with parameter valuation exactly $1/(p-1)$. The same assertion for the reference row has $k_p=0$ since the reference value is a unit. Formula (1) distinguishes the integral modular index from the additional arithmetic divisibility in the original row.

## The two local torsion characters

The connected $p$-torsion of the good ordinary source over $\mathbf Q_p$ is one-dimensional over $\mathbf F_p$, with tame inertia character the cyclotomic character. For example its finite flat Cartier dual is a one-dimensional étale group, on which inertia is trivial. The cyclotomic character is surjective on inertia. Hence the entire Galois image on this torsion is already its inertia image $\mathbf F_p^\times$, proving the assertions on $L$. A chosen Igusa frame may require an unramified extension to compare its point generator to $\zeta_p$, but the actual generator itself is in $L$. Every prime-to-$p$ old transport of it is also defined over $L$.

The target holomorphic factor for the Artin row is the finite twist of powers of the good CM elliptic curve with inducing character
$$
            \xi((\beta))=\Omega^{-1}((\beta))\beta\,\omega_p(\bar\beta).
$$
Compare it to the CM character of the original elliptic source $P$. At the connected prime the twisting character is unramified and has Frobenius value $\omega_p(\bar\pi)$ or its inverse in reciprocal Artin notation: $\Omega((\pi))=1$, the old finite phase of the source at $(\pi)$ is one, and (as an ideal character) $\xi((\pi))/\psi_P((\pi))=\omega_p(\bar\pi)$. The same formula holds on the reference row. This residue is not one. Indeed $\bar\pi\equiv1\bmod\pi$ would force $\operatorname{Tr}(\pi)=1$ for sufficiently large $p$, contrary to the fixed strong ray. In the Serre tensor model, taking the selected integral CM idempotent realizes this comparison already on its connected $p$-torsion: it is the source character times this unramified nontrivial character modulo $p$.

Since $L/\mathbf Q_p$ is totally ramified, the unramified twist is still nontrivial on $G_L$. The source character is trivial on $G_L$ by definition of $L$, so the target one-dimensional formal group $\mathcal F$ has no nonzero $L$-rational $p$-torsion. It then has no nonzero $p$-primary torsion over $L$. This distinguishes using the actual division field from first passing to an unramified field that kills the twist.

The old coefficients and degree calibrations belong to $\mathbf Z_p$. Take their sum of the marked points on the good quotient, in the $p$-adic completion of its $L$-points. The tame projector uses the actual action on the generator, identical to cyclotomic on inertia. Its $\omega_p$-part has zero reduction because inertia acts trivially on the residue field whereas $\omega_p(u)-1$ is a unit for $u\not\equiv1$. The CM projector on this formal kernel gives the same $Q_p$ as before after extension, and shows that it belongs to $\mathcal F(\mathfrak m_L)$ already. The scalar logarithm in a primitive integral differential has valuation $k_p+e_p+1/(p-1)$ by [tame Gauss descent](../notes/2026-12-13-the-tame-gauss-descent-of-the-one-level-heegner-differential-and-the-exact-fractional-valuation-of-its-original-cm-logarithm.md). The comparison can be made in the compositum containing $\zeta_p$; it is an equality of valuations and does not require the tame Gauss uniformizer itself to be in $L$.

## The boundary residue and local saturation

Write $e=p-1$ and choose a uniformizer $\varpi$ of $L$. In an integral parameter of the height-one formal group over $\mathbf Z_p$, the coefficients of $[p](t)$ in degrees $2,\ldots,p-1$ are divisible by $p$, and the coefficient $h$ of $t^p$ is a unit. Thus for $t=\varpi x$,
$$
          \frac{[p](\varpi x)}{p\varpi}
                   \equiv x+c x^p\pmod{\mathfrak m_L},
                \qquad c=\overline{h\varpi^{p-1}/p}\in\mathbf F_p^\times.
$$
If $1+c$ were zero, any nonzero residue $x$ would be a root of this restricted series modulo the maximal ideal; its formal derivative in $x$ is one modulo that ideal. Hensel's lemma would give a nonzero $L$-rational $p$-torsion point. It follows that $1+c\ne0$. The residue field is exactly $\mathbf F_p$, so the boundary map is multiplication by that nonzero scalar. Thus $[p]$ increases the parameter valuation by exactly one even for $v_p(t)=1/e$. At larger valuations this follows from its linear term.

The formal logarithm is an isometry and a bijection on the strict disk $v_p(t)>1/e$. At the boundary, apply the logarithm to $[p](t)$, which is inside the strict disk, and use $\log([p](t))=p\log(t)$. This proves that the logarithm preserves valuation on the whole formal group. It is surjective onto $\mathfrak m_L$: it already maps the strict subgroup onto $\mathfrak m_L^2$, and on the quotient of order $p$ its induced additive map has zero kernel. It also has zero kernel on the full group. Multiplying the primitive differential by a unit leaves all these assertions unchanged.

The logarithm of $Q_p$ can therefore be divided by $p$ in $\mathfrak m_L$ exactly $k_p+e_p$ times before attaining valuation $1/e$. The inverse logarithm on the entire local group gives all the unique divisions over $L$, proving (1). This converts the original unit-slope test into a local division-index test on a torsion-free ramified coordinate. It does not identify that local divisibility with global divisibility of the Heegner point.
