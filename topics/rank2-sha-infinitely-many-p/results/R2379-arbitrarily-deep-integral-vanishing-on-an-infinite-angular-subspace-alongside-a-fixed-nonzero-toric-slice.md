# R2379 — Arbitrarily deep integral vanishing on an infinite angular subspace alongside a fixed nonzero toric slice

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-arbitrarily-deep-integral-vanishing-on-an-infinite-angular-subspace-alongside-a-fixed-nonzero-toric-slice.md)。以下保留全部证明正文。

# Arbitrarily deep integral vanishing on an infinite angular subspace alongside a fixed nonzero toric slice

Let $r$ be any sufficiently large original prime in [the toric cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md). Fix any positive integer $m$. Use the genuine elementary ring class tower $W$ with [integral Selmer corestriction to precision $m$](../notes/2026-12-12-integral-corestriction-lifts-of-the-full-elliptic-selmer-group-to-every-prescribed-finite-precision-in-a-ring-class-tower.md), with its disjoint nonzero character $v$ of minimal augmentation order $\kappa<r-1$. Here $W$ is the $\mathbf F_r$-space of finite characters of the tower. Write $R_0=\operatorname{rank}E(\mathbf Q)\ge2$ and
$$
       b=\log_r|\operatorname{Sel}_{r^m}(E/\mathbf Q)|,\qquad
       e=r-1,\qquad \pi=\zeta_r-1.
$$
For a nonzero direction $z$, take the **primitive actual support** of $z$ and let $A_z(\zeta_r)$ be its integral toric class sum evaluated at its character, in the normalization of [the multi-prime criterion](../notes/2026-12-12-the-coherent-quadratic-toric-form-on-all-regular-split-auxiliaries-and-its-exact-two-prime-test-for-the-original-selmer-group.md). Put $d(z)=v_\pi A_z(\zeta_r)$ with $d(z)=+\infty$ at zero values. Then
$$
 \begin{split}
      d(w)&\ \ge\ e b+R_0 &&(0\ne w\in W),\\
      d(av+w)&=\kappa &&(a\in\mathbf F_r^\times,\ w\in W).
 \end{split}                                                     \tag{1}
$$
In particular $b\ge mR_0$. Every integer fiber coefficient in the genuine cyclic sum for $w$ is divisible by $r^b$. Even the residual $\pi^{R_0}$ beyond $r^b$ in its character value comes from the original rational points. The fixed nonzero slice in (1) belongs to the very same toric construction. The choice of the infinite space $W$ may depend on $m$.

## The finite norm kernel and the entire relative primary group

Fix $w\ne0$ and let $C_w/K$ be the cyclic field it cuts out. Write $G=\langle s\rangle$ for its group, $B_w=\ker(\operatorname{Res}_{C_w/K}E\to E)$, and $P_m(D)=\operatorname{Sel}_{r^m}(E/D)$. If $A_w(\zeta_r)=0$ the claimed character bound already holds. Otherwise all the nontrivial conjugate Rankin values are nonzero, so $B_w(K)$ and its full usual $\Sha$ are finite. The rank-zero CM BSD and period calculation gives
$$
                     \log_r|\Sha(B_w/K)[r^\infty]|=2d(w).       \tag{2}
$$
This equality uses the exact valuation of the characteristic-zero toric period. No bound $d(w)<e$ is required. Indeed the product over the $r-1$ conjugate values is the square of its absolute cyclotomic norm times an $r$-unit after division by the Néron volume. All new primes are regular, the geometric $r$-primary component group at an active prime is $E[r]$ with no Frobenius fixed point, and $C_w/K$ is unramified at $r$ with the augmentation determinant minimal there. Old local factors and the two torsion orders are $r$-units. These are precisely the local checks in the two cited formulas.

Over $K$ the sequence of the cyclic norm gives an exact sequence of finite $r$-primary groups
$$
 0\longrightarrow (E(K)/N E(C_w))[r^\infty]
 \longrightarrow \Sha(B_w/K)[r^\infty]
 \longrightarrow J_w\longrightarrow0,\qquad
 J_w=\ker\bigl(\operatorname{cor}:\Sha(E/C_w)[r^\infty]
                                  \to\Sha(E/K)[r^\infty]\bigr).   \tag{3}
$$
Indeed the local norms are onto at all places: active regular places have good reduction and $r$-divisible local points, others are unramified and the old component groups have order prime to $r$. Thus $H^1(K_u,B_w)\to H^1(K_u,\operatorname{Res}_{C_w/K}E)$ is injective locally. The global norm exact sequence identifies its boundary and lifts every everywhere locally trivial element of the displayed kernel to an everywhere locally trivial class of $B_w$. The point quotient is killed by $r$ and restriction to primary components is exact. The nonvanishing gives $\operatorname{rank}E(C_w)=\operatorname{rank}E(K)$ from the rank-zero norm kernel. Since $E(C_w)[r]=0$, the action of $G$ on $E(C_w)\otimes\mathbf Z_r$ is trivial, by rationalizing the torsion-free lattice. Invariants commute with the flat scalar extension $\mathbf Z\to\mathbf Z_r$, so restriction identifies this lattice with $E(K)\otimes\mathbf Z_r$ and norm acts on it as $r$. Consequently the first term of (3) has order $r^j$ with $j=\operatorname{rank}E(K)=2R_0$.

We can determine the entire kernel to the prescribed precision:
$$
               J_w[r^m]\ \simeq\
     P_m(K)\otimes_{\mathbf Z_r}\mathbf Z_r[\zeta_r]
                       \quad\text{as }\mathbf Z_r[G]\text{-modules}.
                                                                    \tag{4}
$$
In fact put $P=E(K)/r^m E(K)$ inside $P_m(K)$. This is free of rank $j$ over $\mathbf Z/r^m$ and hence injective over this finite principal ideal ring, so choose a splitting $P_m(K)=P\oplus Q$. One can also obtain the splitting by the elementary-divisor theorem. The integral lifting result gives $P_m(C_w)=P_m(K)[G]$ with corestriction augmentation and restriction the group norm vector. The point subgroup at $C_w$ is precisely $N_G P$ in this description, by equality of the point lattices above. The map to $\Sha(E/K)[r^m]\simeq Q$ kills the full point block and is augmentation on $Q[G]$. Hence the relative kernel is the direct sum of $P[G]/N_G P$ and the augmentation kernel on $Q[G]$. The first quotient lattice is cyclotomic; the second is the augmentation lattice, integrally isomorphic to the cyclotomic lattice by $s-1$. All these abelian lattice sequences split over $\mathbf Z_r$, so tensoring with $P$ or $Q$ gives exactly the asserted quotient and kernel. This proves (4) and gives $\log_r|J_w[r^m]|=e\log_r|P_m(K)|$.

Restriction and the two quadratic eigenspaces identify $P_m(K)$ with two copies of $P_m(\mathbf Q)$ as finite abelian groups, since the CM isogeny $\sqrt{-3}$ interchanges the eigenspaces and is a unit at $r$. Combining (2), (3) and (4) gives the more precise identity
$$
 2d(w)=2R_0+2e b+\log_r|J_w/J_w[r^m]|.                         \tag{5}
$$
The first inequality in (1) follows; the remaining term in (5) is even. The second line of (1) follows from the flat mixed slice of the tower. Thus arbitrarily large prescribed precision in the unshifted $W$ directions coexists with the original low-order mixed-character values.

## Exact integral precision in every multivariate augmentation coefficient

Let $U\subset W$ have dimension $n\ge1$. Take the union $S$ of the supports of a basis, evaluate the joint true class sum at common conductor $\prod_{q\in S}q$ and push it onto $G_U=\operatorname{Gal}(D_U/K)$. Denote this group-ring element by $\Theta_U$. For every nontrivial character of $G_U$ its evaluation is divisible by $\pi^{e b+R_0}$. Indeed at its primitive support this is (1). Restoring any omitted prime multiplies the value by its integral horizontal-neighbor trace factor $a_q-\chi(\mathfrak q)-\chi(\mathfrak q)^{-1}$; primitive support remains nonempty throughout. The trivial evaluation is zero by the trivial central Rankin period. Choose generators $g_i$ of $G_U$ and write the unique expansion in the integral group ring
$$
   \Theta_U=\sum_{0\le\alpha_i<r} c_\alpha\prod_{i=1}^n(g_i-1)^{\alpha_i}.
$$
Then its individual integral coefficients satisfy
$$
            e\,v_r(c_\alpha)+|\alpha|\ \ge\ e b+R_0.              \tag{6}
$$
Here $c_\alpha$ are the actual binomial moments of the fiber sums in the representatives $0,\ldots,r-1$.

To see (6), for any element in this basis define $L=\min_\alpha(e v_r(c_\alpha)+|\alpha|)$. If the element is nonzero, its evaluation at $(\zeta_r^{x_1},\ldots,\zeta_r^{x_n})$ has $\pi$-valuation at least $L$. Divide by $\pi^L$ and reduce. Since $(\zeta_r^x-1)/\pi$ reduces to $x$ and $r/\pi^e$ is a unit, this gives the polynomial with monomials $x^\alpha$ on the minimizing indices, each with a nonzero coefficient. It is a nonzero function on $\mathbf F_r^n$ by individual degree less than $r$ in every variable. Thus the actual minimum of the valuations over **all** the directions is exactly $L$. The zero group-ring element also satisfies (6). Apply this to the joint class sum to obtain (6) simultaneously in all degrees.

For the coefficients in the original group basis this gives divisibility by $r^{\max(0,b-n+\lceil R_0/e\rceil)}$, since $|\alpha|\le ne$. In particular the one-dimensional primitive fiber sums themselves are all divisible by $r^b$. Formula (6) retains the higher precision for every lower-degree moment. None of these bounds supplies a uniform upper estimate for $d(w)$ as $m$ varies and the primitive conductors change.
