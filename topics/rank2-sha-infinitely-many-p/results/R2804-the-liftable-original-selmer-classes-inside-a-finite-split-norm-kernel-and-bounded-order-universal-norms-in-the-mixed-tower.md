# R2804 — The liftable original Selmer classes inside a finite split norm kernel and bounded-order universal norms in the mixed tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-liftable-original-selmer-classes-inside-a-finite-split-norm-kernel-and-bounded-order-universal-norms-in-the-mixed-tower.md)。以下保留全部证明正文。

# The liftable original Selmer classes inside a finite split norm kernel and bounded-order universal norms in the mixed tower

Let $A:y^2=x^3+225$ and use the [mixed ring class tower](../notes/2026-12-12-one-infinite-mixed-ring-class-tower-with-exact-rational-point-stability-injective-weil-chatelet-restriction-and-unchanged-divisible-primary-groups.md) with the [new-characteristic local conditions](../notes/2026-12-12-the-entire-new-characteristic-selmer-group-descends-to-one-coordinate-at-every-stage-of-a-growing-mixed-ring-class-tower.md). Write $k$ for the real subfield of a single dihedral coordinate of degree $p$ over $\mathbf Q$, with $p>5$ and good split conductor $s$. Put
$$
 S=\operatorname{Res}_{k/\mathbf Q}A,\qquad H=\ker(N:S\to A),\qquad
 H'=S/A_{\rm diag},\qquad q:H\longrightarrow H'.
$$
The kernel $H$ is connected, since over an algebraic closure the sum of $p$ copies has a section and kernel $A^{p-1}$. Write
$$
 D=\Sha(A/\mathbf Q)[p^\infty],\quad B=\Sha(A/k)[p^\infty],\quad
 C=\Sha(H/\mathbf Q)[p^\infty],\quad C'=\Sha(H'/\mathbf Q)[p^\infty],
 \qquad V=B/\operatorname{res}D .
$$
Both abelian varieties $H,H'$ have rank zero and finite full usual Tate–Shafarevich group, by the analytic rank-zero theorem on the primitive real factor of this coordinate. We give a canonical filtration of the actual finite group $C[q]=\ker(q_*:C\to C')$ by the two rational points, the infinitely liftable residual classes, and all residual classes. The finite dual quotient gives the original Cassels–Tate pairing. Over the entire tower, every usual class has a bounded-order coherent family of norm preimages.

## A global Kummer identification

The stability theorem gives $A(k)=A(\mathbf Q)$ and injectivity of $H^1(\mathbf Q,A)\to H^1(k,A)$. Consequently $H(\mathbf Q)=A(\mathbf Q)[p]=0$. The diagonal has image all of $S(\mathbf Q)$ and its map on global $H^1$ is injective, so $H'(\mathbf Q)=0$ as well. Over the algebraic closure $\ker q$ is the diagonal $A[p]$. The long exact sequence for $q$ now identifies $H^1(\mathbf Q,A[p])$ **injectively** with the global $q$-kernel on $H^1(\mathbf Q,H)$. Write $\iota$ for this map.

The norm onto $A(\mathbf Q_v)$ is surjective at every place. Its cokernel is killed by $p$ by taking diagonal points. At the ramified good $s\ne p$, regularity gives $A(\mathbf F_s)[p]=0$, so $A(\mathbf Q_s)$ is $p$-divisible. At all unramified good places the norm from an unramified local factor is onto, by the connected finite-field norm on reduction and the residue traces on the successive formal quotients, including in residue characteristic $p$. Above $2,3,5$ the angular coordinate splits over $K=\mathbf Q(\sqrt{-3})$ because the corresponding inert or ramified rational prime class has order at most two. Thus its dihedral decomposition group acts on the $p$ real embeddings either trivially or by a reflection. In either case there is a degree-one factor. Infinity also has a real factor. This proves the assertion everywhere. Local Tate duality then gives injectivity of local restriction on the $p$-primary Weil–Châtelet groups (with the product over the local factors of $k$).

For a local point $P$, the image under $\iota$ of its $p$-Kummer class is the boundary $\partial_N P$ for $0\to H\to S\to A\to0$. Indeed if $pR=P$, then the diagonal of $R$ is a norm lift of $P$ giving precisely the diagonal Kummer cocycle. All these local boundaries vanish. Conversely, for $u\in H^1(\mathbf Q,A[p])$ write $x\in H^1(\mathbf Q,A)[p]$ for its image. The inclusion $\alpha:H\to S$ sends $\iota u$ to $\operatorname{res}x$ by Shapiro. If $\iota u$ is everywhere locally trivial, local restriction injectivity implies that $x$ is everywhere locally trivial. This is precisely the criterion for $u$ to be in the usual residual Selmer group. Therefore
$$
             \iota:\operatorname{Sel}_p(A/\mathbf Q)
                         \ \xrightarrow{\sim}\ C[q].                       \tag{1}
$$
It sends rational Kummer points to their norm boundaries. These give a two-dimensional subspace $\partial_N(A(\mathbf Q)/p)$, since the actual global norm is $pA(\mathbf Q)$.

## The finite filtration and its two dual quotients

Write $\beta:S\to H'$ for projection. Then $\beta_*:B\to C'$ has kernel $\operatorname{res}D$: a global preimage for an element of the kernel must be locally trivial by the same local restriction injectivity. A preimage can be taken $p$-primary by projecting to its primary part. This embeds $V$ in $C'$. By functoriality of the Cassels–Tate pairing for the dual maps $\alpha,\beta$,
$$
                V^\perp=\alpha_*^{-1}(B_{\rm div})\subset C .
$$
Here $H'=H^\vee$, by dualizing the norm exact sequence with the product principal polarization on $S$. The left and right kernels of the pairing for $S$ are its divisible subgroup. The resulting pairing on $C\times C'$ is perfect since these groups are finite. These properties are given in [Poonen–Stoll, §3](https://math.mit.edu/~poonen/papers/sha.pdf) and [Milne, Arithmetic Duality Theorems, I §6](https://www.jmilne.org/math/Books/ADTnot.pdf).

Restriction identifies $D_{\rm div}$ with $B_{\rm div}$ by the stability theorem. For $z\in V^\perp$, $\beta_*\alpha_*z=0$, so $z\in C[q]$. Under (1), $\alpha_*\iota u=\operatorname{res}x$ and $\operatorname{res}^{-1}B_{\rm div}=D_{\rm div}$. Thus $V^\perp$ corresponds exactly to the inverse image of $D_{\rm div}[p]$ under $\operatorname{Sel}_p(A/\mathbf Q)\to D[p]$. This is the image of reduction of the compact Selmer group $\varprojlim_n\operatorname{Sel}_{p^n}(A/\mathbf Q)$: the Kummer sequences have surjective transitions on $A(\mathbf Q)/p^n$, giving surjectivity onto $T_pD$, and the first coordinates of $T_pD$ are precisely $D_{\rm div}[p]$. The rational Kummer classes themselves lift. In particular
$$
\begin{split}
 0&\longrightarrow A(\mathbf Q)/p\ \xrightarrow{\partial_N}\ V^\perp
                      \longrightarrow D_{\rm div}[p]\longrightarrow0,\\
 C[q]/V^\perp&\simeq D[p]/D_{\rm div}[p],\\
             [C':V]&=p^{\,2+\operatorname{corank}_{\mathbf Z_p}D}.
\end{split}                                                               \tag{2}
$$
This gives a finite-group criterion for the finiteness of $D$: its index is exactly $p^2$ if and only if $D$ is finite, allowing arbitrary finite reduced primary classes.

Furthermore $q_*C\subset V$ and under the natural identifications the induced pairing
$$
  C[q]/V^\perp\quad\times\quad V/q_*C
            \quad=\quad
 (D[p]/D_{\rm div}[p])\quad\times\quad(D/pD)                             \tag{3}
$$
is the original Cassels–Tate pairing on those two quotients. Here the equality denotes identification of pairings, and the isomorphism on the right factor is **corestriction**. To prove it first observe that in the finite groups $q=q^\vee$ under the dual identifications, since $q=\alpha^\vee\alpha$. It follows that $q_*C$ is exactly the annihilator of $C[q]$ in $C'$. Pairing the class of $\iota u$ with $\beta_*b$ now gives, by adjunction twice,
$$
          \langle\iota u,\beta_*b\rangle_H
         =\langle\operatorname{res}x,b\rangle_S
         =\langle x,\operatorname{cor}b\rangle_A .                       \tag{4}
$$
Changing $b$ by a restricted class changes its corestriction by $pD$. On the finite reduced group $D/D_{\rm div}$, its $p$-torsion pairs perfectly with its quotient by $p$. Every order-$p$ reduced class can be lifted to $D[p]$ by divisibility of $D_{\rm div}$. Thus (4) and perfectness on the left quotients of (3) make corestriction into $D/pD$ injective on the right quotient and show that its image has the full order of $D/pD$. This proves (3).

The [earlier prime-degree finite-index test](../notes/2026-12-10-the-exact-usual-corank-from-two-finite-groups-in-the-prime-degree-dihedral-extension.md) has a rank-one new factor and a nonzero rational local norm row. The present split rank-zero factor has surjective norms at every place, no rational point on $H'$ and injective global restriction. These facts are what provide the whole residual identification (1) and its three subspaces.

## Bounded-order universal norms and the sharp extra digit

In the same mixed tower let $F\subset F'$ be any nested finite real layers, including $F=\mathbf Q$. Restriction on usual groups is injective, with finite total cokernel, and identifies the maximal divisible subgroups. Indeed over $K$ the relative Weil–Châtelet restriction is injective by inflation–restriction: the full point group is constant and its torsion is killed by six, while every relative degree is prime to six. Descend to real layers by quadratic restriction and the odd real relative degree. The finite-cokernel assertion follows from the corresponding assertion from the bottom field, as does the equality on divisible subgroups. The same proof applies to the layers over $K$.

For every prime $\ell$, restriction induces an injection on the **finite reduced** $\ell$-primary groups. Dualizing by Cassels–Tate gives a surjection on reduced groups by corestriction. On the divisible groups the composite $\operatorname{cor}\operatorname{res}=[F':F]$ is surjective. Consequently
$$
             \operatorname{cor}:\Sha(A/F')\twoheadrightarrow\Sha(A/F)       \tag{5}
$$
holds on the entire usual group, prime by prime, throughout either tower. This applies to the coordinate of degree $\ell$ as well.

Every $x\in\Sha(A/\mathbf Q)$ admits a norm-compatible family over all finite real layers with **uniformly bounded orders**, and likewise starting over $K$. For a class of $\ell$-power order use the cofinal chain adding coordinates in their chosen order. At every step of degree $p_i\ne\ell$ take restriction multiplied by the inverse of $p_i$ modulo the current order; this preserves that order. At the unique possible step $p_i=\ell$ take an $\ell$-primary preimage by (5), of some finite order. Continue as before. Norms from the cofinal chain give compatible classes on every finite subfield. A finite sum treats an arbitrary $x$. In contrast, on points $A(F')=A(F)$ in either tower. Every free point which is a norm from all levels would be divisible by the product of arbitrarily many distinct primes in the fixed Mordell–Weil lattice. Thus exactly the torsion points are universal point norms, since their orders divide six.

The cost for coherently divisible classes is sharp at a coordinate of degree $p$. Under restriction $T_pD\simeq T_p B$, corestriction on these two lattices is multiplication by $p$. On individual classes, let $p^e$ kill $B/B_{\rm div}$. For every $b>e$ and every $x\in D_{\rm div}$ of order $p^b$, the least order of a $p$-primary norm preimage in $B$ is $p^{b+1}$. Such a preimage exists by restricting a divisible lift of $x$ through multiplication by $p$ on $D_{\rm div}$. For the lower bound, split off the divisible summand abstractly from $B$. An element of order at most $p^b$ has divisible component of order at most $p^b$, whose norm has order at most $p^{b-1}$. Its complementary finite component has norm of order at most $p^e$. Their sum cannot have order $p^b$. All further prime-to-$p$ steps preserve the achieved order. These conclusions fix the norm cost of any possible original divisible classes, while the index in (2) remains to be bounded for infinitely many distinct $p$.
