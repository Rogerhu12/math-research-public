# Exact reduction of the rational Hecke module at a true pole

Use $p>73$, $p\equiv1\bmod8$, and the local order $\mathcal T$, module $M$, elements $t=T_\ell-1-\ell$, $s=A-2$ from [the integral Mordell–Weil presentation](R2119-the-full-localized-rational-mordell-weil-module-at-two.md). Write $C=\mathbf Q(\zeta_p)^+$, $G=\operatorname{Gal}(C/\mathbf Q)$, let $\tau$ be the restriction to $C$ of the tame inertia generator used for $A$, and let $\sigma_\ell$ be arithmetic Frobenius. The group $G$ acts simply transitively on the cusps. Put
$$
        B_t=\sigma_\ell+\ell\sigma_\ell^{-1}-1-\ell,\qquad
        B_s=\tau+\tau^{-1}-2 \quad\text{in }\mathbf Z[G].
$$
For a cusp $c$, write $h_t(c),h_s(c)$ for the projections of $[B_t c],[B_s c]$ to the $\mathfrak m$-part $U_E$ of the geometric cuspidal group, computed on its 2-primary subgroup. In particular these are defined over $C$.

**Theorem (proved).** Let $P$ be an actual rational source and let $r$ be any true pole of $j(P)$. Then $r$ splits completely in $C$. With a choice of place of $C$ above $r$, let $c_r$ be the cusp reducing to $\bar P$. Under the injective reduction of $U_E$ at that place,
$$
         \operatorname{red}_r M
           =\mathcal T h_t(c_r)+\mathcal T h_s(c_r)
           \ \subseteq U_E\subset J(\mathbf F_r)[2^\infty].        \tag{1}
$$
The image is taken after dyadic completion and projection to $\mathfrak m$. Moreover the maps from $M$ into $U_E$ obtained at **any two** true poles, with arbitrary choices of places, differ by precisely the action of the element of $G$ taking the first cusp to the second. In particular they have the same kernel. These necessary conditions are on the entire fixed rational group, including torsion. They apply even at a simple normalized pole.

## A second integral correspondence

Choose good odd primes $q_i$ tending in Frobenius conjugacy classes to the given inertia element at $p$, simultaneously on the Tate module of $J$, on the prime-level forms, on $C$ and in the 2-adic cyclotomic character. Any fixed finite set of primes can be avoided by Chebotarev. Thus $q_i\to1$ in $\mathbf Z_2$, $\sigma_{q_i}=\tau$ eventually, and $T_{q_i}-1-q_i\to s$ in $\mathcal T$. The latter convergence is integral since a finite free order is a closed lattice with its induced topology in the characteristic-zero algebra. On $B=\mathbf Z_2[\text{supersingular vertices}]$ the Brandt operators $T_{q_i}-1-q_i$ tend to zero. Indeed on the rational degree-zero part this follows from prime-level unipotent inertia. The complementary degree line spanned by the mass vector is killed exactly, and again the lattice topology is induced.

In $M$ the localized classes $[(T_{q_i}-1-q_i)P]$ tend to the second generator in the integral presentation with $D_0=P$. Indeed their free coordinates tend to $s$ and their components tend to zero by [the smooth specialization theorem](R2119-the-full-supersingular-relation-for-tame-isogeny-targets.md) applied to the Hecke translates of $P$, using the just proved Brandt limit. The pair of coordinates embeds the compact module $M$ into a Hausdorff module by (4) of the integral presentation. This proves convergence and independence of the sequence. Denote the limit by $y_s(P)$ and the first generator by $y_t(P)=[(T_\ell-1-\ell)P]_{\mathfrak m}$.

In fact for any rational divisor $D$ the analogous sequence converges in $M$. To see this, choose one geometric cusp $c$. On $J(C)$ the unlocalized formula is
$$
       [(T_{q_i}-1-q_i)D]
          =(T_{q_i}-1-q_i)[D-(\deg D)c]
             +(\deg D)[(\sigma_{q_i}+q_i\sigma_{q_i}^{-1}-1-q_i)c].
$$
After completion and localization the two terms converge separately. The source of rational points is closed in the completed group over $C$ by finite generation and flatness of $\mathbf Z_2$. The component is zero for the CM traces used in the integral presentation by the same Brandt argument. Thus those fixed traces also yield the two generators.

## Reduction

At each rational prime $r\ne p$ the good reduction commutes with all endomorphisms on $J$, and we can avoid $r$ in the sequence. If $r=\ell$, the formula with $T_\ell$ can be interpreted by the endomorphism on the good special fibre, or by replacing $\ell$ in the Frobenius approximation by a sequence approaching its Frobenius away from $r$. More directly, for any good $r$ and cusp $c$ one has over a residue field containing the cusps
$$
 \begin{split}
 \operatorname{red}_r y_t(P)&=
       t[\bar P-\bar c]_{\mathfrak m}+\operatorname{red}_r h_t(c),\\
 \operatorname{red}_r y_s(P)&=
       s[\bar P-\bar c]_{\mathfrak m}+\operatorname{red}_r h_s(c).
 \end{split}                                                     \tag{2}
$$
These follow from the displayed cusp subtraction and the exact cusp Frobenius formula of [the cusp calculation, §2](R2119-merel-depth-on-one-rational-hecke-orbit-of-the-original-jacobian.md). Here the subscript projects the finite group to its dyadic localized summand. These identities give a necessary test for the reduction of an actual point at **every** good prime. The two displayed elements must generate exactly the same $\mathcal T$-submodule as the two elements computed with any fixed odd-class-number inert CM trace, using its degree in the cusp subtraction and multiplying the cusp terms by its degree. This follows because each pair generates $M$ before reduction.

At a true pole, $r\equiv\pm1\bmod p$ and $r>2$ by [the Tate pole description](R2119-the-rational-hecke-spectrum-at-a-true-tate-pole.md). The cusp fibre is étale at $r$, all its points are rational there and the reduction of $P$ is one of them since $j$ has a pole. Use $c=c_r$ in (2). The differences vanish, and reduction is injective on the dyadic cuspidal torsion. This proves (1). The presentation uses the very same two generators over $\mathbf Q$ at all the poles. On their images the label change acts by the indicated element of $G$, commuting with $B_s,B_t$ and the Hecke algebra. Therefore it intertwines the full maps. In particular for any fixed $Y\in M$ the orders of all its localized reductions at the true poles coincide and divide the exponent of $U_E$.
