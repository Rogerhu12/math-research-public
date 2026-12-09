# Simultaneous integer normalizations of the original angular values and their binomial returns

Use the fixed rational numbers $R_n$ from [the binomial returns of the degree-360 spherical line](2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md). Their numerator comes from the full degree-fourteen polynomial of $E_{225}$. The unit reference $B=(x\sigma^2)^{45}$, after the common dilation by $2$, gives the same derivative at the origin as the true rank-zero row of coefficient $5625$. Two integer sequences constructed below have that exact derivative at every retained inert prime. The first one keeps the entire signed ideal and has an explicitly factored height. The second one has a uniform bound independent of the valuations of the $R_n$.

For each retained $p$, put $r=p+1$, $\delta^2=-3$, and use $g=(1+p\delta)/(1-p\delta)$ as the principal norm-one generator. Write $F_p(Y)$ for the spherical quotient of the cited source in this generator. Thus $F_p(0)=0$, $R_{ri}=F_p(g^{ri}-1)$ for every positive integer $i$, and $F_p'(0)\ne0$ is equivalent to finiteness of the usual $p$-primary group of $E/\mathbf Q$. In comparing with the originally marked generator one can equivalently make the common unit change of coordinate on every local row. All the derivatives compared below are in the same coordinate.

## The rational norm-one parameter

Put
$$
 Z(Y)=\frac{Y}{\delta(2+Y)},\qquad
 z_{p,i}=Z(g^{ri}-1)
       =\frac{(1+p\delta)^{ri}-(1-p\delta)^{ri}}
              {\delta((1+p\delta)^{ri}+(1-p\delta)^{ri})}.
$$
Conjugation fixes $z_{p,i}$, so it is a rational number. The coordinate and its inverse $Y(Z)=2\delta Z/(1-\delta Z)$ are integral at $p$. We have $z_{p,0}=0$ and
$$
 v_p(z_{p,i}-z_{p,j})=1+v_p(i-j) \qquad(i\ne j),
$$
since $Z$ respects distances on the principal disk, and $r$ is a $p$-unit. In particular the successive monic Newton basis polynomials at these nodes tend to zero in the $(p,Z)$-adic topology. A sequence of Newton coefficients integral at $p$ gives a bounded power series in $\mathbf Z_p[[Z]]$. The coefficients can be determined one at a time by division at the next node. All the nodes used for these divisions are rational.

For each positive $n$ take the finite set
$$
 \mathcal P(n)=\{p:\ p\ \text{is a retained inert prime},\ p+1\mid n\}.
$$
At $p\in\mathcal P(n)$ write $i=n/(p+1)$. Moving through the positive $n$ in order visits the nodes for each fixed $p$ in the order $i=1,2,\ldots$. These are the only primes imposing congruences at that step. Restricting throughout to any cofinite set of sufficiently large inert primes gives the corresponding assertions on that set.

## An integral sequence preserving the full Rubin ideal

If $R_n\ne0$, let
$$
 A_n=\prod_{p\in\mathcal P(n)}p^{v_p(R_n)}.
$$
These valuations are nonnegative since $R_n=F_p(g^{ri}-1)$ at each prime in the product. The Newton polynomial $D_{p,<i}(Z)$ at this stage interpolates the already prescribed values at $z_{p,0},\ldots,z_{p,i-1}$; its initial value at $0$ is one. Set
$$
 h_{p,i}=i+v_p(i!).
$$
Select the least positive integer $c_n$ satisfying all the congruences
$$
        c_n A_n/R_n\equiv D_{p,<i}(z_{p,i})\pmod {p^{h_{p,i}}}
             \qquad(p\in\mathcal P(n)),
 \qquad V_n=A_n c_n .                                                \tag{1}
$$
The residue $A_n/R_n$ is a rational $p$-unit. The value on the right is also a unit, as it is one at zero and the other coefficients are integral. Existence and uniqueness in the interval from one to $\prod_{p\in\mathcal P(n)}p^{h_{p,i}}$ follow by the Chinese remainder theorem. An empty product is one. At each indicated prime append the Newton coefficient
$$
 \frac{V_n/R_n-D_{p,<i}(z_{p,i})}
      {\prod_{j=0}^{i-1}(z_{p,i}-z_{p,j})}.
$$
Its denominator has valuation precisely $h_{p,i}$, so it belongs to $\mathbf Q\cap\mathbf Z_p$. If instead $R_n=0$, define $V_n=0$ and append a zero Newton coefficient at each indicated prime. This gives
$$
 V_{ri}=F_p(g^{ri}-1)D_p(z_{p,i}),\qquad
 D_p\in \mathbf Z_p[[Z]]^\times,\quad D_p(0)=1 .                     \tag{2}
$$
Thus the entire original Rubin ideal and the positive Smith count in the preceding source are preserved, and the derivative of $F_p(Y)D_p(Z(Y))$ at zero is exactly $F_p'(0)$. The rational reference denominators disappear from these integer values. Their remaining size is bounded, whenever $V_n\ne0$, by
$$
 \log V_n\le
 \sum_{p\in\mathcal P(n)}\big(v_p(R_n)+i+v_p(i!)\big)\log p .        \tag{3}
$$
The first part of this bound records only the prime parts of the actual angular values at the native primes of that index.

## A positive integral sequence preserving the exact first derivative

There is also an integer normalization without the first term in (3). Allow the addition of a multiple of $Z^2$ to each local series and take Newton nodes starting at $z_{p,1}$. Start the correction with the zero polynomial, and write $L_{p,<i}(Z)$ for the polynomial constructed on the first $i-1$ positive nodes. Define
$$
 e_{p,i}=i+1+2v_p(i)+v_p((i-1)!).
$$
Let $W_n$ be the least positive simultaneous representative of
$$
          W_n\equiv R_n+z_{p,i}^2 L_{p,<i}(z_{p,i})
                   \pmod {p^{e_{p,i}}}
                   \qquad(p\in\mathcal P(n)).                        \tag{4}
$$
Every right hand side is a rational $p$-integer, including at zeros of $R_n$. Append to $L_{p,<i}$ the next Newton term with coefficient
$$
 \frac{(W_n-R_n)/z_{p,i}^2-L_{p,<i}(z_{p,i})}
      {\prod_{j=1}^{i-1}(z_{p,i}-z_{p,j})}.
$$
The $p$-valuation of $z_{p,i}^2$ times the displayed denominator is $e_{p,i}$. Therefore all coefficients are integral at $p$, proving
$$
 W_{ri}=\widetilde F_p(g^{ri}-1),\qquad
 \widetilde F_p(Y)=F_p(Y)+Z(Y)^2 L_p(Z(Y)),\qquad
 L_p\in\mathbf Z_p[[Z]].                                            \tag{5}
$$
In particular $\widetilde F_p(0)=0$, $\widetilde F'_p(0)=F'_p(0)$ and $\widetilde F_p$ is nonconstant since $W_{p+1}>0$. The complete characteristic ideal in (2) depends on using its multiplicative correction.

The construction (4) uses rational inputs, rational arithmetic and finite congruences. It bounds the Archimedean size unconditionally by
$$
             0\le\log W_n\le\sum_{p\in\mathcal P(n)} e_{p,i}\log p,
 \qquad       \sum_{n\le X}\log W_n=O(X^2).                          \tag{6}
$$
Indeed $e_{p,i}\le5i$ and the sum of $i$ up to $\lfloor X/(p+1)\rfloor$ is at most $(X/(p+1))^2$ for $p+1\le X$. Then $\sum_{p}\log(p)/(p+1)^2$ converges. The CRT part of (3) obeys the same mean bound. One can also replace $Z^2$ throughout (4), (5) by any fixed $Z^b$, $b\ge2$, adding $(b-2)(1+v_p(i))$ to $e_{p,i}$. This keeps the first $b-1$ Taylor coefficients at zero and gives the same order of mean height with a $b$-dependent constant.

## Integer returns on the same collection of primes

For either sequence $J=V,W$ set
$$
 H^J_{K,a}=\sum_{i=1}^K(-1)^{i-1}\binom Ki J_{ai}/i .
$$
Its denominator divides $\operatorname{lcm}(1,\ldots,K)$. More precisely, when using several row depths $K_j$ with $K_*=\max K_j$, clear the $a$-th entire column by
$$
       d^J_a=\operatorname{lcm}_{1\le i\le K_*}
                    \operatorname{den}(J_{ai}/i).
$$
For $a=(p+1)b$ we have $v_p(J_{ai})\ge1+v_p(bi)$ by (2) or (5). Consequently $p\nmid d^J_a$ at every native prime of this column. The binomial identity (3) of the preceding source applies to the bounded local series in (2) or (5), with exactly the original limiting derivative. In particular put
$$
 E_p(K,b)=v_p(K!)+\min_{t\ge K+1}
                 \{t(1+v_p b)-v_p(t!)\}.
$$
The usual primary group at $p$ is finite if and only if $v_p H^J_{K,p+1}<E_p(K,1)$ for some $K$. At an infinite primary group every native entry $H^J_{K,(p+1)b}$ has valuation at least $E_p(K,b)$. For these new sequences the proof of the prescribed-row determinant nonvanishing theorem (4) of the preceding source still applies: each local series is bounded, nonconstant and zero at the origin. For $V$, nonconstancy follows by the original signed ideal and (2); for $W$ it also follows directly from positivity and (5).

There is a row marking that separates distinct native columns at the first nonzero order while keeping these same denominators. In rows $j=1,\ldots,m$ and distinct columns $a>0$ use the integer matrix
$$
       M_{j,a}=d^J_a\binom{a-1}{j-1} H^J_{K_j,a}.
$$
At any $p$ each of its native columns is divisible by $p^{\min_j E_p(K_j,a/(p+1))}$ if the usual primary group there is infinite. These exponents add over all native columns in the determinant. To check the unconditional leading matrix, suppose $t\le p$ of the columns $a=(p+1)b$ have distinct residues modulo $p$, each $b$ is a $p$-unit, and $F_p'(0)$ is a unit. Reduction of their first $t$ rows after division by $p$ is the rectangular evaluation restricted to those $t$ rows with entries
$$
 d^J_a\, b\,\frac{(p+1)\log g}{p} F'_p(0)\binom{a-1}{j-1}.
$$
The error in the unscaled binomial return has valuation at least two for $K_j\ge1$. The determinant of the Pascal factor is the Vandermonde in the $a$ divided by $\prod_{j=0}^{t-1}j!$. Hence this leading block has rank $t$. This computation only imposes a unit derivative when claiming the indicated equality of leading ranks. The infinite-primary implication for entire columns has no condition on their residues or on $t$.

With a common $K_j=K$ the marked determinant factors exactly into the Pascal determinant times $\prod_a d^J_a H^J_{K,a}$. For $m$ consecutive columns the Pascal determinant is one. The marking contributes $\log^+\binom{a-1}{j-1}\le a\log 2$ when the binomial coefficient is nonzero. Thus it introduces no powers of theta denominators; in the common-depth case its arithmetic reduces to the actual scalar entries. For example at that depth the precise Archimedean upper available from (6) on each such scalar is
$$
 \log^+ |d^W_a H^W_{K,a}|
 \le \log\operatorname{lcm}(1,\ldots,K)+K\log2+
     \max_{i\le K}\ \sum_{p\in\mathcal P(ai)}e_{p,ai/(p+1)}\log p .
$$
The right side includes the primes that occur first in the higher index $ai$, even when $p+1$ does not divide $a$. Neither this height bound nor positivity of $W_n$ establishes that the original derivatives are nonzero at infinitely many primes.
