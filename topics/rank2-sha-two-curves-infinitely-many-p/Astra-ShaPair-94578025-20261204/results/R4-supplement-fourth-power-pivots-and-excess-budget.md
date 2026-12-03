# Near-consecutive independent columns and a quadratic excess budget for the original multiples-of-four minor

**Proved intermediate result.** This applies to exactly the determinant $D_{n,d}$ of [R1](R1-first-independent-minor-and-complex-height.md), with rows $4,8,\ldots,4n$ and first independent columns $4j_1,\ldots,4j_n$. If $b'$ is the size of the union of the four rotations of the support of the original tame divisor, then
$$
 \sum_{s=1}^n(j_s-(s-1))\le b'(4n+1)/4+n.                         \tag{1}
$$
It follows that $\log|D_{n,d}|\le 2n^2\log n+O_d(n^2)$ at all complex embeddings. For every sufficiently large split $p$, put
$$
 V_p(n)=\min_{z_1,\ldots,z_n\in\mathbf Z_p}
             v_p\!\left(\prod_{a<c}(z_a^4-z_c^4)\right).
$$
The minimum exists because finite valuations occur and they are nonnegative integers. At each place $v$ above such $p$, $v(D_{n,d})\ge 2V_p(n)$ with $v(p)=1$. Outside a fixed finite set, the sum of all good inert valuations and all excess split valuations above $2V_p(n)$, weighted as in the product formula, is $O_d(n^2)$.

## Projection preserving the translation law

In the notation of [R70](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md) and [R4](R4-original-wronskian-and-quadratic-global-excess-budget.md), set $h_k(z)=\partial_u^k H(0,z)$. Use the *simultaneous* rotation in the two variables to form
$$
    g_k(z)=\frac14\sum_{\delta\in\mu_4}\delta^k h_k(\delta z),
                       \qquad 0\le k\le4n .
$$
It gives $g_k^{(l)}(0)=h_k^{(l)}(0)$ if $k+l\equiv0\bmod4$, and zero otherwise. In particular $g_0^{(4)}(0)=f_d^{(4)}(0)\ne0$ by R70 immediately after (5). For a period $\lambda$ also $\delta\lambda$ is a period. The multiplier in the $r$th term of the translation formula satisfies $\delta^k(c\overline{\delta\lambda})^{k-r}=\delta^r(c\bar\lambda)^{k-r}$. Hence
$$
 g_k(z+\lambda)=\sum_{r=0}^k {k\choose r}(c\bar\lambda)^{k-r}g_r(z).
$$
Each function has at most simple poles in the union of the rotated supports. As in R4, evaluating on translates of a point where $g_0\ne0$ proves independence. Their Wronskian is a nonzero elliptic function, with total pole degree at most $b'(4n+1)$ since local residues can be concentrated in one row by a constant change of basis. Thus for the first independent indices $a_0<\cdots<a_{4n}$ over all columns of these $4n+1$ rows one gets
$$
      \sum_{i=0}^{4n}(a_i-i)\le b'(4n+1)
$$
from the vanishing sequence formula of R4.

The coefficient matrix is the direct sum of four rectangles, pairing row class $k\bmod4$ with column class $-k\bmod4$. As each new column is supported in just one row class, a scan of the whole matrix retains exactly the union of the independent columns chosen by scanning each block separately. The block for column class zero has $n+1$ pivots and each other block has $n$. These counts agree separately with the counts of $0,\ldots,4n$ in each column class. Within each block every retained column is at least the corresponding index in this initial segment. Thus the total deficiency bound applies to each block individually. If $4t_0<\cdots<4t_n$ are the retained columns in class zero, we get $4\sum_{i=0}^n(t_i-i)\le b'(4n+1)$.

In the zero block, the positive rows are the original raw $S_{4k,4j,d}$ with exactly their original coefficients. Deleting $g_0$ leaves rank $n$ on columns $4t_0,\ldots,4t_n$. The sum of the first independent indices $j_s$ for the positive rows is at most $\sum_{i=0}^n t_i$, by keeping an independent $n$-subset and comparing it with the earliest independent columns. Subtracting $n(n-1)/2$ gives (1).

## Bounds for the same minor

In R1, (1), replace the actual column indices $4j_s$ by $4(s-1)$ using (1) above. The change in the sum of $x\log(x\vee1)$ is $O_d(n\log(n+1))$, since all indices are $O_d(n)$. This gives the claimed complex bound. The moduli of all embeddings agree by $D_{n,d}\in(\sqrt d)^n\mathbf Q(i)$.

For the finite places, take the same original moment measure of [R2](R2-ordinary-valuation-of-the-same-nonzero-minor.md). In R4's finite atomic Cauchy–Binet argument, each of the two alternants is an integral polynomial multiple of the Vandermonde on the fourth powers of the respective atom coordinates. Each thus has valuation at least $V_p(n)$, and the bound $2V_p(n)$ persists on taking the integral measure limit. The fourth-power lower bound in R2, (3), yields
$$
   V_p(n)\ge 2n^2/(p-1)-O(n(1+\log_p n)).
$$
For an upper bound, take $n$ independent Haar-uniform points in $\mathbf Z_p$. For distinct indices and every $\delta\in\mu_4$, $z_a-\delta z_c$ is Haar-uniform, with expected valuation $\sum_{r\ge1}p^{-r}=1/(p-1)$. Factoring the fourth-power differences and taking expectations gives $V_p(n)\le 2n(n-1)/(p-1)$. Also $V_p(n)=0$ if $p>4n$, since the fourth powers modulo $p$ then contain at least $n$ distinct residues. The fixed-modulus prime number theorem and Chebyshev bounds used in R2 now give
$$
 \sum_{p\equiv1(4)}2V_p(n)\log p=2n^2\log n+O(n^2).
$$
Use the lower estimate for $p\le n$ and the upper estimate for $p\le4n$. Omitting any fixed finite set of primes costs at most $O_d(n^2)$.

Finally, putting $w_v=[L_v:\mathbf Q_p]/[L:\mathbf Q]$ for $L=\mathbf Q(i,\sqrt d)$ and omitting a fixed finite set $\mathcal E_d$ as in R4, the complex bound, (3) of R2 and the R1 bound at bad places give
$$
 0\le\sum_{p\notin\mathcal E_d}\sum_{v\mid p}w_v
 \big(v(D_{n,d})-\mathbf 1_{p\equiv1(4)}\,2V_p(n)\big)\log p
     \le O_d(n^2),
$$
where the subtracted term at inert primes is understood as zero. This obtains the quadratic excess budget on the same multiples-of-four matrix as the two original tame-grid comparisons. It gives no lower bound for the part of that excess due to both usual primary groups being infinite.

## A fixed-prime form of the remaining estimate

For each retained good prime let $E_{p,d}(n)$ denote the inner weighted excess in the last displayed formula, including the factor $\log p$. It is nonnegative. Fatou's inequality for counting measure gives
$$
 \sum_{p\notin\mathcal E_d}\liminf_{n\to\infty}\frac{E_{p,d}(n)}{n^2}<\infty.
$$
Indeed the sums before the limit are bounded by one constant independent of $n$, by the proved product-formula estimate. Apply the same statement to the sum of the two rows' excesses after enlarging the fixed exceptional set. Consequently, to contradict cofinite simultaneous usual infinitude it would suffice to prove, at each bad prime in a set $\mathcal P$, a fixed-prime lower bound $\liminf_n(E_{p,137}(n)+E_{p,219}(n))/n^2\ge c(p)$ with $\sum_{p\in\mathcal P}c(p)=\infty$. Such lower bounds need not have a common threshold in $n$. A bound only on a prime-dependent subsequence (a limsup), or an extra $O_p(n)$ number of divisibility factors, does not supply this implication. No such divergent lower bounds are asserted here.
