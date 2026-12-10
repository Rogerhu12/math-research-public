# The entire reference primary over the same dihedral fields and the opposite norm-zero reductions

**Proved.** Take the same large pairs $(\ell,p)$ as in the [large-prime Cartan comparison](2026-12-10-many-rank-one-cartan-quotients-with-distinct-large-study-primes-and-no-short-rational-local-relation.md). In particular $\ell$ is inert in $K$, $p\parallel\ell+1$, $6\mid g=(\ell+1)/p\le\ell^{0.331}$, and the two rational generators of $E:y^2=x^3+225$ have nonzero reduction modulo $p$ at $\ell$. Use the original reference $R:y^2=x^3+5625$. There is a unique cyclic degree-$p$ quotient of the ring class group of $K$ of conductor $\ell$, hence the order-$p$ orbit gives **the same** field $D/K$ for $E$ and $R$. Write $k$ for the fixed field of a reflection in $D/\mathbf Q$ and $w$ for its unique place above $\ell$. Then
$$
      \Sha(R/k)[p^\infty]=\Sha(R/D)[p^\infty]=0 .                  \tag{1}
$$
For $A=E,R$ let $H_A=\ker(\operatorname{Tr}:\operatorname{Res}_{k/\mathbf Q}A\to A)$, $H'_A=(\operatorname{Res}_{k/\mathbf Q}A)/A$. Reduction at $w$ has the following exact images:
$$
  \begin{aligned}
   H_R(\mathbf Q)&\longrightarrow R(\mathbf F_\ell)[p]
                                     &&\text{surjective},\\
   H_E(\mathbf Q)&\longrightarrow E(\mathbf F_\ell)[p]
                                     &&\text{zero}.
  \end{aligned}                                                     \tag{2}
$$
Thus the full norm-zero lattice of the reference is detected by its first residue quotient, while that of the original rank-two curve vanishes on the same residue test. This distinction holds regardless of the unknown original primary group.

## The same new component at the reference curve

The [exact-order average of R1582](../results/R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md) applies separately to both characters. In either case a conjugate order-$p$ character gives a sign-minus analytic rank one form. The argument of the [dihedral model](2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md) applies to both: the augmentation representation gives the full rational orbit of the twists, and $\sqrt{-3}(\sigma-\sigma^{-1})$ for a generator $\sigma$ of $\operatorname{Gal}(D/K)$ identifies $H'_A$ with $H_A$ up to a prime-to-$p$ isogeny. The map $q_A:H_A\to H'_A$ has kernel diagonal $A[p]$ and is a uniformizer up to that isogeny. Thus each new part has completed rank one over the local order and finite Tate–Shafarevich group by the same rank-one argument. No old Cartan divisor on the reference curve is required.

Apply the local calculation (3) of the [Selmer defect theorem](2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md) to $q_A$. The proof there only uses the CM representation, the one uniformizer, and good reduction away from the fixed primes and $\ell$. These hold for the reference too. For $R$ the original residual Selmer group is zero at every retained prime by analytic rank zero and the fixed exceptional set. Consequently the new residual Selmer group has dimension one and maps isomorphically to the transverse line at $\ell$. Its one dimension is filled by the rational Kummer image. Thus the entire $p$-primary Tate–Shafarevich groups of $H_R,H'_R$ vanish, since vanishing of uniformizer torsion excludes all $p$-primary torsion. For $E$ the new residual Selmer group has zero localization at $\ell$ by the nonzero original row.

## The local group and the lift

The extension $k_w/\mathbf Q_\ell$ is totally ramified of degree $p$. Hence reduction of a norm-zero point is killed by $p$. The full local norm-zero group on $p$-completion is identified by reduction with $A(\mathbf F_\ell)[p]$: its reduction kernel is pro-$\ell$ and every residual $p$-torsion point has a lift killed by $p$ in $A(\mathbf Q_\ell)$ by good reduction. The diagonal of this lift has trace zero. In particular $q_A$ kills this entire completed local group. The prime-to-$p$ isogeny $H'_A\to H_A$ identifies the completed localization of the rational group of $H_A$ with that of $H'_A$, and the latter is detected by the local $q_A$-Kummer map since its local denominator $q_A H_A(\mathbf Q_\ell)$ has zero $p$-completion. The two preceding Selmer calculations therefore prove (2).

Let $S_R=\operatorname{Res}_{k/\mathbf Q}R$. By Shapiro and the vanishing on $H'_R$, any class in $\Sha(R/k)[p^\infty]$ is the restriction of a class $z\in H^1(\mathbf Q,R)[p^\infty]$ by the sequence $0\to R\to S_R\to H'_R\to0$. Its possible local values vanish outside $\ell$ by the local norm calculation of the [relative index theorem](2026-12-10-the-exact-usual-corank-from-two-finite-groups-in-the-prime-degree-dihedral-extension.md). At $\ell$ the restriction kernel has order $p$ by local duality. It is filled by the boundary from $H'_R(\mathbf Q)$: indeed the local boundary is onto this kernel by exactness, and the rational points fill the entire completed local group just proved. Subtract that rational boundary from $z$. The result is in the original zero primary group for $R$, and the subtraction changes nothing over $k$. This proves (1) for $k$.

Finally $D=kK$ is quadratic over $k$. Restriction and corestriction identify the two sign components away from $2$ with the group over $k$ and that for the twist by $-3$ over $k$. For a $j=0$ curve $y^2=x^3+B$ this twist has coefficient $-27B$ and is $3$-isogenous over the ground field via the quotient by the subgroup at $x=0$. Thus both components vanish for $R$, proving the other equality in (1).

This rules out a varying reference obstruction even on the common degree-$2p$ field. The original curve still requires that the finite relative index of the preceding theorem be at most $p$ for infinitely many study primes.
