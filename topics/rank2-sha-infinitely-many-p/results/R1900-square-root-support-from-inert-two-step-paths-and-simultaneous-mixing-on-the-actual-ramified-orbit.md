# R1900 — Square-root support from inert two-step paths and simultaneous mixing on the actual ramified orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-square-root-support-from-inert-two-step-paths-and-simultaneous-mixing-on-the-actual-ramified-orbit.md)。以下保留全部证明正文。

# Square-root support from inert two-step paths and simultaneous mixing on the actual ramified orbit

Use the [fixed CM list](../notes/2026-12-11-a-fixed-cm-list-with-simultaneous-full-order-in-every-rational-projection-of-the-cluster.md) in either of the two prime cluster constructions there. Let $w=d_w n-1$, $q=d_q n-1$ be distinct cluster members with $(-w/q)=-1$. Write $\mathcal X_w$ for the level $N=24300$ marked geometric supersingular set and $\mathcal R_w$ for the **specific complete rational orbit of discriminant $-w$**, with a fixed marking root as in [the Frobenius-pair tensor](../notes/2026-12-11-the-integral-tensor-of-frobenius-pairs-its-full-prime-power-bound-and-an-absolute-twelve.md). Let $f_p$ be the projection of $f_w$ in the CM list calculation to $E(\mathbf F_w)[p]$, identified with $\mathbf F_p$, for $p\mid n$.

We prove, with positive constants independent of $w,q,p$ in this family,
$$
       \min_{c\in\mathbf F_p}
       \#\{y\in\mathcal X_w:f_p(y)\ne c\}\gg\sqrt w.                \tag{1}
$$
Consequently for all but $o(h(-w))$ sources $x$ **inside $\mathcal R_w$**, for every admissible $q$ in the cluster and every $p\mid n$ simultaneously,
$$
    \min_{c\in\mathbf F_p}
      \#\{U\in\mathbf P^1(\mathbf F_q):f_p(y_U)\ne c\}
                          \gg \sqrt w.                            \tag{2}
$$
Here $y_U$ is the actual marked quotient of $x$ by $U$. One can count unordered Frobenius pairs instead with a factor of two. At each such source, removing fewer than a sufficiently small fixed multiple of $\sqrt w$ pairs still leaves differences of the remaining rational values generating the **entire** $E(\mathbf F_w)[n]$.

The distinction from mixing on the full graph is important. The source set has size about $\sqrt w$ up to the class number factor. We need an actual square-root lower bound in (1) with no logarithmic loss, even for the smallest factors of $n$.

## 1. A range of distinct CM reductions

Set $F_0=\mathbf Q(\sqrt{-71})$. Start from the entire fixed orbit $\mathcal D$ of order conductor $b$ in $F_0$ used in the fixed list, with one marking orientation. At least one reduction there has $f_p\ne0$ for every $p\mid n$. All these reductions and the isogenies out of them use one common place in characteristic $w$, extended to an algebraic closure. Work first with the geometric curves in characteristic zero. For each $m$ prime to $bN$ use the fully descending neighbors, taking one step for each valuation of $m$ at the respective primes, always increasing the conductor. These give the complete marked orbit of conductor $bm$. Every endpoint determines its starting vertex and its preceding path for a prescribed ordering of the steps, by the unique ascending isogeny at each prime dividing the extra conductor. The CM orders have only scalar sign units.

For some fixed $c_0>0$ the reductions of **all these endpoints together**, for $m\le c_0\sqrt w$, are distinct. We give the argument since the initial order being fixed saves a factor in the range. Write $A_i$ for the finitely many starting curves. Between every pair fix an $F_0$-linear isogeny in characteristic zero, ignoring markings for this comparison. All have bounded degree independent of $w$. If $g_i:A_i\to B_i$ of degrees $m_i$ give two endpoints with the same reduction, take a marked isomorphism $\iota$ of the reductions. Compose
$$
      \bar g_2^\vee\,\iota\,\bar g_1
$$
with a fixed isogeny back to $\bar A_1$. The resulting endomorphism $\alpha$ of $\bar A_1$ has norm at most $C m_1 m_2$. It commutes with the fixed CM order if $c_0$ is small enough. Indeed with $u$ a fixed generator, a nonzero commutator $[u,\alpha]$ lies in the division radical at $w$ since the residue ring is a field. Its positive integer norm is divisible by $w$ and at most $4\operatorname{Nrd}(u)\operatorname{Nrd}(\alpha)<w$. This proves commutation.

The centralizer is $F_0$, so $\bar g_2^\vee\iota\bar g_1$ lifts as a rational homomorphism by composing with the inverse of the fixed comparison. It lifts integrally: its rational Hom denominators are prime to $w$ since the fixed inverse and the index of the fixed order in the maximal order are. At all other primes use specialization on torsion, or cancel a denominator by factoring a numerator killing the full corresponding torsion through multiplication by that denominator. Now compose the lift on the left with $g_2$, on the right with $g_1^\vee$, and divide by $m_1m_2$. The same cancellation applies since the reduction is exactly $\iota$. This gives a degree-one isomorphism preserving the marking by specialization on $N$-torsion. Thus the original marked endpoints were equal. This establishes the distinctness assertion, including across different starting curves.

## 2. The first steps at split elliptic primes

At good primes $l\ne w$ we have $T_l f_p=a_l(E) f_p$ on the whole graph by the Hecke relation for the cusp-cleared map and its Frobenius conjugate. First use squarefree products $u$ of primes split in $K=\mathbf Q(\sqrt{-3})$ outside the fixed bad set (including $b,N,71$). Trace the downward endpoints of conductor $bu$ back separately to each member of $\mathcal D$. The resulting vector is
$$
                \prod_{l\mid u}(a_l(E)-H_l)
                     \big(f_p|_{\mathcal D}\big),                  \tag{3}
$$
where $H_l=0$ for $l$ inert in $F_0$, and $H_l=\sigma_l+\sigma_l^{-1}$ for $l$ split in $F_0$, acting on the fixed old class set. This follows by subtracting the horizontal lines at a new prime and commuting their Artin translations through the preceding traces. No order is divided out.

Call $l$ usable if its factor in (3) is invertible. At each product of usable primes some descending endpoint has nonzero value. Failure of invertibility implies that $a_l(E)$ lies modulo $p$ in the roots of a fixed monic polynomial, for example
$$
                  X\prod_{\xi^{|\mathcal D|}=1}
                           (X-\xi-\xi^{-1}).
$$
In a dyadic range $T\le l<2T$ the count of excluded split primes is
$$
                            O(T/p+\sqrt T).                         \tag{4}
$$
Indeed for split primes the CM Frobenius is an algebraic integer in $K$ of norm $l$, so $4l=a_l^2+3v^2$ with $v$ integral. There are $O(1+\sqrt T/p)$ possible traces for the bounded number of forbidden residues and $O(\sqrt T)$ choices of $v$. We may exclude $l=p$ separately. In particular the sum of reciprocals of excluded primes up to $w$ is bounded uniformly because $p\ge n^\delta$.

## 3. Two steps at every inert elliptic prime

Suppose a current endpoint has nonzero $f_p$. Take a new prime $l$ inert in $K$, outside the excluded fixed set, distinct from $p,w$. At least $l-1$ lines are descending, since there are at most two horizontal lines. At each of their targets the sum over **all** $l+1$ outgoing lines is zero by $a_l=0$. The unique upward line contributes the nonzero value at the current endpoint. Hence at least one further descending line has nonzero value. The resulting $l-1$ or more grandchildren are distinct by the unique ascent, with all paths considered in characteristic zero before reduction. Repeat at distinct inert primes. For each
$$
              m=u v^2\le X=c_0\sqrt w
$$
with $u$ as in Section 2 and $v$ squarefree supported on these inert primes, the number of nonzero endpoints is at least $\prod_{l\mid v}(l-1)$. By Section 1 the lower bounds can be **added** over $m$.

## 4. Recovering the whole square root

Here is a direct lower bound for that weighted count. Fix a sufficiently small constant $\theta>0$. Make squarefree choices $u_0,v$ from primes at most $X^\theta$, split usable for $u_0$ and inert for $v$, omitting the fixed exclusions and $p$. Give each choice mass
$$
                   \frac1{u_0}\prod_{l\mid v}\frac{l-1}{l^2}.
$$
The total mass is $\gg\log X$ by the Euler product, Mertens' theorem and (4): at every allowed prime the local sum is $1+1/l+O(1/l^2)$. Its probability normalization has expected $\log(u_0v^2)$ at most $2\sum_{l\le X^\theta}(\log l)/l\le 2\theta\log X+O(1)$. Thus at least half the mass lies on $u_0v^2\le X^{1/3}$ by choosing $\theta$ small. For each such choice append to $u_0$ one split usable prime in
$$
              (X/(2u_0v^2),\, X/(u_0v^2)] .
$$
There are $\gg X/(u_0v^2\log X)$ choices by the fixed quadratic prime number theorem and (4). This last prime is the unique large one, so there is no duplication. Summing the endpoint counts gives $\gg X$. This proves (1) for $c=0$.

For $c\ne0$ use the graph at the fixed prime $11$, inert in $K$. No vertex can have all its twelve targets of value $c$, since their sum would be $12c\ne0$. Regularity in both directions gives at least $|\mathcal X_w|/12$ vertices of value different from $c$. This completes (1).

## 5. Mixing for each residual projection at once

For each $p$ split the value set into two disjoint parts whose inverse images have size at least $c_1\sqrt w$ each, by (1). Indeed one can separate a largest fiber if it has this size, or accumulate smaller fibers up to the threshold. For each part of size $H$ the number of sources seeing less than half the expected $(q+1)H/|\mathcal X_w|$ edges is at most
$$
                       \frac{16q|\mathcal X_w|^2}{(q+1)^2 H}
                                  \ll\sqrt w
$$
by the adjacency norm in [the large class number calculation](../notes/2026-12-11-simultaneous-large-class-numbers-in-an-ordered-cluster-with-a-common-rough-divisor.md). The number of prime factors of $n$ is bounded by $1/\delta$, and the cluster length is fixed. Since $h(-w)/\sqrt w\to\infty$, the union of these exceptional sets still costs $o(h(-w))$ members of $\mathcal R_w$. Every surviving source has (2) since the two parts have disjoint values. Its Frobenius pairs have equal $f_p$ values within each pair. After the stated deletions at least two different values remain at each $p$, so the differences generate by cyclicity and squarefreeness.

This concerns precisely the rational sources and the actual lines in the integral tensor. A proof about their full weighted sum is still needed.
