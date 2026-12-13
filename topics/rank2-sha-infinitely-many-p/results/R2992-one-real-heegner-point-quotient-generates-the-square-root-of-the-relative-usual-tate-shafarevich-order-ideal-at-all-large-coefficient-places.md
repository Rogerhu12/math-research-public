# R2992 — One real Heegner point quotient generates the square root of the relative usual Tate–Shafarevich order ideal at all large coefficient places

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-real-heegner-point-quotient-generates-the-square-root-of-the-relative-usual-tate-shafarevich-order-ideal-at-all-large-coefficient-places.md)。以下保留全部证明正文。

# One real Heegner point quotient generates the square root of the relative usual Tate–Shafarevich order ideal at all large coefficient places

Take the positive-proportion family of short split conductors of [the two-curve comparison](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md). Thus $K=\mathbf Q(\sqrt{-3})$, $q$ is the split conductor, $p=P^+(q-1)>X^\beta$ with $2/3<\beta<0.6759$ and $q\asymp_\beta X$. Write $F/K$ for the angular extension of prime order $p$, $\Delta=\operatorname{Gal}(F/K)$, and $L$ for a reflection subfield over $\mathbf Q$. Let $A,B,C$ have coefficients $225,2025,25$, and let $J_W=\ker(\operatorname{Res}_{L/\mathbf Q}W\to W)$ for $W=A,C$. Set $M=K(\mu_p)$ and $H=M^+$, and identify the primitive factor of $K[\Delta]$ with $M$ by a fixed generator. On $M$ the involution $\dagger$ conjugates both the coefficients and the angular roots of unity; it is complex conjugation.

Let $U=\Theta U'$ be [the actual two-source Heegner point relation](../notes/2026-12-12-a-fixed-scalar-and-one-translate-identify-the-bounded-cubic-brandt-table-with-the-two-actual-heegner-traces-on-every-prime-order-orbit.md) on $B(F)$ with rational coefficients, and write $\theta\in M^\times$ for the primitive component of $\Theta$. Its nonvanishing follows from the two-curve nonvanishing and the point comparison. For a finite module over a Dedekind ring let $[\,\cdot\,]$ denote its zeroth Fitting ideal, with the coefficient ring indicated by a subscript.

**Theorem.** There is a fixed finite set $S$ of rational primes and a fixed $a\in K^\times$ such that for every retained pair there is a root of unity $\omega\in\mu_p$ for which $Z=a\omega\theta\in H^\times$ and
$$
       [\Sha(J_A/\mathbf Q)]_H
            =(Z)^2[\Sha(J_C/\mathbf Q)]_H
                           \qquad\text{in }\mathcal O_H[1/S].            \tag{1}
$$
The factor $\omega$ corrects the angular origin in the two point maps. This one genuine point quotient gives the relative ideal at every coefficient place outside $S$, including all places above the ramified conductor $q$ and the place above $p$ where the angular characters coincide on reduction. In particular, for every $w\nmid S$ and $\mathfrak l\mid w$ in $M$,
$$
 \ell_{\mathcal O_{H,w}}\Sha(J_A/\mathbf Q)_w
 -\ell_{\mathcal O_{H,w}}\Sha(J_C/\mathbf Q)_w
                     =2v_w Z=2v_{\mathfrak l}\theta,                    \tag{2}
$$
using normalized integral valuations. This uses the primitive factor over the number field. At a nonsemisimple residual group ring the assertion gives its coefficient-place order, without needing integral character idempotents in that group ring.

## A fixed comparison of all integral CM periods

The full $\mathcal O_M$ action on both augmentation varieties over $K$ and their nonzero central values were checked in the two-curve comparison. Over $F$, $J_W$ is integrally $W$ tensored with the augmentation lattice of $\Delta$. On restriction of scalars its endomorphism algebra over $K$ is the centralizer of this cyclic lattice action in $M_{p-1}(K)$, namely $M$, and the maximal order $\mathcal O_K[\zeta_p]$ already acts. Thus [Burungale–Flach, Theorem 1.2 and Definition 1](https://arxiv.org/pdf/2206.09874) give the full equivariant BSD identities for $J_A/K$ and $J_C/K$.

Choose the positive real cube root $u=\sqrt[3]{3}$ and the isomorphism $\varphi:A\to C$ given by $(x,y)\mapsto(u^{-2}x,u^{-3}y)$. In the short invariant differentials $\varphi^*\omega_C=u\omega_A$. This is a CM-equivariant isomorphism over $K_0=K(u)$ and induces a $\Delta$- and CM-equivariant isomorphism $\Phi:J_A\to J_C$ over $K_0$ by functoriality of the permutation twist. The map on rational differentials $u^{-1}\Phi^*$ descends to $K$ and is $M$-linear. Indeed after passing to the common angular splitting field it is the identity on the angular differential lattice tensored with the elliptic map carrying $\omega_C$ to $\omega_A$. The descent action on the angular coordinates is the same for both.

At any base place of residue characteristic different from three the extension $K_0/K$ is unramified and $u$ is a unit. After its local unramified base change, the true isomorphism $\Phi$ identifies the two Néron models, and hence their integral invariant differential lattices. Since Néron models commute with this base change, descent shows that $u^{-1}\Phi^*$ identifies the integral lattices already over the original completion. Tensoring both sides with the inverse different of $K/\mathbf Q$, as required in the equivariant period, preserves this identification. In particular no calculation involving the ramification of $F/K$ or the discriminant of $M$ is lost at $q$ or at $p$.

At the chosen complex embedding the actual isomorphism $\Phi$ gives an integral $\mathcal O_M$-linear isomorphism on Betti cohomology. Choose corresponding rational Betti bases and rational differential bases using this Betti map and $u^{-1}\Phi^*$ respectively. The ratio of the two integration periods in the $M$-linear determinant is then a fixed real scalar $u$ or its reciprocal, according to which side is placed first. Indeed integration commutes with $\Phi^*$, $u$ is real, and the differential and Betti vector spaces occurring in the full $M$-linear determinant each have rank one over $M$. Thus this scalar is independent of the angular embedding and of $p,q$. The associated finite fractional period ideals agree locally at all places outside three. Changing the fixed old conventions alters the comparison by a fixed old scalar and is harmless after including its prime support.

## The primitive central-value and point identity

For an embedding of $M$ extending the chosen CM type, the two central values in the respective equivariant theorems are $L_K(\psi_A\chi,1)$ and $L_K(\psi_C\chi,1)$ with the same angular label $\chi$. This follows from the identical permutation twist; conjugating ideals exchanges the Hecke dual convention on both sides. At a conjugate embedding the same assertion holds with simultaneous conjugation. The Gross–Zagier ratio for the two actual traces, with their fixed maps and old normalizations, reads
$$
      \theta(\chi)\overline{\theta(\chi)}
              =D_0\,L_K(\psi_A\chi,1)/L_K(\psi_C\chi,1)
$$
for a fixed positive constant $D_0$. This is the ratio used in the fixed-scalar comparison cited above. Thus the quotient of the two equivariant special values after division by the corresponding integration periods equals $\theta\theta^\dagger$ times a fixed scalar at every embedding. The scalar is algebraic: both normalized special values are algebraic by the equivariant theorem, and $\theta\theta^\dagger$ is a nonzero algebraic number. The real positive orientation makes the same scalar apply to conjugate embeddings. Its nonunit prime divisors can be included in a fixed $S$.

The two Mordell–Weil groups and their duals over $K$ are zero by the bounded-torsion and augmentation argument in the global norm formula. The two sets of rational component groups have prime support in a fixed set: the new conductor Tamagawa numbers are one, the other good places have good reduction, and the old component primes are those for the two fixed curves. Consequently the quotient of the full equivariant BSD identities gives
$$
              [\Sha(J_A/K)]_M
                 =(\theta\theta^\dagger)[\Sha(J_C/K)]_M
                        \qquad\text{in }\mathcal O_M[1/S].              \tag{3}
$$

The reflection law of the actual point quotient is $\Theta^\dagger=b[g]\Theta$, with $g\in\Delta$ and fixed $b\in K^\times$, $b\bar b=1$. Pick $a\in K^\times$ with $a/\bar a=b$, possible by Hilbert 90. Choose $\omega\in\mu_p$ with $\omega^2$ the primitive value of $[g]$, possible uniquely as $p$ is odd. Then $Z=a\omega\theta$ is fixed by $\dagger$ and $Z^2=(a\bar a)\theta\theta^\dagger$. Include the prime support of $a\bar a$ and of $a$ in $S$.

## Descent to the real coefficient field

The ring $\mathcal O_H$ acts over $\mathbf Q$ by descent of the $\mathcal O_M$ action. The quadratic extension $M/H$ is unramified or split at every finite prime of residue characteristic outside three, including $p$. Away from $3,p$ the larger field is unramified over $\mathbf Q$. At $p$ the inertia subgroup of $M/\mathbf Q$ acts trivially on the unramified factor $K$ and hence does not contain complex conjugation. This shows directly that no relative ramification occurs there.

At an odd rational prime, restriction identifies the rational usual primary group with the invariants in the group over $K$, using restriction and corestriction for the quadratic extension globally and at each completion. More explicitly the obstruction and kernels of isomorphism with the invariants in Weil–Châtelet cohomology are killed by two, and local triviality descends on the odd primary part by local corestriction. If $w$ splits in $M/H$, conjugation interchanges the two components over $w$ and projection of the invariants to either component is an isomorphism. If $w$ is inert, conjugation on the local module is semilinear over the unramified quadratic extension $\mathcal O_{M,\mathfrak l}/\mathcal O_{H,w}$ of completed integer rings. Finite étale Galois descent identifies the module with its invariants tensored back to $\mathcal O_{M,\mathfrak l}$, including for finite torsion modules. In either case
$$
            [\Sha(J_W/\mathbf Q)]_{H,w}\mathcal O_{M,\mathfrak l}
                         =[\Sha(J_W/K)]_{M,\mathfrak l}.
$$
Add two to $S$. Applying the local identities to (3) and descending the ideals gives (1). The relative ramification index is one and $a,\omega$ are units at these places, so (2) follows.

The order-prime valuation in (2) constrains the original Selmer group through the previously established angular polarization comparison. The all-place identity fixes the global fractional ideal of the *relative* point index. A bound at other coefficient primes forcing its original first angular coefficient to survive for infinitely many $p$ is still needed.
