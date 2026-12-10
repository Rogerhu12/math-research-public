# R1640 — All prescribed depths of the mixed pencil

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-unbounded-length-lifts-of-the-elementary-sha-pencil-and-every-shift-of-the-original-primary.md)。以下保留全部证明正文。

# Unbounded length lifts of the elementary Sha pencil and all shifts of the original primary

**Proved.** Take a finite set of sufficiently large study primes $p$ with arbitrary depths $a_p\ge1$. There is a single pair of distinct inert primes $\ell_1,\ell_2$ working simultaneously as follows, for $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$.

For a selected $p$ put $a=a_p$. At each conductor $\ell_i$ take the cyclic order-$p^a$ ring class quotient over $K$. Use any linear combination of their two additive characters with **both coefficients units** modulo $p^a$. In the resulting dihedral extension take compatible reflection subfields $k_j/\mathbf Q$ of degree $p^j$ for $0\le j\le a$. Put $B_j=\Sha(E/k_j)[p^\infty]$ and write
$$
       B_0/(B_0)_{\rm div}\simeq\bigoplus_i\mathbf Z/p^{b_i},
                    \qquad b_i>0 .
$$
Then for every level
$$
\begin{aligned}
 E(k_j)\otimes\mathbf Z_p&=E(\mathbf Q)\otimes\mathbf Z_p,\\
 \operatorname{res}B_0&=p^jB_j,\qquad
 B_j[p]=\operatorname{res}(B_0[p]),\\
 B_j/(B_j)_{\rm div}&\simeq\bigoplus_i\mathbf Z/p^{b_i+j}.
\end{aligned}                                                        \tag{1}
$$
Restriction is injective at every step, trace is onto, and the divisible parts are identified under restriction. All the new primitive quotients at every level have rank zero and their whole primary is killed by a **single** uniformizer, of residual dimension $\dim B_0[p]$.

Consequently for $1\le n\le j$ the actual $\operatorname{Sel}_{p^n}(E/k_j)$ is free of rank $\dim\operatorname{Sel}_p(E/\mathbf Q)$ over $\mathbf Z/p^n$. This does not presume that the original primary is finite.

## Raising the conductor character without changing the obstruction

Use the [simultaneous elementary pencil](../notes/2026-12-10-a-whole-pencil-of-elementary-finite-sha-groups-realizing-the-original-p-torsion-with-no-rank-correction.md) and require $\ell_i\equiv-1\bmod p^a$. In its governing construction enlarge the abelian base $L_0$ to contain $\mu_{p^a}$. This introduces only abelian directions over $K$; the realizing elements were already a fixed complex conjugation times a commutator product, and commutators lift through a surjection of Galois groups. Alternatively adjoin all these cyclotomic fields at the very end and lift the element in the derived subgroup over $K$ to the larger derived subgroup. Such a lift acts trivially on the added fields. The ring class group is cyclic of order $(\ell_i+1)/3$, so the two order-$p$ characters lift to the indicated order. The extensions over $K$ are disjoint by inertia.

Write $S_j=\operatorname{Res}_{k_j/\mathbf Q}E$, $H_j=\ker(\operatorname{Tr}:S_j\to S_{j-1})$, $H'_j=S_j/S_{j-1}$ with diagonal inclusion on each fiber. The trace kernel is connected. In the permutation lattice on $p^j$ embeddings use a rotation $\sigma$ and the reflection fixing a basis point. The primitive quotient lattice is
$$
 \mathbf Z_p[\sigma]/\big(1+\sigma^{p^{j-1}}+\cdots+
                            \sigma^{(p-1)p^{j-1}}\big)
                    =\mathbf Z_p[\zeta_{p^j}].
$$
On $H'_j$ the endomorphism $J(\sigma-\sigma^{-1})$, $J=[\sqrt{-3}]$, is defined over $\mathbf Q$; its eigenvalue is a uniformizer of degree $e_j=p^{j-1}(p-1)$ over $\mathbf Q_p$, just as in R1626 by total ramification and the valuation $1/e_j$.

Modulo the square of this uniformizer the Galois action is exactly (2) of [R1635](../notes/2026-12-10-prescribing-the-entire-first-bockstein-on-the-strict-selmer-hyperplane-of-the-actual-cm-quotient.md) for the character reduced modulo $p$: $\zeta_{p^j}^m\equiv1+m(\zeta_{p^j}-1)$ and inversion negates the linear term. The local conditions at these two layers agree with those used for the pencil. At $p$ use uniqueness of the finite flat model of a group killed by $p$ over $\mathbf Z_p$ (Raynaud's theorem as in R1625) and the finite flat Kummer condition for good reduction; splitting of the reduced character over $K$ suffices. At each $\ell_i$ inertia maps onto the full order-$p^j$ group. Its generator minus one has uniformizer times invertible action, so the primary invariants are just the uniformizer kernel. Frobenius squares to $-\ell_i$ on the representation, hence to one modulo the square of the uniformizer. This gives the identical transverse condition by R1625. Elsewhere use unramified lifts at good primes and zero residual local cohomology at the fixed bad primes. Thus the same nondegenerate lifting obstruction on the common strict kernel gives the elementary primary and rank zero on $H'_j$.

The isogeny from $H'_j$ to $H_j$ induced by
$$
                    J(\tau-\tau^{-1}),\qquad \tau=\sigma^{p^{j-1}},
$$
is prime to $p$: apply the integral permutation-to-augmentation isomorphism via $\tau-1$ separately on each fiber, noting that $\tau+1$ and $J$ are units. Consequently the natural $q_j:H_j\to H'_j$ is this time **not** generally a uniformizer. Its length as scalar in the DVR is $p^{j-1}$ since $\zeta_{p^j}^{p^{j-1}}$ is a primitive $p$th root. The complementary map induced by $[p]-i\operatorname{Tr}$ has valuation $e_j-p^{j-1}>0$, and hence still kills the elementary primary.

## Passing through each relative degree-p step

The rank-zero conclusion and the absence of rational $p$-torsion in $H'_j$ imply both equality of point completions and injectivity of $B_{j-1}\to B_j$. In the degree-$p$ step $k_j/k_{j-1}$ the only nonzero local norm quotients are still the two old lines at $\ell_1,\ell_2$. Indeed the two inertia groups act transitively at every level, so both places are totally ramified with unchanged residue field. At $2,3,5$ the dihedral extensions over $K$ split: the underlying primes are inert rational ideals or the ramified prime of order dividing two in the ring class group. Thus completions over the fixed bad primes have degrees at most two over the ground completions and give no $p$-quotient for large $p$. Elsewhere use the unramified good reduction norm. Rational points already fill the two norm lines. As before this shows that $B_j/\operatorname{res}B_{j-1}$ embeds in the new elementary primary, and that trace is onto by Cassels–Tate duality and injective restriction modulo divisibles.

The complementary map calculation gives $[p]=\operatorname{res}\operatorname{Tr}$ on $B_j$, hence $pB_j=\operatorname{res}B_{j-1}$. To see that no length-one pairs are added, the trace kernel is the image of $\Sha(H_j)[p^\infty]$, by the two-local-boundary argument of the pencil theorem. This kernel has dimension at most $\dim B_0[p]$. It equals $B_j[p]$ by injective restriction, and already contains the copy of $B_0[p]$. This proves the claimed equality on $p$-torsion. The divisible parts therefore agree by restriction and the finite elementary-divisor lengths all shift by one at each step. Iteration proves (1).

The Selmer assertion follows by Kummer exactness and the absence of $p$-torsion: on the $n$th layer the divisible part contributes free rank $2+\operatorname{corank}B_0$, and every original finite cyclic factor contributes another free summand for $n\le j$. In fact restriction identifies the original $p$-Selmer group with each field's $p$-Selmer group, by injectivity and the equality of dimensions. Thus arbitrarily long lifting of **every** residual class after passage to the chosen fields is possible even if an original class has finite height. The first $j$ layers over $k_j$ do not by their sizes distinguish those alternatives.
