# R1639 — All original residual classes on a pencil of elementary finite Sha groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-whole-pencil-of-elementary-finite-sha-groups-realizing-the-original-p-torsion-with-no-rank-correction.md)。以下保留全部证明正文。

# A whole pencil of elementary finite Sha groups realizing the original p-torsion without rank correction

**Proved.** For the fixed $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and **every sufficiently large** $p$ there are two different inert primes $\ell_1,\ell_2$, each $-1\bmod p$, with the following properties. Write $D_i/K$ for the degree-$p$ ring class extensions of conductors $\ell_i$, and let $D/K$ be **any** degree-$p$ subextension of $D_1D_2/K$ other than these two axes. All $p-1$ mixed choices work at once. With $k$ the reflection subfield of $D$, set
$$
 S_k=\operatorname{Res}_{k/\mathbf Q}E,\quad H=\ker\operatorname{Tr},
 \quad H'=S_k/E,\quad
 T=\Sha(E/\mathbf Q)[p^\infty],\quad B=\Sha(E/k)[p^\infty],
 \quad C=\Sha(H'/\mathbf Q)[p^\infty].
$$
Then
$$
\begin{gathered}
 H(\mathbf Q)\otimes\mathbf Z_p=H'(\mathbf Q)\otimes\mathbf Z_p=0,
 \qquad E(k)\otimes\mathbf Z_p=E(\mathbf Q)\otimes\mathbf Z_p,\\
 \lambda C=0,\qquad
 \Sha(H/\mathbf Q)[p^\infty]\simeq T[p]\simeq C,
 \qquad 0\longrightarrow B/\operatorname{res}T
        \longrightarrow C
        \longrightarrow (T_{\rm div}[p])^\ast\longrightarrow0.       \tag{1}
\end{gathered}
$$
Here $\ast$ denotes the finite dual, the middle arrow out of $C$ uses the Cassels–Tate pairing, and the two outer isomorphisms of elementary groups use the residual diagonal and the uniformizer identification, up to units.

Restriction on $T$ is injective, trace $B\to T$ is onto and
$$
 \operatorname{res}T=p B,\qquad B[p]=\operatorname{res}T[p],
 \qquad B/\operatorname{res}T\xrightarrow[\;\operatorname{Tr}\;]{\sim}T/pT.
                                                                    \tag{2}
$$
In particular the entire original primary is finite exactly when the finite relative image equals $C$, with no parity ambiguity. The same pair $\ell_1,\ell_2$ can be used for **any given finite list** of sufficiently large study primes at once.

## Two independent rows and the mixed Bockstein

Write $S=\operatorname{Sel}_p(E/\mathbf Q)$, $W=E(\mathbf Q)/p$. Choose $L_1,L_2$ on $S$ restricting to a basis of $W^\vee$. The common kernel
$$
                   U=\ker L_1\cap\ker L_2
$$
maps isomorphically to $T[p]$ and has even dimension by parity. Choose a nondegenerate alternating form on $U$, including the empty form in dimension zero. Extend it arbitrarily as an alternating form on $\ker L_1$ and use the zero form on $\ker L_2$. Use [R1635](../notes/2026-12-10-prescribing-the-entire-first-bockstein-on-the-strict-selmer-hyperplane-of-the-actual-cm-quotient.md) twice, with the **same** governing cochains and exceptional places, to choose distinct $\ell_1,\ell_2$. Write $\chi_i$ for the corresponding additive degree-$p$ characters. Both ramified primes have nonzero rows on $W$. At $\ell_i$, $\chi_j$ for $j\ne i$ is trivial over $K$, since $(\ell_i)$ is a rational principal ideal prime to $\ell_j$.

For $\chi=a\chi_1+b\chi_2$, $ab\ne0$, the isogeny calculation is unchanged: it is the permutation lattice on $p$ embeddings, with the same reflection and the same $J(\sigma-\sigma^{-1})$. At each $\ell_i$ its inertia maps onto the order-$p$ group. The uniformizer condition is transverse at both places by the proof of [R1625](../notes/2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md). Indeed at either prime we have the same local cyclic extension as for its pure axis. A global relaxed class has only finite local components there: by reciprocity it pairs to zero against $W$, which fills the direct sum of the two finite lines. Intersecting with the transverse conditions shows that the new residual Selmer group is precisely $U$.

For $x,t\in U$ the chosen cocycles vanish literally at both primes. In formula (2) of R1635 the deformation is linear in $\chi$; at the two ramified places take the zero lifts, at the exceptional places both character restrictions are coboundaries, and elsewhere use unramified lifts. The global obstruction proof there therefore gives
$$
 \sum_{i=1}^2\operatorname{inv}_{\ell_i}
                     (\chi\cup f_{x,t})
       =a\operatorname{inv}_{\ell_1}(\chi_1\cup f_{x,t})
        +b\operatorname{inv}_{\ell_2}(\chi_2\cup f_{x,t}).
$$
The omitted cross terms pair unramified classes. The second displayed term is zero and the first is a nonzero multiple of the chosen nondegenerate form. Thus no nonzero residual class lifts to the second layer. The full Selmer module is killed by $\lambda$: otherwise a torsion element of order at least two in uniformizer length supplies such a lift. The rational Mordell–Weil part is consequently zero on completion, using irreducibility to exclude rational $p$-torsion. This proves the assertions on points and the elementary groups, including the natural identification of $\Sha(H)[p^\infty]$ with the strict kernel in the diagonal.

## No rank correction

Use $\alpha$ for the map to $B$ from $\Sha(H)[p^\infty]$ and $\beta$ for the map from $B$ to $C$. The diagonal restriction is injective on $T$ by vanishing of $H'(\mathbf Q)$ on completion. Under the strict-kernel isomorphism, $\alpha$ is the restriction of $T[p]$, since the inclusion of $H[\lambda]$ in $S_k$ is the diagonal inclusion of $E[p]$. In particular $\alpha$ is injective. The argument of [R1627](../notes/2026-12-10-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md) gives
$$
          \ker\beta=\operatorname{res}T,\qquad
          \ker\operatorname{Tr}=\operatorname{im}\alpha .
$$
The two possible local defects are both killed by $W$: for restriction pair against the full two-dimensional norm quotient by reciprocity; for trace subtract the boundary of one rational point matching both defects. All other local conditions are unchanged. As $B/\operatorname{res}T$ is finite we have $B_{\rm div}=\operatorname{res}T_{\rm div}$. The annihilator of $\beta B$ in the finite dual group $\Sha(H)[p^\infty]$ is therefore exactly $T_{\rm div}[p]$ by the description of $\alpha$. This proves the exact sequence in (1).

Restriction remains injective modulo divisible parts. The adjoint trace is thus onto modulo divisible parts by Cassels–Tate; it contains $pT$, hence is onto. On $B$ one has $[p]=\operatorname{res}\operatorname{Tr}$ because the difference factors through $\beta$ and then through a unit times $\lambda^{p-2}$, as in [the elementary-divisor shift](../notes/2026-12-10-the-exact-shift-of-every-reduced-elementary-divisor-over-the-prescribed-prime-degree-fields.md), and $\lambda C=0$. This proves (2). In particular every cyclic length in $T/T_{\rm div}$ increases by one in $B/B_{\rm div}$, with no new lengths: use $pB=\operatorname{res}T$ and $B/\operatorname{res}T=T/pT$.

## A single pair for many study primes

Use common exceptional places $\Sigma$ for the finite list. For each $p$ let $M_p$ be the field over $L_1$ of R1635 cut out by its linear cocycles and governing cochains. More explicitly use the common quotient recording the action on $L_1$ and the values of all those maps. The cocycle identities and (3) there give a group law on the records, so no extra normal closure is required. Over $L_1$ the linear records are additive and the kernel of those records is additive on the remaining cochains. Thus $\operatorname{Gal}(M_p/L_1)$ is a $p$-group, and so is $\operatorname{Gal}(M_p/L_0)$ by the Kummer construction. Since $L_0/K$ is abelian, the derived subgroup of $\operatorname{Gal}(M_p/K)$ is a $p$-group.

In the Chebotarev construction of R1635 the factor $h$ in $hc$ can be chosen in this derived subgroup. To obtain the linear records first take a scalar $a\ne1$ in the group over $K$, and commute a lift with an element fixing $L_1$ and having the required linear records divided by $a-1$. This gives those records, still fixes $L_1$, and belongs to the derived subgroup. The subsequent corrections in (3)–(4) of that proof are themselves commutators.

The derived subgroup over $K$ of the Galois group of the compositum surjects to each of the derived groups just described. They have pairwise coprime orders, so its image is their product (its order is divisible by each factor order). We may therefore prescribe all the $h$ independently and multiply by a common complex conjugation. Apply Chebotarev twice. This finishes the simultaneous assertion.

The two local rows exhaust the rational lattice, and the new finite groups have the smallest possible length for their residual dimension. Surjectivity onto these groups from the relative primary for infinitely many distinct $p$ remains to be proved.
