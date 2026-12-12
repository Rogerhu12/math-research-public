# R2395 — The orthogonal of the discrete tame image is the original divisible Selmer subgroup at every optimal depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-orthogonal-of-the-discrete-tame-image-is-the-original-divisible-selmer-subgroup-at-every-optimal-depth.md)。以下保留全部证明正文。

# The orthogonal of the discrete tame image is the original divisible Selmer subgroup at every optimal depth

Let $E:y^2=x^3+225$, let $r$ be sufficiently large, and let $L_m/\mathbf Q$ be a degree-$r^m$ reflection field of an optimal cyclic ring class character over $K=\mathbf Q(\sqrt{-3})$ as in [the exact tame-depth theorem](../notes/2026-12-12-all-tame-depths-on-one-optimal-prime-and-a-canonical-free-summand-measuring-the-original-selmer-corank.md). Write
$$
 S_m=\operatorname{Sel}_{r^\infty}(E/L_m),\quad
 S=\operatorname{Sel}_r(E/\mathbf Q),\quad
 U_m=(S_0)_{\rm div}[r^m],\quad s=\dim S,\quad c=\dim U_1.
$$
Here $\mathrm{div}$ means the maximal divisible subgroup. For a generator $\sigma$ of the dihedral closure over $K$ put $\tau=J(\sigma-\sigma^{-1})$ with $J=[\sqrt{-3}]$. There is a perfect alternating pairing $B_m$ on the **actual** free module $S_m[r^m]$ of rank $s$ over $\mathbf Z/r^m$ such that
$$
       (\tau S_m)^{\perp_{B_m}}=\operatorname{res} U_m.           \tag{1}
$$
In particular $S_m[r^m]/\tau S_m$ is canonically paired perfectly with the original divisible $r^m$-socle. At $m=1$, restriction identifies $S_1[r]=S$ and under this identification the pairing is a nonzero scalar multiple of the genuine first obstruction $D_u$ of the order-$r$ line $u$. Hence the actual discrete images at different optimal auxiliaries satisfy
$$
       L_u:=\operatorname{res}^{-1}(\tau S_1)=U_1^{\perp_{D_u}}
                      \quad\text{inside the same space }S.       \tag{2}
$$
Here $u$ varies but the subspace $U_1$ does not. In the uniform single-prime obstruction distribution, conditional on invertibility, the incidence with a single fixed nonzero $x\in S$ has probability
$$
 \Pr(x\in L_u)=
 \begin{cases}
  (r^{s-c}-1)/(r^{s-1}-1), & x\in U_1,\\
  (r^{s-c-1}-1)/(r^{s-1}-1), & x\notin U_1 .
 \end{cases}                                                     \tag{3}
$$
The second line occurs only when $s>c$. Thus for a fixed nonzero Kummer class of a rational point the frequency in the first line measures $c$ independently of the finite elementary lengths of the original Tate–Shafarevich group.

## The complete augmentation variety

Set $R=\operatorname{Res}_{L_m/\mathbf Q}E$, and $A=\ker(N:R\to E)$. Use the **entire** augmentation lattice for the $r^m$-cycle. All its nontrivial rational primitive factors at every intermediate depth have nonzero central values by the exact tame-depth theorem. Consequently $A(\mathbf Q)$ and its whole $\Sha$ are finite, and the same holds for its dual. Their point groups have order prime to $r$ since the varieties split as powers of $E$ over an $r$-extension of $K$ disjoint from its residual division field. Let $M=\Sha(A/\mathbf Q)[r^\infty]=\operatorname{Sel}_{r^\infty}(A/\mathbf Q)$. Denote inclusion by $j:A\to R$ and use the product principal polarization of $R$ to write $j^\vee:R\to A^\vee$.

The $r$-divisible torsion sequence of the connected norm kernel gives an injection of $M$ into $S_m$ with image the kernel of corestriction to $S_0$. Indeed $E(\mathbf Q)[r^\infty]=0$ gives injection on global $H^1$ of the torsion coefficients. The local maps $H^1(A)\to H^1(R)$ are injective because all elliptic local norms are onto at these regular conductors. Thus the preimage of the full elliptic Selmer group gives exactly the usual local Selmer conditions for $A$. Conversely every norm-zero elliptic Selmer class lifts globally by the same torsion sequence. Along the tower the intermediate norm followed by restriction acts as multiplication by $r$ on the entire discrete Selmer group at that stage, and restriction is injective, by the exact tame-depth theorem. Composing the steps shows that the full trace followed by restriction acts as $r^m$. We obtain an intrinsic identification
$$
                      j:M\xrightarrow{\ \sim\ } S_m[r^m].        \tag{4}
$$

Over $K$ the map $\sigma-1$ identifies the integral cyclic permutation lattice modulo its norm vector with the augmentation ideal for the full cycle of length $r^m$. The factor $1+\sigma^{-1}$ is invertible at $r$ and $J$ has degree prime to $r$. Thus
$$
        \theta=J(\sigma-\sigma^{-1}):A^\vee\longrightarrow A
$$
is an isogeny of degree prime to $r$. It descends to $\mathbf Q$ since reflection inverts $\sigma$ and negates $J$. It is symmetric, as transposition interchanges $\sigma,\sigma^{-1}$ and the CM dual negates $J$. The full operator on $R$ factors as $\tau=j\theta j^\vee$. Pair $a,b\in M$ by the classical Cassels–Tate pairing of $a$ with $\theta^{-1}b$ on the dual primary group, using the unique inverse at $r$. This is perfect and alternating since $M$ is finite, $\theta$ is symmetric and $r$ is odd. Transport it through (4) to obtain $B_m$.

The map $j^\vee:S_m\to\operatorname{Sel}_{r^\infty}(A^\vee/\mathbf Q)$ factors through the finite reduced primary Tate–Shafarevich group of $R$; the target is finite and the projection from $S_m$ to that reduced group kills exactly its maximal divisible subgroup. Indeed its Mordell–Weil kernel is divisible, so its extension by the divisible part of $\Sha$ is also divisible. The projection is surjective. By functoriality of Cassels–Tate, the orthogonal of $\theta j^\vee S_m$ in $M$ consists exactly of the classes whose $j$-image is zero in the reduced group of $R$. The pairing of that latter finite group with its dual is perfect. Via (4) the orthogonal becomes $S_m[r^m]\cap(S_m)_{\rm div}$. Restriction identifies $(S_0)_{\rm div}$ with $(S_m)_{\rm div}$: it is injective and $\operatorname{res}S_0=r^m S_m$ contains the entire divisible subgroup. Taking $r^m$-torsion proves (1).

## Identification with the actual residual obstruction

Take $m=1$. On the cyclic augmentation factor over $K$, the endomorphism $\tau_A=\theta j^\vee j$ is a unit times $\sigma-1$ at $r$. Its $r$-primary kernel is the diagonal $E[r]$, and its squared kernel is killed by $r$, since $r$ is a unit times $(\sigma-1)^{r-1}$ on the primitive cyclotomic lattice and $r-1\ge2$. Inside $R[r]$ this squared kernel equals $R[r][\tau^2]$. Indeed on the regular residual permutation lattice the last two steps are multiples of $(\sigma-1)^{r-2}$, so lie in the augmentation kernel. Thus the actual two-step sequence for the first obstruction, with the coordinates and orientation in [the minimum-degree proof](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md), is the $r$-primary part of the isogeny sequence
$$
    0\longrightarrow A[\tau_A]\longrightarrow A[\tau_A^2]
                \xrightarrow{\tau_A} A[\tau_A]\longrightarrow0 .
$$
Non-$r$-primary components of these isogenies are disjoint direct summands and do not affect the indicated groups or pairings. The finite condition pulled back from the elliptic Kummer condition of $R$ on this middle group equals its isogeny Kummer condition on $A$, by local injectivity of $H^1(A)\to H^1(R)$. The same is true for the bottom condition. On the quotient use local isogeny Kummer surjectivity from the squared to the first kernel, or the explicit norm lifts in the minimum-degree proof.

For such consecutive isogenies the finite-module Cassels–Tate pairing on the last term and the dual of the first is the ordinary Cassels–Tate pairing of the corresponding isogeny kernels on $\Sha(A)$ and $\Sha(A^\vee)$. This is [Morgan–Smith, §6.1, in particular pp. 40–41](https://arxiv.org/pdf/2103.08530#page=40). Its cochain construction, Definition 3.2 there, reduces for an actual unrestricted global cocycle lift to the sum of local pairings of the differences from the finite local lifts against the dual class. This is precisely the construction of $D_u$ in the stated two-step sequence, up to the sign and coordinate conventions. The unrestricted global cocycle lifts exist by the vanishing of the locally trivial $H^2$ obstruction in the minimum-degree proof.

More explicitly, the top and bottom copies of $E[r]$ are identified through the two-step coordinates there, and the dual copy through the Weil pairing. The isogeny $\theta$ identifies the dual torsion kernel with the first one, since $\tau_A=\theta j^\vee j$ implies $\tau_A\theta=\theta\tau_A^\vee$. All isomorphisms of either residual $E[r]$ copy in these two descriptions differ by a scalar: over $\mathbf Q$ this module is absolutely irreducible for sufficiently large $r$, since the two distinct CM lines over the algebraic closure are permuted by conjugation. Hence the perfect pairing $B_1$ on $S$ is a nonzero scalar multiple of $D_u$, giving (2).

## Comparing different optimal primes

Write $U=U_1$ and $t=s-c$. The alternating first obstructions can be prescribed at a single fresh prime up to scalar, with [the joint Chebotarev distribution](../notes/2026-12-12-the-joint-prime-distribution-of-the-actual-minimal-toric-orders-on-one-auxiliary-conductor.md); invertibility gives an optimal true period by [the rank-zero converse](../notes/2026-12-12-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md). In particular the subspaces realized as $L_u$ are exactly the $t$-dimensional subspaces $L\subset S$ with
$$
                      \dim(L\cap U)\equiv c\pmod 2 .
$$
Necessity follows because the intersection is the radical of the alternating form on $U$. Conversely put $I=L\cap U$. Choose complements of $I$ in $U,L$, of even dimensions $c-\dim I,t-\dim I$ since $s$ is even. Put independent symplectic forms on those complements, pair $I$ perfectly with a complement of $L+U$ of the same dimension, and take all other cross terms zero. The resulting nondegenerate alternating form has $U^\perp=L$ and is realizable. Distinct choices can use independent fresh prime supports and any previously required finite splitting conditions permitted by the single-prime prescription.

For (3), condition on a uniformly prescribed nonsingular alternating form $D$ in the fixed Frobenius family. The functional $D(x,-)$ for $x\ne0$ is uniform on the nonzero functionals vanishing on $x$, by invariance under the stabilizer of $x$ in $\mathrm{GL}(S)$ and transitivity of its action. The event $x\in L_u$ asks that this functional also vanish on $U$. There are $r^{s-c}-1$ admissible nonzero functionals if $x\in U$, and $r^{s-c-1}-1$ otherwise. This proves (3), which is invariant under rescaling the character generator. The positive-density realization and the conditional frequency concern the specified Frobenius family. This gives an arithmetic measurement of $c$; no value of that frequency independent of $c$ is asserted.
