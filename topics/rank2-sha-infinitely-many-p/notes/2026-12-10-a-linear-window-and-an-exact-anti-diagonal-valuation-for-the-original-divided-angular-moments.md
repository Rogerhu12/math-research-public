# A linear window and an exact anti-diagonal valuation for the original divided angular moments

Let $R_d=C^{(d)}(0)/B^{(d)}(0)$ be the [fixed rational theta ratios](2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md) for the curve with coefficient $225$. At $p_*=89$ let $F=D_C/D_B$ be the integral graph coordinate, $u=\log_{89}g$ for the marked generator, and $c=v_{89}(F'(0))$. The [comparison at 89](2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md) with the certified usual Tate–Shafarevich group at this prime gives $c<\infty$, and $v_{89}(u)=1$. We do not require $c=0$.

For every $m\ge1$ choose any positive integers $a_0,\ldots,a_{m-1}$ divisible by $90$, including repeated values. Write $t_j=1+v_{89}(a_j)$ and choose an integer $\ell\ge1$ such that
$$
 89^\ell\ge m,\qquad \ell>c-\min_j t_j .
$$
Put $n=89^\ell-m+1$, and form the single rational matrix
$$
                 V_{ij}=\frac{R_{a_j(n+i+j)}}{(n+i+j)^2},
                   \qquad 0\le i,j<m.                                \tag{1}
$$
The columns have the following simultaneous lattice statement:
$$
          V\,\operatorname{diag}_j(89^{\,\ell-t_j-c})
                             \in\mathrm{GL}_m(\mathbf Z_{89}),\qquad
          v_{89}(\det V)=\sum_j(t_j+c-\ell).                         \tag{2}
$$
Indeed the normalized matrix reduces to an invertible anti-diagonal. Thus its Smith exponents, allowing negative exponents, are the integers $t_j+c-\ell$ in increasing order. One can take $\ell=\max(1,c,\lceil\log_{89}m\rceil)$ independent of the columns. With this choice the entries use $1\le n+i+j\le \max(89^{\max(1,c)},89m)+m$. Along $m=89^\ell$ beyond the fixed threshold, $n=1$ at every size.

For the proof expand $F(e^X-1)=\sum_{d\ge1}\eta_d X^d/d!$. Integrality of $F$ and the Stirling expansion give $\eta_d\in\mathcal O_{K,89}$, with $\eta_1=F'(0)$. For $s\in\mathbf Z_{89}$ the terms with $d\ge2$ in $F(e^{a_jus}-1)/s^2$ define an analytic function $H_j(s)$ of valuation at least $2t_j$. This uses $(d-2)t_j\ge v_{89}(d!)$ and convergence. Consequently, at positive integers $s$ the fixed ratio satisfies
$$
                   R_{a_js}/s^2=\frac{a_ju F'(0)}s+H_j(s).           \tag{3}
$$
When $i+j=m-1$ we have $s=89^\ell$, and the first term has valuation $t_j+c-\ell<2t_j$. Every other $s$ differs from $89^\ell$ by a nonzero integer of absolute value at most $m-1<89^\ell$. Its $89$-valuation is less than $\ell$. This proves (2). For a fixed effective way to determine $c$, inspect the actual rational ratios $R_{90\cdot89^d}$ until $v_{89}(R_{90\cdot89^d})<2(1+d)$. Equation (3) and $c<\infty$ guarantee termination, and then $c=v_{89}(R_{90\cdot89^d})-1-d$. The linear window itself needs no new numerical claim about this constant.

## The necessary precision at the known prime

The same result applies to the two integer sequences preserving $F'(0)$ at $89$ in [the simultaneous integer normalizations](2026-12-09-simultaneous-integer-normalizations-of-the-original-angular-values-and-their-binomial-returns.md). For (2) one can impose a weaker condition on any new integer sequence $J_n$:
$$
      J_n\equiv R_n\pmod{89^{\,2(1+v_{89}n)}}\qquad(90\mid n).       \tag{4}
$$
Indeed the change in (3) after division by $s^2$ has valuation at least $2t_j$. Thus the normalized reduction and all the Smith exponents in (2) are unchanged. This retains the actual pole coefficient at the specified precision without requiring compatible interpolation of every Taylor coefficient at $89$.

In a Chinese-remainder construction using other native primes, impose (4) directly at each $n$. This replaces the full $89$-adic interpolation congruence at that index. Its contribution to the logarithm of the common modulus, summed over $1\le n\le X$, is
$$
  2\log(89)\left(\left\lfloor X/90\right\rfloor+
                  v_{89}(\lfloor X/90\rfloor!)\right)=O(X).
$$
In particular there is no quadratic term at $89$ for this modified construction. The older sequences that maintain the whole $89$-adic interpolation still have the full modulus stated in their own construction.

## The corresponding local integrality at a study prime

If $p$ is another admitted inert prime, $p+1\mid a_j$, and the usual primary group at $p$ is infinite, the same graph coordinate there has $F_p(0)=F'_p(0)=0$. The tail argument for (3) gives
$$
                   R_{a_js}/(a_js)^2\in p^2\mathbf Z_p
                             \quad(s\ge1).                           \tag{5}
$$
More precisely this column is the restriction in $s$ of a convergent power series. With $u_p=\log g_p$, the coefficient of $s^d$ is $\eta_{d+2}u_p^{d+2}a_j^d/(d+2)!$. This formula keeps every Taylor term of the unmodified rational ratios at that prime. For $k<p-2$ and $p>3$, the $k$-th forward difference in $s$ at any integer belongs to $p^{k+2}\mathbf Z_p$. Terms of polynomial degree less than $k$ are killed. For all remaining degrees the lower bound $\min_{d\ge k}(d+2-v_p((d+2)!))\ge k+2$ follows from $k+2\le p-1$; for $d+2\ge p$ one has $d+2-v_p((d+2)!)\ge p-1$. Rationality gives the assertion in $\mathbf Z_p$.

For instance take every $a_j=a$, $p+1\mid a$, and $p>2m$. After removing the fixed factors $a^2$ from the matrix (1), take ordinary forward differences in both sets of consecutive indices. These are integral triangular changes of determinant one. The $(i,j)$ entry in the changed matrix has valuation at least $i+j+2$ by (5) and its difference bound. Hence
$$
                   v_p\big(\det(a^{-2}V)\big)\ge m(m+1)              \tag{6}
$$
at each such prime with infinite primary group. Equations (2) and (6) apply to the same nonzero rational determinant whenever $90\mid a$. In (6) the integer $a$ denotes the common column multiplier and $a^{-2}V$ divides every entry by $a^2$. The proof of (6) uses common column spacing; (2) itself permits unrelated spacings. Neither the linear size window nor the pole at $89$ bounds the contribution of the denominators of the unmodified ratios at primes outside the native columns.
