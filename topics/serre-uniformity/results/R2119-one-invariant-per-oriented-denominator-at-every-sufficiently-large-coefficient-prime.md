# One invariant per oriented denominator at every sufficiently large coefficient prime

Let $p$ be a sufficiently large prime and $N>1$. Set $s=(p-1)/2$. For actual nonsplit-normalizer invariants $J$ of non-CM curves over $\mathbf Q$ use
$$
                    B(J)=\log^+|J|+(\log p)^2 .
$$

**Theorem.** At denominator $N$ there are at most
$$
                                  s^{\omega(N)-1}
$$
distinct such $J$ satisfying, with an absolute effective constant $C$,
$$
 \log N\ \ge\
 \begin{cases}
 C\big(p^{5/2}B(J)+p^3\log p\big),&p\equiv1\bmod4,\\
 C p^{9/2}B(J),&p\equiv3\bmod4 .
 \end{cases}                                                        \tag{1}
$$
More precisely each first-label tuple of [the real-field count, §4](R2119-a-finite-pole-count-for-every-large-coefficient-prime-over-the-common-real-cyclotomic-field.md) gives at most one invariant. In particular a prime-power denominator gives at most one without prescribing any labels. For $p\equiv3\bmod4$ this complements the [shorter height threshold](R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count.md) with more candidates.

## 1. Two actions on the leading terms

Suppose $J,J'$ have the same first-label tuple after normalizing at the least pole. Use the products $V_i,V_i'$ of the cited twelfth-power theorem, $F=\mathbf Q(\zeta_p)^+$ and $\mathcal C=\mathbf F_p^\times/\{\pm1\}$, with $\sigma_h V_i=V_{hi}$. Put
$$
           Z(w)=\prod_i(V_i/V_i')^{w_i},\qquad
           (h w)_{hi}=w_i .
$$
For integral weights of sum zero, $Z(w)$ is a unit of $F$ by the equal finite orders above the poles and the respective equal orders at $p$. We have $Z(hw)=\sigma_h Z(w)$. Whenever $\|w\|_1\le 12$ all its conjugates satisfy
$$
               \big|\log|\sigma_h Z(w)|\big|
                         \ll\sqrt p\,(B(J)+B(J')) .                   \tag{2}
$$

At each pole use the same embedding for both curves in which the first label becomes one. Indeed translating the embedding by the common first label gives orders $m_qv_i$ for both lists, where $m_q=v_q(N)/p$ and $v_i$ are the reference orders for $y^2-\lambda_0x^2$ with $\lambda_0$ a fixed nonsquare. This embedding can be extended to the full cyclotomic field with the same choice for both. In its diagonal frames the two parameters $\lambda,\lambda'$ are nonsquares. Write
$$
             a^2=\lambda/\lambda_0,\quad b^2=\lambda'/\lambda_0,
                 \quad a,b\in\mathcal C
$$
where we mean the classes of square roots of the indicated actual elements of $\mathbf F_p^\times$. Thus $\lambda=\lambda'$ precisely when $a=b$. Put
$$
 G_i=\prod_{[y^2]=i}(1-\zeta_p^y)^{12},\qquad
 G(w)=\prod_i G_i^{w_i},\qquad
 D(w)=-24\sum_{z\in\mathbf F_p}w_{[z^2-\lambda_0]}\zeta_p^z .
$$
For $v\cdot w=0$ the expansions in §4 of the real-field count, with the exact twelfth-power normalization, give
$$
 Z(w)=\frac{\sigma_a G(w)}{\sigma_b G(w)}
 \frac{1+\sigma_a D(w)T+O(T^2)}{1+\sigma_b D(w)T'+O({T'}^2)} .       \tag{3}
$$
Indeed the diagonal form has scalar of class $[1/a^2]$ for the first curve and substitution $y=az$ gives the two displayed coefficients. Both series after removing the leading terms are integral and are the same series when $a=b$. The parameters $T,T'$ have $q$-adic valuation $m_q$. In particular the leading ratio, denoted $R_{a,b}(w)$, is a global unit, as conjugates have the same valuation at the unique prime over $p$. Its conjugate absolute logarithms are $O(\log p)$ for these short weights. If $Z(w)\ne R_{a,b}(w)$, the sum of $m_q\log q$ over all poles with that ordered pair is at most
$$
                         O(p^{3/2}(B(J)+B(J')))                        \tag{4}
$$
by the norm of the difference and (2). When the leading ratio is one throughout a larger set the same bound applies to that set if $Z(w)\ne1$.

## 2. A separating weight

Fix a generator $u$ of $\mathcal C$, put $H=\mathcal C^2$ and $r=|H|$. On $H$, $G_{u^{2j}}=\sigma_{u^j}G_1$ and off $H$ all $G_i=1$. The stabilizer of $G_1$ is exactly $\mathcal C[2]$. We need also the following weighted assertion. If $w$ is supported among
$$
                 1,u^2,\ldots,u^{2(\varphi(r)-1)}
$$
and nonzero, then $G(w)$ has stabilizer exactly $\mathcal C[2]$. Indeed the vector $\log|\sigma_hG_1|$ has a nonzero Fourier coefficient at a faithful character $\chi$ of $\mathcal C/\mathcal C[2]$. Inflating this to an even character modulo $p$, the coefficient is a nonzero constant times
$$
          \sum_{x\in\mathbf F_p^\times}\chi(x)\log|1-\zeta_p^x|
                            =-\tau(\chi)L(1,\bar\chi).
$$
The identity follows by inserting a radial factor tending to one into the logarithm series and summing the Gauss sums. Nonvanishing here only needs the nonreal character case since $r>2$. For completeness, for real $z>1$ the Euler products give
$\zeta(z)^3|L(z,\chi)|^4|L(z,\chi^2)|\ge1$
by $3+4\cos t+\cos(2t)\ge0$. Both nonprincipal series are holomorphic near one by bounded partial sums, so a zero of $L(1,\chi)$ is impossible. The Fourier coefficient for $G(w)$ multiplies the one for $G_1$ by a nonzero polynomial of degree below $\varphi(r)$ evaluated at a primitive $r$-th root, hence remains nonzero. This proves the assertion.

In any given translate of the displayed interval there is a nonzero $w$ of sum zero and $\|w\|_1\le12$ with
$$
                   v\cdot w=v\cdot(hw)=0                             \tag{5}
$$
for a prescribed $h$. Indeed each of the two order sums for six-element subsets has $O(p^{3/2})$ possible integral values. There are more than $O(p^3)$ such subsets, since $\varphi(r)\gg r^{3/4}$ by the elementary product formula (absorb the finitely many primes with $1-1/\ell<\ell^{-1/4}$). Subtract a collision.

## 3. Separating different leading labels

Write $M=\sum_{q\mid N}m_q\log q=(\log N)/p$. First suppose $s$ is odd. Choose (5) on the displayed interval with $h=u^2$. At any ordered pair $a\ne b$, the two equalities
$$
                Z(w)=R_{a,b}(w),\qquad Z(hw)=R_{a,b}(hw)
$$
are incompatible. In fact the action on $Z$ would give $\sigma_{u^2} R_{a,b}(w)=\sigma_u R_{a,b}(w)$ by the action on $G$. The ratio would then be rational, hence $\pm1$ as a unit. It is positive by pairing opposite $y$ in $G_i$, so would be one, contrary to §2 as $\mathcal C[2]$ is trivial. Thus summing (4) over the ordered pairs with $a\ne b$ gives at most $O(p^{7/2}(B(J)+B(J')))$.

Now suppose $s$ even. Take $h=u$ and the interval translated by $u^{-1}$, entirely off $H$. Thus $G(w)=1$ and (1), (4) over all poles force $Z(w)=1$. Therefore $Z(hw)=1$ as well. The weight $hw$ is on the original interval. For every $a/b=t\notin\mathcal C[2]$ we get, by (3), divisibility to depth $m_q$ of a conjugate of the nonzero algebraic integer
$$
                        \sigma_t G(hw)/G(hw)-1 .
$$
Its absolute norm has logarithm $O(p\log p)$. Summing the norm bounds once per $t$, regardless of the number of different $b$, bounds the total mass at these poles by $O(p^2\log p)$.

In either case at least $M/2$ remains at $a/b\in\mathcal C[2]$ by choosing $C$ large. Here **every** weight of sum zero, norm at most twelve and $v\cdot w=0$ has $R_{a,b}(w)=1$. Hence (4) applied to the whole remaining set forces $Z(w)=1$ for every such weight.

## 4. Separating coincident leading terms

The values $D(w)$ for the weights just specified span a rational space of dimension strictly greater than $s/2$ for large $p$. To see this first take the span $W$ of those weights. Choose coordinate vectors forming a basis modulo $W$ and denote their number by $d$. Their six-element subsets have distinct sums of the corresponding $v_i$, since a collision is a dependence modulo $W$. Thus $\binom d6\ll p^{3/2}$ and $d=O(p^{1/4})$.

For unrestricted rational vectors the map $D$ has rank $|I|-1$, where $I=\{[z^2-\lambda_0]:z\in\mathbf F_p\}$. Indeed its kernel requires constancy on $I$ by the prime cyclotomic polynomial. We have $|I|=3p/8+O(1)$. The set of actual elements $A=\{z^2-\lambda_0\}$ has size $(p+1)/2$ and does not contain zero. Its intersection with $-A$ has size $p/4+O(1)$, by expanding the two square indicators for $\lambda_0+x,\lambda_0-x$ with the quadratic character. The cross sum is bounded by one in absolute value since the two roots are distinct (equivalently count the solutions of $y^2=x^2-\lambda_0^2$ by factoring). Therefore $|I|=|A|-|A\cap(-A)|/2$. Subtracting the codimension $d$ proves the rank assertion on $W$.

If $s$ is even write $\iota$ for the element of order two in $\mathcal C$. There are two of the short weights $w_1,w_2$ with
$$
       \Delta=D(w_1)\sigma_\iota D(w_2)-D(w_2)\sigma_\iota D(w_1)\ne0 .
$$
Otherwise all $D(w)$ would lie in a single multiple of the index-two fixed subfield. At the poles $a/b=\iota$, use (3) and $Z(w_j)=1$. The two linear equations in $T,T'$ hold up to valuation at least $2m_q$. Eliminating one parameter shows that a conjugate of $\Delta$ has valuation at least $m_q$, as both parameters have valuation exactly $m_q$. The mass of all these poles is $O(p\log p)$ by the norm of this single nonzero integer, since all derivatives have conjugates of polynomial size.

Finally at $a=b$ choose any one such weight with $D(w)\ne0$. In (3) equality of the power series values with $T\ne T'$ would imply $v_q(\sigma_a D(w))\ge m_q$ by dividing the difference by $T-T'$. Thus if $J\ne J'$, which ensures distinct parameters at every pole, the total mass here is again $O(p\log p)$. This contradicts the remaining mass in §3. The tuple count follows from $s$ possible first labels per prime with one prescribed by normalization.
