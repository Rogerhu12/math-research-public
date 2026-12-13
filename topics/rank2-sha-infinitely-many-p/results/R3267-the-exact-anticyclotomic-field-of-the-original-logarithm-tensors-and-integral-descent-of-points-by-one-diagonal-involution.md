# R3267 — The exact anticyclotomic field of the original logarithm tensors and integral descent of points by one diagonal involution

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-anticyclotomic-field-of-the-original-logarithm-tensors-and-integral-descent-of-points-by-one-diagonal-involution.md)。以下保留全部证明正文。

# The exact anticyclotomic field of the original logarithm tensors and integral descent of points by one diagonal involution

Let $H_0=K_{(M)}$ and $E=E_1/K$, with the fixed old $M$ as in the [elliptic quotient fields](../notes/2026-12-13-the-two-minimal-elliptic-quotient-fields-of-the-original-ordinary-newforms-and-the-integral-cm-lattice-at-every-prime.md). For a strong-ray prime $p$ and $b\ge1$ let $F_b/H_0$ be the quotient of the ray extension of modulus $Mp^b$ given on an old-normalized generator by
$$
    (\beta)\longmapsto \bar\beta/\beta\bmod\mathfrak p^b.
$$
Its group is $(\mathbf Z/p^b)^\times$ by the Chinese remainder theorem. Fix a Néron differential on $E$ in the holomorphic CM type and extend its $p$-adic elliptic logarithm $\overline{\mathbf Q}$-linearly to
$$
            \mathcal V=E(\overline K)\otimes_{\mathcal O_K}
                                                   \overline{\mathbf Q}.
$$
Use the algebraic Galois action on the point factor, fixing these tensor coefficients.

Each of the two genuine logarithms $L_{D,b}$ from the [single top orbit](../notes/2026-12-13-a-single-top-tame-orbit-gives-the-exact-relative-heegner-logarithm-test-at-linear-height-in-the-depth.md), and likewise $H_{D,b}$ from the [two-orbit comparison](../notes/2026-12-13-global-heegner-logarithm-generators-of-the-original-ordinary-division-lattices-using-two-tame-orbits-per-conductor.md), has a unique preimage in $\mathcal V$. Over $H_0$ its exact field of definition is $F_b$. Every primitive and imprimitive wild angular character occurs in this tensor, at one fixed faithful tame angular character. The two rows together imply
$$
                  \operatorname{rank}_{\mathcal O_K} E(F_b)
                          \ \ge\ \varphi(p-1)\,p^{b-1}.                 \tag{1}
$$
For integral points whose class modulo torsion has descended from a larger old ray field, a single diagonal involution realizes this descent at the cost of the fixed integer $2M$.

## The logarithm preimages and their stabilizers

At the exact depth $i$ of a wild character $\chi$ of order $p^{i-1}$ the modular formula gives the primitive reading $G_{i,\chi}J_D(\gamma^{-1}\chi(\gamma)-1,\chi(\gamma)-1)$ as a sum of abelian logarithms. Resolving the CM factors over the algebraic closure gives the logarithm of a tensor in $\mathcal V$. The elliptic logarithm on this space is injective by the $p$-adic analytic subgroup theorem on powers of $E$: take a $K$-basis of points modulo torsion in the finite span under consideration. A linear relation among their logarithms over the algebraic numbers would put a multiple of this tuple of points in a proper algebraic subgroup, hence impose a CM relation. See the [simultaneous CM logarithm argument](../notes/2026-12-13-every-inverse-weight-value-of-the-genuine-ordinary-point-quotient-is-transcendental-and-both-normalized-rows-are-linearly-independent.md).

Here it matters which two coordinates enter the toric character. On the diagonal the inducing character for the differentials before taking the primitive is $\delta_D((\beta))\beta\,\omega(\bar\beta)\chi(\bar\beta)\chi(\beta)$, and the marked toric character is $\epsilon_D(\beta)\omega(\beta)\chi(\beta)^2$, where $\epsilon_C=\epsilon_B\Omega^{-1}$. Their quotient on the holomorphic component is therefore
$$
 \Phi_{B,\chi}((\beta))=\Omega^{-1}((\beta))\epsilon_B(\beta)^{-1}
                  \beta\,(\omega\chi)(\bar\beta/\beta),\qquad
 \Phi_{C,\chi}((\beta))=\Omega((\beta))\epsilon_B(\beta)^{-1}
                  \beta\,(\omega\chi)(\bar\beta/\beta).
$$
Using the conjugate inducing character gives the common antiholomorphic companion, the conjugate CM character of the reference rank-zero curve at a finite angular twist. It has nonzero central value at every finite wild character by the unit reference series, including the original rank-zero value at the trivial character. Its point component vanishes by the rank-zero theorem as in the [fixed ordinary Heegner construction](../notes/2026-12-13-one-fixed-ordinary-weight-two-quotient-and-a-norm-compatible-heegner-point-for-all-the-genuine-inverse-weight-characters.md). At trivial wild conductor the deleted $p$-indices are retained in the modular primitive. The deletion is the ordinary degeneracy combination of the newform and its canonical quotient pullback, which preserves the toric class character on the old split CM marking. Equivalently the fixed ordinary construction gives the same toric character after the common rational norm twist by $\omega$.

The resulting tensor is in the finite-character eigenspace for $\Phi_{D,\chi}/\psi_E$, up to simultaneous inversion of the convention for all point characters. This is descent of the holomorphic CM eigenspace on the point factor; multiplying a logarithm by any algebraic normalization multiplies the tensor by that scalar. Every such component is nonzero. The reference is a unit and the numerator is nonzero by the [actual inverse-weight point theorem](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md) and the opposite-coordinate reference identity. Both global logarithm constructions use all $\chi$ of order dividing $p^{b-1}$, with nonzero algebraic multipliers, including the Gauss factors and frame changes. They therefore have precisely these nonzero components.

Over $H_0$ the old and infinity-type ratios cancel, leaving $(\omega\chi)(\bar\beta/\beta)$ or its inverse. Each character factors through $F_b$ and an exact-order-$p^{b-1}$ label is faithful on its cyclic group. Since the character spaces are distinct, any element fixing the sum fixes each component. This proves the exact stabilizer. Fixed point tensors belong to $E(F_b)\otimes_{\mathcal O_K}\overline{\mathbf Q}$ by the trace projector in characteristic zero. Before restriction to $H_0$ the two rows have different old cubic characters, so the two tensors contributing at each $\chi$ are independent. Changing coefficient embedding while fixing $K$ gives $\varphi(p-1)/2$ distinct conjugates of the tame character, since $K\subset\mathbf Q(\mu_{p-1})$. Each has all $p^{b-1}$ wild characters with multiplicity at least two; these follow by conjugating the entire set of wild labels. This proves (1). The scalar logarithm also transforms through the algebraic differential and algebraic coefficients when a local field automorphism acts on its numerical value. The stabilizer above is that of the canonical point tensor.

## A fixed integral descent operator

Take $a\ge b$ and $F_b\subset L'\subset K_{(Mp^a)}$. Write $S=\operatorname{Gal}(L'/F_b)$. The ray group over $H_0$ is abelian. In it choose the element inducing $(-1,-1)$ in the two unit factors modulo $p^a$, represented by a generator congruent to $1\bmod M$. Its restriction $\tau$ to $L'$ is in $S$ and has order dividing two. On all $p$-primary torsion of $E(L')$, $\tau$ acts as negation. To verify the exponent here, the principal ideal of $1+Mp^a$ fixes the ray extension and acts by this scalar on $p$-power torsion, using the CM reciprocity formula at ideals prime to $pM$. Hence that torsion is killed by $p^a$.

All prime-to-$p$ torsion of $E(L')$ is killed by $M$, uniformly in $p,a$. For $\ell\mid M$ use the same generator $1+Mp^a$ on $\ell$-power torsion. For $\ell\nmid Mp$, choose an integer $c\equiv1\bmod Mp^a$ with $c\not\equiv0,1\bmod\ell$; here $2\mid M$. The ideal $(c)$ belongs to the ray kernel, is prime to $\ell M p$, and acts on the $\ell$-power torsion of $E$ as $c$. This leaves no nonzero $\ell$-power torsion in $L'$.

Now suppose $P\in E(L')$ and $gP-P$ is torsion for every $g\in S$. The actual point
$$
                         P^*=M(P+\tau P)
$$
belongs to $E(F_b)$, since $M(1+\tau)$ kills every torsion difference and commutes with $S$. Moreover $P^*-2MP$ is torsion. For any Néron–Tate height this gives the equality $\widehat h(P^*)=4M^2\widehat h(P)$. In particular the natural inclusion of $E(F_b)$ modulo torsion in the $S$-invariants of $E(L')$ modulo torsion has cokernel killed by $2M$, and is saturated at $p$. The same statement holds coefficientwise for point tensors in a fixed free $\mathcal O_K$ coefficient lattice, using any basis of it. This bound concerns descent of the points from the stated ray fields. Periods in a chosen modular differential are a separate factor in comparing their logarithms to the original central derivative.
