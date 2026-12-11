# The multiplicative projection after dividing a rooted derivative relation by p

Continue with the actual pair and the sibling spaces of [the whole-ball calculation](R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree.md). The following identity may be applied with any vertex as center, provided the projective data through distance three from that center are available. Write $\mu$ for the multiplicative projection of the residual Kummer class and $\beta_v$ for its value at a marked vertex, independent of the marking. All unit classes are written additively.

At the center choose a basis $(R,Q)$ of $E[p]$ and lift to $(\widetilde R,\widetilde Q)$ of $E[p^2]$, with multiplication by $p$ giving the original basis. Use the same fixed marking averaged over the split diagonal group in a given frame at every vertex where a marked point $X$ is used. The denominator is prime to $p$. Use the centered $r$-line divisor and the completed fundamental projection as in [the corrected sum](R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module.md). Put
$$
       \sigma:(R,Q)\mapsto(R+Q,Q),\qquad
       \mathcal D_\sigma=-\sum_{a\in\mathbf F_p}[a]\,\sigma^a ,
$$
where $[a]$ is the Teichmüller lift, including $[0]=0$. Let $\phi_a:E\to E_a$ quotient by $R+aQ$, and take
$$
       R_a=\phi_a(\widetilde R+[a]\widetilde Q),\qquad
       T_a=\phi_a Q .
$$
Here and below multiplication of a vector by a scalar is taken at its indicated precision. The frame $(R_a,T_a)$ is on $E_a[p]$, and $\sigma_a$ adds $T_a$ to $R_a$. Let $\beta_{a,b}$ be the class at the next quotient by $R_a+bT_a$.

**Theorem.** The integral centered maps admit a canonical division
$$
       Z_Q=\frac{\mathcal D_\sigma X-
                       \sum_a\mathcal D_{\sigma_a} X_a}{p}
$$
with the above choices, and its actual multiplicative projection is
$$
                  \boxed{\displaystyle \mu Z_Q=-\sum_{a,b} b\,\beta_{a,b}.} \tag{1}
$$
All indices here run over $\mathbf F_p$. In particular this is an assertion about a point obtained by division, not just an equality between the original derivatives modulo $p$. The coherent lift prescription matters.

## 1. Division in the lattice of maps

On the order-$p$ translation lattice the sum $N_\sigma$ is zero by cuspidality. Modulo $p$ one has $\mathcal D_\sigma=(\sigma-1)^{p-2}+N_\sigma$. The [two-length identity](R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md) applied across the line $Q$, coming back to the center, identifies the residual Kummer classes of the two terms in the numerator. Indeed the normalized generators of the next lines are $R+aQ$, and the lifts $R_a$ satisfy the dual condition. The translation at the center is precisely $\sigma$, insensitive to reversing both frame signs. This is the same reversal as in (3) of [the marking difference theorem](R2119-every-marking-difference-moves-to-the-next-sphere-modulo-p.md).

We detail why division is valid before evaluating the maps. Work on the full projective $p^3$-frame curve with a variable $r$-line, using the two geometric components, and pass if needed to full $r$-frames of degree prime to $p$. The centered maps define homomorphisms of compact Jacobians in the $\mathbf Z_p$-completed homomorphism lattice. On a geometric component a map with zero Kummer class modulo $p$ on the open curve induces zero on the $p$-torsion of the source Jacobian. This follows by the Kummer covering $[p]$ of the target and the abelianized fundamental group of the compact source, or by extension of a lift of the map through that covering. Restriction from the compact curve to the open is injective in degree one. The same test applies to the completed lattice by taking representatives modulo $p$. A homomorphism killing $p$-torsion factors through $[p]$ on the source, hence is divisible by $p$. Thus the indicated quotient exists on homomorphisms and is unique by torsion-freeness. It is defined over the original base by uniqueness and Galois equivariance on both components. Evaluating on the divisor centered by subtracting the $r$-average gives the stated division of the centered maps, killing any constant ambiguity. All the needed $p$-frames for the two-length identity can be fixed after a prime-to-$p$ scalar extension of the projective data, as in §1 of the corrected sum.

Put $\Delta=\sigma-1$. In $\mathbf Z_p[\sigma]/(N_\sigma)$ one has
$$
       H=\Delta\mathcal D_\sigma/p\text{ integral},
                    \qquad H\equiv-1\bmod\Delta .
$$
Indeed this ring is $\mathbf Z_p[\zeta_p]$ with $\Delta$ a uniformizer. The leading term of $\mathcal D_\sigma$ is $\Delta^{p-2}$ modulo $\Delta^{p-1}$, and $\Delta^{p-1}/p\equiv-1\bmod\Delta$ by the cyclotomic polynomial. Consequently translating the parent by $\sigma^t$ in its derivative changes $\mu Z_Q$ by $-t\beta_{\rm ctr}$, while a child shift $R_a\mapsto R_a+t_a T_a$ contributes $+t_a\beta_a$. Here $\beta_{\rm ctr}$ denotes the center and $\beta_a$ the child indexed by $a$. These rules follow from the common multiplicative projection of all markings. They hold for shifts after reindexing the children as well.

## 2. Reindexing and the carry

Write $L_a=\sum_b b\,\beta_{a,b}$ and $F_Q=\mu Z_Q+\sum_a L_a$. A shift $R_a\mapsto R_a+t_aT_a$ changes $L_a$ by
$$
                  -t_a\sum_b\beta_{a,b}=-t_a(\beta_a-\beta_{\rm ctr})
$$
by the neighbor product. Combined with §1 the net contribution is $t_a\beta_{\rm ctr}$.

For a change of the two lifted basis vectors by $1+pA$ the child shifts are
$$
          t_a=\det(R+aQ,A(R+aQ))
$$
in the original basis. This is a polynomial of degree at most two in $a$, so $\sum_a t_a=0$. Hence $F_Q$ is unchanged. Under $\widetilde R\mapsto\widetilde R+\widetilde Q$ the children are reindexed by $a\mapsto a+1$ and there is a shift
$$
                   t_a=(1+[a]-[a+1])/p\bmod p .
$$
The sum is one by telescoping, exactly canceling the parent change $-\beta_{\rm ctr}$. Thus $F_Q$ is invariant under $R\mapsto R+Q$ with no dependence on the chosen lifts. This cancellation would not follow by allowing arbitrary unrelated lifts at the children.

Lastly replace $\widetilde R,\widetilde Q$ by $[c]\widetilde R,[d]\widetilde Q$ for $c,d\ne0$ modulo $p$. Reindex $a$ by $ad/c$. There is no carry by Teichmüller multiplicativity. The diagonal averages of the markings are unchanged, and
$$
                 \mathcal D_{\sigma^u}=[u]^{-1}\mathcal D_\sigma
$$
exactly. Both the parent and child operators scale by $[c/d]$ since the translation is raised to $d/c$. The same reindexing for $b$ scales the weighted sum by $c/d$ modulo $p$. Thus $F_Q$ scales by $c/d$.

## 3. Descent and compact vanishing

On the geometric curve $Y$ of [the pointed unit test](R2119-a-one-dimensional-rational-unit-test-on-the-pointed-auxiliary-curve.md) use the point $Q$ as the marked point and fix the pairing $\zeta=e_p(R,Q)$. By §2 the class $F_Q$ with coefficients $\mu_p$ descends to $Y$. More explicitly, pull to a full determinant component and descend first through the principal subgroup and then the translations fixing $Q$. On each of these covers the kernel and obstruction in inflation-restriction are from the same cover without $r$-line, so are killed by $e_r$ as in §2 of the rooted identity. One may first delete elliptic fibers and then restore them since the full-frame to pointed cover is unramified there for $p>3$.

Holding $\zeta$ fixed and replacing $Q$ by $dQ$ uses $c=d^{-1}$, so the diamond pullback character is $d^{-2}$. Replacing $\zeta$ by $\zeta^c$ with $Q$ fixed scales $F_Q$ by $c$. Thus the geometric $\mu_p$ class has Galois character $\omega$, the mod-$p$ cyclotomic character. Its residues lie in the untwisted $\mathbf F_p$ at each geometric cusp. At a component cusp the cusp is rational, so the residue must vanish. At a multiplicative cusp a Galois element of cyclotomic value $d$ moves the label by $d$, hence the residue at the new cusp must be $d^{-1}$ times the old one by Galois equivariance. Diamond pullback gives instead $d^{-2}$ times the old one. Taking $d\ne1$ proves vanishing. These statements apply to both $r$-types by coprime widths.

The resulting compact class would give a vector in the Jacobian $p$-torsion with Galois character $\omega$ and diamond pushforward $d^2$. Eichler–Shimura gives eigenvalues $\ell+\ell^2$ at good primes. This system is absent by the argument of §1 of the pointed unit test, now using Wiese's Proposition 4.2 with $d=2$ instead of $p-3$. Indeed the two possible systems are weight four with traces $\ell+\ell^2$ and weight $p-1$ with traces $(\ell+\ell^2)/\ell^2=1+\ell^{-1}$, precisely the two excluded there. Consequently the geometric class vanishes. Pullback gives zero on the original components, hence also arithmetically since the $r$-contrast kills constant classes.

This proves (1) by specialization. In particular the right side uses actual second-vertex unit values, even though the integral division was performed on centered maps. The equality does not by itself determine the additive component of the full residual Kummer class.
