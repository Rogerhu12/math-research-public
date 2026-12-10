# R1643 — One rotation on a free Selmer module and its first pairing

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-rotation-on-a-free-field-selmer-module-recovers-every-original-smith-index-and-the-first-pairing.md)。以下保留全部证明正文。

# One rotation on a free field Selmer module recovers all original Smith indices and the first pairing

**Proved.** Take $E:y^2=x^3+225$ and any depth $j\ge1$ of the [elementary pencil tower](../notes/2026-12-10-unbounded-length-lifts-of-the-elementary-sha-pencil-and-every-shift-of-the-original-primary.md). Use its mixed dihedral rotation $\sigma$ of order $p^j$, $J=[\sqrt{-3}]$ and the actual rational endomorphism
$$
             M=J(\sigma-\sigma^{-1})
               \quad\text{of }\operatorname{Res}_{k_j/\mathbf Q}E.
$$
It acts on the field Selmer groups by Shapiro. Write $S=\operatorname{Sel}_p(E/\mathbf Q)$, $s=\dim S$, $d=\operatorname{corank}\Sha(E/\mathbf Q)[p^\infty]$ and $b_i$ for the lengths of the cyclic factors of the finite reduced primary over $\mathbf Q$, counted with multiplicity. The module
$$
                Y_{j+1}=\operatorname{Sel}_{p^{j+1}}(E/k_j)
$$
is free of rank $s$ over $\mathbf Z/p^{j+1}$. In Smith form, recording a zero entry by exponent $j+1$, the exponents of $M$ on this one free module are
$$
                   \boxed{\ \{\min(b_i,j+1)\}_i
                          \ \cup\ \{j+1\}^{\,2+d}.\ }             \tag{1}
$$
Thus finiteness at $p$ is equivalent to **some** depth having only two zero entries. The auxiliary primes need not stabilize as $j$ varies. In degree $p$ the matrix divided by $p$ modulo $p$ is identified below with the original Cassels–Tate form using the finite auxiliary pairing. In particular we are computing an action on finite Selmer groups, without taking the divisible subgroup over a new field as input.

## Kernel on the full restriction of scalars

Put $A=\operatorname{Res}_{k_j/\mathbf Q}E$, $H=\ker(\operatorname{Tr}:A\to E)$, $H'=A/iE$ for the **full** diagonal $i$. The map induced by $M$ from $H'$ to $H$ is a prime-to-$p$ isogeny. On the permutation lattice $\sigma-1$ is an isomorphism modulo the diagonal onto the augmentation lattice, and $J,\sigma^{-1},1+\sigma$ are units at $p$ since the group has odd order. Reflection negates both skew factors, giving descent. The natural inclusion of $H$ gives an injection on $H^1$ of $p$-divisible groups since $E(\mathbf Q)[p^\infty]=0$. It follows globally that the kernel of $M$ on $H^1(\mathbf Q,A[p^\infty])$ is exactly the diagonal image. Also $H'(\mathbf Q)[p]=0$: the permutation quotient modulo $p$ has a filtration by the powers of $\sigma-1$ with graded pieces after tensoring equal to $E[p]$ or its quadratic twist by $K$, none with fixed vectors. Thus the diagonal on cohomology is injective.

A global diagonal class lying in the field Selmer group is an original Selmer class. Its Weil–Châtelet image is locally zero after restriction; as in the tower proof the only possible restriction kernels are at the two totally ramified places. There the norm quotients are now $E(\mathbf F_{\ell_i})/p^j$ by good reduction and invertibility of $p$ on the formal part. Each is cyclic of order $p^j$ by the two distinct Frobenius eigenlines modulo $p$ and $p^j\mid\ell_i+1$. The two rational point rows are independent modulo $p$, hence fill the direct sum by Nakayama. Global reciprocity kills both possible localizations. Thus on each finite layer the kernel is the restriction of the original layer, using absence of $p$-torsion to identify layers with Selmer torsion.

At depth $j$ the tower calculation gives lengths $b_i+j\ge j+1$ over the field. Thus its free-layer conclusion extends through $j+1$ itself. The original kernel there has cyclic lengths $\min(b_i,j+1)$ together with $2+d$ copies of $j+1$. The kernel of a scalar $p^a$ on $\mathbf Z/p^{j+1}$ has length $a$ for $0\le a\le j+1$; the number of the indicated factors is already $s$. This proves (1).

## The first matrix, including its pairing

Take $j=1$. The map $M$ kills the first layer and has image in that layer on $Y_2$. For $x\in S$ choose $y\in Y_2$ with $py=ix$, and define $A_1 x$ by $i A_1x=M y$. This is well defined by freeness and $Y_1=iS$. Write $U$ for the common strict kernel of the two original rows, $C_H=\Sha(H)[p^\infty]$ and $C_{H'}=\Sha(H')[p^\infty]$. The residual diagonal identifies $U$ with $C_H$ via an isomorphism $\iota$, and $T:H'\to H$ induced by $M$ identifies $C_{H'}$ with $C_H$. Then $A_1x\in U$ and for every $z\in U$,
$$
    \left\langle\iota z,T^{-1}\iota(A_1x)\right\rangle_{H,H'}
                =\langle \bar z,\bar x\rangle_{E,E},                 \tag{2}
$$
where bars mean the images in the original Tate–Shafarevich group. All pairings use the indicated order of the arguments and the canonical product dualities.

Indeed $M=\alpha T\beta$ with $\beta$ the projection from the restriction of scalars and $\alpha$ inclusion of the trace kernel. The entire Selmer modules of $H,H'$ are elementary and equal their Tate–Shafarevich primaries by the pencil theorem. On the residual group $\alpha\iota z=iz$, by the diagonal on the actual torsion modules. Hence $T\beta y=\iota(A_1x)$, in particular proving membership in $U$. Also $\operatorname{Tr}y=x$ on Selmer groups: $[p]-i\operatorname{Tr}$ factors through $\beta$ followed by the complementary isogeny divisible by $\lambda^{p-2}$, which kills this elementary image, and $i$ is injective. By adjointness for Cassels–Tate, pairing $\iota z$ against $\beta y$ is pairing the restriction of $\bar z$ against the Weil–Châtelet image of $y$, hence pairing $\bar z$ against $\bar x$. This proves (2).

In particular $A_1$ restricted to $U$ is self-adjoint for the perfect alternating form on the left of (2). Its rank equals the number of original *length-one* finite cyclic factors. Larger lengths first register in (1) at the depth where the available exponent exceeds that length. The formulas alone do not force rank $s-2$ at some finite depth as $p$ varies.
