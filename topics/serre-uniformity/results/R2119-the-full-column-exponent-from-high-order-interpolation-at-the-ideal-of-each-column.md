# Interpolation at the ideal dividing each column

Throughout, $K$ is imaginary quadratic of fundamental discriminant $-D$, $D\to\infty$, and $O=\mathcal O_K$. Exponents are fixed unless a diagonal subsequence is specified. Dense means up to a factor $D^{o(1)}$ in cardinality. We use the scalar independence lemma of [the scalar polynomial independence theorem](R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale.md). The proof allows the selected scalar coordinates to come from either position of each pair.

## 1. Hypotheses and the saving

Suppose $P=D^{\theta+o(1)}$, $\theta>0$, is supported on inert rational primes. Take $D^{\beta+o(1)}$ distinct primitive integral ideal columns $\mathfrak b$ of norm $\le D^{\beta+o(1)}$, with $\beta>0$, and a dense incidence graph with $D^{a+o(1)}$ rows, $a>0$. On an incidence the integer coordinates $x_{i\mathfrak b},y_{i\mathfrak b}$ have absolute value at most $D^{A+o(1)}$ and

$$
 \alpha_i x_{i\mathfrak b}+\gamma_i y_{i\mathfrak b}\in\mathfrak b
 \tag{1}
$$

for nonzero $\alpha_i,\gamma_i\in O$ of polynomial height. Assume the following.

* On every complete rectangle, the integral coordinate matrix, with both scalar rows per row index, factors modulo $P$ in fixed dimension $s$, usually two.
* On no dense subgraph do the coordinate pairs admit bounded-rank linear assignments. It suffices that this be known for the complex matrix of the left side of (1), since taking linear combinations in each pair preserves bounded rank. This is the consequence of [the tensoring theorem](R2119-tensoring-the-short-columns-on-dense-edges-at-every-positive-exponent.md) after fixing the signs and residue phases in [the common-value obstruction](R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md).
* There are $r$ fixed integer parameters $X_{\mathfrak b}$ per column, of polynomial size, and row polynomials $U_i,V_i,W_i$ in these $r$ variables, of bounded degree and integer coefficients bounded by a fixed power of $D$, such that on the incidences

$$
 U_i(X_{\mathfrak b})x_{i\mathfrak b}+
 V_i(X_{\mathfrak b})y_{i\mathfrak b}+W_i(X_{\mathfrak b})=0.
 \tag{2}
$$

The bounds on $r$, degrees and polynomial heights are independent of the number of rows chosen later. For relations obtained by a fixed list of monomials in a fixed pivot tuple, the coefficient bound follows by taking minors of the evaluation matrix. If a solution is required outside a specified linear subspace, some member of the resulting bounded-height kernel basis is outside it.

Define

$$
 H_i=\gamma_i U_i-\alpha_i V_i,\qquad
 G_{i,1}=-\gamma_i W_i,\qquad G_{i,2}=\alpha_i W_i .
$$

At each incidence, (1) and (2) imply

$$
 H_i(X_{\mathfrak b})x_{i\mathfrak b}\equiv G_{i,1}(X_{\mathfrak b}),
 \qquad
 H_i(X_{\mathfrak b})y_{i\mathfrak b}\equiv G_{i,2}(X_{\mathfrak b})
                    \pmod{\mathfrak b}. \tag{3}
$$

For a fixed $\sigma>0$, suppose a dense subgraph admits a primitive divisor $\mathfrak c_{\mathfrak b}\mid\mathfrak b$ depending only on its column with

$$
 N\mathfrak c_{\mathfrak b}\ge D^{\sigma-o(1)},\qquad
 H_i(X_{\mathfrak b})\text{ a unit modulo }\mathfrak c_{\mathfrak b}
 \tag{4}
$$

at all its incidences. **Theorem (proved).** Under these hypotheses one has

$$
 \boxed{\ \theta\le A-\sigma\ }. \tag{5}
$$

The saving is independent of the number of fixed parameters. In particular, for split prime columns of norm $D^{\beta+o(1)}$ and $A=1/4+\beta/2$ the bound is $1/4-\beta/2$ when the denominator is nonzero modulo the column prime on a dense graph.

## 2. Interpolation and the two determinants

First remove columns whose ramified part has norm at least $D^\delta$, costing at most $D^{\beta-\delta+o(1)}$ columns for any fixed $\delta>0$. In fact the ramified part of a primitive ideal has norm dividing $D$ and the claim follows by counting norms divisible by each possible divisor, using the divisor bound. Let $\delta$ decrease sufficiently slowly and keep only the split part of $\mathfrak c_{\mathfrak b}$, with no change to the exponent in (4).

Fix $d>r+1$ and $k=d-r-1$. Restrict to the graph of (4), pruning columns of degree below half the average. All remaining columns have $D^{a-o(1)}$ incident rows. For arbitrarily large fixed $m$, take $m$ scalar rows and dense common columns on which the monomials of degree $d$ in these rows are independent. This follows from [the scalar polynomial independence theorem](R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale.md) using the second hypothesis above. Write the vector of selected scalar entries as $v_{\mathfrak b}\in\mathbf Z^m$. Denote the corresponding polynomials in (3) by $H_j,G_j$, allowing repeated denominators. Put $n=\binom{m+d-1}{d}$, the dimension of the space of homogeneous forms $F$ of degree $d$.

Write $F^{[\nu]}$ for the integral Hasse derivative, the coefficient of $Y^\nu$ in $F(X+Y)$ in the $m$ arguments of $F$. Impose the polynomial identities

$$
 \Big(\prod_{j=1}^m H_j\Big)^d F^{[\nu]}(G_1/H_1,\ldots,G_m/H_m)=0
                           \qquad (|\nu|<k).
 \tag{6}
$$

Each left side is interpreted after clearing by the indicated product. It is an $O$-valued polynomial in $r$ variables of degree $O_d(m)$. Its coefficients in an integral basis of $O$ are integral linear forms in the coefficients of $F$, with entries bounded by $D^{C_d m+o(1)}$ for a fixed $C_d$ independent of $m$. There are $O_d(m^{k-1})$ derivative indices. Thus (6) imposes $R\ll_d m^{r+k-1}=m^{d-2}$ integer linear equations. Constants here can depend on the fixed pivot parameters and their polynomial bounds. The coefficient estimate follows by multiplying at most $dm$ algebraic integers of bounded polynomial size, with a number of terms bounded for fixed $m,d$, and taking the two integral coordinates.

For each fixed $\eta>0$, the integral solutions to (6) with coefficients of absolute value at most $D^\eta$ span a space of dimension at least

$$
 n-R\left(1+C_d m/\eta\right)-o(1).
 \tag{7}
$$

Indeed map the integer box of side $\lfloor D^\eta\rfloor$ by the equations. There are at most $D^{R(\eta+C_d m)+o(1)}$ possible images. Differences from one point in a largest fiber give that many lost exponents relative to the original box, and lie in the kernel. A rank-$l$ space contains at most $(2D^\eta+1)^l$ integer points in the difference box, by projection to $l$ independent coordinates. This proves (7). For fixed $d>r+1,\eta$, as $m$ increases the loss in (7) is $o_m(n)$.

Select $l=(1-o_m(1))n$ independent small forms in this kernel. By monomial independence their evaluations have rank $l$. Choose $l$ columns giving a nonzero integer determinant $\Delta$. For every entry of a column, (3), (4) and (6) give

$$
 F(v_{\mathfrak b})\equiv0\pmod{\mathfrak c_{\mathfrak b}^{\,k}}.
$$

Indeed write $h=\prod_j H_j(X_{\mathfrak b})$, $a_j=hG_j(X_{\mathfrak b})/H_j(X_{\mathfrak b})$. Then $h v_{\mathfrak b}-a$ has entries in $\mathfrak c_{\mathfrak b}$, and in the expansion of $F(h v_{\mathfrak b})$ around $a$ every term of order less than $k$ vanishes by homogeneity and (6). Thus $h^d F(v_{\mathfrak b})\in\mathfrak c_{\mathfrak b}^{\,k}$, and $h$ is a unit there. Since only one prime over each split rational prime occurs, the intersection of this ideal power with $\mathbf Z$ is $(N\mathfrak c_{\mathfrak b})^k\mathbf Z$. Thus the product of these $k$-th powers divides $\Delta$.

Independently, lift the rank-$s$ factorization modulo $P$ to write $v_{\mathfrak b}=T u_{\mathfrak b}+P z_{\mathfrak b}$ in integers, with fixed $m\times s$ matrix $T$. In the evaluation of degree-$d$ forms, terms of order $j<d$ in $P z_{\mathfrak b}$ have combined rank at most

$$
 J=\sum_{j=0}^{d-1}
     \binom{m+j-1}{j}\binom{s+d-j-1}{d-j}=O_{s,d}(m^{d-1})
$$

over $\mathbf Q$, by expanding into monomials in $z_{\mathfrak b}$ and $u_{\mathfrak b}$. The remaining terms are divisible by $P^d$. Expanding the determinant gives $P^{d(l-J)}\mid\Delta$ for $l>J$. This is coprime to all the column norm factors by inertness and primitivity. The archimedean determinant bound therefore gives

$$
 d\theta(1-J/l)+k\sigma\le d A+\eta
$$

on taking the limit in $D$ first. Let $m$ grow with $d,\eta$ fixed. Finally let $d$ grow, so $k/d\to1$ for every fixed $r$. This proves (5).

## 3. Mixed divisors and the least positive exponent

One can weaken (4) to

$$
 N\gcd\big((H_i(X_{\mathfrak b})),\mathfrak c_{\mathfrak b}\big)
        \le D^{o(1)}
$$

uniformly on the retained incidences. The expansion with $h$ still gives $\mathfrak c_{\mathfrak b}^{\,k}\mid (h^d F(v_{\mathfrak b}))$. Remove from that power its ideal gcd with $(h^d)$, of norm $D^{o(1)}$ for fixed $m,d$. The remaining ideal still lies over split primes on at most one side and has norm $\ge D^{k\sigma-o(1)}$, as required. No squarefreeness is needed.

Here is a useful way of producing (4) if the supply of much smaller primitive ideals is sparse. Assume that for some fixed $u_0>0$, on no subsequence are there $D^{u-o(1)}$ primitive ideals of norms $\le D^{u+o(1)}$ for a fixed $0<u<u_0$. Suppose on a dense set of edges the individually usable factor satisfies

$$
 N\!\left(\mathfrak b/
 \gcd\big((H_i(X_{\mathfrak b})),\mathfrak b\big)\right)\ge D^\delta
 \tag{8}
$$

for fixed $\delta>0$. Then there is a dense subgraph satisfying (4), for example with $\sigma=u_0/2$.

Indeed for every compact interval of exponents $[u,v]\subset(0,u_0)$, there is a uniform power saving for the count of primitive ideals up to $Y$ relative to $Y$ on $D^u\le Y\le D^v$. Otherwise a sequence of violating exponents has a convergent subsequence giving forbidden supply. The same applies to all ideals after removing rational contents. Contents $>D^{u/4}$ cost $O(YD^{-u/4}\log(2Y))$ by summing the elementary estimate $A(Y/l^2)\ll (Y/l^2)\log(2Y)$ for ideals divisible by $(l)$. Smaller contents reduce to the primitive estimate on $[u/2,v]$. Dyadic summation now shows that the number of columns divisible by an ideal of norm in $[D^u,D^v]$ saves a fixed power relative to $D^\beta$.

Take $0<u<\min(\delta/2,u_0/5)$, $v=u_0/2$. Outside a power-small exceptional set every prime factor of $\mathfrak b$ has norm $<D^u$ or $>D^v$, and the product of the small factors has norm $<D^u$. Otherwise multiplying them until the first crossing of $D^u$ gives a forbidden divisor of norm at most $D^{2u}$. Also remove the power-small set of columns divisible by the square of an ideal of norm above $D^v$, using the convergent tail $\sum_{N\mathfrak l>D^v}(N\mathfrak l)^{-2}\ll D^{-v}\log D$. Thus only boundedly many large prime factors remain and they each occur to exponent one. By (8) at least one is coprime to the denominator at the given incidence. Order the large prime factors in each column once and for all, and color edges by the first usable position. One color is dense. The prime in that position is the required column-dependent divisor, fixed before any scalar rank selection.

For applications one can alternatively choose prime columns at the outset. Let $u_*>0$ be the infimum of the fixed positive exponents giving primitive supply along subsequences, and suppose the set is nonempty. On a diagonal subsequence this exponent is attained with $D^{u_*+o(1)}$ as norm cutoff. For fixed $0<\kappa<u_*/4$ discard the primitive ideals of norm below $D^{u_*-\kappa}$ and those having a divisor of norm in $[D^\kappa,D^{u_*-\kappa}]$, which are power-negligible. Every remaining ideal has a prime factor above $D^{u_*-\kappa}$, since multiplying smaller prime factors up to a first crossing of $D^\kappa$ would give a forbidden divisor. Its cofactor has norm at most $D^{\kappa+o(1)}$. Diagonalize in $\kappa$ to get $D^{u_*-o(1)}$ distinct prime ideals of norm $D^{u_*+o(1)}$. They are split after removing the $O(\log D)$ ramified primes, because inert prime ideals are not primitive. Thus with these columns one may use $\sigma=u_*$ as soon as a dense subgraph has nonvanishing denominator modulo the column prime. If the infimum is zero instead, a fixed arbitrarily small positive supply exponent is available on a subsequence and [the tensoring theorem](R2119-tensoring-the-short-columns-on-dense-edges-at-every-positive-exponent.md) applies directly to the common ideal value when $\theta>1/4$.
