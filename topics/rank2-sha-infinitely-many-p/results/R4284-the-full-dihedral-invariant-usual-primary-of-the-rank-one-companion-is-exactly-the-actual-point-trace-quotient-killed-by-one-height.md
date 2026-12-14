# R4284 — The full dihedral-invariant usual primary of the rank-one companion is exactly the actual point-trace quotient killed by one height

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-full-dihedral-invariant-usual-primary-of-the-rank-one-companion-is-exactly-the-actual-point-trace-quotient-killed-by-one-height.md)。以下保留全部证明正文。

# The full dihedral-invariant usual primary of the rank-one companion is exactly the actual point-trace quotient killed by one height

Keep the ordinary, split, nonanomalous hypotheses and the choices of $E,A=E^\epsilon,M,F_n,M_n,T,\gamma,c$ of the [integral reflection-field pairing](../notes/2026-12-14-two-genuine-reflection-field-trace-fibers-and-their-cassels-tate-pairing-give-the-original-strict-bockstein-at-every-precision.md). In particular $\Sha(A/\mathbf Q)[p^\infty]=0$ and $T$ generates $A(\mathbf Q)\otimes\mathbf Z_p$. Set $N=p^n$, $\Delta_n=\operatorname{Gal}(M_n/\mathbf Q)$, and
$$
 C_n=\big(E(\mathbf Q)\otimes\mathbf Z_p\big)/
        \operatorname{Tr}_{F_n/\mathbf Q}\big(E(F_n)\otimes\mathbf Z_p\big).
$$
The sum defining this trace is for the original curve. The action of $\Delta_n$ on the following usual primary is for its rank-one companion $A$. The homomorphism $h_n(T,-):C_n\to N^{-1}\mathbf Z/\mathbf Z$ is the actual Cassels–Tate pairing of the previous note.

**Theorem.** There is a canonical marked isomorphism
$$
          \Sha(A/M_n)[p^\infty]^{\Delta_n}
             \ \xrightarrow{\ \sim\ }\
                \ker\big(h_n(T,-):C_n\to N^{-1}\mathbf Z/\mathbf Z\big).
                                                                         \tag{1}
$$
It takes an actual locally trivial torsor to its image under the marked dual norm map and then to the class of the rational point defining its trace fiber. Both corestriction and restriction respect (1). On the right corestriction keeps the point and restriction multiplies it by $p$ from one layer to the next.

Assume $s_M\ne0$. In the first alternative of the [point-norm dichotomy](../notes/2026-12-14-a-one-factor-bound-for-actual-anticyclotomic-point-norms-and-the-exact-dichotomy-for-capitulation-of-the-original-usual-primary.md) the groups in (1) are uniformly bounded. In the second their orders are $p^{n+O(1)}$. A primitive generator $P^0$ of the $\mathbf Z_p$-kernel of $H_M(T,-)$ gives a **unique** true torsor $Z_n$ under $A/M_n$ in the left side of (1), whose order is at least $p^{n-C}$ and whose cyclic subgroup has bounded index. It satisfies
$$
       \operatorname{cor}_{n+1/n}Z_{n+1}=Z_n,\qquad
       \operatorname{res}_{n+1/n}Z_n=pZ_{n+1}.                         \tag{2}
$$
The reduced image also has order at least $p^{n-C'}$. In particular the direct limit of the usual primary groups under restriction contains a $\operatorname{Gal}(M_\infty/\mathbf Q)$-fixed copy of $\mathbf Q_p/\mathbf Z_p$ arising from these actual torsors. The fixed group here is taken before passing to the quotient by divisibility.

## Exact image of the dual norm map on locally trivial torsors

For each $B=A,E$ put $R_B=\operatorname{Res}_{F_n/\mathbf Q}B$, $J_B=\ker(\operatorname{Tr}:R_B\to B)$ and write $\delta_B$ for the point-to-fiber connecting map. Use the self-dual product polarization on $R_A$. For the inclusion $i:J_A\to R_A$, its dual is the quotient $\phi:R_A\to J_A^\vee=R_A/A_{\rm diag}$. Let $D:J_A^\vee\to J_E$ be the integral isomorphism induced by $\gamma-\gamma^{-1}$ and the quadratic twist, marked as in the previous note.

All local point traces are surjective. This was shown for both curves by base change to $M$ in the [local trace theorem](../notes/2026-12-14-the-actual-reflection-field-trace-torsor-realizes-the-original-beilinson-flach-boundary-in-the-reduced-usual-primary.md). Consequently the restriction map on the local $H^1$ of $A$ to the local factors of $F_n$ is injective on its $p$-primary part. Indeed it is dual to the local trace on the dual elliptic curve by local Tate duality. The exact sequence for the diagonal $A\to R_A$ then gives an injection
$$
               \phi_*:\Sha(A/F_n)[p^\infty]\hookrightarrow
                                 \Sha(J_A^\vee/\mathbf Q)[p^\infty].
                                                                         \tag{3}
$$
If a locally trivial torsor maps to zero, exactness first lifts it to $H^1(\mathbf Q,A)[p^\infty]$. Local injectivity makes its preimage everywhere locally trivial, so the vanishing of the rational primary gives (3).

The exact image of (3) is the Cassels–Tate orthogonal complement of $\delta_A(A(\mathbf Q)\otimes\mathbf Z_p)$. One inclusion is functoriality. For the reverse inclusion, $i_*:\Sha(J_A/\mathbf Q)[p^\infty]\to\Sha(A/F_n)[p^\infty]$ is onto with kernel the displayed point image. This follows from the exact trace sequence, the vanishing of the rational primary, and local surjectivity, as in [the invariant-character construction](../notes/2026-12-14-a-genuine-invariant-character-of-the-reduced-primary-over-the-dihedral-tower-from-the-kernel-of-the-original-point-height.md). An orthogonal element defines a finite character on $\Sha(A/F_n)[p^\infty]$, hence on its finite reduced quotient. By Cassels–Tate perfectness modulo divisibility this character is obtained by pairing with an actual class there. Therefore the original orthogonal element is in the image of $\phi_*$ up to a divisible element of $\Sha(J_A^\vee/\mathbf Q)$.

This last error can be corrected without multiplying the original element by $N$. The endomorphism $N-\mathrm{diag}\circ\operatorname{Tr}$ of $R_A$ is zero on the diagonal and factors as $s\circ\phi$ for $s:J_A^\vee\to R_A$. Thus $\phi\circ s=[N]$. For any divisible error $e$ choose a locally trivial $e'$ in that divisible subgroup with $Ne'=e$. Adding $s_*e'$ to the preimage corrects the error exactly. This proves the exact orthogonal-complement assertion for the full usual groups.

## The cyclic action on the lift

Let $P\in C_n$ lie in the height kernel. Its trace fiber $\delta_E(P)$ is a well-defined element of $\Sha(J_E/\mathbf Q)[N]$. Orthogonality just proved gives one and only one element $Z\in\Sha(A/F_n)[p^\infty]$ such that $D\phi_*Z=\delta_E(P)$. Over $M$ and then under Shapiro, the composite
$$
                    R_A\xrightarrow{\phi}J_A^\vee
                         \xrightarrow{D}J_E\longrightarrow R_E
$$
acts on $\Sha(A/M_n)$, after the fixed twist identification, by $\gamma-\gamma^{-1}$, up to changing both shift conventions to their inverses. The fiber $\delta_E(P)$ maps to zero in $H^1(R_E)$. It follows that $(\gamma-\gamma^{-1})Z|_{M_n}=0$, which gives $\gamma Z|_{M_n}=Z|_{M_n}$ since $\gamma^2$ generates the odd order group. Restriction from $F_n$ already guarantees reflection invariance and is injective at odd $p$.

Conversely let a torsor be invariant under $\Delta_n$. The reflection-fixed condition descends it uniquely to $\Sha(A/F_n)[p^\infty]$ by quadratic restriction and corestriction. Applying the same composite shows its image in $H^1(\mathbf Q,R_E)$ vanishes after base change to $M$, hence vanishes before that quadratic base change. Thus its image in $H^1(\mathbf Q,J_E)$ is $\delta_E(P)$ for a rational point, or equivalently its class in $C_n$ on the primary part. Functoriality puts this point class in the height kernel. This proves (1). In particular the argument does not average a lift over a group of order $p^n$. Such an average could lose every digit of the desired order.

Trace and repetition on the restriction of scalars commute with the two operators $\gamma-\gamma^{-1}$ and with the quotients by the diagonals. Trace sends the trace fiber over $P$ to the trace fiber over $P$. Repetition sends it to the one over $pP$. Formula (2) now follows from uniqueness.

## Sizes and the infinite-level consequence

The original point rank is two. For the displayed model, Gebel, Pethő and Zimmer give the basis $(-6,3),(-5,10)$ modulo the rational three-torsion in [Computing integral points on Mordell's elliptic curves, Example 2, p. 129](https://www.academia.edu/50876243/Computing_integral_points_on_Mordells_elliptic_curves). The reflection-fixed part of the full cyclic trace lattice on $E(M_n)$ equals the trace lattice from $F_n$, since the reflection idempotent is integral over $\mathbf Z_p$ and commutes with the full cyclic norm. In the first alternative the norm lattices contain $N(E(\mathbf Q)\otimes\mathbf Z_p)$ and one fixed integral line with bounded excess index. This line is in the positive eigenspace for $E$ when $s_M\ne0$, by the point-norm dichotomy. Hence $|C_n|=p^{n+O(1)}$. In the second alternative every point norm has coordinates divisible by $p^{n-C_1}$, so $|C_n|=p^{2n+O(1)}$. In both cases the nonzero strict reading has fixed valuation and proves that the image of $h_n$ has order $p^{n+O(1)}$. This yields the two order estimates in (1).

In the second case the class of the primitive point $P^0$ has order at least $p^{n-C}$ in $C_n$; (1) gives this bound on $Z_n$. For the reduced bound, $D\phi_* Z_n=\delta_E(P^0)$, and the latter has order at least $p^{n-C'}$ modulo the divisible subgroup by the bounded old nontrivial character support in the invariant-character construction. Projections of divisible elements remain divisible. Finally (2) implies that the images of the cyclic groups generated by $Z_n$ in the direct limit are nested by the usual $p$-division relation. The order of the image of $Z_n$ there is still at least $p^{n-C}$: its restriction to any higher level $m$ is $p^{m-n}Z_m$. Their union is therefore a nonzero divisible $p$-group of Prüfer rank one.

The new fixed torsors need not descend to rational locally trivial torsors. In cyclic Hochschild–Serre descent their obstruction takes values in $H^2(G_n,A(M_n))$, which is a point norm quotient for this discrete Mordell–Weil module. Finiteness of the bottom rank-one primary alone does not control that quotient. The cohomological dimension one of $\mathbf Z_p$ on discrete $p$-primary torsion coefficients also does not give a vanishing theorem for the discrete nontorsion point module.
