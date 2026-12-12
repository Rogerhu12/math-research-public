# R2419 — Factoring the native generator gives exact division above the native depth and a uniform bound on the diagonal

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-factoring-the-native-generator-gives-exact-division-above-the-native-depth-and-a-uniform-bound-on-the-diagonal.md)。以下保留全部证明正文。

# Factoring the native generator gives exact division above the native depth and a uniform bound on the diagonal

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $r$ be sufficiently large and split. Set $S_K=\operatorname{Sel}_r(E/K)$ and $s=\tfrac12\dim S_K$. For $s\ge4$ choose the one regular tame mark $q$ for any prescribed depth $n$ from [the simultaneous native-slope theorem](../notes/2026-12-12-all-native-slopes-on-one-tame-prime-and-an-integral-trace-identity-over-ordinary-anticyclotomic-layers.md). Write $N_j$ for the native anticyclotomic layer of degree $r^j$, $T_i$ for the tame angular layer of degree $r^i$ and $F=N_jT_i$, $F'=N_jT_{i-1}$, where $0\le j\le i\le n$ and $i\ge1$. Use $P(D)=\operatorname{Sel}_{r^\infty}(E/D)$ and $H=\operatorname{Gal}(F/F')$.

For all strict inequalities $i>j$ we have, on the entire discrete group,
$$
                 N_H=r,\qquad rP(F)=\operatorname{res}P(F'),
                 \qquad \ker(\operatorname{cor}_{F/F'})=P(F)[r].
                                                               \tag{1}
$$
On the diagonal $i=j$, independently of its depth, we have
$$
           r(r-N_H)=0,\qquad r^2P(F)=r\operatorname{res}P(F'),
               \qquad r^2\ker(\operatorname{cor}_{F/F'})=0.       \tag{2}
$$
The norm and restriction statements also hold on the reflection fields. For either shape the kernel $M=\ker(\operatorname{cor}_{F/F'})$ over $K$ satisfies
$$
     (\sigma-1)^{r^j}M=0,\qquad
     \log_r |M|\le 2s r^j,                                     \tag{3}
$$
where $\sigma$ is a generator of the tame factor, and $\log_r$ measures the order over the full field $F$. This is the usual primary Selmer group of the top relative augmentation variety over $F'$; it has rank zero and hence equals its primary Tate–Shafarevich group. The bounds require no optimality of the pure native direction.

## The linear factors all have the same actual kernel

Let $\delta$ generate the native factor; use $\delta=1$ when $j=0$. Write $h=\sigma^{r^{i-1}}$ and $H=\langle h\rangle$. The local norm, torsion, invariant descent, equal corank and corestriction-surjectivity statements for this step are proved in the simultaneous native-slope theorem. In particular $M$ is finite. Identifying it with the Selmer group of the norm-kernel variety uses the connected norm kernel, global torsion vanishing, and local surjectivity of the norm on points. The norm element
$$
             N_H=\Phi_{r^i}(\sigma)
$$
annihilates $M$ by injectivity of restriction. Thus $M$ is a module over $\mathcal O_i=\mathbf Z_r[\zeta_{r^i}]$ via $\zeta_{r^i}\mapsto\sigma$, and $\pi=\sigma-1$ is a uniformizer. Put $d=r^j$ and for $0\le a<d$ define
$$
          f_a=\delta-\sigma^{a r^{i-j}}.
$$
The native factor has order $d$, so polynomial factorization over $\mathcal O_i$ gives
$$
                   \prod_{a=0}^{d-1}f_a=\delta^d-1=0
                              \quad \text{on }M.                  \tag{4}
$$
Every individual kernel on $M$ is precisely the original $S_K$ by restriction. Indeed $\delta\sigma^{-a r^{i-j}}$ generates a graph subgroup $B_a$ of order $d$. Its fixed field $C_a$ is cyclic of degree $r^i$ with faithful tame coordinate. Invariants on $P(F)$ descend to $P(C_a)$ by local norms and torsion vanishing. The image of $H$ in the quotient is its top subgroup of order $r$. There the full discrete trace acts by $r$, and the residual group of $C_a$ is the original residual group, by the simultaneous native-slope theorem. Hence $M^{B_a}=P(C_a)[r]=S_K$, as claimed. In particular $\pi$ kills $\ker f_a$ for every $a$.

If $f_1\cdots f_m z=0$ for commuting factors with $\pi$ killing each kernel, then $f_2\cdots f_m(\pi z)=0$ and induction gives $\pi^m z=0$. The length of the kernel of a product is at most the sum of the kernel lengths, by mapping successively to the intermediate images. Applying both statements to (4) proves (3).

## Evaluating the trace on the entire group

In $\mathcal O_i$ the ramification index is $e_i=(r-1)r^{i-1}$, and $h-1$ has valuation $r^{i-1}$. If $i>j$ both $r$ and $h-1$ kill $M$ by (3). For every $z\in P(F)$ we have $(h-1)z\in M$. In the expansion
$$
              N_H=r+\sum_{b=1}^{r-1}\binom{r}{b+1}(h-1)^b
$$
the linear coefficient is divisible by $r$ and the higher powers contain a second difference. Thus $N_H=r$ on $P(F)$. Surjective corestriction and injective restriction give (1).

If $i=j$, set $v=r^{i-1}$, so (3) reads $\pi^{rv}M=0$. Since $2(r-1)v\ge rv$, we have $r^2M=0$. Multiply the last trace expansion by $r$. Every term with $1\le b<r-1$ then kills $P(F)$, since its coefficient is divisible by $r^2$ and $(h-1)P(F)\subset M$. For $b=r-1$, the operator on $M$ after the first difference has valuation $e_i+(r-2)v=(2r-3)v\ge rv$. This proves $rN_H=r^2$ on $P(F)$ and the remaining statements of (2). In addition $rM$ is fixed by $H$, since $e_i+v=rv$. Quadratic descent to reflection invariants preserves these identities and corestriction-surjectivity because the norm commutes with the involution and $2$ is a unit.

In particular, for $j\ge1$ the consecutive tame steps from $i=j$ to $i=n$ give $r^{\,n-j+2}P(N_jT_n)=r\operatorname{res}P(N_jT_{j-1})$. Only the diagonal step can cost one extra factor of $r$ over this entire interval.