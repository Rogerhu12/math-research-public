# A uniform reciprocal bound for negative rotation signs in the short split range

Fix $F=\mathbf Q(i)$ or $\mathbf Q(\sqrt{-3})$. For $W\ge1$ integral let $\mathcal Q_F(W)$ consist of primes $q>3$ admitting a representation
$$
           q=N_{F/\mathbf Q}\alpha,\qquad
           0\ne\operatorname{Tr}\alpha\equiv0\bmod W,
                   \qquad \alpha\in\mathcal O_F .
$$

**Theorem (proved).** Uniformly in $W$ and $Y\ge3$,
$$
   \#\{q\in\mathcal Q_F(W):Y<q\le2Y\}
            \ll \frac{Y}{W\log Y}\left(\frac W{\varphi(W)}\right)^2,
   \qquad
   \sum_{\substack{q\le Y\\q\in\mathcal Q_F(W)}}\frac1q
            \ll \frac{\log\log(3Y)}{W}\left(\frac W{\varphi(W)}\right)^2 . \tag{1}
$$
In particular the second bound is $o(1)$ uniformly for $W\ge(\log\log(3Y))^2$ as $Y\to\infty$.

Here is the application to the actual levels of a non-CM curve. Suppose the product of the attained levels with field $F$ is $P_F>1$. Use any selection of other levels, with product $W$ (possibly different quotient fields). At any prime $q>3$ split in $F$ with $4q^6<P_F$, if **a single Frobenius lift** has negative sign at all the selected other levels, then $q\in\mathcal Q_F(W)$. Indeed the short split calculations of [the Eisenstein correction theorem](R2119-short-split-primes-correct-arbitrarily-many-rotation-signs.md) and [the bounded-rank theorem](R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank.md) give a true nonzero trace of norm-$q$ origin in $F$ for every such lift. They exclude poles. A coefficient at $q$ would force trace zero by own-prime supersingularity on that good model over $\mathbf F_q$, so $q$ is not among the coefficients. The outer normalizer coset has trace zero at the full attained depth, giving divisibility by $W$. The short calculation uses only the comparison of twelfth powers with the fixed reference over $F$, so this application holds also for a cube invariant.

## Proof of (1)

Write $4q=t^2+D b^2$, with $D=4$ or $3$, $0<|t|\le\sqrt{8Y}$ a multiple of $W$ and $|b|\le\sqrt{8Y}$. Fix $t$. For a prime $r\ge5$ split in $F$ and not dividing $t$, two residue classes of $b$ modulo $r$ make $t^2+D b^2$ zero. For every such $r\le z=Y^{1/30}$ these classes must be avoided.

For completeness use the following elementary upper sieve. In all divisor sums let $d$ be squarefree with only these allowed sieving primes. Put
$$
       g(d)=2^{\omega(d)}/d,\qquad h(d)=\prod_{r\mid d}\frac{2}{r-2},
                \qquad G=\sum_{d\le z}h(d).
$$
The number of $b$ satisfying the forbidden conditions at every prime dividing $d$ is $B g(d)+O(2^{\omega(d)})$, where $B$ is the length of the interval. For real weights $\lambda_d$ supported at $d\le z$ with $\lambda_1=1$, summing the square of the sum of those weights for which $d\mid t^2+Db^2$ majorizes the desired count. The main term divided by $B$ equals
$$
 \sum_{d,e}\lambda_d\lambda_e g([d,e])
    =\sum_{a\le z} h(a)^{-1} y_a^2,\qquad
        y_a=\sum_{a\mid d}g(d)\lambda_d ,
$$
since $\sum_{a\mid m}h(a)^{-1}=1/g(m)$. Choose $y_a=\mu(a)h(a)/G$ and invert on multiples. This gives $\lambda_1=1$, $|\lambda_d|\le1/g(d)\le z$, and main term $B/G$. The total error is $O(z^6)$ by $2^{\omega([d,e])}\le de$.

We have
$$
                   G\gg\log z\left(\frac{\varphi(|t|)}{|t|}\right)^2 .
$$
Indeed first take the unrestricted product $\prod_{r\le z^\gamma}(1+h(r))$ over the allowed primes, with $\gamma>0$ a sufficiently small absolute constant. Under the probability weights proportional to its expanded summands, the expected log of a divisor is $\sum 2(\log r)/r\le2\gamma\log z+O(1)$ by the prime number theorem with partial summation (or the elementary Mertens estimate). Thus at least half the mass has $d\le z$ for large $z$. Before excluding factors of $t$ the product is $\gg_\gamma\log z$ by the Mertens estimate in the fixed split progression modulo four or three. Excluding these factors costs the multiplier $\prod_{r\mid t,\ r\ {\rm sieved\ before\ exclusion}}(1-2/r)\gg(\varphi(|t|)/|t|)^2$, since $(1-2/r)/(1-1/r)^2=1-1/(r-1)^2$. All small ranges are included by changing the constant.

Consequently each $t$ costs $\ll \sqrt Y (|t|/\varphi(|t|))^2/\log Y$ possibilities for $b$. For $|t|=Wm$ the arithmetic factor is at most $(W/\varphi(W))^2(m/\varphi(m))^2$. The latter $m$-factor has bounded average by expanding its Euler factors as $1+O(1/r)$ and summing over squarefree divisors, giving the convergent majorant $\prod_r(1+O(1/r^2))$. This proves the dyadic bound. Summing dyadic intervals gives the reciprocal bound. Finally $W/\varphi(W)=W^{o(1)}$ by the Euler product, which suffices for the stated uniform consequence.
