# R1693 — The reduced primary groups for an arbitrary free Selmer plane

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-reduced-primary-groups-and-the-cyclic-difference-for-an-arbitrary-free-original-selmer-plane.md)。以下保留全部证明正文。

# The reduced primary groups and cyclic difference for an arbitrary free original Selmer plane

Let $E/\mathbf Q$ be $y^2=x^3+225$ and $F=\mathbf Q(\sqrt{-11})$. Use one of the pure deep anticyclotomic extensions $B/F$ with cyclic group $G=\langle\sigma\rangle$ of order $q=p^a$ from [the free Selmer lattice and the perfect finite plane](../notes/2026-12-10-a-free-selmer-lattice-and-a-perfect-finite-plane-in-the-pure-deep-tower.md). Fix a sufficiently large odd study prime as in that construction. Write $c$ for the reflection used there, with $c\sigma c=\sigma^{-1}$. The two signs here are the eigenspaces of this particular reflection. The number of conductor primes of $F$ is the positive even number $n=d-2$. Each is totally ramified in $B$, with the two full local norm quotients described in that construction. Put
$$
 A=\mathbf Z/q,\qquad \Lambda=\mathbf Z_p[G],\qquad
 N=\sum_{\gamma\in G}\gamma,\qquad z=\sigma-1,\qquad
 w=\sigma-\sigma^{-1}.
$$
Since $w=z(1+\sigma^{-1})$, $w$ and $z$ have the same kernel on discrete $p$-primary modules. Multiplication by $w$ interchanges the two signs.

For an abelian variety over a number field write $S$ for its usual $p$-primary Selmer group, $D$ for its maximal divisible subgroup, and $C=S/D$ for the finite reduced group. This $C$ is canonically the primary Tate–Shafarevich group modulo its maximal divisible subgroup. Subscripts $F,B$ mean the curve $E$ over the corresponding field. Write $H$ for the full kernel of the norm on $X=\operatorname{Res}_{B/F} E$ and use $S_H,D_H,C_H$ over $F$. The identifications for $B$ are those from Shapiro. At the base $C_F$ is entirely positive, $D_F^+$ has corank $r=2+\delta$, and $D_F^-$ has corank one, generated divisibly by the negative rational point in the construction. Put
$$
 h=\dim_{\mathbf F_p} C_F[p],\qquad d=r+h,\qquad n=\delta+h.
$$
The integer $h$ is even by the perfect alternating Cassels–Tate pairing on $C_F$.

The prescribed positive strict kernel at precision $q$ is a free $A$-plane $\Pi$. As usual identify the base $q$-Selmer group with $S_F[q]$ using the vanishing of rational $p$-primary torsion. The full switched kernel has positive part $\Pi$ and one free negative line. Its intersection with $D_H$ is a free positive $A$-line $L\subset\Pi$. These are the actual strict plane and slope-dependent line in [the arbitrary-plane construction](../notes/2026-12-10-every-line-of-an-arbitrary-free-selmer-plane-in-one-family-of-pure-deep-slopes.md). Use the two finite subgroups
$$
 K=\operatorname{im}(L\to C_F),\qquad P=\operatorname{im}(\Pi\to C_F).
$$
Write $\#K=p^\ell$, $\#P=p^f$ and $b=f-\ell$. Both $K$ and $P/K$ are cyclic, the latter because it is a quotient of $\Pi/L$. In particular $0\le b,\ell\le a$. The cyclic $K$ is isotropic. Form its symplectic reduction
$$
                         C_* = K^\perp/K
$$
in the original reduced pairing. Let $e_1,\ldots,e_h$ be the elementary divisor lengths of $C_*$ with zeros appended to reach $h$. There are at most $h$ elementary divisors since a subgroup and then a quotient of a finite abelian $p$-group on $h$ generators each need at most $h$ generators.

For every extension with these prescribed local rows and with the nonzero first obstruction of the pure-deep construction, one has
$$
 C_B^+\simeq\bigoplus_{j=1}^{h}\mathbf Z/p^{a+e_j},\qquad
 C_B^-\simeq A^{\,n}.                                                   \tag{1}
$$
There are also canonical descriptions involving the action. Write $i$ for the diagonal map from $E$ to $X$, $\alpha$ for the inclusion of $H$, and use the same letters on primary groups. Then
$$
 \begin{split}
 \ker(i:C_F\to C_B)&=K,\qquad
 \operatorname{Norm}_{B/F} C_B=K^\perp,\qquad q C_B=i(K^\perp),\\
 w C_B^-&=i(P)\simeq P/K,\qquad
 w C_B^+=p^{\,a-b}\alpha(C_H^-),\qquad z^2 C_B=0 .                    \tag{2}
 \end{split}
$$
Each of the two difference images has order $p^b$. Thus the action is trivial exactly when $P=K$. In particular the elementary lengths of the positive reduced group use just $K$, whereas the induced difference on the two signs also reads the rest of the projected strict plane.

## The maps from the old and new varieties

Recall the full norm-kernel results used here. The dual of $D_H$ is free of rank one over $\Lambda/(N)$. The group $C_H$ is killed by $z$ and is a free $A$-line in each sign. On $D_H$ the map $w$ is surjective with finite kernel $L$. Indeed $z$ is a nonzerodivisor on the free rank-one lattice over $\Lambda/(N)$, as is clear over $\mathbf Q_p$ from the nontrivial characters. The finite switched kernel $S_H[z]$ has positive part $\Pi$ and one free negative line. Its projection onto $C_H$ is surjective by $wD_H=D_H$ and $w C_H=0$. We use these facts equally for the fields with a nonrational strict plane.

The maps $i$ and $\alpha$ are injective on full Selmer groups. For $i$ this follows from inflation-restriction and $E(B)[p^\infty]=0$. For $\alpha$ use $0\to H[p^\infty]\to X[p^\infty]\to E[p^\infty]\to0$ and $E(F)[p^\infty]=0$. Their images intersect in the same copy of $\Pi$. To see the local conditions in this assertion, the addition isogeny from $E\times H$ to $X$ has kernel the antidiagonal copy of $E[q]$ using $i$. A pair of classes with opposite images therefore comes from $H^1(F,E[q])$. On the two factors the conditions are the usual and switched finite-level conditions, by the Kummer sequences ($H(F)[p^\infty]=0$ as well). At each conductor their intersection is strict. Away from the conductors the two conditions agree. The resulting common group is exactly $\Pi$, since the negative old generator has primitive nonzero local value and no negative strict class remains.

The image $i D_F+\alpha D_H$ is divisible and equals $D_B$. Indeed the isogeny $E\times H\to X$ gives an isomorphism up to finite kernel and cokernel on Selmer groups, for example by composing with an isogeny in the opposite direction to obtain a nonzero integral multiplication. The divisible subgroups have the same rational corank. Set $\Pi_D=\Pi\cap D_F$. Its order is $p^{2a-f}$, while $\#(L\cap D_F)=p^{a-\ell}$. The preceding intersection computation gives
$$
 \ker i_C=K,\qquad
 \ker\alpha_C=(\Pi_D+L)/L\subset C_H^+,\qquad
 \#\ker\alpha_C=p^{a-b}.                                                \tag{3}
$$
Here and below subscripts on maps indicate passage to the finite reduced groups when needed.

Give $X$ the induced product polarization. The dual of $H$ is $X/iE$. On the permutation lattice the map $z$ induces an integral isomorphism from the quotient by the diagonal to the augmentation lattice: its kernel is the diagonal and its image is the lattice of coordinate sums zero. Its multiple $w$ gives the same isomorphism over $\mathbf Z_p$, since $1+\sigma^{-1}$ is a unit. Thus $w$ furnishes a prime-to-$p$ identification of the dual of $H$ with $H$ in the $p$-local category, reversing the signs of $c$. Write $j:X\to H$ for $w$ with image in $H$. The dual of $\alpha$ under this identification is $j$, and $\alpha j=w$, $j\alpha=w$. The Cassels–Tate pairing of $C_H$ with the reduced group of its dual gives a perfect pairing between opposite signs of $C_H$. The pairings on $C_F$ and on each sign of $C_B$ are perfect alternating. Functoriality and (3) imply
$$
 j C_B=C_H^+\oplus p^{a-b}C_H^-,\qquad
 \operatorname{Norm}_{B/F} C_B=K^\perp .
$$
The full $C_H^+$ comes from $\Pi$, and its image under $\alpha$ is $i(P)$. Applying $\alpha$ proves the two $w$ assertions in (2). Also $w^2 C_B=0$ since $w C_H=0$. Hence $z^2 C_B=0$ and $z C_B$ is killed by $q$. The endomorphism $N$ on $C_B$ is $q+\binom q2 z=q$, as $q$ is odd. Since $N=i\operatorname{Norm}_{B/F}$, this proves the first line of (2), identifying $q C_B^+$ with $C_*$.

## The size of the two signs

Let $Y=S_B^G$. Over $F$ this is the relaxed Selmer group defined by the preimages of the finite local conditions over $B$. Inflation-restriction gives this identification inside full cohomology. Away from the conductor the allowable local condition is unchanged. At a conductor prime the extra local allowance in infinite level is the kernel of restriction on the local Weil–Châtelet group. Local Tate duality identifies its dual with $E(F_v)/\operatorname{Norm} E(B_w)$ on the primary part. Each sign of this quotient is $A$. The local norm quotients and the unchanged unramified conditions here are exactly those of [the full field and norm calculation](../notes/2026-12-10-the-entire-pure-deep-field-selmer-lattice-its-reduced-signs-and-the-exact-rational-norm.md).

Poitou–Tate comparison of these local conditions identifies $Y/iS_F$ with the annihilator in the added local groups of the localization of the compact usual Tate-module Selmer group. Equivalently one may pass to the limit in finite usual Selmer duality. The compact group here is $T_p S_F$; the transition maps on the finite quotient $C_F$ kill it in the inverse limit. Reduction modulo $q$ identifies $T_p S_F/q$ with $D_F[q]$. The kernel of its positive evaluation at the local norm quotients is $\Pi_D$ and the negative generator gives a primitive vector in $A^n$. Consequently
$$
 \#(Y^+/iS_F^+)=p^{an-(ar-2a+f)}=p^{ah-f},
 \qquad Y^-/iS_F^-\simeq A^{n-1}.                                    \tag{4}
$$
On the divisible subgroup, invariance gives $D_B^G=iD_F+\alpha L$: for a representative $i x+\alpha y$ the condition is exactly $wy=0$. Thus $(D_B^G)^+/iD_F^+=K$ and $(D_B^G)^-=iD_F^-$.

The positive invariants of $C_B$ all lift to invariants in $S_B$. Indeed take a positive lift $s$. If $ws\in D_B$, then $ws$ is negative and belongs to $\alpha S_H$. The quotient $(D_B\cap\alpha S_H)/\alpha D_H$ is entirely positive, by (3). Hence $ws\in\alpha D_H=wD_B$, and subtraction of a positive divisible class gives an invariant lift. Applying (4) to $Y^+/(D_B^G)^+$ and multiplying by the size $p^b$ of $w C_B^+$ gives
$$
 \# C_B^+=\# C_F\ p^{ah-2\ell},
 \qquad \# C_B^+[q]=p^{ah}.                                         \tag{5}
$$
The second identity uses $\# C_*=\#C_F/p^{2\ell}$.

By (4) the group $A^{n-1}$ injects into $C_B^-$. For an upper bound use the exact sequence of abelian varieties $H\to X\to E$ over $F$. The norm of a negative class in $\Sha(X/F)[p^\infty]$ belongs to $\Sha(E/F)[p^\infty]^-=0$. A lift to $H^1(F,H)$ therefore exists. Its localizations are boundaries of points in $E(F_v)$, determined in the local norm quotients; all other primary local quotients vanish. Changing the lift adds a global point boundary. The resulting map to these products modulo the images of $E(F)$ has kernel given by the image of $\Sha(H/F)[p^\infty]$, by subtracting that global boundary. The negative global point removes a primitive line from the $n$ free local negative quotients. The divisible part of $\Sha(H/F)[p^\infty]$ maps into the divisible part for $B$. We conclude
$$
 \# C_B^- \le \# C_H^-\,p^{a(n-1)}=p^{an}.
$$
The elementary divisors in $C_B^-$ occur in pairs, since its restricted alternating pairing is perfect. At least $n-1$ have length at least $a$ and $n$ is even. There must be at least $n$ such factors. Equality holds in the upper bound and $C_B^-\simeq A^n$.

## The positive generator bound at the first digit

It remains to exclude additional positive factors of length less than $a$, which would not be excluded by the order calculation on its own. Write $\epsilon=1$ when $K\ne0$ and $\epsilon=0$ otherwise. At precision $p$, $(S_B[p])^{G,+}$ is the relaxed finite Selmer group on the positive side. At each conductor the finite and transverse directions span the full local group at this precision: finite classes stay finite and the transverse classes are killed by restriction. Elsewhere the base finite condition is unchanged. The finite Poitou–Tate comparison adds $n$ local dimensions and subtracts the rank of the evaluations on the dual original Selmer group. This evaluation has rank $n$, since the independent positive rows have two-dimensional strict kernel in dimension $d$. Thus
$$
                  \dim (S_B[p])^{G,+}=d .
$$
The corresponding invariant divisible classes at precision $p$ have dimension $r+\epsilon$ on the positive side and one on the negative side: use $D_B^G/iD_F=K$ and the divisibility of $iD_F$, so that $p$-torsion surjects onto $K[p]$. It follows that the subspace of positive invariant reduced $p$-torsion with an invariant lift of order dividing $p$ has dimension $h-\epsilon$.

All the remaining obstruction to an invariant lift of order dividing $p$ maps injectively to $\alpha D_H[p]/wD_B[p]$. Indeed divisibility gives a positive lift $s\in S_B[p]$ of any such invariant reduced element. As above $ws\in\alpha D_H$, and it is killed by $p$. Its coset modulo $wD_B[p]$ is independent of lift and vanishes exactly for invariant lifts. The obstruction space has dimension $\epsilon$. To check it, $\dim D_H[p]=q-1$, $\dim D_B[p]=(q-1)+r+1$, and
$$
 \dim \ker(w\mid D_B[p])=r+1+\epsilon .
$$
Thus $\dim(C_B[p])^{G,+}\le h$. Since $w C_B^+$ is cyclic, $w$ on $C_B^+[p]$ has image of dimension at most one. This gives $\dim C_B^+[p]\le h+1$. The dimension is even, and $h$ is even, so it is at most $h$. By (5) the $q$-torsion of this group has order $p^{ah}$. It follows that it has exactly $h$ elementary divisors and that every one has length at least $a$. Applying $q$ subtracts $a$ from each length. Part (2) now identifies the remaining lengths with those of $C_*$ and proves (1).

In particular, a plane contained in the base divisible Selmer group gives $K=P=0$, even when its points have not been identified with Mordell–Weil classes. At the other extreme a line with nontrivial finite projection removes the two copies of its length from the positive order, before the shift by $a$ on each of the original $h$ elementary divisors. The argument concerns reduced primary groups and places no finiteness assumption on the original divisible Tate–Shafarevich subgroup.
