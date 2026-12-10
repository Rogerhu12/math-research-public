# R1650 — The full three-conductor primaries and the exact localization depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-whole-primary-in-the-three-conductor-fields-and-one-localization-line.md)。以下保留全部证明正文。

# The whole primary in the three-conductor fields and one localization line

**Proved under the original residual dimension four.** Use the fields of [the third conductor theorem](../notes/2026-12-10-the-top-cyclic-digit-and-simultaneous-index-preservation-on-mixed-heegner-conductors.md). We work over $F=\mathbf Q(\sqrt{-11})$ with the same $E$ and old primary $T=\Sha(E/\mathbf Q)[p^\infty]$. Fix a good two-conductor field $D$ and a new conductor $k$ with $L_k(x_D)\ne0$ and $u_{ij}$ nonzero at $k$. Let $P=DD_k$. Let $A$ run through the degree-$p$ mixed fields in $P/F$ in which the actual three-conductor trace is nontorsion. Write $B_A=\Sha(E/A)[p^\infty]$ and take a common reflection for signs. The old negative point is primitive at $i,j$.

Write $W^\pm$ for the subgroups of $H^1(F,E)[p^\infty]^\pm$ supported locally on the three conductors, with each localization in the relative local Weil–Châtelet group of the ramified degree-$p$ field. These three local extensions do not depend on $A$. Then for **all** these $A$ restriction gives the same presentation
$$
 B_A^+=W^+/U,\qquad B_A^-=W^-\simeq(\mathbf Z/p)^2,\qquad
 \operatorname{Gal}(A/F)\text{ acts trivially on }B_A.             \tag{1}
$$
Here $U$ is the image in $T[p]$ of the one-dimensional space
$$
 X=\ker(L_i,L_j,L_k)\subset\operatorname{Sel}_p(E/\mathbf Q).
$$
In particular $U\ne U_D$, the old two-conductor kernel. Moreover
$$
 W^+/T=
 \begin{cases}
    0&T\text{ infinite},\\
    \mathbf Z/p&T\text{ finite}.
 \end{cases}                                                     \tag{2}
$$
In either case $B_A^+\simeq T$ abstractly. The trace on either sign is represented by multiplication by $p$ on $W^\pm$. In particular $\ker(\operatorname{Tr}:B_A^+\to T)=\operatorname{res}_A T[p]$ has order $p$.

## The common presentation

The $L_i,L_j$ are independent on rational points. The third row is nonzero on $x_D\in\ker(L_i,L_j)$, so the three rows have rank three on the old four-dimensional Selmer group. Thus $X$ has dimension one, intersects the old rational points trivially and differs from $\mathbf F_p x_D$. The switched residual group of the trace kernel $H=\ker(\operatorname{Res}_{A/F}E\to E)$ consists of exactly $X$ on the positive sign and zero on the negative sign by the third conductor theorem. Indeed every member of $X$ is strict at the three primes, hence is allowed, and the switched dimensions are one and zero. Its genuine rank-one cyclotomic lattice fills the entire residual group. In particular the global Weil–Châtelet restriction kernel is $U$: the norm of points is $pE(F)$ on completion by the same injective rows at $i,j$ as for $D$, and the norm-zero lattice modulo its uniformizer gives this kernel via cyclic cohomology. Its generator maps to the indicated residual class by the first derivative formula.

Both $H$ and $H'=(\operatorname{Res}_{A/F} E)/E$ have zero $p$-primary Tate–Shafarevich group, the former by the third conductor theorem and the latter by the isomorphism on $p$-parts induced by the rotation difference. The exact sequence with quotient $H'$ now shows that every element of $B_A$ lifts to $H^1(F,E)$, and we can take the primary part of a lift. Its local images must and need only die over $A$. Away from the conductors the local relative groups are zero by good unramified norm surjectivity and the fixed prime conditions. At each conductor the other factors split, so the local extensions are independent of the nonzero exponents in the character. This proves the quotient presentations and triviality of the cyclic action.

## Localization and pairing

Each conductor gives one local relative line of either sign by norm and local duality. For clarity, local specifications in $H^1(F_v,E)[p]$ at these places, with zero elsewhere, come from $H^1(F,E)[p]$ if and only if they annihilate the old ordinary $\operatorname{Sel}_p(E/F)$ under the sum of local Tate pairings. This is the finite Poitou–Tate exact sequence for $E[p]$ with the self-dual Kummer conditions relaxed at these places: the local quotient by Kummer is $H^1(F_v,E)[p]$, and globally $H^1(F,E[p])$ maps onto $H^1(F,E)[p]$. It applies separately to the signs. The local relative line pairs perfectly with the corresponding local norm quotient. On the negative sign the old Selmer group is just the old point line, with nonzero reduction at $i,j$. Hence a plane of local triples occurs. There is no old negative primary, so $p W^-=0$ and this proves the entire negative assertion.

On the positive sign the old point rows give two independent equations, so $[W^+:T]\le p$ by reciprocity. For classes of order dividing $p$ the three independent Selmer rows give **three** equations. Thus $(W^+)[p]=T[p]$. If $T$ is infinite it is divisible of corank two, by the residual dimension and alternating pairing. Since $pW^+\subset T$, one can then subtract a member of $T$ to reduce any element to order dividing $p$. This proves the infinite case of (2).

If $T$ is finite then $B_A^+$ is finite and has a perfect alternating pairing (equivalently use the reflection-fixed subfield). Since $|T|$ is square and $|U|=p$, (1) and the bound on $[W^+:T]$ force this index to be exactly $p$. If $T$ has type $(p^h,p^h)$, then $B_A^+$ has the same order and contains $T/U$, which already has an element of order $p^h$. Paired elementary divisors now give $B_A^+\simeq T$. In the infinite case quotienting the divisible group by the line also preserves its abstract type. Trace is $p$ on lifts; the kernel formula follows from $(W^+)[p]=T[p]$.

## The exact cost of a nonzero localization

In the finite case adjointness gives $pW^+=U^\perp$ for the Cassels–Tate pairing on $T$. Consequently
$$
 W^+\simeq\mathbf Z/p^{h+1}\oplus\mathbf Z/p^h,\qquad p^hW^+=U.     \tag{3}
$$
Indeed in a paired basis with $U$ spanned by $p^{h-1}e_1$, its orthogonal is generated by $e_1,pe_2$. Use $(W^+)[p]=T[p]$ and the order of $W^+$ to recover the two lengths. Every positive global class with nonzero localization in the allowed line therefore has order **exactly** $p^{h+1}$. In the infinite case there is no such class at any order.

In the common field $P$ the kernel on $W^+$ is always exactly $T[p]$. In fact the distinct kernels $U_D,U$ span $T[p]$ and both die there. Conversely for any class dying over $P$ its multiple by $p$ dies over each of $D,A$ by corestriction, hence is zero. Use $(W^+)[p]=T[p]$ once again. In particular the kernel of $B_A^+\to\Sha(E/P)$ has dimension one in **both** cases. This common unramified step over $A$ cannot distinguish them by an extra positive dimension. The distinction in (2) is instead the existence of a global lift of the allowed local line at some finite depth.
