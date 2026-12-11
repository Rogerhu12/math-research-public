# R2129 — Across every cyclic order the compatible classes principalized over the cubic angular tower are exactly the point evaluations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-across-every-cyclic-order-the-compatible-classes-principalized-over-the-cubic-angular-tower-are-exactly-the-point-evaluations.md)。以下保留全部证明正文。

# Across every cyclic order the compatible classes principalized over the cubic angular tower are exactly the point evaluations

Fix a sufficiently large inert $p$, $K=\mathbf Q(\sqrt{-3})$, $D=E_1$, $E=E_{225}$, $C=E_{1/225}$, $\mathcal O=\mathcal O_{K,p}$ and $k=K_p$. Put $F_j=K(\vartheta\bmod p^j)$, $F_\infty=\bigcup F_j$, $F'_j=F_j(\sqrt[3]{15})$. Write $\operatorname{Gal}(F_\infty/K)=\Delta\times\Gamma$ with $|\Delta|$ prime to $p$, $\Gamma\simeq\mathbf Z_p$. The fixed field of $\Delta$ is the anticyclotomic $\mathbf Z_p$-extension $K_\infty$: the principal angular character gives the anticyclotomic line (uniqueness by abelian class field theory over $K$). Use the original orientation $T_c=T(\Psi^c(E))$, $T_0=T(\Psi(C))$, $T_0=T_c\vartheta$, and $A_c=T_c\otimes_\mathcal O k/\mathcal O$. On the source use the conjugate coefficient action, so the actual anti-CM map $u$ is linear in these coordinates.

For a compatible original integral class $v\in H^1(K,T_c)$ denote its successive reductions inside $H^1(F_\infty,A_c)[p^m]$ by $v_m$, so $p v_{m+1}=v_m$. Its transferred class $\beta_m(v)$ on $C/F_m$ is the one from the original graph. Over $F'_j$ use the original scaling $C\simeq D$. For every $a\ge m$ and every primitive cyclic subgroup $H\subset D[p^a]$ use the isogeny $q_H:D\to D/H$, defined over $F_a$ by scalar Galois action at this thickness.

**Theorem.** In the oriented rational equivariant Hom space of [the unrestricted Weil–Châtelet comparison](../notes/2026-12-11-all-equivariant-maps-from-the-geometric-brauer-group-to-a-single-weil-chatelet-group.md), consider the condition on a lift $v$ of a Tate vector that for every $m$ some $j\ge a\ge m$ and some such $H$ satisfy
$$
               q_{H*}\operatorname{res}_{F'_j/F_m}\beta_m(v)=0.        \tag{1}
$$
The resulting subspace is exactly the span of the two evaluations at $(-6,3)$ and $(6,21)$. The definition permits different orders, fields and directions at every $m$. Testing a cofinal set of $m$ or clearing a common bounded power of $p$ gives the same rational subspace. The geometric input in (1) is principalization through an actual cyclic elliptic isogeny, realized by the explicit genus-two construction of [the first neighbor calculation](../notes/2026-12-11-two-cyclic-covers-over-the-fixed-cubic-field-and-the-exact-first-elliptic-neighbor-image.md).

If $r=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$ and $c\in\{0,1\}$ is the original capitulating corank over $K_\infty$ from [the anticyclotomic capitulation calculation](../notes/2026-12-11-the-original-tate-shafarevich-classes-that-capitulate-in-the-supersingular-anticyclotomic-tower.md), the span has $k$-dimension $1+c$ inside dimension $1+r$. For every integral vector outside it there exists $d_v$ such that every image in (1) has order at least $p^{m-d_v}$ for all sufficiently large $m$, including after further passage to the entire cubic angular tower.

## The two actual point modules in a common relaxed group

Let $U$ be the $\Delta$-trivial part of the discrete global cohomology of $A_c$ over $F_\infty$, with the original finite conditions away from $p$ and relaxed condition at $p$. Use direct limits of the finite-level structures. Inside $U$ lie the actual divisible-coefficient Kummer groups
$$
 P_E=e_1(E(F_\infty)\otimes\mathbf Q_p/\mathbf Z_p),\qquad
 P_C=e_1u^{-1}(C(F_\infty)\otimes\mathbf Q_p/\mathbf Z_p),\qquad
 P=P_E+P_C.                                                            \tag{2}
$$
Here $e_1$ is the trivial tame projector and the indicated orientations are applied throughout. Over $F_\infty$ the infinite transfer is an actual coefficient identification at every depth. Away from $p$ it preserves the finite conditions on the points, by good reduction and prime-to-$p$ old inertia as in the angular comparison. The identity $gug^{-1}=\vartheta(g)u$ shows that $P_C$ uses the physical tame $\omega$ part of $C$ and that source $\Gamma$-invariants correspond to physical $\Gamma$-eigenvectors with eigencharacter $\vartheta$. The action on the transported point group is the inverse twist.

For a fixed $m$, allowing $a,j$ to increase, (1) is equivalent to $v_m\in P$. Indeed first use the conjugation-fixed line $H_{+,a}$. Embed thickness $m$ into thickness $a$. Formula (2) of the first neighbor calculation says the kernel there is exactly the sum of the two finite Kummer point groups in the two original coordinates. That argument in the cubic eigenspaces applies over every $F_j$ with $j\ge a$. Changing the line gives the same vanishing: the old cubic operator realizes each CM unit on the original class, and the induced isogeny between the neighbors has degree prime to $p$, by formula (5) there. Restriction proves necessity. Conversely, point representatives of two summands of $v_m$ as in (2) have some common denominator $p^a$. Both representatives and their equality descend to one finite level after increasing $j\ge a$. The old inertia of order three eliminates all $p$-torsion invariants on $E,C$ over $F_\infty$, so finite-coefficient cohomology there injects into divisible-coefficient cohomology; the equality thus holds at thickness $a$ and descends in the direct limit. Tame projection preserves the actual point groups. Applying the same old graph criterion gives (1).

## The equality after localization and the identification of the lost line

For a discrete module $B$ put $X_B=B^\vee$, using the unramified trace to interpret $\mathcal O$-duality. Write $T=\gamma-1$, $\Lambda=\mathcal O[[\Gamma]]$, $R=\Lambda_{(T)}$, a DVR of residue field $k$. Inversion of $\Gamma$ under Pontryagin duality preserves the augmentation prime. All localizations below use the original source augmentation.

The finitely generated relaxed dual $X_U$ has $\Lambda$-rank one: the tame projector gives exactly the original relaxed module over $K_\infty$ by restriction-corestriction, and its rank is the signed relaxed control used in the anticyclotomic capitulation calculation. The tame projector on the actual source points likewise returns the points over $K_\infty$ at $p$. Formula (3) of that calculation, with its bounded trace identification and $r_0=2$, gives
$$
                  (X_{P_E})_R\simeq R\oplus k^d,\qquad d=1+c.          \tag{3}
$$
Conjugating the CM scalar action on the original $E$ preserves these assertions.

For the transported group one has $(X_{P_C})_R\simeq R$. Its generic rank is at most one as a quotient of $X_U$. Before the inverse character twist the physical tame part has unbounded point ranks at finite levels: the actual character calculation in [the finite eigenspace formula](../notes/2026-12-11-the-exact-original-primary-length-in-the-moving-eigencharacter-on-one-fixed-curve.md) gives rank one at the growing primitive factors of even angular level $m$, of principal order $p^{m-1}$. Their point groups tensored with $k/\mathcal O$ inject into the full tower point group by restriction on cohomology and vanishing of residual torsion invariants. A finitely generated torsion $\Lambda$-module has bounded rational dimensions of its coinvariants under $\Gamma^{p^j}$, by the structure theorem and the finite degrees of its distinguished factors. The finite point ranks thus force positive generic rank. The inverse character twist is an automorphism of the Iwasawa algebra and preserves that rank. Next the Tate invariants of $P_C$ have rank one: these are precisely the Tate vectors in the kernel $I$ in (4) of the unrestricted comparison, one divisible line up to a finite group. In fact restriction identifies $H^1(K,A_c)$ with the invariants over $F_\infty$ by inflation–restriction and $H^0(F_\infty,A_c)=0$, and the transferred Weil–Châtelet class is zero exactly on the transported point group. Hence $(X_{P_C})_R/T$ has dimension one over $k$. A finite rank-one module over the DVR with this fiber dimension is torsion-free.

Dualizing the actual sum in (2) gives an injection
$$
         (X_P)_R\hookrightarrow (X_{P_E})_R\oplus (X_{P_C})_R
$$
with both projections surjective. As $X_P$ is a quotient of $X_U$, its rank is one. The kernel of the first projection is torsion and embeds into the torsion-free second factor, so it is zero. Under the resulting isomorphism $(X_P)_R\simeq (X_{P_E})_R$ the second projection onto $R$ kills exactly $(X_{P_E})_{R,\mathrm{tors}}$. Taking the duals of the fibers at $T=0$ gives, inside the original rational Tate invariants,
$$
 \begin{split}
 V_p(P^\Gamma)&=V_p(P_E^\Gamma),\\
 V_p(P_C^\Gamma)&=\operatorname{Ann}\big((X_{P_E})_{R,\mathrm{tors}}\big)
                                \quad\text{in the first space}.        \tag{4}
 \end{split}
$$
Here $V_p$ denotes the rational Tate module in the indicated CM orientation. The fiber is obtained by taking $X_B/TX_B$ and tensoring with $k$; localization at $(T)$ and reduction compute this same space. The torsion in (3) is killed by $T$ and embeds in the fiber. The first equality also detects integral membership of a given compatible Tate vector: if a $p^t$ multiple of the vector is in $T_p(P_E^\Gamma)$, its original $m$-th coordinate is $p^t$ times its $(m+t)$-th coordinate and hence already belongs to $P_E^\Gamma$.

The torsion in (3) consists precisely of the bounded trace functionals of the anticyclotomic capitulation calculation. Its common annihilator is $k u_0$, the specialization of the original relaxed Iwasawa generator, by the invariant-line proof there. That result also gives
$$
       V_p(P_E^\Gamma)=(E(K)\otimes_{\mathcal O_K}k)+k u_0.            \tag{5}
$$
Use the same conjugate CM convention here. For $c=0$, $u_0$ is on the strict original point line; for $c=1$, its image generates the unique extra capitulating Weil–Châtelet Tate line. On the other hand (4) identifies precisely this $k u_0$ with the lost line $V_p I$ of the unrestricted comparison. This identifies them as lines of actual original cohomology.

Every oriented Hom is represented rationally by an original $v$ modulo $V_p I$. Conditions (1)–(2) and (4)–(5) show that all the qualifying vectors before quotient are the original points plus that same lost line. This proves independence of the lift and proves the asserted evaluation span after quotient. The $K$-point space in this orientation is the CM span of the two original independent rational points, since $\sqrt{-3}$ interchanges the conjugation eigenspaces and has $p$-unit square. Before quotient the dimension is $1+d=2+c$; afterward it is $1+c$. The unrestricted Hom dimension is $1+r$. Both evaluations descend under complex conjugation; extending scalars and taking fixed vectors gives the corresponding span over $\mathbf Q_p$.

Finally a vector outside (1) has nonzero image $(w_m)$ in $T_p(U/P)$. If $w_{m_0}$ has order $p^b>1$, compatibility gives exact order $p^{m-m_0+b}$ for $w_m$ at all later $m$. Every $p^t$ annihilating one of the neighbor classes in (1) annihilates $w_m$ by the necessity in (2). Any annihilation over the whole tower descends to a finite level by finite presentation. This proves the uniform lower bound, allows cofinal tests and bounded denominators, and leaves open whether all equivariant Hom have a witness of type (1) at infinitely many distinct primes.
