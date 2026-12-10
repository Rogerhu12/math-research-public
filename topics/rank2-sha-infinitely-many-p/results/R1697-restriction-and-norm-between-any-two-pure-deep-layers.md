# R1697 — Restriction and norm between any two pure deep layers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-every-kernel-of-restriction-between-two-pure-deep-layers-comes-from-the-original-cyclic-subgroup.md)。以下保留全部证明正文。

# Every kernel of restriction between two pure deep layers comes from the original cyclic subgroup

For $E:y^2=x^3+225$ over $F=\mathbf Q(\sqrt{-11})$, let $B_a/F$ be a pure deep anticyclotomic extension of degree $p^a$, with the independent $n=d-2$ local rows and nonzero first obstruction of [the free norm-kernel computation](../notes/2026-12-10-a-free-selmer-lattice-and-a-perfect-finite-plane-in-the-pure-deep-tower.md). Let $B_j$ be its unique subextension of degree $p^j$, with $1\le j\le a$. We use the pure-deep conclusions at each such layer. In the compatible construction these have the same residual rows and the same nonzero residual first obstruction: a top generator at a conductor maps to a generator in each lower cyclic quotient, and its slope in the first-order coefficient is the same modulo $p$. The strict and switched kernels below are the actual ones at each precision. Use the same reflection $c$ at every layer.

Write $C_j$ for the usual primary Tate–Shafarevich group over $B_j$ modulo its maximal divisible subgroup, and write $C_F$ for the corresponding group at the base. Write $i_j:C_F\to C_j$ for restriction. The positive strict $A_j$-plane and its selected free line are $\Pi_j$ and $L_j$, where $A_j=\mathbf Z/p^j$. Their images in $C_F$ are $P_j$ and $K_j$ respectively. The group $K_j$ is cyclic, say of order $p^{\ell_j}$. By [the arbitrary-plane reduced calculation](../notes/2026-12-10-the-reduced-primary-groups-and-the-cyclic-difference-for-an-arbitrary-free-original-selmer-plane.md),
$$
 \begin{gathered}
 \ker i_j=K_j,\qquad z^2 C_j=0,\qquad p^j z C_j=0,\qquad
 i_j\operatorname{Norm}_{B_j/F}=p^j\quad\text{on }C_j,\\
 C_j^-\simeq A_j^{\,n},\qquad
 \#C_j^+=p^{jh}\#C_F/p^{2\ell_j},
 \end{gathered}                                                       \tag{1}
$$
where $h=\dim_{\mathbf F_p}C_F[p]$ and $z$ is a compatible cyclic generator minus one. Every one of the $h$ positive elementary divisors has length at least $j$.

For $1\le t<a$ let $r_{a/t}:C_t\to C_a$ and $n_{a/t}:C_a\to C_t$ be restriction and corestriction. Then
$$
 \begin{split}
 \ker r_{a/t}&=i_t(K_a)=i_t(K_a)^+
                  \simeq K_a/K_t,\qquad K_t=p^{a-t}K_a,\\
 n_{a/t} C_a&=(i_t K_a)^\perp,\qquad
 r_{a/t} n_{a/t}=p^{a-t}\quad\text{on }C_a .
 \end{split}                                                         \tag{2}
$$
Orthogonality here is in the original perfect pairing on the reduced group at $B_t$. In particular restriction is injective on the entire negative side, and the norm is surjective there. Every reduced class over $B_t$ which becomes divisible upstairs is the restriction of a class already defined over $F$. The finite kernel has order $p^{\min(a-t,\ell_a)}$. The positive image of the norm has the same index in the lower positive group, and contains the full kernel of restriction. More precisely,
$$
 r_{a/t} C_t^+ /p^{a-t} C_a^+
      \simeq (i_t K_a)^\vee                                          \tag{3}
$$
by the pairing. Consequently the possible discrepancy between restriction and multiplication by the relative degree consists of just one cyclic factor.

## Compatibility of the actual lines

Realize $H_j$ as the full norm kernel of $\operatorname{Res}_{B_j/F}E$. Repeating a tuple over all lifts of its embeddings maps $H_t$ into $H_a$, since its sum stays zero. On diagonal copies of the base curve this sends $i_t(x)$ to $i_a(x)$ on full cohomology. The base restriction on full Selmer groups is injective since $E(B_a)[p^\infty]=0$. The map $H_t\to H_a$ sends divisible Selmer classes into divisible ones. Hence a common base class from $\Pi_t$ still belongs to $\Pi_a$, and a class in $L_t$ still belongs to $L_a$. In the base full Selmer group the two containments give
$$
 \Pi_t=\Pi_a[p^t]=p^{a-t}\Pi_a,\qquad
 L_t=L_a[p^t]=p^{a-t}L_a.                                            \tag{4}
$$
Indeed the left side already has the entire order of the indicated subgroup, in both cases. Projection to $C_F$ gives $K_t=p^{a-t}K_a$ and also $P_t=p^{a-t}P_a$. Uniqueness of the subgroup in the cyclic $L_a$ is being used before passing to the finite quotient.

On $C_a$, $(1+z)^{p^t}=1+p^t z$ by (1). Summing the successive powers up to the relative degree gives the relative norm element
$$
 \sum_{k=0}^{p^{a-t}-1}(1+z)^{p^t k}
   =p^{a-t}+p^t\binom{p^{a-t}}2 z=p^{a-t}.
$$
Here $p$ is odd and $p^a z C_a=0$. This proves the last identity of (2) directly on every pair of layers.

## The radical of the one-step kernel

First take $a=t+1$ and put $A=\ker(r_{t+1/t}\mid C_t^+)$. On either sign the norm image is the annihilator of the restriction kernel, by functoriality of the Cassels–Tate pairing and perfectness on the reduced groups. In the negative sign $p C_{t+1}^-$ already has the full order of $C_t^-$. Since restriction composed with norm gives this image, restriction there must be injective.

On the positive sign write $\operatorname{rad} A=A\cap A^\perp$. The order of the norm image is $\#C_t^+/\#A$. The image under restriction of this norm image is $p C_{t+1}^+$, and its kernel under restriction is precisely $\operatorname{rad} A$. Taking orders and using (1) gives
$$
 \#A\ \#\operatorname{rad} A
   =\frac{\#C_t^+}{\#(p C_{t+1}^+)}
   =p^{2(\ell_{t+1}-\ell_t)}.                                       \tag{5}
$$
The second equality uses that the positive group at level $t+1$ has exactly $h$ nonzero factors, all of length at least $t+1$.

The evident subgroup $i_t(K_{t+1})\subset A$ already has order $p^{\ell_{t+1}-\ell_t}$. It belongs to the radical. In fact, if $y\in A$, then $p y=0$ by norm after restriction. As $t\ge1$,
$$
          i_t\operatorname{Norm}_{B_t/F}y=p^t y=0 .
$$
Thus $\operatorname{Norm}_{B_t/F}y\in K_t$. For $x\in K_{t+1}$ functoriality gives
$$
     \langle i_t x,y\rangle_{B_t}
         =\langle x,\operatorname{Norm}_{B_t/F}y\rangle_F=0,
$$
since $K_t\subset K_{t+1}$ and the original alternating pairing vanishes on a cyclic subgroup. The subgroup just found accounts for both factors on the left of (5). Hence $A=\operatorname{rad} A=i_t(K_{t+1})$.

For an arbitrary difference of levels use the one-step result inductively. If $y\in C_t$ dies in $C_a$, then its image at $B_{t+1}$ belongs to $i_{t+1}(K_a)$. Subtract $i_t(x)$ for a corresponding $x\in K_a$. What remains dies at level $t+1$ and hence belongs to $i_t(K_{t+1})\subset i_t(K_a)$. The reverse inclusion follows from $\ker i_a=K_a$. This proves (2). The subgroup $i_t(K_a)$ is cyclic and isotropic, so that the norm contains it. Divide $C_t^+$ by this subgroup under restriction, and use $r_{a/t} n_{a/t}=p^{a-t}$; the resulting quotient in (3) is exactly $C_t^+/(i_t K_a)^\perp$.

Let $p^e$ be the exponent of $C_F$. When $a-t\ge e$, equations (4) force $K_t=P_t=0$ in every such compatible lower subfield, so $z C_t=0$ there. The restriction from this lower level to the top can still kill $i_t(K_a)$. This distinguishes the behavior of a lower layer admitting a specified deeper extension from that of an arbitrary field prescribed only at the lower precision.
