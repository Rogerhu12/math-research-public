# The full Pell order and a small signed index at the coefficient prime on all thirteen rows

Use the notation of [the thirteen-row prime-power bound](R2119-a-prime-power-order-restriction-on-all-thirteen-aligned-pell-rows-by-counting-singular-branches.md) with $p$ sufficiently large. Thus $m=|n-n_0|$, $r\mid m$, $M=m/r$, $H=\log|J|$, $R=\operatorname{ord}_p\gamma$ in the quadratic residue algebra, and $U$ is the common odd modulus there.

**Theorem.** On every one of these rows,
$$
                    \log\gcd(R,m)\ll H/p .                          \tag{1}
$$
There is an absolute $c>0$ such that for $H\le c p\log R$ one has a factorization $m=B L$ with
$$
     (B,L)=1,\qquad \operatorname{lcm}(U,r)\mid B,\qquad
          \log B\ll H/p,\qquad B\le R^{1/4},\qquad L>1 .            \tag{2}
$$
Every prime factor $\ell$ of $L$ satisfies
$$
                \ell\equiv\pm1\bmod R/\gcd(R,2).
$$
In particular for some sign and $j=n_0\pm B$,
$$
                  \gamma^n=\gamma^j\bmod p,\qquad
                          J\equiv J_j\bmod p .                       \tag{3}
$$
Here $J_j$ is the invariant at index $j$ on the same sequence, including the choice of $e$ at eight. The sign can be taken to satisfy $n-n_0\equiv j-n_0$ even modulo $R$. Consequently throughout the thirteen rows $H\gg p\log R$ if $m$ has no prime divisor at least $R/2-1$.

## 1. Powers at primes dividing the order

We use (1) of the prime-power bound, including its convention on the two alternatives. It gives total weight $\ll H/p$ for the powers it selects, since $H\gg p$ by the integral height lower bound or already by including a fixed prime of $U$ away from $r$ at its first power for large $R$. The order $R$ tends to infinity with $p$ since $\gamma$ is fixed and not torsion.

Let $\ell\mid R$ and $1\le j\le\min(v_\ell R,v_\ell M)$. If $\ell\nmid r$, the reduced order $R/\gcd(R,\ell^{j-1})$ is divisible by $\ell$. Neither alternative can hold since $\ell$ is odd. Thus all the indicated powers at every $\ell\mid R$ are selected unless some reduced order drops to at most $4U$. Here for $\ell\mid r$ use $R/\gcd(R,\ell^j)$ as in the cited bound.

In case of a drop, take the first such $j$ at this $\ell$. All previous powers there already contribute at least $(j-1)\log\ell$. When $\ell\nmid r$ we have $R\le4U\ell^{j-1}$. For $\ell\mid r$ we have $R\le4U\ell^j$ and $\ell$ is bounded. Thus a drop itself implies $\log R\ll H/p$, proving (1) in this case. Otherwise summing the selected terms gives $\log\gcd(R,M)\ll H/p$ and (1) follows since $r$ is bounded.

## 2. Keeping the full multiplicities

Under the small height assumption choose $c$ so that no drop of the preceding kind is possible, and so $\gcd(R,m)\le R^{1/4}$. If $\ell\mid R$ occurs in $M$ to higher exponent than in $R$, we have $\ell^{v_\ell R}\le R^{1/4}$. For all the extra powers the reduced order is at least $R^{3/4}$, exceeding both $4U$ and $2(\ell+1)$ for large $R$. Thus these too are selected.

For $\ell\nmid R$ the reduced order is unchanged throughout, so either all its powers in $M$ are selected or none. All fixed primes dividing $rU$ are selected to all available powers in $M$ for $R$ large: if $\ell\nmid R$ this follows from the same size test. Let $B$ consist of the full powers in $m$ of all primes selected in $M$, including also all primes of $r$ with their full exponents. The total cost and boundedness of $r$ give $\log B\ll H/p$. By shrinking $c$ we obtain $B\le R^{1/4}$. This gives (2) since $m\asymp H\gg p$ and $R\le p+1$.

The remaining primes satisfy one of the two alternatives of the prime-power bound with reduced order $R$. Either gives $\ell\equiv\pm1\bmod R/\gcd(R,2)$. Therefore $L$ has a single such sign. Since $B$ is even this gives the claimed index congruence modulo $R$. Equation (3) follows from the Pell pair at three and four, and from the projective ratio $(-1)^e\gamma^n$ at eight.
