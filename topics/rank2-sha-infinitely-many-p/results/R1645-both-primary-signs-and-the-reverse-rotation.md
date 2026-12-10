# R1645 — Both full primary signs and the reverse rotation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-two-signs-of-the-whole-primary-in-the-nontorsion-mixed-minus-eleven-fields.md)。以下保留全部证明正文。

# The two signs of the whole primary in the nontorsion mixed minus-eleven fields

**Proved under the stated residual dimension.** Use one of the actual nontorsion mixed slopes with independent lifting forms from [the long Kummer orbit theorem](../notes/2026-12-10-long-kummer-orbits-and-nonzero-heegner-traces-in-many-mixed-prime-degree-fields.md). Thus $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, $\dim\operatorname{Sel}_p(E/\mathbf Q)=4$, $D/F$ is cyclic of order $p$, with both chosen inert conductors ramified, and $k=D^{\langle c\rangle}$ for a reflection $c$. Write
$$
   T=\Sha(E/\mathbf Q)[p^\infty],\quad
   B=\Sha(E/D)[p^\infty]=B^+\oplus B^-,
   \qquad w=\sigma-\sigma^{-1}
$$
for a generator $\sigma$ of the cyclic group. The two signs are the primaries of $E/k$ and $E^{(-11)}/k$. Then as abelian groups
$$
     \boxed{\qquad B^+\simeq T,\qquad B^-\simeq(\mathbf Z/p)^2.\qquad} \tag{1}
$$
In particular the first isomorphism is **not** given by restriction: restriction has kernel a specified nonzero line in $T[p]$. The rotation difference interchanges the signs and satisfies
$$
\begin{gathered}
 w^2 B=0,\qquad w B^-=\operatorname{res}T[p]\quad(\text{order }p),\\
 w B^+=
 \begin{cases}
        \ker(w:B^-\to B^+) & T\text{ finite},\\
        0 & T\text{ infinite}.
 \end{cases}                                                       \tag{2}
\end{gathered}
$$
If $T$ is finite of exponent $p^h$, then $h$ is the **first** $n\ge1$ such that $w B^+[p^n]\ne0$.

## Two norm lines on each sign

Work over $F$ with $S_D=\operatorname{Res}_{D/F}E$, $H=\ker N$, $H'=S_D/E$. Set $C=\Sha(H/F)[p^\infty]$, $C'=\Sha(H'/F)[p^\infty]$. Denote the inclusion and projection maps by $\alpha,\beta$ and $q=\beta\alpha$. The map $\psi:H'\to H$ induced by $w$ is an isomorphism on primary parts, reversing signs. Indeed $\sigma-1$ carries the permutation module modulo its diagonal isomorphically to the augmentation module, and $1+\sigma^{-1}$ is a unit at $p$. By the mixed theorem $C$ is elementary of dimension one on either sign and $w C=0$. The same holds for $C'$ and $qC=0$. On $B$ we have $w=\alpha\psi\beta$, so $w^2B=0$.

At the two ramified places the local norm quotient on the $p$-part is reduction modulo $p$, with one line of each sign. Away from these places the local norm is onto on the primary part, by the unramified good norm argument and the fixed old-prime exceptions. The positive rational lattice of rank two fills both positive lines. The negative lattice has rank one by [R1631](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md) and maps nontrivially to both negative lines. Thus the localization of $E(F)/p$ into the four local dimensions is injective and the norm of global points on completion is exactly $p E(F)^\wedge_p$. Consequently $\alpha:C\to B$ is injective: the kernel lies in the global boundary of points modulo norms with zero local boundaries.

Any class in $\ker\beta$ lifts to a Weil–Châtelet class over $F$ whose localizations lie in the duals of the two norm quotients. On the positive sign both are killed by reciprocity against the two independent rational rows. Hence $\ker\beta^+=\operatorname{res}T$. On the negative sign the two possible localizations satisfy one nonzero linear equation by reciprocity against the negative point. The original negative primary is zero, so $|\ker\beta^-|\le p$ (take sign-projected lifts). But $\alpha C^-$ belongs to this kernel and has order $p$. Thus $p\le|B^-|\le p^2$, and the finite alternating Cassels–Tate pairing for the elliptic twist over $k$ forces $B^-=(\mathbf Z/p)^2$. We have $\beta B^-=C'^-$, hence $wB^-=\alpha C^+$ and $\ker w|_{B^-}=\alpha C^-$.

## Positive restriction and trace

Let $U$ be the kernel of restriction on $T$. It has dimension exactly one: the nontorsion slope supplies a nonzero class as proved in the mixed theorem, and the whole restriction kernel on global cohomology is a quotient of $H'(F)/qH(F)$, of order $p$ on completion by the rank-one lattice, absence of residual rational torsion and the uniformizer map. Thus $\operatorname{res}T[p]$ has order $p$. On the positive sign
$$
       \ker(\operatorname{Tr}:B^+\to T)=\alpha C^+
                                      =\operatorname{res}T[p].       \tag{3}
$$
Indeed trace-zero classes lift globally to $H^1(F,H)$, and on this sign the full local norm defects can be corrected by a single rational point. The second equality follows by order and $\operatorname{Tr}\operatorname{res}=[p]$.

The group $T[p]$ has dimension two by hypothesis and the original rank two. Thus either $T$ is entirely divisible of corank two or it is finite of type $(\mathbf Z/p^h)^2$: use the perfect alternating pairing on the quotient by divisibles. In the divisible case $\operatorname{res}T$ already traces onto $T$ and contains (3), so $B^+=\operatorname{res}T\simeq T$ and $\beta B^+=0$.

In the finite case $B^+$ is finite since it maps to the finite group $C'^+$ with kernel $\operatorname{res}T$. By adjointness its trace is $U^\perp$ of index $p$ in $T$. Indeed use Cassels–Tate on $F$ and $D$, where the signs are orthogonal and the positive pairings are perfect. Therefore $|B^+|=|T|$ by (3), and $\beta B^+=C'^+$. As $\operatorname{res}T\simeq T/U$ contains an element of order $p^h$, the paired elementary divisors of $B^+$ must be exactly $h,h$. These facts prove (1) and (2).

Finally $\ker w|_{B^+}=\operatorname{res}T$ has index $p$ in the finite case and contains $pB^+=B^+[p^{h-1}]$. Thus the first nonzero level of the indicated map is $h$, as asserted. Equivalently the rank of $w$ on the whole primary (its image is elementary) is two in the finite case and one in the divisible case. Determining the latter rank cannot be replaced by the unconditional nonzero arrow from the negative sign alone.
