# R1821 — One trace-normalized third inverse in the full integral tower of every sifted conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-trace-normalized-third-inverse-in-the-full-integral-tower-of-every-sifted-conductor.md)。以下保留全部证明正文。

# One trace-normalized third inverse in the full integral tower of every sifted conductor

Use the [sifted primes](../notes/2026-12-11-four-small-cm-multipliers-and-one-bounded-generator-with-all-study-factors-admissible.md), the [fixed function and maps](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md) and [both ordinary axes](../notes/2026-12-11-the-connected-and-etale-ordinary-axes-of-the-fixed-rational-function-at-every-large-split-prime.md). Fix one such $q$ sufficiently large, a prime above it and its arithmetic CM generator $\lambda=\psi(\mathfrak q)$. Write $m=(q-1)/6$, $m_n=mq^{n-1}$. Take $a$ generating $\mathcal O_{K,\mathfrak q}^\times/\mu_6$ topologically. One can take a bounded generator $a_0$ at the first level and choose one of $a_0,a_0+\lambda$ for $a$. Indeed the two $m$th powers differ modulo $\lambda^2$ by $ma_0^{m-1}\lambda$ and lift the same sixth root modulo $\lambda$. At least one has nontrivial principal component modulo $\lambda^2$, which generates the principal units by the ordinary logarithm. Use a **single** such $a$ for all layers.

Write $G(P)=B(w(P))$, $w=1/x^3$, $\Delta H(P)=H([a]P)-H(P)$. On the union of all $E[\lambda^n]$ there is a unique function $H$ in characteristic zero satisfying
$$
      \Delta^3 H=G,\qquad H(0)=0,\qquad
      \sum_{P\in E[\lambda^n]\setminus E[\lambda^{n-1}]}H(P)=0
                                      \quad(n\ge1)                  \tag{1}
$$
and invariant under $\mu_6$. It is Galois equivariant over $K$. It satisfies the exact distribution relation
$$
             \sum_{[\lambda]P=Q} H(P)=\lambda H(Q)
                              \quad(Q\in E[\lambda^\infty]).        \tag{2}
$$
On the full kernel, **including the origin**, represent $H$ by the interpolation polynomial $H_n(w)$ of degree less than $1+(q^n-1)/6$. It has coefficients in $K$.

Use one fixed exceptional set $S$ as in the fixed-function and ordinary comparisons. Suppose that the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite at $q$ and at every prime divisor $p$ of $m$. Then
$$
                       H_n(w)\in\mathcal O_K[S^{-1}][w]
                                      \quad\text{for every }n.      \tag{3}
$$
This includes the connected integral structure at $\mathfrak q$, where the interpolation points coalesce. At every prime outside $S$ away from $q$, the order of $H_n$ modulo integral polynomials is **independent of $n$**, without any infinitude assumption on the primary groups. Its part at a rational $p\mid m$ is precisely (3) of the fixed-function calculation. At the two primes over $q$ the orders are nondecreasing under extension of the layer.

Thus if at arbitrarily large sifted conductors a single coefficient of any $H_n$ fails (3), then the original infinitude follows. All the possible good denominator primes tend to infinity. The layers and the two markings may be chosen separately for each conductor.

## The full integral model

Put $R=\mathcal O_K[S^{-1}]$ and
$$
       C_n(w)=w\prod_{P\in(E[\lambda^n]-0)/\mu_6}(w-w(P)).
$$
Then $R[w]/C_n$ is the coordinate ring of the invariant quotient of the full finite flat kernel. In fact $w$ is regular there since the poles are nonzero points of order three, disjoint in every good fibre. The monic polynomial lies in $R[w]$ by integrality and Galois stability and vanishes on the kernel by flatness. At every place other than $\mathfrak q$ the kernel is étale, the orbit coordinates are distinct, and this gives the isomorphism on geometric fibres. At $\mathfrak q$ the entire special kernel is supported on the origin, with local ring $k[t]/t^{q^n}$ in a smooth parameter $t$. Indeed $[\lambda]$ has zero differential and degree $q$ on reduction. The invariant ring has dimension $1+(q^n-1)/6$ by the averaging idempotent and the generic rank. The powers of $w$ from zero through $(q^n-1)/6$ have distinct leading degrees $0,6,\ldots,q^n-1$, so they are a basis. Nakayama and equality of the locally free ranks prove the isomorphism at this last place as well. This argument also shows why interpolation with an arbitrary separated set of characteristic-zero values need not be integral at $\mathfrak q$.

The polynomials $C_n$ divide $C_{n+1}$ integrally. Once (1) is constructed, $H_{n+1}\bmod C_n=H_n$, which proves the monotonicity of the denominator orders.

## Normalization and distribution in characteristic zero

By (2) of the ordinary axes calculation the sum of $G$ on every kernel is zero. Thus every primitive shell has sum zero, and modulo rotations it is one cycle of length $m_n$. The difference $\Delta$ is invertible on sum-zero functions over the field of characteristic zero. This proves existence and uniqueness on each shell, as well as equivariance since all the operators are over $K$. For nonzero $Q$ the difference between the two sides of (2) is killed by $\Delta^3$, using (2) there for $G$. Its sum on each primitive shell is zero by (1), as the successive primitive shells map onto one another with full fibres. Hence it vanishes. At $Q=0$ this is the first shell normalization.

## The good primes away from the tower prime

On a primitive shell of length $m_n$, in a split coefficient ring, the trace-zero vectors are exactly the image of $\Delta$ integrally. For a scalar $c$, integrality of $cH$ on this shell is equivalent to
$$
                      cG\in\Delta^4 O^{m_n}.                        \tag{4}
$$
Indeed if $cH$ is integral its exact zero sum puts it in $\Delta O^{m_n}$. Conversely applying $\Delta$ to an integral fourth preimage gives the unique normalized third preimage. All such assertions descend under faithfully flat unramified extension at places away from $q$.

If the residue characteristic does not divide $m_n$, the sum-zero module has an integral difference inverse. If $p\mid m$, the sum over fibres to the first shell carries $G$ on the $n$th shell to $\lambda^{n-1}G$ on the first by (2) for $G$. Here $\lambda$ is a unit. This pushforward induces an isomorphism on the quotients by $\Delta^4$ over $O$ at $p$. Indeed the kernel subgroup has order $q^{n-1}$ prime to $p$. Its average splits off the invariant summand on which pushforward is an isomorphism, and on the complement $\Delta$ is invertible since $\sigma^{m}-1$ is invertible there, with $\sigma=[a]^*$. This last assertion follows from the integral trace-kernel inverse for that subgroup. The original first-shell order therefore persists unchanged. The full étale model is the product over the shells and the origin. This proves the unconditional orders away from $q$ and their vanishing under the stated hypotheses.

## The two primes above the tower prime

Assume the usual $q$-primary group infinite. Then $r_q\ge4$ by rank two, cofiniteness and parity. At the connected prime the ordinary axes result gives $G=\Delta^4 J$ on the formal group with $J$ integral and invariant over the completed unramified coefficients. Every connected kernel lies in that formal neighborhood. More precisely a formal series evaluates in its complete integral coordinate ring, since the reduction of the local parameter is nilpotent there. The restriction of $\Delta J$ to each full kernel is integral, has zero sum separately on each characteristic-zero shell by permutation, and vanishes at the origin. By uniqueness it is the desired $H$. The full integral model and descent of integrality give (3) at $\mathfrak q$.

At the conjugate prime the same $\lambda$ is the étale CM generator. The other assertion of the ordinary axes calculation, now with the markings exchanged, gives integral fourth preimages on every primitive shell. Equation (4) gives the integral normalized third preimages there. The étale orbit coordinates are separated, so (3) holds there too. This completes the proof.

## The one formal limit at the connected place

Under (3) obtained above, the polynomials at the connected place converge coefficient by coefficient to the formal series of $\Delta J$. In fact $C_n\bmod\mathfrak q=w^{1+(q^n-1)/6}$ and $C_{n+1}/C_n$ reduces to $w^{m_{n+1}}$. All the nonconstant shell factors are in the maximal ideal $(\lambda,w)$, so $C_n\in(\lambda,w)^{n+1}$. The formal quotient by $C_n$ agrees with the full kernel quotient by distinguished division. Thus $H_n-\Delta J$ belongs to $(\lambda,w)^{n+1}$, using $w$ as the formal rotation parameter. In the characteristic-zero logarithm the limit is forced to be
$$
           \sum_{j\ge1}\frac{[z^{6j}]\,G(\exp_E z)}
                              {(a^{6j}-1)^3}\,z^{6j}.
$$
Here $[a]$ acts by $z\mapsto az$ and the constant is zero. The same formula applies for any choice of topological generator and is independent of formal multiplicative coordinates. This is convergence of the actual global interpolation polynomials at the connected place. It gives no uniform archimedean bound on their coefficients that would force a denominator at a good place.
