# R1 — All-tame divided differences of actual shifted moment matrices

**Proved intermediate result.** This supplies a cross-prime determinant budget of order $H^2\log H$ (rather than the previous trivial-branch-only $O(H^2)$) for arbitrary shifted columns of a fixed total moment degree. It does not prove that the net budget is positive or that any new original primary group is finite.

## 1. Original inputs and matrices

Retain exactly the signed Robert function $f_d$ and invariant derivative $D$ of [053b R6, (1), (4), (5)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), for $d=137,219$. Write $a_{d,n}=d^{-n-1}D^nf_d(O)$ for positive even $n$. They belong to a fixed number field. At all sufficiently large good split rational primes $p$, choose the ordinary place as in R6, with common unit formal period $\Omega$. Its integral measure $\mu_d$ satisfies $\int_{\mathbf Z_p}x^n\,d\mu_d=\Omega^n D^nf_d(O)$. Transport it by the map $x\mapsto d^{-1}x$ and multiply by $d^{-1}$; denote this new integral measure by $\lambda_d$. Hence
$$
  \Omega^n a_{d,n}=\int_{\mathbf Z_p^\times} x^n\,d\lambda_d + \epsilon_{d,n},
  \qquad v_p(\epsilon_{d,n})\ge n. \tag{1}
$$
The bound is simply the integral over $p\mathbf Z_p$, and avoids any Euler-factor normalization. All valuations below use $v_p(p)=1$. In the notation of [93e R32, integral ideal and full original formal germ](../../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md), the original trivial tame Mellin transform belongs to $T^s\mathcal O[[T]]$ for $s=2$, or $s=4$ when both original usual primary groups are infinite. Dilation by the unit $d^{-1}$ and scalar $d^{-1}$ preserves this membership: in the trivial summand the dilation acts as multiplication by a binomial-series unit. No assertion about depth on other summands is required.

Take distinct positive even row indices $J$ in $[H,2H)$, with $H$ a positive integer, and a square matrix $M$ with these rows. A column is specified by a list of $r$ pairs $(d_\ell,k_\ell)$, where $d_\ell\in\{137,219\}$ and $k_\ell\ge0$ is even; its entry at row $j$ is
$$M_{j,\mathrm{col}}=\prod_{\ell=1}^r a_{d_\ell,j+k_\ell}.$$
The total degree $r$ is the same for all columns, but shifts, colors and their multiplicities may vary. Let every column have at least $q$ zero shifts, where $0\le q\le r$. We do not divide by a reference moment or assume that any normalized original leading coefficient is a unit.

Partition $J$ into residue classes $C$ modulo $p-1$. Put $t_j=(1+p)^j-1$, $e_j=v_p(t_j)=1+v_p(j)$, and
$$
  B_j=\sum_{\substack{i\in C\\i\ne j}}(1+v_p(i-j)),\qquad
  b_j=sq e_j\,{\bf1}_{p-1\mid j}.
$$
For every such split prime, if $j-b_j\ge B_j$ for all $j\in J$, then
$$
 v_p(\det M)\ \ge\
 \sum_{j\in J}b_j+
 \sum_{\substack{i<j,\ i,j\in J\\ i\equiv j\pmod{p-1}}}(1+v_p(i-j)).
 \tag{2}
$$
For fixed $r,q$ this hypothesis holds simultaneously at every sufficiently large good split $p$ once $H$ is sufficiently large; no uniform bound on the nonnegative shifts is needed. The valuation of zero is infinity.

## 2. Integral divided-difference proof including all tame classes

For each residue $c$ modulo $p-1$, define
$$
 L_{d,c}(T)=\int_{\mathbf Z_p^\times}\omega(x)^c(1+T)^{\log_p\langle x\rangle/\log_p(1+p)}\,d\lambda_d(x)\in\mathcal O[[T]] .
$$
The binomial coefficients are integral and the transform evaluates to the unit moment at $T=t_j$ if $j\equiv c$. By the input, $L_{d,0}\in T^s\mathcal O[[T]]$. In class $C$ with residue $c$, the function for a shifted factor is
$$
 F_{d,k,c}(T)=L_{d,c+k}((1+p)^k(1+T)-1).
$$
The residue index is taken modulo $p-1$. Substitution is integral because the constant $(1+p)^k-1$ lies in $p\mathcal O$. Thus $F$ is an integral series on the open unit disk, and (1) reads
$$ \Omega^{j+k}a_{d,j+k}=F_{d,k,c}(t_j)+\epsilon_{d,j+k}. $$
Multiply each row of $M$ by the unit $\Omega^{rj}$ and each column by $\Omega^{\sum_\ell k_\ell}$. Its entries are now the products of the displayed expressions. Since every factor is integral, the difference from the product of the $F$ evaluations has valuation at least $j$. If $c=0$, every zero shift contributes a factor $T^s$ to the analytic product; so we may divide its analytic series by $T^{sq}$. Divide the corresponding actual row by $t_j^{sq}$ when $c=0$. The normalized matrix on each class has entries
$$
   A_{j,\mathrm{col}}=G_{C,\mathrm{col}}(t_j)+\eta_{j,\mathrm{col}},
   \qquad G_{C,\mathrm{col}}\in\mathcal O[[T]],\
   v_p(\eta_{j,\mathrm{col}})\ge j-b_j. \tag{3}
$$
Here $G$ is the product of the $F$ with that common factor removed, or the original product in nontrivial classes. The row division accounts for precisely $\sum b_j$ in (2).

Fix a class with nodes $t_{j_1},\ldots,t_{j_m}$ (in any order). For $1\le u\le m$ the divided difference at the first $u$ nodes of a function with values $z_i$ is
$$
   \sum_{i=1}^u \frac{z_i}{\prod_{1\le h\le u,\ h\ne i}(t_{j_i}-t_{j_h})}.
$$
For $G\in\mathcal O[[T]]$ this is integral. Indeed for the monomial $T^n$ it is zero for $n<u-1$ and otherwise the complete homogeneous symmetric polynomial of degree $n-u+1$ in the nodes. The identity follows by partial fractions of $\prod(1-t_{j_i}X)^{-1}$ (or the polynomial interpolation identity), and the sum for the power series converges since every node lies in $p\mathcal O$. For the error terms in (3) each summand is integral because the valuation of its denominator is at most $B_{j_i}$, by the exact odd-prime identity $v_p(t_i-t_j)=1+v_p(i-j)$. This proves integrality of every divided-difference row of (3).

The row operation taking evaluations to these ordered divided differences is triangular, with diagonal entry $\prod_{h<u}(t_{j_u}-t_{j_h})^{-1}$. Apply it separately to every residue class, permuting rows first if necessary. The resulting square matrix is integral. Its determinant times the product of all within-class Vandermonde determinants, times the previously extracted row factors and a unit, is $\det M$. This proves (2), not just a rank bound for the reduction.

For the uniform hypothesis, for every fixed row $j$ the number of other nodes in its class is at most $2\lfloor H/(p-1)\rfloor$; for valuation at least $h\ge1$ in their index differences the number is at most $2\lfloor H/((p-1)p^h)\rfloor$. Therefore $B_j\le 2Hp/(p-1)^2\le 5H/8$ for split $p\ge5$. Also $b_j\le4q(1+\log(2H)/\log5)$, which is $o(H)$ for fixed $q$. This proves the stated simultaneous hypothesis.

## 3. Explicit cross-prime budget

Let $J_H$ consist of all positive even integers in $[H,2H)$ and $N=|J_H|=H/2+O(1)$. Sum the within-class term of (2), weighted by $\log p$, over sufficiently large good split primes (one chosen place per rational prime):
$$
 V(H)=\sum_{p\equiv1\bmod4}^{\rm good}\log p
 \sum_{\substack{i<j\in J_H\\i\equiv j\pmod{p-1}}}(1+v_p(i-j)).
$$
Then
$$ V(H)=(1/8+o(1))H^2\log H. \tag{4} $$
Indeed write $h=(p-1)/2$. For $h\le N$ the $N$ consecutive half-indices are distributed among $h$ classes with counts differing by at most one. Thus the number of pairs is $N^2/(2h)-N/2+O(h)=N^2/(p-1)+O(N)$. For $h>N$ there are no pairs. The total error is $O(H^2)$ by Chebyshev's estimate $\sum_{p\le H+O(1)}\log p=O(H)$. The main sum uses the prime number theorem in the fixed progression $1\bmod4$, giving $\sum_{p\le H,\ p\equiv1(4)}\log p/(p-1)=(1/2+o(1))\log H$ by partial summation. The extra $v_p(i-j)$ contribution is $O(H^2)$: for each positive $a$, pairs with $p^a\mid i-j$ and $p-1\mid i-j$ number at most $N^2/(hp^a)$ by counting subsequent half-indices from each first one. Summation in $a,p$ is bounded by a constant times $H^2\sum_p\log p/(p-1)^2$. This proves (4). Fixed bad primes contribute only $O(H^2)$.

For the depth part, the same elementary count gives
$$
 W(H)=\sum_{p\equiv1\bmod4}^{\rm good}\log p
          \sum_{\substack{j\in J_H\\p-1\mid j}} (1+v_p(j))
       =(1/2+o(1))H\log H .
$$
In fact the number of multiples is $H/(p-1)+O(1)$ for $p\le 2H+1$; the weighted total error is $O(H)$. For the valuations count multiples of $(p-1)p^a$ in this interval. Their number is at most $2H/((p-1)p^a)$ by bounding by the count in $[1,2H]$, giving total $O(H)$. This gives an unconditional extra $2qW(H)$; under failure of G1, all sufficiently large study primes have simultaneous usual infinitude, and on those ordinary primes the depth term increases to $4qW(H)$ (if all sufficiently large good split primes are included, as in the ordinary inputs). The finitely many omitted primes cost $O(qH)$ in this term.

Thus (4) is a genuine cross-prime constraint on shifted original matrices even without the trivial branch. It avoids the pair-count loss in [7b892d4e R2](../../GPT62-ShaPair-7b892d4e-20261213/results/R2-ordinary-actual-bracket-gain.md), whose explicit bonus counted only pairs of trivial-branch weights.

## 4. Quantifiers and remaining budget

The matrices have actual entries, not arbitrary residue classes. Nonzero minors do exist with suitable shifts, e.g. with $r=2,q=1$, one unshifted $a_{137,j}$ and a shifted $a_{137,j+k}$ per column. The unshifted entries are nonzero by the absolute Euler product in [period-balanced R1, (1)](../../GPT62-ShaPair-0a6e7b2c-20261213/results/R1-period-balanced-moment-amplification.md). For any fixed distinct even row indices, the sequences $k\mapsto a_{137,j+k}$ (even $k$) are linearly independent: the same formula gives $a_{137,n}\sim-4c^{n+1}n!$, with nonzero $c=\bar\lambda/\beta$, since the primary Hecke series tends to 1 by absolute convergence at weight 3 and dominated convergence as the weight grows. A nonzero linear combination is dominated by the term of highest $j$ after division by its factorial and common exponential. Consequently the columns for all even shifts span the full row space, yielding a finite nonzero minor. This existence statement gives no height bound for the chosen shifts and is not a route to G1 by itself; the example also has a common global row factor.

The leading term in (4) is independent of failure. For fixed $q$, the failure-specific extra term is only order $H\log H$. One must pay all archimedean factorial growth, denominators (including reference scaling if introduced), and the actual choice of a nonzero minor. The bounds concern one ordinary place at each split prime; no unproved conjugate-place gain is counted. In particular dividing a square matrix by arbitrary common global row scalars cannot create a net product-formula gain. The useful next problem is a genuine shifted/nonhomogeneous minor with a sufficiently low height and failure-specific Smith improvement *on that same minor*. No new successful study prime has been proved; G1 and G2 remain open.
