# R2194 — One projective slope for both reduction types and simultaneous linear precision at a fixed step

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-projective-slope-for-both-reduction-types-and-simultaneous-linear-precision-at-a-fixed-step.md)。以下保留全部证明正文。

# One projective slope for both reduction types and simultaneous linear precision at a fixed step

Use the original real degree-$90$ section $C$ for $E:y^2=x^3+225$ and the single rational reference $B$ of the [total-weight determinant with its ordinary witness](../notes/2026-12-11-one-total-weight-without-prime-selectors-and-an-ordinary-nonzero-determinant-in-every-size.md). Thus $C(0)=0$, $B(0)=1$, and the unit-ball mass of $B$ at $19$ is a unit. Put
$$
             u_n(A)=A^{(n)}(0),\qquad R_n=u_n(C)/u_n(B).
$$
We use these rational numbers only at weights at which the denominators below are nonzero. We give a single projective difference with the native interpretation at both ordinary and inert primes. A translated interpolation then supplies arbitrarily many digits simultaneously at a fixed finite set, with the largest weight only linear in the precision. We include a bound for the rational height of the interpolant.

## The analytic germ at each reduction type

For a retained inert $p$ put $e_p=p+1$, and let $\Phi_p=D_{C,0}/D_{B,0}$ be the ratio of the true Newton functions of the [tame-independent period calculation](../notes/2026-12-11-one-tame-independent-period-for-the-entire-inert-gram-matrix-by-moving-an-elliptic-pole-between-the-two-slots.md). For every $e_p\mid n$ one has $u_n(B)\ne0$ and $R_n=\Phi_p(n/e_p)$. The series
$$
        G_p(X)=\Phi_p(X/e_p)/X\quad\text{belongs to }
                    p\mathcal O_p\langle X\rangle,\qquad
        \lambda_p=G_p(0)=D'_{C,0}(0)/e_p.                            \tag{1}
$$
Indeed the denominator Newton function is a unit, the constant of the numerator is zero, and all its nonconstant coefficients are in $p\mathcal O_p$. In terms of the original reflected mass, $\lambda_p=p M_0^{(p)}/(2e_p\gamma_p)$.

At a large good split prime $q=\pi a$ choose the ordinary embedding at $(\pi)$. For $A=B,C$ use its ordinary measure $\mu_A$, common unit period $\Omega_q$, and
$$
         f_{A,q}(X)=\int_{\mathbf Z_q^\times}
                        \exp(X\log\langle x\rangle)\,d\mu_A(x).
$$
The constant $f_{C,q}(0)$ is zero by the original unary connected trace and $C(0)=0$. The native ordinary linear coefficient vanishes exactly when $f'_{C,q}(0)$ vanishes: the [ordinary logarithmic character](../notes/2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md) is $(q-1)\log\langle x\rangle/\log(1+q)$.

For the selected reference write $b_q=f_{B,q}(0)$. Outside a fixed finite set,
$$
                       b_q\ne0,\qquad c_q=v_q(b_q)\in\{0,1\}.         \tag{2}
$$
To see the uniform bound, the normalized trace on the nonunit ball gives $b_q=1-a^{-1}(W(a)B)(O)$ in the marking where $W(a)$ acts on the discarded coset. The opposite marking uses the inverse finite operator and has the same proof. This trace holds for an arbitrary section before taking a component on an old eigenline. The [algebraic oriented unary action](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md) is over $K=\mathbf Q(\sqrt{-3})$ and takes only finitely many old values. Thus $z_a=(W(a)B)(O)$ belongs to a fixed finite subset of $K$. Since $|a|=\sqrt q$, $a-z_a\ne0$ for $q$ large. Clear the fixed denominators by one integer $d$. Then $0<|N(d(a-z_a))|=O(q)$, and divisibility by $\pi^2$ would force $q^2$ to divide that integer. This proves (2), since $a$ is a unit at the chosen prime. At $19$ we have $c_{19}=0$ separately.

The series
$$
             G_q(X)=\frac{f_{C,q}(X)}{X f_{B,q}(X)}
                \in q^{1-c_q}\mathcal O_q[[X]],\qquad
             \lambda_q=G_q(0)=f'_{C,q}(0)/b_q                        \tag{3}
$$
converges whenever $v_q(X)>0$. In fact all nonconstant coefficients of either $f$ are divisible by $q$, from the integral moments of $\log\langle x\rangle$ divided by the factorial. The denominator $f_{B,q}/b_q$ has constant one and integral coefficients. For all positive $n$ divisible by $q-1$ and $q$,
$$
             v_q\bigl(R_n/n-G_q(n)\bigr)
                       \ge n-2c_q-v_q(n).                             \tag{4}
$$
Indeed the two actual moments $\Omega_q^n u_n(A)$ differ from $f_{A,q}(n)$ by elements of $q^n\mathcal O_q$. The two reference values then have valuation $c_q$, both numerators are integral, and the periods cancel. This proves nonvanishing of the reference at these weights. At $19$ the fixed calculation gives $v_{19}(\lambda_{19})=1$.

Thus for either reduction type, outside the fixed exceptions, $\lambda_p\ne0$ is equivalent to finiteness of the entire usual primary. The local integral scalings in (1) and (3) are allowed to differ, and the reading of the rational sequence uses its original Taylor ratios.

## A common total weight of linear size in the step

Take any finite set $\mathcal P$ of retained study primes, omitting $19$ from this list and using it in addition as the witness. Let $W$ be divisible by $6$, by every $p+1$ at inert places, and by every $q-1$ at split places including $19$. Take $v_p(W)\ge1$ at all the indicated primes. For $1\le l\le2m$ put $j_l=W(m+l)$. Choose any integer $D$ with $6m<D\le 12m+1$, set $r=DW$, and form
$$
        Y_l=\frac{R_{r-j_l}-R_{j_l}}{r-2j_l},\qquad
        K_{ij}=Y_{i+j}+{\bf1}_{i\ne j}Y_{|i-j|},                     \tag{5}
$$
omitting the second summand at equality. This is the projectively normalized complementary determinant of the two Taylor columns at weights $j_l,r-j_l$. Its total weight $r$ is common throughout the matrix. In particular neither the ordinary factorials nor the inert block binomials occur.

For each $p\in\mathcal P\cup\{19\}$ one has
$$
                         Y_l\equiv\lambda_p\pmod {p^{v_p(W)}}.        \tag{6}
$$
Indeed the model function for $R_n$ is $XG_p(X)$ at either type. Its divided difference at distinct arguments $x,y$ both divisible by $W$ is congruent to $G_p(0)$ modulo $p^{v_p(W)}$, by the integral coefficients in (1) and (3). At an ordinary $q$, replacing the model by the two positive-weight ratios costs at most $v_q(r-2j_l)+2c_q$ digits from the bound $\min(j_l,r-j_l)\ge(m+1)W$ in (4) before division by the weights. More explicitly, $v_q(r-2j_l)\le\log_q(12mW+W)$, while $W$ is divisible by $6q$ and $\min(j_l,r-j_l)\ge(m+1)W$. Hence this error has valuation at least $v_q(W)$, as required. The same proof applies if the indicated local modulus is replaced by any smaller one.

Take $v_{19}(W)\ge2+v_{19}(2m-1)$. Equation (6) makes $K/\lambda_{19}$ congruent to $2\mathbf1\mathbf1^{\rm t}-I_m$ to precision exceeding $v_{19}(2m-1)$. Thus
$$
          v_{19}(\det K)=m+v_{19}(2m-1),\qquad
          v_p(\det K)\ge m v_p(W)\ \text{when }\lambda_p=0.            \tag{7}
$$
The same rational determinant is nonzero in every size for every such choice. The size of its largest weight satisfies $\log r=\log W+O(\log(m+1))$, even for sets of both reduction types. Taking $W$ to be the least common multiple of the listed tame lengths and assigned prime powers minimizes this step among multiples with those conditions.

## Arbitrarily high simultaneous precision at a fixed step

Fix $W$ once with the preceding tame divisibilities, $v_p(W)\ge1$ at all indicated primes and $19^2\mid W$. For $s\ge1$ choose a nonnegative integer $a\le s$. We interpolate at the integers $a+1,\ldots,a+s$ and evaluate at zero. For $1\le j\le s$ the cardinal coefficients are the integers
$$
 L_j=(-1)^{j-1}\binom{a+j-1}{j-1}\binom{a+s}{s-j}.
$$
Their absolute values are at most $\exp(O(s))$ uniformly for $a\le s$. Use the rational scalar
$$
                Z_{s,a}=\sum_{j=1}^s L_j\,\frac{R_{W(a+j)}}{W(a+j)}.
                                                                         \tag{8}
$$
Set $d_p=s v_p(W)+v_p((a+s)!/a!)$. For $a=s$ one has, at all study primes and at $19$,
$$
                            Z_{s,s}\equiv\lambda_p\pmod {p^{d_p}} .
                                                                         \tag{9}
$$
In particular it has exact valuation one at $19$. If all the chosen primary groups are infinite, the product of all $p^{d_p}$ at those study primes divides its reduced numerator. The largest derivative in (8) is only $2sW$, and no additional divisibility of $W$ is required when $s$ increases.

Here is the interpolation remainder in the integral weight variable. For any $G(X)\in\mathcal O[[X]]$ and $v_p(W)>0$, the estimate
$$
 v_p\left(\sum_{j=1}^s L_jG(W(a+j))-G(0)\right)
          \ge s v_p(W)+v_p\big((a+s)!/a!\big)
$$
follows first for each monomial by polynomial division by the monic $\prod_{j=1}^s(X-W(a+j))$. The remainder has degree less than $s$ and the quotient has integral coefficients. Evaluation at zero of the interpolation error is a multiple of the constant term of that monic polynomial. Truncation and continuity at the finitely many arguments give the result for the formal series. The inert series (1) supplies at least one extra digit by its global factor $p$.

For the split places apply this argument to $G_q$ from (3). The integral cardinal coefficients preserve (4), so it suffices to have
$$
               (a+1)W-2-\log_q((a+s)W)\ \ge\ d_q.                   \tag{10}
$$
For $a=s$ this holds uniformly: $d_q\le s v_q(W)+2s/(q-1)$, $q\ge5$, $6q\mid W$, and one may use $n-v_q(n)\ge n/2$ directly in (4) at each $n\ge(s+1)W$. Equivalently the error at the smallest nodes alone loses at most half their exponents, while $v_q(W)\le W/5$. This proves (9), including at $19$.

The starting point can be chosen nearer to zero to reduce the total height. Let $b=\max_q v_q(W)$ over the ordinary places in the test including $19$ and take
$$
     a=\min\left(s,\left\lceil
                \frac{s(b+1)+2+\log_2(2sW)}{W}\right\rceil\right).
$$
When $a<s$, (10) follows since $v_q((a+s)!/a!)\le 2s/(q-1)\le s$. For $a=s$ the preceding proof applies. Thus (9) holds with $Z_{s,a}$ and the corresponding $d_p$ for this shorter window as well. This variant still has $v_{19}(Z_{s,a})=1$. The translation of the interpolation window is what allows unbounded ordinary precision despite using the original positive-weight sections, including their nonunit balls.

## A height estimate for the projective slopes

The Gaussian estimate and the arithmetic of the regular derivative in the total-weight note give
$$
                    \log H(R_n)\le \tfrac12\log(n!)+O(n+1).
$$
Here $H$ is the usual rational multiplicative height. Indeed one common exponential integer clears the two jets at each $n$ and their complex absolute values are bounded by $c^{n+1}\sqrt{n!}$. For (8) take the product of their reduced denominators and one further multiple $W\,{\rm lcm}(1,\ldots,a+s)$. The elementary bound $\log{\rm lcm}(1,\ldots,2s)=O(s)$ follows, for example, by subdividing dyadically and using the central binomial coefficient on each dyadic interval. Together with the cardinal coefficient bound this gives
$$
 \log H(Z_{s,a})
     \ \le\ \frac12\sum_{j=1}^s\log((W(a+j))!)
                 +O\big(Ws(a+s)+s+\log W\big).
                                                                         \tag{11}
$$
In fact each summand in the homogeneous numerator after clearing uses one numerator and all the other denominator coordinates, so only one copy of the product of input heights occurs. In particular the factorial term in (11) is bounded by
$$
           \frac W2\left(sa+\frac{s(s+1)}2\right)\log((a+s)W).
$$
This uses a single chosen step for both reduction types and true rational ratios throughout. For fixed $W$ the guaranteed precision $d_p$ grows at least linearly in $s$, whereas the upper bound (11) contains a quadratic number of total-weight units before the logarithmic factor. A further bound on common content, or a different height estimate for the same native input, is required to infer nonvanishing at infinitely many places.
