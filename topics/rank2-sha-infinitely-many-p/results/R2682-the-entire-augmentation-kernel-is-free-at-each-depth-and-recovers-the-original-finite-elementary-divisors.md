# R2682 — The entire augmentation kernel is free at each depth and recovers the original finite elementary divisors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-entire-augmentation-kernel-is-free-at-each-depth-and-recovers-the-original-finite-elementary-divisors.md)。以下保留全部证明正文。

# The entire augmentation kernel is free at each depth and recovers the original finite elementary divisors

Use the single-prime field $L_n/\mathbb Q$ of R2678 with nondegenerate symmetric first lifting form, and write $L_i$ for its degree-$p^i$ subfield, $L_0=\mathbb Q$. This paper uses only the algebraic conclusions of R2678. The prime $p$ may be any sufficiently large prime for the fixed non-CM curve of R2, including supersingular primes. The depth $n$ is arbitrary but finite. Write
$$
 B_i=\operatorname{Res}_{L_i/\mathbb Q}E,\quad
 A_i=\ker(B_i\to B_{i-1}),\quad C_i=\ker(B_i\to E),\quad
 T_i=\Sha(E/L_i)[p^\infty],\quad H_i=\Sha(C_i/\mathbb Q)[p^\infty].
$$
Take $B_0=E$, $C_0=0$. All these trace kernels are connected; the corresponding projections or augmentations of permutation lattices are surjective with free kernel. Put $D_i=(T_i)_{\rm div}$, $U_i=T_i/D_i$, $R=\operatorname{rank}E(\mathbb Q)$, $d=\operatorname{corank}_{\mathbb Z_p}D_0$. List the elementary divisors of $U_0$ as $p^{e_1},\ldots,p^{e_f}$ with every $e_j>0$. Then $s=\dim_{\mathbb F_p}\operatorname{Sel}_p(E/\mathbb Q)=R+d+f$. R2678 gives $E(L_i)=E(\mathbb Q)$, torsion free, and $\Sha(A_i/\mathbb Q)[p^\infty]\simeq(\mathbb Z/p)^s$.

For every $1\le i\le n$:

1. Restriction embeds $T_0$ in $T_i$ with image $p^iT_i$ and identifies $D_0$ with $D_i$. The groups $U_i$ have elementary divisors exactly $p^{e_j+i}$ for $1\le j\le f$. The global norm $T_i\to T_0$ is surjective, its kernel is $T_i[p^i]$, and its composite with restriction back to $T_i$ is multiplication by $p^i$. In particular these formulas hold with one ramified prime at which the local residual cohomology is zero. The entire Galois action on $T_i$ need not be inferred to be trivial from the norm computation.
2. The full augmentation kernel has
   $$
                  H_i\simeq(\mathbb Z/p^i)^s .
      \tag{1}
   $$
   The natural maps $H_i\to H_{i-1}$ induced by the adjacent traces are surjective and have kernel $H_i[p]$. In particular a single length-$n$ free module realizes this whole system by ordinary reduction, with its actual cyclic Galois endomorphisms. The adjacent group $\Sha(A_i)[p^\infty]$ identifies with this bottom $H_i[p]$.
3. Fix a compatible generator $g$ of the cyclic groups acting on the permutation lattices. There is a canonical identification under the diagonal inclusion of torsion
   $$
                 H_i[g-1]=\operatorname{Sel}_{p^i}(E/\mathbb Q).
      \tag{2}
   $$
   On the free module (1), the Smith diagonal of $g-1$ over $\mathbb Z/p^i$ is, up to order, $R+d$ zero entries, and $p^{\min(i,e_j)}$ for $1\le j\le f$, where $p^i$ denotes zero in the ring. In particular the operator is divisible by $p$. The module carries a perfect symmetric pairing into $\mathbb Q_p/\mathbb Z_p$ for which $g$ is orthogonal. Its Cayley transform $(g-1)(g+1)^{-1}$ is skew-adjoint with the same Smith diagonal.

The calculation of $H_i$ uses the integral augmentation lattice rather than splitting its rational character constituents, which would give an elementary abelian group of order $p^{is}$ in place of (1). The faithful central values in R2678 confirm the order at ordinary study primes. The proof below obtains the group structure in all cases, without invoking analytic nonvanishing.

## The local norm maps

At each adjacent step, and for the full norm to the bottom, every local norm between the local groups of $E$ has cokernel of order prime to $p$. The same is true for the local map $C_i\to C_{i-1}$.

Here are the details, including the cases in which residue fields grow. The prime $p$ and all original bad primes split completely in $L_n$. In split permutation coordinates the maps are integral surjections of free lattices and admit integral right inverses, hence surject on points. This includes the restrictions to the kernels of augmentation: lift any tuple of sum zero by placing each coordinate in one chosen lift of its embedding. Away from these places and the unique conductor prime $q$ all varieties in the trace sequences have good reduction. Over the unramified splitting extension the sequences are split sequences of good abelian schemes with connected kernels, by the primitive permutation projections. They descend as smooth surjections with connected kernels over the unramified base. Lang's theorem on the residue field and smooth lifting give surjections on the local points, including for the Weil-restricted adjacent maps. At $q\ne p$ the residue fields never grow: every $L_i$ is totally ramified and Frobenius on the reductions of $E[p]$ is $-I$. The local group of $E$ has no $p$-adic completion at these places, by good reduction and $\#E(\mathbb F_q)$ prime to $p$. For $C_j$ the diagonal-embedding calculation of R2674 gives
$$
      C_j[p^\infty]^{I_q}=E[p^j],\qquad
      C_j(\mathbb Q_q)[p^\infty]=0,
$$
since a Frobenius lift on $E[p^j]$ has no eigenvalue one even modulo $p$. Local compact groups of abelian varieties at $q\ne p$ have an open pro-$q$ subgroup, so vanishing of rational $p$-torsion implies vanishing of the $p$-completion. All the stated cokernels at $q$ therefore have trivial $p$-part: they are finite, as each map has a right inverse up to an integer (or by openness on local points). Real places give no $p$-part.

Whenever a sequence $0\to Y\to Z\to W\to0$ just considered has these local norm properties, its cohomology and local triviality give a surjection from $\Sha(Y)[p^\infty]$ onto the kernel of $\Sha(Z)[p^\infty]\to\Sha(W)[p^\infty]$. Indeed a class in the kernel has a global lift in $H^1(Y)$; take its $p$-primary part, using that Weil–Châtelet groups over number fields are torsion. At every place its localization lies in the image of the local point cokernel, with trivial $p$-part. Conversely the kernel on $\Sha(Y)[p^\infty]$ is the $p$-part of the global point cokernel. This follows from the same global long exact sequence, the local norm assertion ensuring that this part of the global cokernel is locally trivial.

## Exact transfer at all steps

Consider first a single adjacent step $L_j/L_{j-1}$ and let $\sigma$ generate its Galois group. Using $0\to A_j\to B_j\to B_{j-1}\to0$ and Shapiro, the preceding argument gives
$$
 0\longrightarrow E(L_{j-1})/pE(L_{j-1})
   \longrightarrow \Sha(A_j)[p^\infty]
   \longrightarrow \ker(\operatorname{cor}_{j/j-1}:T_j\to T_{j-1})
   \longrightarrow 0 .
      \tag{3}
$$
The factor $p$ in the point quotient uses the actual equality $E(L_j)=E(L_{j-1})$. Thus the transfer kernel is elementary of dimension $s-R=d+f$. Restriction embeds $T_{j-1}$ into $T_j$: the full restriction kernel on Weil–Châtelet groups is $H^1(\langle\sigma\rangle,E(L_j))$, which is zero because the points are torsion free with trivial action. Rationally on primary Tate modules, the isogeny $B_j\sim B_{j-1}\times A_j$ and finiteness of the $p$-primary of $A_j$ show that the coranks of $T_{j-1}$ and $T_j$ agree. Therefore restriction identifies their divisible subgroups. An injective image of a divisible $p$-group splits, and equal coranks leave no divisible complement. The injection now persists on finite reductions. Cassels–Tate adjunction of restriction and corestriction and the perfect pairings on those finite reductions imply that corestriction is surjective there. It is surjective on the divisible parts by $\operatorname{cor}\operatorname{res}=p$, hence on all of $T_{j-1}$.

Suppose inductively that $\dim T_{j-1}[p]=s-R$, which holds at $j=1$. The kernel in (3) contains $\operatorname{res}T_{j-1}[p]$ and has the same dimension, so they coincide. In particular this kernel is fixed by $\sigma$ and killed by $p$. Since $(\sigma-1)T_j$ lies in the kernel, $(\sigma-1)^2=0$ and $p(\sigma-1)=0$ on $T_j$. The norm endomorphism is consequently
$$
 \operatorname{res}\operatorname{cor}
   =\sum_{a=0}^{p-1}\sigma^a
   =p+\binom p2(\sigma-1)=p
   \qquad\text{on }T_j .
      \tag{4}
$$
Thus $\operatorname{res}T_{j-1}=pT_j$ by surjectivity, and $T_j[p]$ is exactly the kernel in (3) by injectivity of restriction. This proves the required induction. On finite reductions we get $U_{j-1}\simeq pU_j$ and $\dim U_j[p]=f$ since $D_j$ is divisible of corank $d$. Multiplication by $p$ therefore adds one to precisely the old positive exponents, with no additional factors. Composing the restriction and transfer identities, or inducting with (4), gives $\operatorname{res}_{i/0}\operatorname{cor}_{i/0}=p^i$ on $T_i$, the stated global image and kernel, and
$$
                   T_i[p^i]\simeq(\mathbb Z/p^i)^{d+f}.
      \tag{5}
$$

## Freeness of the full integral group

Apply the local norm result to $0\to C_i\to B_i\to E\to0$. By (5) the exact sequence is
$$
 0\longrightarrow E(\mathbb Q)/p^i E(\mathbb Q)
    \longrightarrow H_i
    \longrightarrow T_i[p^i]\longrightarrow0 .
       \tag{6}
$$
This proves $\#H_i=p^{is}$, entirely algebraically. It is essential to control the exponent before splitting (6). Apply the local result also to $0\to A_i\to C_i\to C_{i-1}\to0$. The point group $C_{i-1}(\mathbb Q)$ is zero since its points are the trace-zero points of the torsion-free group $E(L_{i-1})=E(\mathbb Q)$. Consequently there is an exact sequence
$$
             0\to\Sha(A_i)[p^\infty]\to H_i\to H_{i-1}
$$
at the first two nonzero terms. Its left term is killed by $p$. Induction starting with $C_0=0$ proves that $H_i$ is killed by $p^i$. The last term of (6) is free over $\mathbb Z/p^i$ by (5), so (6) splits as a sequence of modules over this ring. This yields (1). Since the kernel of $H_i\to H_{i-1}$ has order $p^s$, comparing the already computed orders gives surjectivity, and as the kernel is elementary it equals $H_i[p]$. Repeating gives all quotient maps. These choices of abstract splittings in (6) play no role in specifying the actual trace maps.

## The cyclic operator and its symmetric pairing

For the full trace lattice $I=(g-1)\mathbb Z[\operatorname{Gal}(L_i/\mathbb Q)]$, the map $g-1:C_i\to C_i$ is an isogeny with kernel the constant tuples whose coordinate lies in $E[p^i]$. Therefore its Selmer group maps isomorphically onto $H_i[g-1]$, as $C_i(\mathbb Q)=0$. Its local conditions on the diagonal $E[p^i]$ are precisely the usual ones. At split places use the Smith form of $g-1$ on the augmented permutation lattice: its cokernel is cyclic of order $p^i$, since $I/(g-1)I\simeq\mathbb Z/p^i$ by $g-1\mapsto1$. The split integral change of basis makes this a single multiplication by $p^i$ and identity maps on the other factors. Its induced identification on the kernel is the diagonal one up to a unit, preserving the Kummer condition. At other good unramified places both sides are the unramified condition, by connected good reduction and Lang's theorem. At $q$ the cohomology of $E[p^i]$ is zero since that of $E[p]$ is zero in all degrees. This proves (2). Under (2) the left term of (6) is exactly the usual point Kummer subgroup: take as a lift of a rational point $P$ to the trace source the constant tuple with coordinate $Q$ satisfying $p^i Q=P$. The adjacent trace sends a constant tuple to the constant tuple with coordinate multiplied by $p$, hence acts on (2) by the usual transition on the original finite-level Selmer groups.

Kummer exactness gives
$$
 \operatorname{Sel}_{p^i}(E/\mathbb Q)
    \simeq(\mathbb Z/p^i)^{R+d}\oplus
       \bigoplus_{j=1}^f\mathbb Z/p^{\min(i,e_j)} .
       \tag{7}
$$
For the abstract splitting at finite level, the point submodule is free and hence injective over the finite self-injective ring $\mathbb Z/p^i$. Alternatively use the splitting of the divisible point subgroup in the infinite discrete Selmer group and take $p^i$-torsion, noting the absence of rational $p$-torsion. On a free module of rank $s$ over $\mathbb Z/p^i$, comparison with the kernel of a Smith diagonal identifies its entries as asserted. In particular $g-1$ is zero modulo $p$, so for odd $p$ the element $g^{p^{i-1}}$ acts trivially on $H_i$, by the binomial theorem. This assertion concerns the augmentation kernel; formula (4) does not require such triviality on $T_i$.

For the pairing, the dual of the augmented lattice is the permutation lattice modulo its diagonal. As in R2674, multiplication by $g-1$ gives an integral isomorphism $C_i^\vee=B_i/E\to C_i$. For the sign use instead
$$
             u_i=g-g^{-1}=(g-1)(1+g^{-1}):C_i^\vee\longrightarrow C_i .
$$
The factor $1+g^{-1}$ is an integral automorphism here, since $\Phi_{p^j}(-1)=1$ for all $j\ge1$ and the cyclic group order is odd. The standard product polarization of the permutation variety makes $g$ adjoint to $g^{-1}$. Hence $u_i^\vee=-u_i$, using the natural biduality. Composing Cassels–Tate with $u_i^{-1}$ in the second argument gives a symmetric perfect pairing on the finite primary group $H_i$. Indeed the Cassels–Tate pairings for dual varieties are negatives of their transposes, and the skew isomorphism cancels that sign. It is perfect since the $p$-primary group of each variety is finite. The construction commutes with the cyclic action and pairs it isometrically. Thus $g+1$ is invertible, and taking adjoints and using $g^\dagger=g^{-1}$ gives
$$
        \big((g-1)(g+1)^{-1}\big)^\dagger
                          =-(g-1)(g+1)^{-1}.
$$
The Cayley transform has the same Smith invariants as $g-1$.

The symmetric pairings are compatible through depth. Write $t:C_i\to C_{i-1}$ for the trace. Its adjoint by $u_i,u_{i-1}$ is the repeated-coordinate inclusion $\jmath:C_{i-1}\to C_i$, as follows from the adjoint permutation maps and the identity $u_i t^\vee=\jmath u_{i-1}$. Their composite $\jmath t$ is the subgroup norm $\sum_{a=0}^{p-1}g^{a p^{i-1}}$, which acts by $p$ on $H_i$, since $g^{p^{i-1}}$ acts trivially there. Therefore
$$
            (t x,t y)_{i-1}=p(x,y)_i .
       \tag{8}
$$
Identifying $p^{-i}\mathbb Z_p/\mathbb Z_p$ with $\mathbb Z/p^i$ gives reduction of the symmetric pairings in these coordinates.

The $R+d$ directions in (7) coming from the integral inverse-limit Selmer group are a free fixed direct summand as modules at each depth. Indeed its image at level $i$ has rank $R+d$ over $\mathbb Z/p^i$ by the infinite discrete Selmer sequence and the splitting of its maximal divisible subgroup. A free submodule of a finite free module over $\mathbb Z/p^i$ is a direct summand (no equivariant complement is being assumed). The remaining Smith entries read precisely the finite reduced exponents when $i>\max_j e_j$. Thus growth of true rank-zero trace kernels and their orthogonal cyclic actions admits the original extra divisible directions in exactly the same fixed kernel as the rational points. Detecting their absence at infinitely many study primes requires an independent bound on this fixed summand.

Primary references: J. S. Milne, [*Arithmetic Duality Theorems*](https://www.jmilne.org/math/Books/ADTnot.pdf), I §§4–7, for local and Cassels–Tate duality and functoriality; B. Mazur and K. Rubin, [*Diophantine stability*](https://arxiv.org/abs/1503.04642), for trace twists and their finite local conditions. The field, the usual adjacent faithful groups, and the symmetric first lifting calculation are given in R2678.
