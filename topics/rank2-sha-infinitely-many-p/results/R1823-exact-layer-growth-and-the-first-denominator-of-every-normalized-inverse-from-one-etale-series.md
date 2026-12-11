# R1823 — Exact layer growth and the first denominator of every normalized inverse from one étale series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-exact-layer-growth-and-the-first-denominator-of-every-normalized-inverse-from-one-etale-series.md)。以下保留全部证明正文。

# Exact layer growth and the first denominator of every normalized inverse from one étale series

Use the [self-dual integral Fourier law](../notes/2026-12-11-a-self-dual-integral-fourier-law-and-equal-denominators-at-both-primes-in-the-entire-cm-tower.md) for $E=E_{225}$, $q=\lambda\rho$ with the arithmetic CM generators, $G=B\circ w$ and $a$ generating $\mathcal O_{K,\mathfrak q}^{\times}/\mu_6$ topologically. Work at the place $(\rho)$, where $E[\lambda^n]$ is étale. Choose compatible primitive points $Q_n$ with $[\lambda]Q_{n+1}=Q_n$. Push the unit restriction of the measure
$$
          b+q^n\mathbf Z_q\longmapsto
                       \lambda^{-n}G([b]Q_n)
$$
to principal units. Write its series as $\Theta(T)=\sum_{j\ge1}\theta_j T^j$ over the completed unramified integers $W$, using $1+T$ for the principal component of the acting generator. Here the action on the point index uses the embedding at $(\lambda)$ and the coefficient valuation uses $(\rho)$. The total unit mass is zero.

For $d\ge1$ let $\kappa_d(n)$ be the least $h\ge0$ such that $q^h H^{[d]}_{\lambda,a,n}$ has integral coefficients at both primes above $q$. For $1\le d<q$ one has at **every** $n\ge1$
$$
      \kappa_d(n)=\max(0,n-1-b_d),\qquad
            b_d=\min_{1\le j\le d}v_q(\theta_j).                    \tag{1}
$$
The convention for infinite $b_d$ gives zero at every level. Finite $b_d$ gives its first failure at level $2+b_d$, with both coefficient primes appearing at once and no change in the growth rate thereafter. Neither changing the point generator nor changing the topological generator affects $b_d$.

In particular $\kappa_3$ uses just the two coefficients $\theta_2,\theta_3$ since $\theta_1=0$. A failure for arbitrarily large split $q$ implies the desired finiteness for infinitely many study primes, regardless of the factorization of $(q-1)/6$. In this criterion only the two places above $q$ are tested.

## An integral proof with arbitrary normalization order

On the primitive layer in the étale algebra, $\Delta=[a]^*-1$ has image the sum-zero lattice, including when $q$ divides the orbit order. The same argument as for the normalized third inverse shows that the denominator exponent at this shell is the order exponent of the class of its $G$-tuple modulo $\Delta^{d+1}$. Namely multiplying the normalized inverse by a scalar gives an integral tuple if and only if its exact zero sum allows a further integral difference preimage, which is equivalent to divisibility of the scaled $G$ by $\Delta^{d+1}$. All nontrivial tame components of this quotient vanish, because $\Delta$ is a unit there. The trivial tame projection equals the principal-unit pushforward up to unit factors, including the six rotations and $\lambda^n$. Reversal of the cyclic index changes a power of the difference by a unit.

Consequently the obstruction at level $n$ has the exact order of $\Theta$ in
$$
                  W[T]/(T^{d+1},(1+T)^{q^{n-1}}-1).               \tag{2}
$$
Indeed the preceding argument proves this for the primitive shell. All earlier shells have quotient maps from (2) at level $n$, and the origin contributes zero. Their product therefore has the same order. The equality at the connected place is the integral Fourier law. All operations involve finite free lattices or exact quotient modules, so the unramified extension used to split the étale kernel does not change these orders.

When $d<q$, the relation in (2) generates the ideal $(q^{n-1}T)$ modulo $T^{d+1}$, by the binomial coefficients and the invertible constant term after factoring. This gives (1). A change of primitive point translates the measure by a unit group element and a change of generator substitutes $(1+T)^u-1$ with $u$ a $q$-adic unit, possibly including inversion. Both preserve the successive content ideals when the constant coefficient is zero.

## The exact formula also beyond degree $q$

For arbitrary $d$ put $z=q^{n-1}$, and use the rational power series with constant term one
$$
                 L_z(T)=\frac{zT}{(1+T)^z-1}.
$$
Then the full formula is
$$
       \kappa_d(n)=\max\left(0,n-1-
                   \min_{1\le i\le d} v_q([T^i]L_z(T)\Theta(T))\right).
                                                                    \tag{3}
$$
Indeed the unique characteristic-zero truncated quotient of the scaled $\Theta$ by $(1+T)^z-1$, determined through degree $d-1$, is integral exactly when the scaled class is zero in (2). Factoring $zT$ gives (3). This avoids discarding any binomial terms in deep inverse order.

At each fixed $d$, if $\Theta$ has a nonzero coefficient through degree $d$, then for all sufficiently large $n$ the term subtracted from $n-1$ in (3) is exactly
$$
                   \min_{1\le i\le d}v_q
                    \left([T^i]\frac{T}{\log(1+T)}\,\Theta(T)\right).
$$
Indeed the factors $L_z$ converge coefficientwise in $\mathbf Q_q$ to $T/\log(1+T)$, and multiplication by this series is invertible over the fraction field. At least one limiting coefficient in the window is nonzero. The minimum valuation on the finite window is thus eventually constant. If the entire window vanishes then $\kappa_d(n)=0$ for every $n$ by (3). The smallest positive inverse order producing unbounded denominators is exactly the order of $\Theta$, with infinity allowed.

The [two-axis Selmer bound](../notes/2026-12-11-the-connected-and-etale-ordinary-axes-of-the-fixed-rational-function-at-every-large-split-prime.md) gives $\operatorname{ord}\Theta\ge 2+\operatorname{corank}_{\mathbf Z_q}\Sha(E/\mathbf Q)[q^\infty]$. In particular the latter corank being positive forces $\kappa_3(n)=0$ for every $n$ by even parity. The order bound need not be an equality for this one restricted direction. The formulas detect precisely what the actual normalized inverse supplies.
