# R1637 — The divided trace on every two-prime mixed field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-divided-trace-in-every-mixed-cyclic-field-of-a-two-prime-heegner-conductor.md)。以下保留全部证明正文。

# The divided trace in every mixed cyclic field of a two-prime conductor

Let $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$ and use the same nonsplit-at-two map, fixed CM point and rational one-prime classes $v_i=\mathcal P_{\ell_i}\bmod p\in V=E(\mathbf Q)/p$ as in [the single-orbit construction](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Fix distinct auxiliary primes $\ell_1,\ell_2$ inert in $F$ and in the CM field of $E$, with $\ell_i+1=pg_i$ and $p\nmid g_1g_2$. The fixed primitive generator $T$ of the negative quadratic twist is to have nonzero reduction modulo $p$ at both primes. All fixed exceptional study primes are omitted.

Let $D_i/F$ be the degree-$p$ ring class subfields and put $L=D_1D_2$. The conductor-$\ell_1\ell_2$ ring class group over $F$ is the product of the two local groups: $h_F=1$, scalar units are the only units, and the projective local factors separate by the Chinese remainder theorem. Denote by $U$ the trace down to $L$ of the actual image under $f$ of a conductor-$\ell_1\ell_2$ CM point. Use coherent choices of lower neighbors. The two cyclic norms satisfy
$$
                               N_1U=N_2U=0,                           \tag{1}
$$
by the two Hecke distribution formulas and $a_{\ell_i}=0$. The group $\mathrm{Gal}(L/F)$ has independent generators $\sigma_1,\sigma_2$. Choose the common translate of $U$ for which complex conjugation sends $U$ to $-U$: on this odd-order group a change of place or a class in the fixed ideal marking can be bisected. In the lower derivatives, translating a ring class generator point leaves its derived class unchanged modulo $p$.

For every $1\le a<p$ let $D=L^{\langle\sigma_1\sigma_2^a\rangle}$, a degree-$p$ field ramified at both primes. Use $\sigma=\sigma_2$ on this quotient and set $\lambda_-=\sigma-\sigma^{-1}$. Write $A_D$ for the kernel of the norm in $E(D)\otimes\mathbf Z_p$. Define
$$
                             R_a=\mathrm{Tr}_{L/D}U .
$$
Then $R_a$ has an integral first quotient $Q_a=R_a/\lambda_-\in A_D$, and
$$
 \begin{split}
 Q_a\notin\lambda_-A_D
    &\quad\Longleftrightarrow\quad
       \operatorname{red}_{\ell_2}(v_1)\ne0
                       \text{ in }E(\mathbf F_{\ell_2})/p\\
    &\quad\Longleftrightarrow\quad
       \operatorname{red}_{\ell_1}(v_2)\ne0
                       \text{ in }E(\mathbf F_{\ell_1})/p .          \tag{2}
 \end{split}
$$
Thus the two residual evaluations coincide in vanishing and decide, simultaneously in every nonaxis cyclic subfield, whether the order of the actual trace is exactly one. Either nonzero evaluation implies $\Sha(E/\mathbf Q)[p^\infty]=0$. In particular, if both one-prime classes vanish, all $p-1$ of these traces are divisible by $\lambda_-^2$ in their own Mordell–Weil lattices, and the two-prime Kolyvagin class vanishes as well. This last assertion uses only the fixed rank-one negative twist and the stated local primitivity.

## Integral division and reduction at both ramified places

In the group ring use the polynomial
$$
           B=\sum_{j=0}^{p-1}\sigma_1^j
                 \frac{\sigma_2^{aj}-1}{\sigma_2-1}.
$$
By (1) one has $R_a=(\sigma_2-1)BU$. The element $BU$ belongs to $\ker N_2$, where $\sigma_2-1$ is injective; it therefore inherits invariance under $\sigma_1\sigma_2^a$ from $R_a$. Multiplying by the unit $(1+\sigma^{-1})^{-1}$ gives precisely $Q_a$ in $A_D$. This unit is integral since $p$ is odd. The sign of $Q_a$ is positive by the exact skew sign of $\lambda_-$.

At the prime of $F$ above $\ell_2$, the first field $D_1$ splits completely: the Frobenius ideal there is the rational principal ideal $(\ell_2)$, trivial in the other ring class quotient. The generator $\sigma_2$ acts through inertia and is trivial on reduction. The actual conductor-neighbor reduces to the relative Frobenius of its lower neighbor at $\ell_1$, with the old marking transported. Taking its two prime-to-$p$ traces therefore reduces $U$ to $g_2\mathrm{Fr}_{\ell_2}$ of the lower $R_{\ell_1,p}$ in $D_1$, at the compatible place. Specializing $B$ on reduction now gives $a \sum_j j\sigma_1^j$, and the extra skew-unit factor specializes to $1/2$. We obtain on the $p$-part of the residue points
$$
       \overline{Q_a}\big|_{\ell_2}=
          \tfrac{a g_2}{2}\,\mathrm{Fr}_{\ell_2}
              \overline{D_1^{(1)}R_{\ell_1,p}},                    \tag{3}
$$
where $D_1^{(i)}=\sum_jj\sigma_i^j$. This last lower derivative represents the genuine rational class $v_1$ modulo $p$. The residue group $E(\mathbf F_{\ell_2^2})$ has exponent $\ell_2+1$: its squared Frobenius is $[-\ell_2]$. Since $v_p(\ell_2+1)=1$, its $p$-Sylow maps isomorphically to the residual quotient modulo $p$. The factor in (3) is a unit and the positive rational points embed under residue extension, since its degree is two. Choices of compatible translates do not change the vanishing in (3).

Interchange the two anchors for the other place: the same subgroup is generated by $\sigma_2\sigma_1^{a^{-1}}$. In the cyclic quotient the anchor $\sigma_1$ equals $\sigma_2^{-a}$. The ratio $(\sigma_1-\sigma_1^{-1})/(\sigma_2-\sigma_2^{-1})$ on the norm kernel is a unit with residue $-a$ at $\sigma_2=1$. Both generators of the quotient act as inertia on the residue at $\ell_1$. The symmetric calculation consequently gives a unit times $g_1\mathrm{Fr}_{\ell_1}\overline{D_1^{(2)}R_{\ell_2,p}}$, detecting precisely the reduction of $v_2$ there. Retaining both marks and both norm factors in (3) is essential.

## Local and global obstruction for the divided point

The class of $Q_a$ in $A_D/(\sigma-1)(E(D)\otimes\mathbf Z_p)$ belongs to $H^1(\mathrm{Gal}(D/F),E(D))[p]$. It has *negative* arithmetic conjugation sign: evaluation of a cocycle at $\sigma$ reverses the sign on the quotient. Its inflation is locally trivial away from $\ell_1,\ell_2$, by the unramified norm on good reduction and the fixed component-group exceptions. At either ramified place its relative cohomology class is trivial if and only if $\overline{Q_a}=0$ in the $p$-Sylow of the residue group. Indeed inertia acts trivially on reduction, and the formal kernel has multiplication by $p$ invertible, so its cohomology for this degree-$p$ extension vanishes. In the $p$-completion the relative class is thus exactly the residue of a norm-zero representative.

These arithmetic negative local classes pair perfectly with the negative lines of the local norm quotients. Each such line is generated by the reduction of the fixed point $T$ by hypothesis. Global reciprocity with $T$ makes the two invariants sum to zero. Hence the local classes vanish together or neither vanishes. If both vanish the inflated class is in $\Sha(E/F)[p]^-=0$ by analytic rank one of $E^{(-11)}$ and the fixed exclusions. Finally, passing from $A_D/(\sigma-1)(E(D)\otimes\mathbf Z_p)$ back to $A_D/\lambda_- A_D$ loses no positive class. Its possible kernel is the sign reversal of the negative part of $N_G(E(D)\otimes\mathbf Z_p)/p(E(F)\otimes\mathbf Z_p)$, as proved by the exact norm sequence for the single orbit. That negative part vanishes already at one ramified place where $T$ is primitive. This proves (2). The converse when $Q_a$ is divisible follows immediately by local reduction.

For comparison, the two-prime usual Kolyvagin class has negative sign. If the two one-prime classes vanish then its transverse localizations vanish by the finite-to-singular relation; it is finite elsewhere. It lies in the negative residual Selmer group, which is generated by $T$. Its localization at either of the two conductor primes is zero and the localization of $T$ there is nonzero. It is therefore the zero global cohomology class. For arbitrary one-prime values, the [alternating scalar through the Selmer tower](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md), applied with this fixed negative generator and the nonsplit-at-two marking, specifies the exact unit comparison between the two evaluations in its local Tate coordinates. Formula (3) also reads their vanishing directly on the actual two-prime point of the mixed field. The next cyclic digit on the common vanishing locus is not settled by this local reduction.
