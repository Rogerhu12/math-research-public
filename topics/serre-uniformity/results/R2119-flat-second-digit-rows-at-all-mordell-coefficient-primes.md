# Flat second-digit rows at all coefficient primes, including elliptic Wieferich primes

In the notation of [the quadratic second-digit theorem](R2119-a-quadratic-condition-on-the-next-coefficient-prime-digit-of-an-original-mordell-index.md), take one of the four fixed curves $M_d:y^2=x^3+(3d)^3$, its specified integral generator $G$, an actual coefficient prime $p>37$ with $p\nmid6d$, $t=\operatorname{ord}(\bar G)\ge3$, $L=\operatorname{lcm}(6,t)$ and $h=v_p B_L$. For an admissible $s\bmod L$, meaning $(s,6)=1$ and $t\nmid s$, put $a_s=q_p(D_s)$, $b_s=q_p(D_{s+L}/D_s)$ and $c=q_p(C)$ as in that theorem. The necessary next-digit equation is

$$
a_s+k b_s+\binom{k}{2}c=0\pmod p. \tag{1}
$$

This paper bounds the number of rows for which all three coefficients vanish. It does not assume $h=1$. The Ward identity and its normalization used below are proved in the linked theorem.

## Geometric classes with no restriction on the next digit, including at an elliptic Wieferich prime

At the first level $p$, without any hypothesis on $h=v_pB_L$, the number of admissible classes $s\bmod L$ on which (1) is identically zero is

$$
                       O\big(\sqrt t+t^{5/6}p^{1/9}\big).                  \tag{6}

$$
In particular, whenever $t\ge p^{2/3+\delta}$ for a fixed positive $\delta$, the fraction of classes with no restriction is $O(p^{-\delta/6})$, including all cases with $p^2\mid B_L$. This is an integer residue test; it uses neither a density assertion about the order of $G$ nor a non-Wieferich hypothesis. When $h=1$ the linked theorem's $O(t^{2/3})$ bound is already available at all orders.

Write $R=\mathbf Z/p^2\mathbf Z$ and $\Gamma=(R^\times)^p$, the subgroup of $p-1$ Teichmüller units. We use the following specialization of [Shkredov–Solodkova–Vyugin, *Intersections of multiplicative subgroups and Heilbronn's exponential sum*, Proposition 18, equation (44)](https://arxiv.org/pdf/1302.3839#page=13). The Heilbronn estimates also appear in [*Mathematical Notes* 101 (2017), 58–70](https://doi.org/10.1134/S0001434617010060). For any $u,v,b\in R^\times$,

$$
                    |u\Gamma\cap(b+v\Gamma)|\ll p^{2/3}.                  \tag{7}

$$
Indeed divide by $b$. In their proposition set $Q=\Gamma,\ Q_1,Q_2$ the two resulting cosets, switching order if necessary. The cross-correlation at every $x\in\Gamma$ is the same as at 1 by invariance. The three sets have product of sizes $(p-1)^3$, below the stated $O(p^5)$ hypothesis. Dividing their bound $O(p^{-1/3}(p-1)^2)$ by $p-1$ proves (7).

Fix $s_0=1$ or $5$, $n=L/6$, and take indices $s=s_0+6i,\ 0\le i<n$. Denote by $S$ the positions $i$ of the identically zero classes and let $A=|S|$. Every position in $S$ has $D_{s_0+6i}\in\Gamma\bmod p^2$, since its constant coefficient $a_{s_0+6i}$ in (1) is zero. We will use just those locations, without any hypothesis on the slopes.

Choose an integer midpoint $j\in[0,n-1]$. Count the positive radii $u$ for which $j-u,j+u\in S$ as $m_j$. Discard the midpoint if $P=[s_0+6j]\bar G$ is the origin; at most one midpoint is lost. Every unordered pair of distinct elements of $S$ of the same parity has an integer midpoint, and at most $A/2$ such pairs have the discarded midpoint. Thus $\sum m_j\gg A^2$ for large $A$. Each eligible radius has $1\le u\le(n-1)/2$. The abscissas $x([6u]G)$ are integral at $p$ and have pairwise distinct reductions on this interval: $[6]\bar G$ has order $n$, and no two such radii are equal up to sign modulo $n$.

Fix three distinct radii $u_1,u_2,u_3$ present at the same retained midpoint. Write $x_i=x([6u_i]G)$ and $X=x([s_0+6j]G)$. Every $x_i-X$ is a $p$-unit since the two endpoints of the pair are admissible. With $s=s_0+6j,\ a_i=6u_i$, the division identity in the linked theorem yields

$$
 \frac{D_{s+a_i}D_{s-a_i}}{D_s^2}
   =\frac{\psi_{a_i}(G)^2}{(3d)^{a_i^2}2^{2a_i^2/3}3^{a_i^2/2}}\,(x_i-X).

$$
The factor on the right preceding the difference is a unit depending only on the radius; $D_s$ is a unit, but need not be in $\Gamma$. Dividing the first two of these formulas by the third shows that $Y_i=(x_i-X)/(x_3-X)$, for $i=1,2$, each belongs to one prescribed coset of $\Gamma$ independent of the midpoint. They also satisfy

$$
 Y_2=b_1Y_1+b_0,\qquad b_1=\frac{x_2-x_3}{x_1-x_3},\quad b_0=1-b_1 .

$$
Both coefficients are units, by distinct reductions. Estimate (7) therefore allows at most $O(p^{2/3})$ values of $Y_1\bmod p^2$. The fractional linear map determining $Y_1$ has unit determinant. In particular each allowed $Y_1$ fixes $X\bmod p$. An abscissa on the nonsingular reduced elliptic curve has at most two points above it, and the $n$ possible midpoints reduce to distinct points. A fixed triple of radii consequently occurs at $O(p^{2/3})$ midpoints.

Summing over the $O(n^3)$ triples of radii gives $\sum_j\binom{m_j}{3}\ll n^3p^{2/3}$. If $A\gg\sqrt n$ with a sufficiently large absolute constant, removing the terms with $m_j<3$ preserves $\gg A^2$ in the sum of the radii. Hölder's inequality then gives the lower bound $\gg A^6/n^2$ for the sum of triples. Thus $A\ll n^{5/6}p^{1/9}$; the alternative $A\ll\sqrt n$ is already allowed in (6). Sum over $s_0=1,5$. No step treats a Teichmüller lift in $\mathbf Z/p^2\mathbf Z$ as an ordinary integer root of unity.