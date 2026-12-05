# Arbitrarily deep tests on the same nonzero integer sequence

**已证明（中间结果）。** Use [R49's original integer approximants](R49-nonzero-original-integer-logarithm-filters-at-every-weight.md) and their notation $u_m,P_{d,m},a_d$, with $a_{137}=6,a_{219}=8$. For integers $i,R\ge1$, put $B=2R-1$, $l_B=\operatorname{lcm}(1,\ldots,B)$, and
$$
 \lambda_j=(-1)^{j-R}\binom{j-1}{R-1}\binom{B}{j}\quad(R\le j\le B),\qquad
 J_{d,i,R}=l_B\sum_{j=R}^{B}\frac{\lambda_j}{j}
          P_{d,4ij}u_{4i}^{\,j}u_{8i}^{\,B-j}.                          \tag{1}
$$
This single integer sequence, including its range of summation, is defined independently of every study prime. Unlike the first interpolation formula, its precision has no upper restriction on $R$ at a fixed prime.

For every $i,R$,
$$
 v_2(J_{d,i,R})=2iB+a_d+v_2(i)+v_2(l_B),\qquad J_{d,i,R}\ne0.             \tag{2}
$$
Indeed the $\lambda_j$ are the Lagrange weights for evaluating polynomials of degree $<R$ at zero using the consecutive integers $R,\ldots,2R-1$; this follows from $\prod_{s\ne j}(-s)/(j-s)$ on that set. In particular $\sum\lambda_j=1$. By the all-weight valuations of $u,P_d$, after division of (1) by $l_B\,2^{2iB+a_d}i$ each summand is $\lambda_j$ times a 2-adic unit. Their sum is odd, proving (2).

For a sufficiently large split ordinary prime $p$ with $h=p-1\mid4i$ put $k=4i/h,\ v=v_p(k)$. For every $R\ge1$,
$$
 \boxed{\quad
 \frac{J_{d,i,R}}{u_{8i}^{\,B}}
  \equiv l_B\,4i\log(1+p)\,\mathcal M'_{d,p}(0)
                         \pmod {p^{(R+1)(1+v)}W}. \quad}                    \tag{3}
$$
There is no study-prime denominator on the left, as $u_{8i}$ is a unit. The factor $l_B$ on the right must be retained even when $p\le B$.

For the proof define $K(Y)=\sum_{j=R}^B\lambda_jY^j/j$. Then
$$
 YK'(Y)=Y^R\sum_{a=0}^{R-1}(-1)^a\binom{R+a-1}{a}(Y-1)^a
               \equiv1\pmod{(Y-1)^R}
$$
over $\mathbf Z[Y]$. Indeed $YK'$ is supported in degrees $R,\ldots,B$, and its derivatives of positive order $<R$ at 1 are zero by polynomial interpolation, while its value at 1 is 1. The polynomial on the right has the same two conditions by truncating $Y^{-R}$ at $Y=1$, which proves uniqueness in degrees $\le B$. Integrating their difference after division by $Y$ shows that
$$
 K(1+z)-K(1)-\log(1+z)=\sum_{a\ge R+1}c_a z^a/a,\qquad c_a\in\mathbf Z .
$$
Hence for $v_p(z)\ge1+v$, multiplication by $l_B$ puts the difference in $p^{(R+1)(1+v)}W$. For $a\le B$ the denominator divides $l_B$. For $a\ge2R$ with $a\ge R+1$, we have $v_p(a)\le a-R-1$: for $a<5$ the valuation is zero and for $a\ge5,\ p\ge5$ one has $v_p(a)\le a/2-1$. These bounds include $R=1$.

Take R43's same frame and its integral measure $\mu_d$. Put
$$
 r=\Omega^{-4i} u_{4i}/u_{8i}.
$$
It is crucial that $r$ itself, rather than a finite approximation, is used in $K(r x^{4i})$. Reduction of the unmarked moments on the unit layer, whose mass is $1-\bar\pi^{-1}\in W^\times$, gives $r\equiv A_U(k)/A_U(2k)\bmod p^{4i}$, where $A_U(t)=\int_{\mathbf Z_p^\times} (x^h)^t\,d\mu_U(x)$. This shows $r\in1+p^{1+v}W$, the only required property. The full integral of $l_B K(r x^{4i})$ is exactly the left side of (3), by $\int x^{4ij}d\mu_d=\Omega^{4ij}P_{d,4ij}$. On $p\mathbf Z_p$ the integrand lies in $p^{4iR}W$ because $l_BK$ is integral and its first exponent is $R$. This precision is at least $(R+1)(1+v)$, since $4i=(p-1)k$, $p\ge5$, and $k\ge1+v$. On the units $r x^{4i}\in 1+p^{1+v}W$, so the preceding logarithm approximation applies to the whole integral. The constant $K(1)$ and the constant logarithm $\log r$ both disappear by $\mu_d(\mathbf Z_p^\times)=0$. Integrating $4i\log\langle x\rangle$ yields exactly (3).

Thus at every eligible fixed prime the nonzero sequence has the following alternatives. If the actual Mellin derivative vanishes, $v_p(J_{d,i,R})\ge(R+1)(1+v)$ for all $R$. If it is nonzero, for all sufficiently large $R$ the valuation equals $v_p(l_B)+v_p(4i\log(1+p)\mathcal M'_{d,p}(0))$, hence is $O_{p,i}(\log R)$. This uses (3) at increasing precision and $u_{8i}\in W^\times$. The first alternative follows in particular from infinitude of the usual primary group by R43. The displayed alternatives are about the exact original derivative. Combined with R43's full autocorrelation and the already registered usual finiteness equivalence of [4ec5 R9, §4](../../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md), the nonzero-derivative alternative is precisely usual primary finiteness at these ordinary study primes. This still gives no infinite-prime supply.

The largest derivative index in (1) is $4i(2R-1)$. Each summand still has total derivative weight $8i(2R-1)$, and $\log |\lambda_j|=O(R)$. Consequently $\log|J_{d,i,R}|=O(iR\log(2iR))$; allowing $R$ to exceed $p$ does not improve its order in $i$. The known factor $2^{2iB+a_d+v_2(i)+v_2(l_B)}$ from (2) removes $O(iR+\log i+\log R)$ from the logarithmic size, leaving the factorial scale in the current estimate.
