# Explicit constants in the common nonsplit normalizer argument

**Proved.** Retain the notation and construction of [the common proof of the two radical estimates for a nonsplit normalizer](R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate.md). For a nonsurjective prime of a non-CM curve over $\mathbf Q$, let $a+b=c$ be the positive coprime triple obtained there. Then
$$
 \boxed{\quad \log\log p\ge10^6\quad\Longrightarrow\quad
 p\le10^4 H,\qquad \log\operatorname{rad}(abc)\le \tfrac{17}{20}\log c .\quad}
 \tag{9}
$$
This is an absolute threshold. To obtain it, we let the section degree tend to infinity before estimating the constants, and use an elementary count of split prime ideals. References to numbered sections and equations (1)–(8) below refer to the companion proof above.

## 1. Explicit jet cost

Use (5) with $a_i\ge1$ and $H_0,H_1$ bounding $h(b)+\log p$ on targets and tests respectively, with the same unweighted depth assumption. Its left side is at most
$$
 (|\mathcal T|+11n)H_1+
 9\frac{|\mathcal T|}{n} H_0\sum_i |Z_i|a_i^2.
 \tag{10}
$$
Here are details to keep the constants uniform. In §2.1 take the annulus $3/4\le |b|\le5/4$ and let $V_p\ge1$ bound the affine coordinates of all basis sections there. Such a finite bound exists by compactness of the inverse image of this annulus. Its numerical value disappears in the limit. Cauchy's formula on circles of radius $1/4$ about points of $|b|=1$ allows $V=2^L V_p^n 68^j$, using $|\Delta|\le17$ on $|b|=1$. The finite-place estimate is unchanged. Thus for $j\le C_* L$ where $C_*$ is fixed as $L\to\infty$,
$$
 \begin{aligned}
 h(1:\mathbf v_j(z))\le{}&
 (L+3n+5j)h(b_z)+j(5h(b_z)+\log17)+(3n+2j)\log p\\
 &+ L\log2+n\log V_p+j\log68+\log(2n(1+L+3n+5j))\\
 \le{}& (L+10j)(h(b_z)+\log p)+o(L).
 \end{aligned}
$$
The error is uniform over the fixed finite sets and this range of orders. For a target of weight $a_i$, summing over $j<\lfloor La_i\rfloor$ gives at most $(a_i+5a_i^2)L^2 H_0+o(L^2)$. The maximal minors cost another $O(N\log N)=o(L^2)$ in total. The kernel dimension is at least $2nL/3$, so the coefficient height divided by $L$ has limsup at most $9H_0\sum_i|Z_i|a_i^2/n$ by §2.2. For a test $x$, the product formula uses the coefficient height once, the row at order $r_x$ and the loss $r_x H_1$. Since $\sum_x r_x\le n(L+3n)$, all orders are in the allowed range and the total cost after division by $L$ and passage to the limit is (10).

By equation (7) and Theorem 4.2 in [S. Le Fourn, *Surjectivity of Galois representations associated with quadratic Q-curves*](https://arxiv.org/pdf/1212.4713), 2013, pp. 18–21,
$$
 p\le 2\cdot10^{3.5}\big(\max(H/12+3,985)+4\log 2\big).
$$
In particular $p\le10^4 H$ in the range of (9). The polynomial
$$
 (1+16b+16b^2)^3-j b^4(1+16b)
$$
has leading coefficient $4096$. The elementary polynomial root bound gives $h(b)\le h(j)+30$, since its coefficients have absolute values at most $10^5\max(1,|j|)$ at infinity and at most $\max(1,|j|_v)$ at finite places before division by $4096$. An isogeny of degree $m$ changes the height of $j$ by at most $9.204+12\log m$ by [F. Pazuki, *Modular invariants and isogenies*](https://arxiv.org/pdf/1611.01094), 2019, Theorem 1.1(1). For all auxiliary degrees $\le p^{1/3}$ we can therefore take
$$
 y=\log p,\qquad H_0=20y,\qquad H_1=2H .
$$
The total depth requirement follows from $W_r\le H+\log1729$.

## 2. A supply of split primes

For the given $r$ use the corresponding ring $\mathcal O=\mathbf Z[i]$ or $\mathbf Z[\zeta_3]$. Each choice below is made separately for its own ring. For $x\ge1$ we claim
$$
 \left|2\sum_{\substack{\ell\le x\\ \ell\ {\rm split}}}
       \frac{\log\ell}{\ell}-\log x\right|\le1000.
 \tag{11}
$$
Indeed the number $R(x)$ of nonzero integral ideals of norm at most $x$ satisfies $|R(x)-c_0 x|\le20\sqrt x$ with $1/2\le c_0\le1$. Both rings are principal. Count nonzero lattice points in a disk of radius $\sqrt x$ and divide by the number of units. Centered fundamental parallelograms have radius at most one and area $1$ or $\sqrt3/2$, giving the bound by comparison with disks of radii $\sqrt x\pm1$.

Let $\Lambda_{\mathcal O}(m)$ sum $\log N\mathfrak p$ over prime ideal powers $\mathfrak p^a$ of norm $m$. It is at most twice the rational von Mangoldt function. The rational sum over $(k,2k]$ is at most $\log\binom{2k}{k}\le2k\log2$ for integers $k\ge1$, by the factorial valuations. Summing over successive powers of two up to the next such power gives $\sum_{m\le x}\Lambda_{\mathcal O}(m)\le6x$, and partial summation gives $\sum_{m\le x}\Lambda_{\mathcal O}(m)/\sqrt m\le12\sqrt x$.

The sum of $\log N\mathfrak a$ for ideals of norm at most $x$ differs from $c_0 x\log x$ by at most $61x$, by partial summation of $R$ and $\log x\le\sqrt x$. By unique factorization of ideals the same sum is $\sum_{m\le x}\Lambda_{\mathcal O}(m)R(x/m)$, differing from $c_0 x\sum_{m\le x}\Lambda_{\mathcal O}(m)/m$ by at most $240x$. Rational prime powers of exponent at least two contribute at most $2\sum_{k\ge2}\log k/(k(k-1))\le8$ to the last normalized sum. The unique ramified rational prime contributes less than one at exponent one. Division by $c_0 x$ in the comparison proves (11).

Thus $(y^{3/4},y]$ contains at least $y^{3/4}/10$ split primes. Indeed their sum of $\log\ell/\ell$ is at least $(\log y)/8-1000\ge(\log y)/10$ in the range (9). Take two disjoint sets of $s=\lfloor y^{3/4}/100\rfloor$ such primes, giving two coprime choices of $M_0$. Since $\log y\ge10^6$, the construction of §3 gives
$$
 M_0\le p^{1/3},\quad D_0=2^s\le p^{1/100},
 \quad \psi(m)\le2m,\quad XS\le p,\quad D_0/S\le2y .
$$
In fact $\log M_0\le s\log y$, $\sum_{\ell\mid M_0}1/\ell\le1/100$, and there are at most $y$ dyadic intervals. In (7) we may use
$$
 B_*=\exp(y^{1/4}/1000).
$$
Each factor has logarithm at least $1/(2\sqrt y)$ and each selected $m$ has at least $s/2$ factors.

## 3. Comparison

Use $A_0=p^2/(10^4D_0\sqrt X)$ and $a_f=A_0/\sqrt f\ge1$. There are at most $2p^2$ labels in $\mathcal L$, giving $|\mathcal T|\le8p^2 XS$. At most two order-$e$ automorphisms, $p+1$ bases per automorphism, $2f$ subgroups and twelve points of order four give $|Z_f|\le100pf$. Hence
$$
 \sum_f |Z_f|a_f\le100pD_0 A_0\sqrt{2X}\le n/3,\qquad
 \sum_f |Z_f|a_f^2\le100pD_0A_0^2\le p^5/(D_0X).
$$
At least $p/2$ labels match for every embedding, and depth is at least $w_r(q)/3$. The split subgroup count of §3 and (10) give
$$
 \frac{p^3}{6\cdot10^4}(S/D_0)W B_*
 \le 40p^3 H+3000p^4 (S/D_0)y .
$$
In particular
$$
 W\le10^9((D_0/S)H+py)/B_*\le10^{14} yH/B_*.
$$
Since $y^{1/4}/1000\ge \log y+20\log10$ for $\log y\ge10^6$, the two choices together give $W_r\le H/1000$. The radical comparison in §4 now gives $\log\operatorname{rad}(abc)\le0.84 H$ using $p\le10^4H$, $|T|\le1729e^H$ and $\log\log p\ge10^6$. Since $\log c\ge H-\log1728$, this proves (9).

## 4. Two versions of the arithmetic input

With any constant $K>0$ such that $c\le K\operatorname{rad}(abc)^{11/10}$ for every positive coprime $a+b=c$, an admissible bound for the exceptional primes is
$$
 \max\{\exp(\exp(10^6)),\ 10^6(1+\log^+ K)\}.
$$
Indeed (9) gives $(13/200)\log c\le\log K$, and $H\le\log c+\log1728$.

More explicitly, by [the integer radical proof, part 2](R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md), for such triples with $\log c\ge T_0$ one has $\log\operatorname{rad}(abc)>(7/8)\log c$, where
$$
 T_0=2^{\,2^{\,3\cdot 2^{25\,600\,000}}}.
$$
This is the specialization at $\eta=1/8$ of the statement $\mathrm{OAI.NumberTheory.ABC.Effective.log\_radical\_bound}$, whose three successive parameters are $2^{512000}$, $2^{(2^{512000})^{50}}$ and $T_0$. With this input one can take
$$
 C=10^5 T_0 .
$$
In fact $p>C$ gives $\log\log p>10^6$ and $\log c\ge p/10^4-\log1728>T_0$, contradicting (9). This proves the absolute bound over $\mathbf Q$ using the effective logarithmic radical estimate alone. $\square$
