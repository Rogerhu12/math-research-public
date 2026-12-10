# R57.373. Simultaneous differences of the fixed ordinary periods; nonzero minors of every size

Write $B_s=P_{137}(s)/P_1(s)$ as in R372. Each is a well-defined nonzero number in a fixed number field for all sufficiently large multiples of four. For these weights put
$$
       C_b(s)=B_s/s^b,\qquad b=2,\ 4 .
$$
For a sufficiently large split prime $p$ write $r_p=a_{137}(p)+a_{219}(p)$. Always $r_p\ge2$. If **both** original usual $p$-primary groups are infinite, $r_p\ge4$. We use the hypothesis $r_p\ge b$ only for the lower bounds at $p$. All valuations are normalized by $v_p(p)=1$.

Choose once a sufficiently large auxiliary prime $q$ split in the three fields $K,T,k$ of R372 and with $\chi_{137}(q)=-1$. Such primes exist by the quadratic Chebotarev theorem: the squareclasses $-1,30003,-419,137$ are independent, by the valuations at $419,3,137$ and the sign. For any positive multiple $t$ of $q-1$ define the **same numbers at all places**
$$
 D_{m,b}(n;t)=\det(C_b(t(n+i+j)))_{0\le i,j<m},\qquad
 d_{j,b}(n;t)=\Delta_n^j C_b(tn),
$$
where $\Delta_n h(n)=h(n+1)-h(n)$. We prove:

* For every fixed $t,m,b$, $m\ge1$, the determinant is nonzero at a set of positive integers $n$ of natural density one. In fact the exceptional $n$ beyond a fixed cutoff lie in a finite union of sequences each growing at least exponentially in the preceding term. The same holds for any **nontrivial polynomial-coefficient linear combination of distinct fixed shifts**, including every $d_{j,b}$. These sequences therefore have no eventual polynomial-coefficient recurrence.
* Simultaneously at all sufficiently large split $p$ with $p-1\mid t,\ r_p\ge b$, put $a=1+v_p(t)$. At every place over $p$,
$$
 v_p(d_{j,b})\ge b+\min\left(tn,\ aj+v_p(j!)-\left\lfloor j/(p-1)\right\rfloor\right).       \tag{1}
$$
For every $m\ge1$, as soon as $tn\ge 2a(m-1)+v_p((2m-2)!)$,
$$
 v_p(D_{m,b})\ge bm+a m(m-1)
       +2\sum_{i=0}^{m-1}v_p(i!)
       -\left\lfloor\frac{m(m-1)}{p-1}\right\rfloor.          \tag{2}
$$
For $2m\le p$ the last two terms may both be omitted, giving the bound $m(b+a(m-1))$. In particular, under failure of the original infinitude assertion, we may impose the $b=4$ bound simultaneously at all matched split primes outside a **fixed finite set**.

### The actual scalar Euler correction

At each matched prime, R372 (2)–(4) give exactly
$$
 B_s=H_p((1+p)^{2s}-1)\,T_p(p^s/\alpha_{1,s}),\qquad
 H_p=L_{137,p}/L_{1,p}\in X^{r_p}\mathcal O[[X]],                \tag{3}
$$
where $H_p$ has exact finite order $r_p$. The binomial and the elliptic stabilization cancel. Unless $p$ splits in $T,k$ and $\chi_{137}(p)=-1$, the last multiplier is one. In that exceptional case it equals
$$
                         T_p(Z)=((1-Z)/(1+Z))^4 .
$$
Indeed for scalar Frobenius the two $F_p$ in R372 have arguments $-Z,Z$; at a nonscalar Frobenius $F_p$ is even. In particular $q$ is a prime of the exceptional type. The same proof works at every coefficient place, choosing the corresponding Gaussian ordinary embedding.

### Nonzero despite interpolation at a fixed prime

Work at $q$. Put
$$
 h(x)=H_q((1+q)^{2tx}-1)/(tx)^b .
$$
This is meromorphic on the closed disk $x\in\mathbf Z_q$, with at most a pole at zero; we have **not** assumed $r_q\ge b$. Also
$$
 A(x)=\alpha_{1,tx}=\pi_0(\pi_0^{2t})^x ,
$$
where $\pi_0$ is the ordinary Gaussian root at weight two. This follows directly from the ideal theta expansion. It is an analytic unit-valued function since $q-1\mid t$. Both functions are quotients of restricted series on the entire closed disk, by the exponential and binomial expansions. In particular $h$ is not identically zero.

Use a separate indeterminate $W$, and for the finitely many shifts $j\ge0$ involved put
$$
 R_j(x,W)=h(x+j)\left(\frac{A(x+j)-q^{tj}W}{A(x+j)+q^{tj}W}\right)^4 .
$$
The desired sequence at that shift is exactly $R_j(n,q^{tn})$ for all large $n$. Over the field of meromorphic functions of $x$, the $R_j$ have pairwise distinct fourth-order poles in $W$, since the pole at $-q^{-tj}A(x+j)$ has valuation $-tj$ on the disk. Any nontrivial polynomial-coefficient linear combination has a pole. In the determinant $\det(R_{i+j}(x,W))$ the pole for $j=m-1$ in the shift notation has order exactly $4m$: the reversing permutation has this order, and every other permutation has strictly smaller order. This proves nonvanishing of the rational function **for every size**, without any nondegeneracy assumption on a matrix of special values. The linear assertion applies to coefficients in any number field after fixing an extension of the embedding. For complex polynomial recurrences one can descend to the number field of the sequence by linear algebra on the finite-dimensional space of possible coefficient vectors of fixed degrees and order.

Multiply by all necessary $(x+j)^b$, constants and polynomial denominators in $W$, then remove the largest power of $W$ dividing the resulting polynomial. This gives
$$
                      \sum_{i=0}^N g_i(x)W^i,\qquad g_0\ne0
$$
with restricted analytic coefficients, scaled together to be integral. All denominators cleared are nonzero at the large integer inputs in question. A zero implies $v_q(g_0(n))\ge tn$. By Strassmann and expansion about each zero, the zeros $z$ of $g_0$ in $\mathbf Z_q$ are finite in number, each of some finite multiplicity $e_z$, and near such a zero
$v_q(g_0(n))=e_z v_q(n-z)+O(1)$. On the complement of the chosen neighborhoods the valuation is bounded by compactness. Thus sufficiently large exceptional integers near the same $z$ satisfy, for $n'>n$,
$$
                  n'-n\ \ge\ q^{\,tn/e_z-O(1)} .
$$
This proves the sparsity statement. Notice that replacing $T_q$ by its limit one at the outset would destroy the pole argument.

In particular $C_b(4n)$ itself cannot obey an eventual linear recurrence with polynomial coefficients. Otherwise a state of consecutive values of length the recurrence order would propagate via a rational matrix in $n$ beyond the finitely many zeros of the leading polynomial. Any order-plus-one fixed equally spaced observations would then be dependent over the field of rational functions in $n$. Clear denominators and sample the starting indices $(q-1)n/4$, at spacing $(q-1)/4$, contrary to the preceding result. The sequence of the unnormalized $B_{4n}$ has the same obstruction by clearing the polynomial normalization.

### A lower bound at all matched places at once

Let $p$ now be any matched prime with $r_p\ge b$. Put $\lambda=2t\log(1+p)$, of valuation $a$, and expand
$$
 h_p(x)=\frac{H_p(\exp(\lambda x)-1)}{(tx)^b}
         =\sum_{k\ge0} c_k x^k .
$$
It is regular also at zero. In a term contributing to $x^k$ we have $j\ge b$ positive exponents $e_i$ in the exponential series, of sum $k+b$. The denominator loss from factorials is at most
$$
 \sum v_p(e_i!)\le\sum(e_i-1)/(p-1)\le k/(p-1).
$$
After division by $t^b$ this proves the precise convenient estimate
$$
                     v_p(c_k)\ge b+ak-\lfloor k/(p-1)\rfloor .
$$

For any integer $n\ge1$, $\Delta_n^j n^k$ vanishes for $k<j$ and is an integer multiple of $j!$ otherwise, by the falling-factorial expansion. The coefficient bound is nondecreasing in $k$ and tends to infinity, so the difference on $h_p(n)$ has valuation at least $b+aj+v_p(j!)-\lfloor j/(p-1)\rfloor$. By (3) each value omitted in this calculation has the form $h_p(n+i)(T_p-1)$ with valuation at least $b+tn$ for $i\ge0$. This proves (1).

Perform the unit triangular forward-difference operations in both row and column indices, using $\Delta^i$ for row $i$ and $\Delta^j$ for column $j$, both based at zero displacement. The resulting entry at $i,j$ is $d_{i+j,b}$, with determinant unchanged. In the indicated range the error cutoff of (1) can be dropped. Every determinant term then has total valuation at least
$$
 bm+a m(m-1)+2\sum_{i=0}^{m-1}v_p(i!)
                    -\left\lfloor m(m-1)/(p-1)\right\rfloor
$$
since $(i+j)!$ is divisible by $i!j!$, and the sum of the floors is at most the floor of the sum. If $2m\le p$ every single floor in the entry bound is zero, proving the sharper version. If the entries are normalized instead by the index $(n+i+j)^b$ rather than by the weight $(t(n+i+j))^b$, the determinant is multiplied by $t^{bm}$, so the first term $bm$ becomes $abm$.

### A common-height consequence

For any finite set $\mathcal P$ of these split primes take $t$ a multiple of
$\operatorname{lcm}(q-1,\{p-1:p\in\mathcal P\})$. If all of them have $r_p\ge b$, for every $m$ with $2m\le\min\mathcal P$ and all sufficiently large $n$ outside the sparse exceptional set,
$$
 h(D_{m,b}(n;t))\ge
       \sum_{p\in\mathcal P} m\big(b+(m-1)(1+v_p(t))\big)\log p .       \tag{6}
$$
Indeed use the height of the reciprocal and all places over each $p$; the normalized local degrees add to one. R354 (2) supplies sets of unbounded cardinality with their minimum tending to infinity on the same weights, enlarged by the fixed factor $q-1$ as needed. For $b=4$ under simultaneous failure at all the primes, the difference terms in (6) give a genuinely quadratic-in-size payment even when $t$ is a unit at all these primes. The nonzero matrix uses the original ratios themselves, not a matrix chosen by Chinese remaindering their reductions. If a nonzero determinant violates (6) for $b=4$, some $p\in\mathcal P$ has $r_p\le3$ and hence at least one original usual primary group finite. This has not been shown on unbounded sets with minimum tending to infinity. In particular the density-one statement concerns shifts at **fixed** $t,m$ and gives no uniform small-height estimate.
