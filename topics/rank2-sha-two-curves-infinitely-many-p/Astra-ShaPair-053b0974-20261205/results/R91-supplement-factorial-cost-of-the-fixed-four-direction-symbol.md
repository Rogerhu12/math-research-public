# A lower bound for the denominators of the fixed four-direction symbol

Use the four Gaussian primes $\alpha_i$, $0\le i\le3$, of distinct rational split norms, the numbers $\gamma_i=\alpha_i/\bar\alpha_i$, and the totally positive generator $\xi$ of the cyclic, totally real quintic field $E$ in the differentiated negative mother construction. Put $K=\mathbf Q(i)$, $F=KE$, and
$$
D(n)=\sum_{i=0}^3\xi^i(\gamma_i^n-1).
$$
Enlarge the fixed finite set $S$ of places to include the infinite places, the bad and ramified primes, the supports of the bases and coefficients, and the index of the power basis of $\xi$ (after clearing a fixed denominator). Let $\mathcal W$ be the places of $F$ outside $S$ whose rational prime splits completely in $E$. Define
$$
 e_w(H)=\max_{1\le n\le H}\operatorname{ord}_w D(n),\qquad
 A(H)=\sum_{w\in\mathcal W}e_w(H)\log Nw.
$$
The valuations here are integral and nonnegative. For all sufficiently large integers $H$ one has
$$
 H\log H\ll A(H)\ll H^2. \tag{1}
$$
Also, on any sequence of $H$ on which the part of $A(H)$ above rational primes $p\le H$ is $O(H\log H)$, the part above $p>H$ is $\gg H\log H$. All constants may depend on the original choices.

## The sum before taking prefix maxima

At a place above $\bar\alpha_i$, the term $\xi^i\gamma_i^n$ has strictly smallest valuation for sufficiently large $n$. Thus the total logarithmic contribution from finite poles is $c n+O(1)$ for a fixed $c>0$. At every complex embedding $|D(n)|\ll1$ and $|D(n)|\ge |\gamma_0^n-1|^2/2\gg n^{-C}$ by total positivity and the fixed two-logarithm bound used in the construction.

The total contribution of positive finite valuations in $S$ is $o(n)$. At a place at which all the bases are units this is Evertse's bound for a fixed-place nondegenerate sum of $S$-units. The five terms $\xi^i\gamma_i^n$ and $-\sum_i\xi^i$ have logarithmic height $O(n)$. Every nonempty subsum is nonzero by independence of $1,\xi,\xi^2,\xi^3$ over $K$. At a place above $\alpha_i$ first omit the term $\xi^i\gamma_i^n$ of positive linear valuation. The remaining terms have valuations bounded independently of $n$ and retain the nonvanishing subsum property. Evertse's bound gives positive valuation $o(n)$ for their sum. Restoring the omitted term preserves the estimate by the ultrametric inequality. This exhausts the possibilities since the rational norms of the four primes are distinct. Here the local lower bound in Theorem 2 is used with an arbitrary positive epsilon and a fixed set of places, after common clearing of the denominators by an $S$-unit of logarithmic height $O(n)$. [Evertse, Compositio Math. 53 (1984), Theorem 2, p. 228](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf).

For $w\notin S$ whose Frobenius on $E$ is nonidentity, the residue of $\xi$ has degree five over the residue field of $K$. Divide the four numbers $\gamma_i^n-1$ by their minimum power of the rational uniformizer. Linear independence of the first four powers of the reduction of $\xi$ gives
$$
\operatorname{ord}_w D(n)=\min_{i}\operatorname{ord}_w(\gamma_i^n-1).
$$
The sum of these valuations weighted by $\log Nw$ is $o(n)$. Indeed Corvaja and Zannier, Proposition 2, applies over $F$ to the pair of $S$-units $(\gamma_0^n,\gamma_1^n)$. No positive power pair lies in a proper one-dimensional subgroup because the two bases have disjoint prime support. The proposition gives the global logarithmic gcd at most $\epsilon\max_i h(\gamma_i^n)$ apart from finitely many $n$. It bounds the outside-$S$ gcd as well, and changing height normalization introduces only the fixed field degree. The original number-field theorem includes these nonrational inputs. [Corvaja–Zannier, Monatsh. Math. 144 (2005), Proposition 2, formula (2.8)](https://arxiv.org/pdf/math/0311030). [Levin–Wang, J. reine angew. Math. 767 (2020), Theorem 1.13(a) and formula (1.4)](https://doi.org/10.1515/crelle-2019-0033).

The product formula now gives $\sum_{w\in\mathcal W}\operatorname{ord}_w D(n)\log Nw=c n+o(n)$. In particular its sum over $1\le n\le H$ is $\gg H^2$.

## Five occurrences of the same prime power

Include the fifth base $\gamma_4=1$. Fix an unramified rational prime $p_0\ge17$ away from all supports. Put $B=p_0^2-1$. At any chosen place of $K$ over $p_0$, every $\gamma_i^B$ belongs to $1+p_0\mathcal O$, and $\lambda_i=\log(\gamma_i^B)$, $0\le i\le4$, are pairwise distinct. This follows from injectivity of the logarithm there and the distinct nontrivial prime supports.

Suppose that $n_1<\cdots<n_5$ lie in one class modulo $B$. With $t_j=(n_j-n_1)/B$, the determinant
$$
V=\det(\gamma_i^{\,n_j-n_1})_{1\le j\le5,\ 0\le i\le4}
 =\det(\exp(t_j\lambda_i))
$$
is nonzero. To see this, expand the exponential matrix by Cauchy–Binet, first truncating each exponential and then passing to the limit. The term with exponents $0,1,2,3,4$ equals the product of the two Vandermonde determinants divided by $\prod_{r=0}^4r!$. Divide by that nonzero term. For every other increasing set of nonnegative exponents $k_0,\ldots,k_4$ let $d=\sum_{r=0}^4(k_r-r)>0$. Each alternant divided by its Vandermonde is an integral homogeneous polynomial of degree $d$. Indeed each difference of two variables divides the alternating polynomial, and their product divides it over $\mathbf Z$ by unique factorization. Since every $\lambda_i$ is divisible by $p_0$ and every $t_j$ is integral, the valuation of the resulting term is at least $d-(d+10)/(p_0-1)>0$ by the factorial valuation bound. This tends to infinity with $d$, so the quotient is a unit.

Expansion as a determinant of five fixed bases to powers at most $n_5-n_1$ gives $h(V)\ll n_5-n_1$. All entries are integral outside $S$. If $w^a\mid D(n_j)$ for all five indices, multiply the five equations by the adjugate of this matrix. The vector to which the matrix was applied has entries $\xi^i\gamma_i^{n_1}$ for $i\le3$, and $-\sum_i\xi^i$ in its last position. Its first coordinate is a $w$-unit. Thus $w^a\mid V$, and the product formula for $V$ bounds
$$
 a\log Nw\le [F:\mathbf Q]h(V)\ll n_5-n_1.
$$
Partition the occurrences in each of the fixed $B$ classes into disjoint consecutive blocks of five. Their spans sum to at most $H$ in each class. Consequently, uniformly in $w$ and $a$,
$$
 \#\{n\le H:\ w^a\mid D(n)\}\ll 1+\frac{H}{a\log Nw}. \tag{2}
$$

## Charging the true common denominator of the symbol

Sum (2) over all $w\in\mathcal W$ and $1\le a\le e_w(H)$ with weight $\log Nw$. The previous quadratic lower bound yields
$$
 H^2\ll A(H)+H\sum_{e_w>0}\log(1+e_w).
$$
For $A=A(H)$, the sum on the right is $\ll_F A/\log(2+A)$. There are at most $[F:\mathbf Q]\sqrt A$ prime ideals of norm up to $\sqrt A$, each contributing $O(\log(2+A))$. At larger norms use $\log(1+e_w)\le e_w\log2\ll e_w\log Nw/\log A$. We already have $A(H)\gg H$ from a single index. The displayed bounds give the lower bound in (1). The upper bound follows from $h(D(n))\ll n$ by summing before taking maxima.

For the assertion about $p>H$, suppose $A_{\le H}\le C H\log H$ on the sequence in question. The number of prime ideals of $F$ over rational primes $p\le H$ is $O_F(H/\log H)$ by the Chebyshev upper bound. Concavity of $\log(1+x)$ and $\sum_{p\le H}e_w\ll A_{\le H}$ therefore give $\sum_{p\le H}\log(1+e_w)\ll_{F,C} H\log\log H/\log H=o(H)$. Equation (2) shows that these primes contribute $o(H^2)$ to the sum before taking maxima. The same argument proving (1), now applied to its complement, gives the claimed lower bound above $H$.

The ideal measured in (1) clears $1/D(n)$ on this set of places. In particular the term $2e_w(H)$ in the direct finite-jet estimate for the differentiated source has a genuine factorial-scale aggregate even after restriction to primes splitting in $E$. The true coefficients also contain the old factors $b^-_{d,n-1}$ and a change to the fixed algebraic local coordinate. Their prime divisibilities can cancel the symbol cost. Estimating those cancellations is necessary to turn (1) into a lower bound for the denominators of the original germ.
