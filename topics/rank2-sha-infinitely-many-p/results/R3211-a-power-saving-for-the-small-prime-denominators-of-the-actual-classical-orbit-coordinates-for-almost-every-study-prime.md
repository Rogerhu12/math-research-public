# R3211 — A power saving for the small-prime denominators of the actual classical orbit coordinates for almost every study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-power-saving-for-the-small-prime-denominators-of-the-actual-classical-orbit-coordinates-for-almost-every-study-prime.md)。以下保留全部证明正文。

# A power saving for the small-prime denominators of the actual classical orbit coordinates for almost every study prime

Let $q_b\in J[\Gamma_{b-1}]$ be the global coordinates of the Artin tame sum in the orbit of the integral Eisenstein tame sum for the original $E_{225}$. Use the [fixed base field and genuine reference lattice](../notes/2026-12-13-global-descent-of-the-classical-orbit-quotients-and-the-exact-local-index-of-the-genuine-eisenstein-reference-lattice.md). Retain the fixed excluded set $S$ and [external denominator exponents](../notes/2026-12-13-the-exact-external-denominator-of-the-descended-classical-orbit-quotient-and-its-stabilization-at-every-fixed-external-prime.md) $h_v(b)$. All logarithms below are real.

Uniformly in the strong-ray study prime $p$, depth $b\ge2$ and $T\ge1$,
$$
 \sum_{\substack{v\mid\ell,\ \ell\notin S\cup\{p\}\\
                           \operatorname{ord}_p(\ell)>T}}
       h_v(b)\log\mathrm N v
                     \ll_J \frac{b\,p^{b-1}\log p}{T}.                 \tag{1}
$$
The fixed forms and old markings are implicit in the bound. In particular take fixed $\delta,\theta>0$ with $\delta+2\theta<1$. Apart from $O(X^{\delta+2\theta}/\log X)$ rational primes $p\in[X,2X]$, every strong-ray study prime in that interval satisfies
$$
 \sum_{\substack{v\mid\ell,\ \ell\notin S\cup\{p\}\\\ell\le X^\delta}}
               h_v(b)\log\mathrm N v
                       \ll_J b\,p^{b-1-\theta}\log p .                  \tag{2}
$$
The exceptional set is independent of $b$. At the same primes, (1) also controls the contribution from arbitrary large $\ell$ outside at most $p^{\theta+o(1)}$ residue classes modulo $p$. Accordingly a contribution of order $p^{b-1}\log p$ at a fixed depth can only persist on large external primes in those few residue classes.

## Size of an integral reference resolvent

For $1\le j\le b-1$ put $a=j+1$, $n=p^j$, and choose a primitive character $\chi$ of the cyclic group of order $n$. Work with the actual integral $C_a(x)$ at its own conductor depth and set
$$
                 W_j=\sum_x\chi(x)^{-1} C_a(x),\qquad M_j=J(\mu_n).
$$
This is a nonzero algebraic integer over $M_j$, by the complete reference resolvent calculation. Under the subgroup of the compositum $M_jJ_a$ fixing $M_j$, its conjugates differ by $n$-th roots of unity because the action on $C_a(x)$ is a translation in the cyclic group. Thus for a place $w$ of $M_j$ unramified over its underlying rational prime $\ell\notin S\cup\{p\}$, $v_w(W_j)$ is independent of the extending place. We normalize by $v_w(\ell)=1$. The norm bound below also works when $M_j$ and $J_a$ intersect.

At any complex embedding the absolute value of a single Eisenstein form evaluation used in $C_a(x)$ is $O_J(p^a)$. To check the dependence at the cusps, the target CM order has conductor at most $c_0p^a$ for a fixed old $c_0$: a cyclic isogeny of degree $p^a$ from the fixed CM curve ensures its endomorphism lattice contains $p^a$ times the old order. A reduced complex period ratio for this target thus has imaginary part $O_J(p^a)$, by the usual binary quadratic form expression $\operatorname{Im}z=\sqrt{|D|}/(2A)$ with $A\ge1$. The fixed holomorphic form is bounded in each of its finitely many cusp expansions. Its invariant pointwise Petersson norm in weight one is consequently $O_J(p^{a/2})$ on these targets. The calibrated differential has lattice area equal to a fixed source area divided by $p^a$. Its inverse square root gives one more factor $p^{a/2}$ in the value. All Galois conjugates have the same degree of isogeny, and only finitely many source areas, old forms and old levels occur. This proves the bound, including the Eisenstein constant terms.

There are $p-1$ terms in each $C_a(x)$ and $n=p^{a-1}$ terms in $W_j$. It follows that every archimedean conjugate of $W_j$ is $O_J(p^{2a})$. By its global integrality and the product formula in $M_jJ_a$, dividing by $[M_jJ_a:M_j]$ and using the equality of valuations above each $w$, we get
$$
        \sum_{\ell\notin S\cup\{p\}}\sum_{w\mid\ell}
                           v_w(W_j)\log\mathrm Nw
                \ll_J [M_j:\mathbf Q]\,a\log p
                \ll_J \varphi(p^j)a\log p .                            \tag{3}
$$
No lower bound on an individual Hecke $L$-value is used.

## Residue-degree savings in the scalar coordinate denominator

For $v\mid\ell$ the denominator of $q_b$ is the largest negative valuation amongst its finite character components. The trivial component is zero. For exact order $p^j$ use the primitive quotient at depth $a=j+1$, whose denominator is bounded at each $w\mid v$ by $v_w(W_j)$ since its numerator resolvent is an algebraic integer. For sufficiently large $p$, $J$ and $\mathbf Q(\mu_{p^j})$ are linearly disjoint: $J$ is unramified at $p$ while every nontrivial subfield of the cyclotomic field is totally ramified there. Hence varying the primitive character for this fixed $j$ permutes all the conjugate choices of $w$ over $v$ (and the angular-field ambiguity in the resolvent is a root of unity). In particular the maximum can be bounded using all $w$ of this one $M_j$. The same conclusion follows by allowing the bounded number of old conjugacy orbits.

For each $w$ over $v$, its residue degree over $\mathbf Q$ is a multiple of $\operatorname{ord}_{p^j}(\ell)$, since its residue field contains the $p^j$-th roots of unity. Therefore
$$
           \log\mathrm N v\le
             \frac{[J:\mathbf Q]}{\operatorname{ord}_{p^j}(\ell)}
                                        \log\mathrm N w .
$$
Replace the maximum by the sum, use $\operatorname{ord}_{p^j}(\ell)\ge\operatorname{ord}_p(\ell)$ and apply (3). Summing $\sum_{j<b}(j+1)\varphi(p^j)\le b p^{b-1}$ proves (1).

Finally put $Y=X^\delta$, $T=X^\theta$. If some prime $\ell\le Y$ has $\operatorname{ord}_p(\ell)\le T$, then $p$ divides $\prod_{\ell\le Y}\prod_{1\le k\le T}(\ell^k-1)$. The log of this positive integer is $O(YT^2)$ by the elementary Chebyshev upper bound for $\sum_{\ell\le Y}\log\ell$. Each such $p\in[X,2X]$ contributes at least $\log X$, proving the exceptional-set assertion and (2). For each remaining $p$, the number of units of order at most $T$ modulo $p$ is at most $T\tau(p-1)=p^{\theta+o(1)}$ by cyclicity. The possible uncontrolled primes must lie in these classes and exceed $X^\delta$. This does not yet control their total height or prove infinitude of successful study primes.
