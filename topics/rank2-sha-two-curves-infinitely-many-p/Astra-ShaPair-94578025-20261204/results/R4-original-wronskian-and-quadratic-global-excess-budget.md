# The Wronskian of the original Kronecker rows and the prime-divisibility budget of one nonzero minor

**Proved intermediate result.** Fix $d=137$ or $219$ and use the unprojected Kronecker kernel $H(u,z)=F(u,z)+f_d(z)$ from [R70, (1)](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md). The raw coefficients of $F$ are $S_{k,l,d}/(k!l!)$. For $k=1,\ldots,n$ take the first $n$ independent columns of $(S_{k,l,d})_{l\ge0}$ over the original number field, with indices $j_1<\cdots<j_n$; put $\Delta_{n,d}=\det(S_{k,j_s,d})_{k,s=1}^n$. These indices exist, and if $b$ is the number of marks in the support of the original divisor, then
$$
  0\le \sum_{s=1}^n(j_s-(s-1))\le b(n+1)+n .                      \tag{1}
$$
In particular the same nonzero algebraic number satisfies
$$
 \log|\Delta_{n,d}|\le \tfrac12 n^2\log n+O_d(n^2)                 \tag{2}
$$
at every complex embedding. At every sufficiently large split prime $p$ and each place over $p$ we have, with $v(p)=1$,
$$
           v(\Delta_{n,d})\ge B_p(n):=2\sum_{i=0}^{n-1}v_p(i!).     \tag{3}
$$
The split prime sum of $B_p(n)\log p$ is $\tfrac12n^2\log n+O_d(n^2)$, including or omitting any fixed finite set. For this same original minor the sum of all good inert valuations and all excess split valuations over (3), with their product-formula weights, is $O_d(n^2)$.

## Wronskian on the elliptic curve

Let $h_k(z)=\partial_u^kH(0,z)$, $0\le k\le n$, so $h_0=f_d$, and $h_k^{(l)}(0)=S_{k,l,d}$ when $k>0$. For a period $\lambda$, R70 gives exactly
$$
 h_k(z+\lambda)=\sum_{r=0}^k {k\choose r}(c\bar\lambda)^{k-r}h_r(z).
$$
The functions are independent: take $z_0$ with $h_0(z_0)\ne0$ outside the poles and any nonzero period $\lambda$. For a potential relation with last nonzero coefficient at $k$, evaluation at $z_0+m\lambda$ gives a polynomial in the integer $m$ of degree $k$ with nonzero leading coefficient. Hence the germs at zero are independent by analytic continuation.

Let $W(z)$ be the determinant of these rows differentiated in $z$ to orders $0,\ldots,n$. It is periodic since the translation matrix above is constant and has determinant one. Each $h_k$ has at most a simple pole at each of the $b$ marked classes; this is the simple-pole formula of R70 in the variable $z$. At a lift of any such mark use a constant invertible row operation to kill all residues except possibly one: the residue map to $\mathbf C$ has rank at most one. After this operation all other rows and their derivatives are regular at the mark. Only one row can have a pole in each determinant term, of order at most $n+1$. Thus $W$ is elliptic, its total pole degree at most $b(n+1)$. All rows are regular at zero.

For completeness, let $a_0<\cdots<a_n$ be the successive independent Taylor columns of the $n+1$ rows, equivalently their vanishing sequence after constant row reduction at zero. Independence of the germs implies that this sequence is finite. The new rows have leading terms $c_i z^{a_i}$ with $c_i\ne0$. By factoring $z^{a_i}$ from row $i$ and $z^{-j}$ from derivative column $j$ in the Laurent field, the remaining determinant has nonzero constant term $\prod_i c_i\det[(a_i)_j]_{i,j=0}^n$, where $(a)_j$ is the falling factorial. This is a Vandermonde on distinct $a_i$. Consequently $W\ne0$ and
$$
 \sum_{i=0}^n(a_i-i)=\operatorname{ord}_0W\le b(n+1)
$$
by the equality of the pole and zero degrees of a nonzero elliptic function. Deleting $h_0$ from the invertible matrix of the columns $a_0,\ldots,a_n$ leaves row rank $n$ and thus some nonzero $n$-minor after deleting one column. The first independent columns have componentwise indices no larger than those of any nonzero minor on the reduced rows. It follows that $\sum_s j_s\le\sum_i a_i$, proving (1) after subtracting $n(n-1)/2$. Column factorials and nonzero row factorials do not change any of the first independent indices. These first independent columns can equally be defined over the original number field since they are detected by algebraic minors.

## Complex sizes

Use the unprojected entire kernel $(\sigma(u)/u)A(z)F(u,z)/u$ of R70, proof of (6). For $F/u$ the normalized indices are the row powers $m=k-1$ and column powers $l=j_s$. Its two separate constant-one pole-clearing factors preserve the determinant on the chosen indices by the triangular argument in [R1](R1-first-independent-minor-and-complex-height.md). The separate-circle Cauchy bounds and the row and column factorials therefore give
$$
 \log|\Delta_{n,d}|\le \tfrac12\sum_{s=1}^n
       (s\log s+j_s\log(j_s\vee1))+O_d(n^2).
$$
Indeed $j_n=O_d(n)$ by (1), and the shift $s-1$ in the power of $u$ changes the total only by $O(n\log(n+1))$. The mean-value bound for $x\log(x\vee1)$ on $[0,O_d(n)]$ and (1) show that replacing all $j_s$ by $s-1$ also costs only $O_d(n\log(n+1))$. This proves (2) in the chosen complex frame. R68 shows $S_{k,l,d}\in\sqrt d\,\mathbf Q(i)$ for this fixed row, so $\Delta_{n,d}=(\sqrt d)^n q$ with $q\in\mathbf Q(i)$. Every complex embedding has the same modulus.

## The finite-place sum for this minor

[R2](R2-ordinary-valuation-of-the-same-nonzero-minor.md), equation (2), gives the original moment matrix up to unit row and column factors for the integral measure $\nu$ on $\mathbf Z_p^2$. It applies for every $k>0,l\ge0$; choosing either of the two split places amounts to taking $\bar\pi$ for that place and $\pi$ for its conjugate in the same ordinary kernel construction. The extra embeddings over $\mathbf Q(i)$ only change the quadratic coefficient character. For integral points $t_1,\ldots,t_n\in\mathbf Z_p$,
$$
 v_p\!\left(\prod_{a<c}(t_c-t_a)\right)\ge \sum_{i=0}^{n-1}v_p(i!).
$$
Indeed the determinant of the polynomials $\binom{t_a}{i}$, $0\le i<n$, is integral and equals the Vandermonde divided by $\prod i!$; binomial polynomials are integral-valued on $\mathbf Z_p$ by density. For an integral finite atomic measure the moment matrix factors as the matrix of row monomials times the diagonal of atom masses times the transpose of the column monomial matrix. Cauchy–Binet on this factorization yields a sum of products of two alternants on the two coordinates of the *same subset of atoms*. Each is divisible as an integral polynomial by the ordinary Vandermonde, since every pairwise difference of its variables is a distinct prime divisor. No division by $n!$ occurs. Thus (3) holds for finite integral atomic measures, and for $\nu$ by approximation of its finitely many continuous integrands using masses of residue boxes. This proves (3).

The classical prime number theorem in the progressions modulo four, by partial summation, gives $\sum_{p\le x,\;p\equiv1(4)}\log p/(p-1)=\tfrac12\log x+O(1)$. From Legendre's formula $v_p(i!)=i/(p-1)+O(1+\log_p i)$ for $p\le i$, the error summed with weights $\log p$ over $p\le i$ is $O(i)$ by the Chebyshev bounds. It follows that $\sum_{p\equiv1(4)}v_p(i!)\log p=\tfrac12 i\log i+O(i)$. Summing over $i<n$ and multiplying by two gives the asserted split main term. Omitting any fixed finite set costs $O_d(n^2)$.

More precisely, use $L=\mathbf Q(i,\sqrt d)$ and weights $w_v=[L_v:\mathbf Q_p]/[L:\mathbf Q]$. Fix a finite set $\mathcal E_d$ containing the exceptions in (3) and the exceptions in good-place raw integrality in the [R69 supplement](../../Astra-TwoSha-421b40c0-20261203/results/R69-supplement-integrality-of-the-original-raw-kronecker-array-at-all-good-primes.md). At these finitely many places the lower bound $v(\Delta_{n,d})\ge -O_{v,d}(n^2)$ follows as in R1 since $j_n=O_d(n)$. The product formula and (2),(3) give
$$
 0\le \sum_{p\notin\mathcal E_d}\sum_{v\mid p}
 w_v\big(v(\Delta_{n,d})-\mathbf 1_{p\equiv1(4)}B_p(n)\big)\log p
 \le O_d(n^2).                                                        \tag{4}
$$
All terms are nonnegative by (3) and good-place integrality. The estimate uses neither Selmer bound nor a postulated sign for a principal complex minor. A lower bound exceeding this quadratic budget under the hypothesis that both usual primary groups are infinite at all sufficiently large primes is still missing.
