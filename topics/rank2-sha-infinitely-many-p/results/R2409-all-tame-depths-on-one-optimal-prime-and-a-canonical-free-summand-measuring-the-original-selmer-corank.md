# R2409 — All tame depths on one optimal prime and a canonical free summand measuring the original Selmer corank

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-tame-depths-on-one-optimal-prime-and-a-canonical-free-summand-measuring-the-original-selmer-corank.md)。以下保留全部证明正文。

# All tame depths on one optimal prime and a canonical free summand measuring the original Selmer corank

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $r$ any sufficiently large prime. Write
$$
   s=\dim\operatorname{Sel}_r(E/\mathbf Q),\qquad
   c=\operatorname{corank}_{\mathbf Z_r}\operatorname{Sel}_{r^\infty}(E/\mathbf Q).
$$
For a primitive order-$r^m$ ring class character $\theta$ of squarefree conductor supported at regular split primes, put $u=\theta^{r^{m-1}}$. Use its cyclic field $F_m/K$, the subfields $F_j/K$ of degrees $r^j$ and their common reflection fields $L_j$ as in [the filtration calculation](../notes/2026-12-12-one-finite-primary-group-calculates-the-entire-selmer-filtration-of-a-dihedral-tame-extension.md). Thus $F_0=K$, $L_0=\mathbf Q$. Each $t$ in the support is good, $6r\mid t-1$ and $r\nmid\#E(\mathbf F_t)$. Let
$$
    S_j=\operatorname{Sel}_{r^\infty}(E/L_j),\quad
    C_j=\Sha(E/L_j)[r^\infty]/\mathrm{div},\quad
    \tau=J(\sigma-\sigma^{-1}),\quad J=[\sqrt{-3}],
$$
where $\sigma$ generates the cyclic group over $K$. The last operator acts on the restriction of scalars from the reflection field and is defined over $\mathbf Q$.

**Theorem.** For the unaveraged fixed-vector toric sum,
$$
  v_{\zeta_{r^m}-1}\Theta(\theta)\ge s,\qquad
  v_{\zeta_{r^m}-1}\Theta(\theta)=s
        \ \Longleftrightarrow\ D_u\text{ invertible}.             \tag{1}
$$
Here $D_u$ is the first obstruction on the original usual residual Selmer group. In the equality case every intermediate primitive orbit also has exact valuation $s$ and both its individual CM central factors are nonzero. Neither a bound on $s$ nor prior nonvanishing is required.

In the equality case take $e_1,\ldots,e_{s-c}$ to be the positive elementary lengths of $C_0$, allowing the empty list. Then
$$
 \begin{split}
   C_j&\simeq\bigoplus_{i=1}^{s-c}\mathbf Z/r^{e_i+j},\\
   \operatorname{res}S_0&=r^m S_m,\qquad
   S_m[r^m]\simeq(\mathbf Z/r^m)^s,\\
   \tau S_m&\subset S_m[r^m]\quad\text{is a free direct summand of rank }s-c,\\
   S_m[r^m]/\tau S_m&\simeq(\mathbf Z/r^m)^c .
 \end{split}                                                     \tag{2}
$$
The image is taken on the **entire discrete Selmer group**, not on its $r^m$-torsion. It is independent of the cyclic generator. Thus at one such prime and depth the rank of the displayed quotient being two is equivalent to finiteness of the entire original usual $r$-primary group, regardless of the number of finite elementary divisors.

## The prime-power converse

Put $h=r^{m-1}$ and $n=h(r-1)$. Over $K$ write $A$ for the top relative norm kernel from $F_m$ to $F_{m-1}$. Its integral cyclic lattice is $(\sigma^h-1)\mathbf Z[C_{r^m}]\simeq\mathbf Z[\zeta_{r^m}]$. Use $U=\operatorname{Sel}_r(E/F_m)$ and $\pi=\sigma-1$. Then
$$
 U[\pi]=\operatorname{res}\operatorname{Sel}_r(E/K),\qquad
 \operatorname{Sel}_r(A/K)=U[\pi^n].
                                                               \tag{3}
$$
The first statement and the corresponding subgroup statements follow by local norm surjectivity, inflation–restriction and $E(F_m)[r]=0$. For the second, local norm surjectivity identifies the Selmer group on the kernel with the kernel of corestriction. After the injective restriction back, the relative trace is $\pi^n$ modulo $r$. All these local and cohomological calculations in the filtration proof precede the use of a size bound. The invariant space has dimension $2s$, since $J$ identifies the two reflection signs.

Invertibility of $D_u$ means that the Selmer group at $F_1$ is already the original one, by [the rank-zero converse](../notes/2026-12-12-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md). Thus $U[\pi^r]=U[\pi]$ and nilpotence gives $U=U[\pi]$, also when $m=1$. The cyclic action on the torsion-free quotient of the Pontryagin dual of the full discrete Selmer group is now trivial: it is trivial modulo $r$ and the principal congruence subgroup has no $r$-torsion. Hence the primitive rational Bloch–Kato Selmer spaces of the top factor vanish. As in that converse, [Burungale and Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465v2#page=5) applies to every associated weight-two CM newform, giving the asserted primitive nonvanishing. This applies separately to every intermediate field.

For any nonzero primitive period, the integral BSD calculation of [uniform primitive nonvanishing](../notes/2026-12-12-uniform-primitive-nonvanishing-above-arbitrary-regular-tame-layers-and-their-exact-primary-orders.md) gives a finite group $M=\Sha(A/K)[r^\infty]$ of length $2v_{\zeta_{r^m}-1}\Theta(\theta)$. The formula through this equality uses no bound on that valuation. The top kernel has finite points of order prime to $r$, whence $M[r]=U[\pi^n]$. This proves the lower bound in (1). In the invertible case $M[r]$ has dimension $2s$ and is killed by $\pi$. Over $\mathbf Z_r[\zeta_{r^m}]$ one has $r$ a unit times $\pi^n$ with $n>1$, so $M$ itself is killed by $\pi$ and has length $2s$. Conversely equality in (1) implies $U[\pi^n]=U[\pi]$ by the same lower bound, hence $U=U[\pi]$. This proves (1).

## The exact image on the infinite discrete group

At each step the relative norm kernel has rank zero, finite usual Tate–Shafarevich group and elementary primary part killed by $\sigma-1$ over $K$. Consequently the proof of [exact division](../notes/2026-12-12-exact-division-of-the-full-usual-primary-selmer-group-across-every-successful-tame-step.md) applies without the earlier numerical restriction. Indeed for $g$ generating the relative order-$r$ subgroup, $(g-1)$ on the discrete group lands in the kernel of corestriction, the primary group of the relative kernel by local norms. That group is killed by $r$ and $g-1$, so $\sum g^i$ acts as $r$. Injection of restriction on the full groups follows from torsion vanishing and stability of points up to index prime to $r$, and on their finite quotients from equality of coranks. Corestriction is onto by Cassels–Tate duality on the finite quotients and by multiplication by $r$ on divisible parts. Thus restriction identifies $S_{j-1}$ with $r S_j$ and $C_{j-1}$ with $r C_j$. The residual dimension is always $s$ and the corank always $c$. This gives the first two lines of (2).

For the remaining lines, ordinary descent over $F_m/K$ holds also at infinite precision: global torsion vanishes and the same local norm argument descends the Kummer conditions by duality. Since $1+\sigma^{-1}$ and $J$ are units at $r$, taking reflection invariants gives
$$
                  S_m[\tau]=\operatorname{res} S_0=r^m S_m.
$$
The image of $\tau$ is killed by $r^m$ and is isomorphic to $S_m/r^m S_m$, free of rank $s-c$ over $\mathbf Z/r^m$ by the first line of (2). A free submodule of a finite free module over this ring splits, as is seen by Smith reduction. Changing the cyclic generator to $\sigma^b$ multiplies $\tau$ by the reflection-invariant unit $(\sigma^b-\sigma^{-b})/(\sigma-\sigma^{-1})$ interpreted as the geometric Laurent sum with augmentation $b$, prime to $r$. This proves the asserted canonicity.

Finally for any finite list of sufficiently large $r$ with prescribed depths $m_r$, impose simultaneous regularity and $r^{m_r}\mid t-1$ on one split auxiliary $t$. In the conditional density in [the joint distribution proof](../notes/2026-12-12-the-joint-prime-distribution-of-the-actual-minimal-toric-orders-on-one-auxiliary-conductor.md), the commuting scalar, cochain and commutator calculations only use regularity, odd order and the linear alternating obstruction. Its use of deep congruences and the density-one assumption was for the previous nonvanishing implication. Replacing that implication by (1) gives independent probabilities $\prod_{i=1}^{s_r/2}(1-r^{1-2i})$ for (2) together with equality in (1), simultaneously for all depths through $m_r$. This is a joint supply of genuine optimal fields, with the original $c$ in the last line of (2) still to be bounded.
