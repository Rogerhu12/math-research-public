# R2858 — Strict symmetric-square classes in one-point division fields and a height bound for the first layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-strict-symmetric-square-classes-in-one-point-division-fields-and-a-height-bound-for-the-first-layer.md)。以下保留全部证明正文。

# Strict symmetric-square classes in one-point division fields and a height bound for the first layer

Use the rank-two non-CM curve $E:y^2=x^3+5x^2-12x$ of R2826. Fix generators $P_1,P_2$ of its rational Mordell–Weil lattice. Let $p$ be any sufficiently large prime, $n=p^m$, $R_m=\mathbf Z/p^m$, $T=T_pE$, $T_m=E[n]$ and $W_m=\operatorname{Sym}^2T_m$. Let $S$ be $p$, infinity, and the primes of bad reduction. For a number field $L$ write $H^1_{\rm str}(L,W_m)$ for global classes unramified outside the primes above $S$ and restricting to zero at all finite places above $S$. At infinity use Tate-modified cochains. Let
$$
 A_m=\Sha(E/\mathbf Q)[p^m],\qquad
 r=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$

**One fixed point throughout the tower.** Fix any rational point $P$ primitive in the Mordell–Weil lattice, choose $[p]Q_{j+1}=Q_j$ and $Q_0=P$, and set $K_m=\mathbf Q(Q_m)$. Then $[K_m:\mathbf Q]=p^{2m}$. Define $e_p(P)$ by the divisibility of $P$ in $E(\mathbf Q_p)^\wedge_p\simeq\mathbf Z_p$; it is a finite nonnegative integer. Write $k_m$ for the length over $\mathbf Z_p$ of the image of the full usual $\operatorname{Sel}_{p^m}(E/\mathbf Q)$ in the local Kummer group at $p$. Then
$$
 \begin{aligned}
 \operatorname{length}H^1_{\rm str}(K_m,W_m)
   &\ge \operatorname{length} A_m-k_m-\min\{m,e_p(P)\},\\
 \operatorname{length}H^1_{\rm str}(K_m,W_m)
   &\ge (r-1)m-\min\{m,e_p(P)\}.                                  \tag{1}
 \end{aligned}
$$
The classes are obtained by a canonical projection of compact cohomology over $\mathbf Q$. If $r\ge2$, reductions of suitable integral global lifts give compatible classes at every depth on this single division tower. More precisely, there is a free parameter lattice of rank at least $r-1$ for these classes, whose kernel at depth $m$ modulo $p^m$ has length at most $\min\{m,e_p(P)\}$. The orders of the classes from a primitive parameter are consequently at least $p^{\max(0,m-e_p(P))}$. No assertion about equality of the whole strict group is required.

**An actual nonzero first-layer class, uniformly in $p$.** Suppose $\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]\ge2$, allowing finite as well as divisible usual classes. Then for at least one $P'=aP_1+bP_2$ and $pR=P'$,
$$
 \begin{gathered}
 [\mathbf Q(R):\mathbf Q]=p^2,\qquad
 H^1_{\rm str}(\mathbf Q(R),\operatorname{Sym}^2E[p])\ne0,\\
 |a|,|b|\ll\sqrt p,\qquad \widehat h(R)\ll_E 1/p .                 \tag{2}
 \end{gathered}
$$
Every branch works, with the corresponding conjugate class. Unless the critical three-dimensional configuration described below occurs, one of the **two fixed** generators can be used, giving $\widehat h(R)\ll_E1/p^2$. We give the exact set of working directions inside the rational plane in the critical case.

## The untwisted compact group and the twist by a point

Let $G_S=\operatorname{Gal}(\mathbf Q_S/\mathbf Q)$. R2854, using Weston's proof of Theorem 5.5, establishes for this specific curve and every sufficiently large $p$ that $H^2(G_S,\operatorname{ad}^0T/p)=0$ and that $H^1(G_S,\operatorname{ad}^0T)$ is free of rank two, with exact reduction at every precision. The fixed rational two-torsion makes $a_p$ even, eliminating the possible weight-two congruence $a_p^2\equiv1\bmod p$ by Hasse. By dévissage the adjoint degree-two group vanishes at every precision. Poitou–Tate duality and $(\operatorname{Sym}^2T)^*(1)=\operatorname{ad}^0T$ therefore give
$$
        H^1_c(G_S,W_m)=0,\qquad H^2_c(G_S,W_m)\simeq R_m^2.        \tag{3}
$$
The integral version reads $0,\mathbf Z_p^2$ respectively. Compact support is relative to $S$. The groups $H^0(\mathbf Q_v,T_m)$ vanish at every finite $v\in S$ for large $p$, by the absence of local $p$-torsion. At $p$ the odd-good-prime reduction order is even and less than $2p$, and formal $p$-torsion over $\mathbf Q_p$ is zero. At the fixed bad places the local torsion is bounded independently of $p$. Thus $H^1_c(G_S,T_m)$ injects into $H^1(G_S,T_m)$ and identifies with its subgroup strict at $S$. Such classes are usual Selmer classes, since at good places outside $S$ the unramified condition is the local finite condition. Call this group $B_m$. The same identification holds integrally.

Write $x_m(g)=gQ_m-Q_m$, a representative of the Kummer class of $P$. Its restriction to the absolute group of $F_m=\mathbf Q(E[p^m])$ surjects onto $T_m$. Indeed the residual Kummer class of a point nonzero modulo $p$ in the rational Mordell–Weil lattice remains nonzero by the central scalar lemma on $\operatorname{Gal}(F_m/\mathbf Q)$. Its residual translation image is all of $E[p]$ by irreducibility, and Nakayama gives $T_m$. The full torsion image is $\operatorname{GL}_2(R_m)$ for the considered $p$. The joint affine image is the full semidirect product. The orbit of a point in the fiber has size $p^{2m}$, and its stabilizer has zero translation in the chosen coordinates. This proves the claimed field degree and independence up to conjugacy of the branch. The proof also applies to any $P'$ nonzero modulo $p$.

Twist the coefficient module itself by the given Kummer cocycle. Put $M_{P,m}=W_m\oplus T_m$ as an abelian group, with action
$$
       g(w,t)=(gw+x_m(g)\odot gt,\,gt),                             \tag{4}
$$
where $\odot$ is the ordinary symmetric product in $\operatorname{Sym}^2$. The cocycle identity for $x_m$ proves directly that (4) is an action. The connecting map of $0\to W_m\to M_{P,m}\to T_m\to0$ on compact-support cohomology is
$$
              \partial_{P,m}:B_m\longrightarrow H^2_c(G_S,W_m).
                                                                         \tag{5}
$$
The twist $x_m$ itself need not be strict. The strict condition applies to the second class being lifted. By (3) every class $y$ in the kernel of (5) has a unique compact lift to $H^1_c(G_S,M_{P,m})$. On $G_{K_m}$ the cocycle $x_m$ vanishes identically, and (4) splits as the displayed direct sum. Restrict and project onto $W_m$ to obtain a linear map
$$
       \Phi_{P,m}:\ker\partial_{P,m}\longrightarrow
                         H^1_{\rm str}(K_m,W_m).                     \tag{6}
$$
A local coboundary in (4) restricts and projects to a local coboundary over $K_m$, including at places where new invariants appear. Outside $S$ everything is unramified. Thus (6) really takes values in the strict group rather than an unrestricted global group. For compatible branches the maps commute with reduction of coefficients followed by restriction to the next field. Changing the representative while retaining the same geometric point requires transporting its splitting in (4); choosing a different point conjugates the field and the map.

## The exact kernel

Inside $H^1(G_S,T_m)$ one has
$$
             \ker\Phi_{P,m}=B_m\cap R_m[x_m].                        \tag{7}
$$
For the forward inclusion let $(z,y)$ be an ordinary cocycle representing the compact lift. Over $F_m$ the entries have law
$$
      z(gh)=z(g)+z(h)+x_m(g)\odot y(h).
$$
For $g,h\in G_{F_m}$ the commutator belongs to the common kernel of the two translation coordinates and its central evaluation is $x_m(g)\odot y(h)-x_m(h)\odot y(g)$. In particular it fixes $K_m$. If (6) vanishes, its evaluation on that commutator must vanish, since $W_m$ is trivial on $G_{F_m}$. For $h\in\ker(x_m|_{G_{F_m}})$ and all $g$ we obtain $x_m(g)\odot y(h)=0$. Surjectivity of $x_m$ implies $y(h)=0$, since multiplication by a basis vector into the degree-two symmetric algebra is injective even over $R_m$. Thus $y|_{G_{F_m}}=f\circ x_m|_{G_{F_m}}$ for an additive endomorphism $f$ of $T_m$. It commutes with $\operatorname{GL}_2(R_m)$ by equivariance. Such endomorphisms are the scalars, as is seen by commuting with the two elementary unipotents. The scalar lemma $H^1(\operatorname{GL}_2(R_m),T_m)=0$ now gives $[y]=c[x_m]$ globally.

Conversely, if $c[x_m]\in B_m$, the column
$$
            \left(\frac c2 x_m(g)\odot x_m(g),\ c x_m(g)\right)     \tag{8}
$$
is a global cocycle in (4) and vanishes on $G_{K_m}$. We check compact liftability. Locally at finite $v\in S$ write $c x_m(g)=(g-1)t'$. If $c\ne0$ in $R_m$, reduction modulo the power of $p$ exactly dividing $c$ and the absence of local invariants show $t'=ct$ for some $t\in T_m$. Thus $c(x_m(g)-(gt-t))=0$. Substitution into (4) proves that (8) is the local coboundary of $(-c(t\odot t)/2,ct)$. The case $c=0$ is immediate. Hence (8) represents a compact lift, unique by (3), and (6) vanishes. This proves (7).

The Kummer exact sequence gives $\operatorname{length}B_m=2m+\operatorname{length}A_m-k_m$. The target of (5) has length $2m$. A multiple in (7) must vanish at $p$, which forces its multiplier to be divisible by $p^{\max(0,m-e_p(P))}$. Indeed the integral Kummer image is saturated in $H^1(\mathbf Q_p,T)$ since the quotient injects into the torsion-free Tate module of the local Weil–Châtelet group. Reduction of integral cohomology modulo $p^m$ injects into cohomology with $T_m$ coefficients. The image of a fixed nontorsion point in the local completion is nonzero since a multiple in the formal neighborhood has nonzero logarithm. Thus the kernel in (7) has length at most $\min\{m,e_p(P)\}$ (in fact equal for the full $B_m$). This proves the first line of (1). Since $k_m\le m$ and $\operatorname{length}A_m\ge rm$, it implies the second.

For the compatibility assertion take the integral strict Selmer lattice $X$ of R2854. It is saturated in $H^1(G_S,T)$, has rank at least $r+1$, and injects modulo every $p^m$ into $B_m$. The kernel of $\partial_P:X\to H^2_c(G_S,\operatorname{Sym}^2T)=\mathbf Z_p^2$ is saturated of rank at least $r-1$ and admits unique integral compact lifts by (3). Restriction and projection as above, now at every $m$, give the asserted parameter lattice and kernel bound. A cyclic subgroup generated by a primitive parameter has order $p^m$ before projection; at most $p^{\min(m,e_p(P))}$ of it lies in its kernel.

## The first layer and the height

Work over $\mathbf F_p$. Write $B=B_1$, $U=\langle P_1,P_2\rangle\subset H^1(G_S,E[p])$ and $d=\dim\Sha[p]$. Then $\dim B\ge1+d$, so for $d\ge2$ it is at least three. For $x\in U$ call its projective direction successful if (6) for this Kummer class has nonzero image. The map (5) is the ordinary-first, compactly-supported-second cup product followed by symmetric multiplication. It depends linearly on $x$. On $B\times B$ it is an alternating bilinear form valued in $H^2_c(G_S,W_1)=\mathbf F_p^2$, equal up to the choice of a unit factor and sign to (7) of R2854. For clarity, the product of two degree-one classes changes sign under interchange and transposition of coefficients; the symmetric product identifies the two coefficient maps. Both classes here have unique compact preimages because the local $T_1$ invariants at the finite members of $S$ vanish. Equivalently use the local primitive calculation of R2854 or polarize the strict lift (8), which gives $\partial_x x=0$ for every strict $x$. Consequently a strict $x$ is successful exactly when it lies on a two-dimensional subspace on which both scalar alternating forms vanish. This equivalence uses the exact kernel (7). An $x$ outside $B$ is always successful because (5) has target dimension two while $B$ has dimension at least three and (7) is zero.

If $U\not\subset B$, at least one fixed generator is outside $B$. If $U\subset B$ and $\dim B\ge4$, the common orthogonal of any $x\in U$ has dimension at least $\dim B-2\ge2$ and contains $x$, so every direction is successful. It remains to consider $U\subset B$ and $\dim B=3$. Write $\Omega:\bigwedge^2 B\to\mathbf F_p^2$ for the two forms. If $\operatorname{rank}\Omega\le1$, every direction succeeds by the same orthogonal argument. If its rank is two, its kernel is a line of decomposable bivectors, defining a unique plane $D_0\subset B$ on which both forms vanish. The successful directions in $U$ are **exactly** the lines in $D_0\cap U$: all $p+1$ directions when $D_0=U$, and one direction otherwise. In particular there is always at least one. This is the only case in which both fixed basis directions could fail.

For any successful residual line in $U$ the pairs of integer coefficients reducing into that line form a lattice in $\mathbf Z^2$ of index $p$. The elementary box argument gives a nonzero vector in this lattice of sup norm at most $\lceil\sqrt p\rceil$: take differences of two of the $(\lceil\sqrt p\rceil+1)^2$ box vectors in the same coset. At large $p$ its reduction cannot vanish. Its rational point $P'=aP_1+bP_2$ is nonzero modulo $p$. The affine orbit argument proves $[\mathbf Q(R):\mathbf Q]=p^2$ and (6) gives nonzero strict cohomology there. The fixed quadratic height form on $P_1,P_2$ gives $\widehat h(P')\ll_Ep$ and $\widehat h(R)=\widehat h(P')/p^2$. For a fixed generator the sharper bound is immediate. Multiplying a residual direction by a unit and adding $p$ times a rational point do not change the conjugacy class of the one-point field: the corresponding linear map on the division fibers is rational and bijective, with rational inverse on those fibers by Bézout.

The CM construction R1543 gives a strict class over a fixed point field for an inert prime and a one-dimensional CM-square character. Its obstruction space has one coefficient rather than two. Here the coefficient is the irreducible non-CM symmetric square, the base field is $\mathbf Q$, all sufficiently large primes are covered, and the height and projective-direction assertion (2) removes the potential first-layer kernel loss by varying the rational point only in the three-dimensional case. These are lower bounds on specified actual strict groups. The base vanishing (3) alone does not bound these groups over the nonnormal point fields.

- [R1543, the CM one-point theorem](../notes/2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md).
- [R2826, finite strict marks](../notes/2026-12-13-arbitrary-splitting-intervals-for-the-complete-usual-group-in-a-pure-torsion-field-at-additive-extra-depth.md).
- [R2854, the compact obstruction and its alternating forms](../notes/2026-12-13-the-entire-exterior-commutator-of-strict-usual-marks-and-simultaneously-unobstructed-symmetric-square-planes.md).
- Tom Weston, *Unobstructed modular deformation problems*, proof of Theorem 5.5. https://arxiv.org/pdf/math/0212091
