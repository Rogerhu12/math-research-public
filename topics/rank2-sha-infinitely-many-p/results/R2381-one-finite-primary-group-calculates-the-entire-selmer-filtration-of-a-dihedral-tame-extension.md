# R2381 — One finite primary group calculates the entire Selmer filtration of a dihedral tame extension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-finite-primary-group-calculates-the-entire-selmer-filtration-of-a-dihedral-tame-extension.md)。以下保留全部证明正文。

# One finite primary group calculates the entire Selmer filtration of a dihedral tame extension

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and a cyclic anticyclotomic $F_m/K$ of degree $r^m$, ramified only at primes above regular split auxiliaries as in [uniform primitive nonvanishing](../notes/2026-12-12-uniform-primitive-nonvanishing-above-arbitrary-regular-tame-layers-and-their-exact-primary-orders.md). Write $s$ for a generator, $F_j=F_m^{\langle s^{r^j}\rangle}$ and $L_j$ for the reflection field in $F_j$, with the same complex conjugation at all levels. Put $R_j=\operatorname{Res}_{L_j/\mathbf Q}E$, $B=\ker(N:R_m\to R_{m-1})$, $h=r^{m-1}$ and $n=h(r-1)$. Assume the top factor has rank zero, finite usual $\Sha$ and $d=v_r\#\Sha(B/\mathbf Q)<n$. These are the conclusions there, and also hold at $m=1$ for all the [short auxiliary pairs](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md). No hypothesis is made on the lower factors.

**Theorem.** With restriction as the inclusion of smaller Selmer groups there are identifications
$$
  V=\operatorname{Sel}_r(E/L_m)
      \simeq\operatorname{Sel}_r(B/\mathbf Q)
      \simeq\Sha(B/\mathbf Q)[r^\infty],\qquad
  \operatorname{Sel}_r(E/L_j)=V[\tau^{r^j}],                     \tag{1}
$$
where $\tau=\sqrt{-3}(s-s^{-1})$ is a rational endomorphism. The dimension of $V$ is exactly $d$. There are positive integers $b_i$ such that
$$
 V\simeq\bigoplus_i(\mathbf F_r[\tau]/\tau^{b_i})^2,\qquad
 \dim\operatorname{Sel}_r(E/L_j)=2\sum_i\min(b_i,r^j),
 \qquad 2\sum_i b_i=d.                                           \tag{2}
$$
In particular $2\#\{i\}$ counts the original Selmer dimension, and a single pair at any successful conductor suffices to prove $\Sha(E/\mathbf Q)[r^\infty]=0$. The top dimension alone need not give the number of pairs.

## Local norms, including an imprimitive inertia group

All the norms $R_m\to R_j$ are onto on local points. To see this, for a place of $L_j$ the algebra above it has total degree $r^{m-j}$. At every conductor prime $t$ the local field below is an extension of $\mathbf Q_t$ of $r$-power degree, since $t$ splits in $K$. Good reduction, the prime-to-$t$ nature of $r$ and regularity imply $r$-divisibility there: the residue degree is an $r$-power and no eigenvalue of Frobenius on $E[r]$ can become one by raising to that power. The diagonal followed by norm is sufficient.

Away from these primes and $3$ the extension is unramified. Norms of the connected reduction over finite fields are onto by Lang's theorem, and successive formal traces are onto over an unramified local extension, also in residue characteristic $r$. The diagonal covers the component quotient because $r$ avoids the fixed geometric component orders. At $3$, the inertia is a reflection and equals its own normalizer, hence is the decomposition group. In the permutation sets of embeddings an orbit downstairs of size two has an orbit of size two above it. Above a fixed letter the odd fiber has a fixed letter. Thus every local factor downstairs has a degree-one factor above. The same orbit argument works at infinity. For the cyclic extensions $F_m/F_j$ all places outside the regular conductor are unramified and the same norm proof applies.

There is no $E(F_m)[r]$ because the $r$-group over $K$ would have a nonzero fixed vector. In particular restriction on $H^1$ for $E[r]$ from any $L_j$ to $L_m$ is injective, by going up to the Galois field $F_m$.

## Why the top norm vanishes on the whole residual group

The exact sequence on $r$-torsion for the norm has connected kernel before taking torsion. Its cohomology gives, by Shapiro,
$$
 0\longrightarrow\operatorname{Sel}_r(B/\mathbf Q)
   \longrightarrow V \xrightarrow{N}\operatorname{Sel}_r(E/L_{m-1})
                                                                   \tag{3}
$$
exact at the first two terms. Indeed the global kernel on $H^1$ is obtained without a quotient by rational torsion, and $H^1(\mathbf Q_v,B)\to H^1(\mathbf Q_v,R_m)$ is injective by the local norm calculation. This checks the preimage of the usual Kummer conditions at every place. The first term has dimension $d$, since $B(\mathbf Q)$ is finite of order prime to $r$ and $\Sha(B)[r^\infty]$ is elementary by the totally ramified real multiplication of degree $n$.

On $R_m$ over $K$ the composite of $N$ with diagonal inclusion back into $R_m$ is $\sum_{i=0}^{r-1}s^{ih}$. Modulo $r$ this is $(s-1)^n$. Also $\tau=(s-1)\sqrt{-3}(1+s^{-1})$ where the second factor is invertible on $r$-torsion. Conjugation inverts $s$ and negates $\sqrt{-3}$, so $\tau$ descends. Over $K$ these identities show that the norm kernel on $V$ is $\ker\tau^n$: restriction to $K$ is injective at the odd prime, and the diagonal map on the target of (3) is injective by the preceding restriction argument. The operator is nilpotent on $V$. If $\tau^n$ had nonzero image, a Jordan chain of length at least $n+1$ would put at least $n$ dimensions in this kernel. This contradicts $d<n$. Thus (3) identifies the full $V$ with its first term.

## Descent of every layer and the paired lengths

Over $K$, Shapiro identifies $V$ after quadratic descent with the conjugation-fixed part of $\operatorname{Sel}_r(E/F_m)$. This use of descent is exact since two is invertible. The kernel of $\tau^{r^j}$ on the latter space is precisely the invariants under $s^{r^j}$. Global inflation–restriction identifies the full invariant cohomology with that over $F_j$ by vanishing of $E(F_m)[r]$. The Selmer conditions descend: on $H^1$ of the elliptic curve local restriction is injective by local duality and surjectivity of the corresponding norms, just proved. Taking reflection invariants proves the second assertion in (1).

The perfect alternating pairing on the finite primary group uses the symmetric prime-to-$r$ isogeny $B^\vee\to B$ given by $\sqrt{-3}(s^h-s^{-h})$ on the quotient by the block diagonals. Its adjunction makes $\tau$ self-adjoint: the product adjoint sends $s$ to its inverse and conjugates the CM scalar, and the operators commute. For each $b\ge1$ the space
$$
   \ker\tau^b/(\ker\tau^{b-1}+\tau\ker\tau^{b+1})
$$
has the perfect alternating form induced by $(x,y)\mapsto\langle\tau^{b-1}x,y\rangle$. Indeed the annihilator of $\ker\tau^b$ is $\tau^b V$, so a radical vector satisfies $\tau^{b-1}x=\tau^b z$ and then $\tau^{b+1}z=0$. This space counts exactly the blocks of length $b$. Its dimension is even, proving (2). In the single-pair case the two rational point classes exhaust the original Selmer group. Existence of such pairs for infinitely many study primes is not asserted.
