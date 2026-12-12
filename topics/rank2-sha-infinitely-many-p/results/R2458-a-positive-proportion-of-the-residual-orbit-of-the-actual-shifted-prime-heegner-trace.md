# R2458 — A positive proportion of the residual orbit of the actual shifted-prime Heegner trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-positive-proportion-of-the-residual-orbit-of-the-actual-shifted-prime-heegner-trace.md)。以下保留全部证明正文。

# A positive proportion of the residual orbit of the actual shifted-prime Heegner trace

Use the coefficient-$225$ modular map $f:X\to E$, $F=\mathbf Q(\sqrt{-11})$, and its fixed conductor-one CM point $x$ of [the first two cyclic derivatives](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). The underlying elliptic curve has $j$-invariant $-32768$, and $f(x)=0$. At a prime $\ell$ inert in both $F$ and the CM field of $E$, take the neighbor $x_\ell$, write $P_\ell=f(x_\ell)$ and $H_\ell=F[\ell]$. Suppose $\ell+1=pg$ with $p$ prime, and let $D/F$ be the cyclic degree-$p$ subfield of $H_\ell$. Write $R=\operatorname{Tr}_{H_\ell/D}P_\ell$. It has trace zero to $F$.

Take $\ell\le X$, $p>X^{0.67}$, on the fixed shifted progression in [the nontorsion trace theorem](../notes/2026-12-10-the-exact-order-p-heegner-trace-of-a-fixed-class-number-one-cm-point-on-the-shifted-prime-pairs.md). On every such pair with $R$ nontorsion,
$$
 k_{\ell,p}:=\dim_{\mathbf F_p}
     \mathbf F_p[\operatorname{Gal}(D/F)](R\bmod p)
 \ \ge\
 \left(\frac1{134}-
   O_E\left(\frac{\log\log(3p)}{\log p}\right)\right)(p-1).           \tag{1}
$$
The ambient mod-$p$ group is the actual $E(D)/pE(D)$. In the notation of the first two cyclic derivatives, $b=\operatorname{ord}_{\sigma-\sigma^{-1}}(R)$ in the integral norm-zero lattice satisfies $k_{\ell,p}=\max(0,p-1-b)$. In particular all the actual derivatives $D_jR$ with
$$
     \left(\frac{133}{134}+
        O_E\left(\frac{\log\log(3p)}{\log p}\right)\right)(p-1)
                          <j<p
$$
are nonzero modulo $p$, where a sufficiently large positive constant in the threshold is understood. On the old good subfamily $b$ is even as well. The previous shifted-prime result supplies $\gg X/\log X$ pairs after its exceptional sets, hence infinitely many distinct study primes for (1). More generally if $g\le p^\eta$ for some $\eta<1/2$ and $R$ is nontorsion, the proportion $1/134$ may be replaced by $1/2-\eta$ with the same error.

If $t_p$ of the good auxiliary conductors occur for the same $p$, over the compositum of their cyclic degree-$p$ fields the joint residual span of these actual traces and their conjugates has dimension at least
$$
                         \sum_\ell(k_{\ell,p}-1).                     \tag{2}
$$
Only the at most one-dimensional fixed space of each individual residual orbit can enter relations across different conductors.

Before the partial trace there is a uniform assertion for every sufficiently large prime $p$. One may choose an admissible $\ell$ with $p\mid\ell+1$ such that in $E(H_\ell)/p$ the orbit of $P_\ell$ under the subgroup of order $p$ spans dimension at least $(1/2-o(1))(p-1)$. This last assertion does not assert that all these independent vectors survive the trace to $D$.

## A fixed positive height gap

The rational prime $7$ is inert in $F$ since $-11$ reduces to the nonsquare $3$ modulo $7$. It is a good prime for $E$. At every conductor prime to $7$, the unique prime of $F$ above $7$ splits completely in the ring class field: the corresponding ideal is principal with rational generator $7$, a unit at the conductor, so its invertible ideal class in that order is trivial. The same complete splitting holds in any compositum of these fields.

There is a constant $c>0$ such that a nontorsion point in any of these fields has $\widehat h\ge c$. Indeed all its conjugates over $F$ are locally in the same unramified quadratic extension $F_7/\mathbf Q_7$. The residue group $E(\mathbf F_{49})$ has fixed finite size $N$. For a point of degree $d$ the normalized off-diagonal local discrepancy at $7$ is at least $\log7\,(1/N-1/d)_+$ by counting coincident reductions. The place has weight one. The global Baker–Petsche height-discrepancy inequality, with error $(\frac12\log d+16/5)/d$ for $j_E=0$, gives a positive lower bound for all sufficiently large degrees. For the bounded degrees Northcott's theorem gives a positive lower bound for nontorsion points. Also the torsion of the entire compositum injects into the finite torsion of $E(F_7)$, so it has order prime to all sufficiently large study primes.

[M. Baker and C. Petsche, *Global discrepancy and small points on elliptic curves*, Theorem 8.](https://arxiv.org/pdf/math/0507228)

## Size of the actual geometric input

The height of each $P_\ell$ is $O_E(\log(2\ell))$. Here and below the fixed curve $X$, map $f$ and CM center are included in the constant. One direct verification uses the monic polynomial $\Phi_\ell(-32768,Y)$ for the $j$-invariants of the neighbors. Their conductor-$\ell$ order has class number $\ell+1$ since $\ell$ is inert and the fixed order has class number one and units $\{\pm1\}$. The $\ell+1$ distinct neighbor $j$-values are conjugate over $F$, so form the entire root set. Their individual absolute logarithmic height is the logarithmic Mahler measure of that monic integer polynomial divided by $\ell+1$ (equivalently use the transitive action over $F$ and $j(x)\in\mathbf Q$). Bröker–Sutherland's coefficient bound gives $\log\|\Phi_\ell(-32768,Y)\|_2\ll \ell\log(2\ell)$, which bounds its log Mahler measure. On the fixed modular curve a sufficiently large multiple of $j^*\mathcal O(1)$ minus the pullback of a symmetric ample line under $f$ is ample. The height machine thus gives $\widehat h(f(x_\ell))\ll 1+h(j(x_\ell))$. Finally the triangle inequality for the Néron–Tate norm gives
$$
                   H_R:=\widehat h(R)\ll_E g^2\log(2\ell).             \tag{3}
$$
[R. Bröker and A. Sutherland, *An explicit height bound for the classical modular polynomial*.](https://arxiv.org/abs/0909.3442)

## Integral combinations of the conjugates

Let a cyclic group of prime order $p$ act on a number field containing a nontorsion trace-zero point $U$. Assume that its ambient field has the fixed nontorsion height gap $c$ above and no $p$-torsion. For a generator $\sigma$ the first $p-1$ conjugates $\sigma^iU$, $0\le i<p-1$, are independent modulo torsion over $\mathbf Z$. Indeed the rational group ring on the norm-zero quotient is the field $\mathbf Q(\zeta_p)$ and the cyclic submodule generated by $U$ is nonzero.

Choose an integer $B\ge1$ with $8(p-1)B^2\widehat h(U)<cp^2$, and choose coefficients $a_i$ independently and uniformly in $[-B,B]\cap\mathbf Z$. The mean height of $\sum a_i\sigma^i U$ is at most $(p-1)B^2\widehat h(U)$: the mixed terms in the quadratic height average are zero. At least half the coefficient vectors give height at most twice this bound. Their images modulo $p$ are pairwise distinct. For if two coincided their difference, nonzero modulo torsion by independence, would be a $p$-multiple of a nontorsion point; its height would be at least $cp^2$. The inequality $\widehat h(A-B')\le2\widehat h(A)+2\widehat h(B')$ gives the opposite strict bound. Consequently the dimension $k(U)$ of the residual cyclic orbit satisfies
$$
                  p^{k(U)}\ge (2B+1)^{p-1}/2.                         \tag{4}
$$
In particular when $p/\widehat h(U)$ tends to infinity one may take $B$ a sufficiently small fixed multiple of $\sqrt{p/\widehat h(U)}$, rounded down, obtaining
$$
       \frac{k(U)}{p-1}\ \ge\
             \frac{\log(p/\widehat h(U))}{2\log p}
                                -O_E(1/\log p).                       \tag{5}
$$

Apply this with $U=R$. Since $g\le 2X^{0.33}$ and $p>X^{0.67}$, (3) gives $H_R\ll_E p^{66/67}\log(2p)$. Substitution in (5) proves (1), as well as its general-$\eta$ version. In the local norm-zero lattice $A$ of the cyclic trace note, $\sigma-1$ and $\sigma-\sigma^{-1}$ generate the same maximal ideal of $\mathbf Z_p[\zeta_p]$, and $p$ has valuation $p-1$. The inclusion $A/pA\hookrightarrow E(D)/p$ is injective since the norm kernel is saturated. A vector of valuation $b$ in this free module generates a cyclic submodule of dimension $\max(0,p-1-b)$ upon reduction. The derivative criterion in that note now gives the asserted nonzero high derivatives.

For (2), the $D_\ell$ for distinct $\ell$ have jointly independent degree-$p$ groups. Each one is totally ramified at its private conductor prime and the others are unramified there; inductively each is disjoint from the preceding compositum. In the compositum $C$, the inclusion $E(D_\ell)/p\hookrightarrow E(C)/p$ is injective: a $p$-division point there is unique since $E(C)[p]=0$, hence descends if its multiple is fixed. Let $V_\ell$ be the residual orbit of $R$ in this common space. In a relation $\sum x_\ell=0$ with $x_\ell\in V_\ell$, apply $\sigma_\ell-1$ on the private factor: it fixes every other summand, so $(\sigma_\ell-1)x_\ell=0$. The finite cyclic module $V_\ell$ over $\mathbf F_p[\sigma_\ell-1]$ has invariant space of dimension one when nonzero. Thus the kernel of the sum map has dimension at most the number of nonzero summands, proving (2).

## The full neighbor before the trace

For any large $p$ take a prime $\ell\equiv-1\bmod 3960p$ with $\ell\ll p^L$ for an absolute $L$, by Linnik's least-prime theorem in an arithmetic progression. It is inert in both quadratic fields and $\ell\ne7$. The ring class group is cyclic of order $\ell+1$, acting transitively with trivial stabilizer on the marked neighbors; let $\tau$ generate its subgroup of order $p$. If $(\tau-1)P_\ell$ were torsion, that torsion would be fixed by $\tau$ for all large $p$, since all torsion is in the fixed finite local torsion group and its automorphism group has bounded order. Iterating the action would give $[p](\tau-1)P_\ell=0$ and hence $(\tau-1)P_\ell=0$. The $p$ distinct points of the $\tau$-orbit of $x_\ell$ would then share one value of $f$, contrary to $p>\deg f$. Thus $U=(\tau-1)P_\ell$ is nontorsion, has zero norm for this subgroup, and has height $O_E(\log(2p))$. Formula (5) gives proportion $1/2-O_E(\log\log(3p)/\log p)$ for its orbit, contained in that of $P_\ell$.

[T. Xylouris, *On Linnik's constant*.](https://arxiv.org/abs/0906.2749)

For the projected trace, the earlier implication to vanishing of the full usual primary group requires $b=0$. Estimate (1) bounds the lost residual degrees on a positive-proportion scale and identifies many nonzero actual cyclic derivatives on the same shifted-prime pairs. Its numerical bound on $b$ still permits positive even valuations.