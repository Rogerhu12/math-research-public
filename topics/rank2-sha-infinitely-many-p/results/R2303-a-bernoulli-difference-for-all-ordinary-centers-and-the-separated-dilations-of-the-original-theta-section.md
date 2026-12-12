# R2303 — A Bernoulli difference for all ordinary centers and the separated dilations of the original theta section

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-bernoulli-difference-for-all-ordinary-centers-and-the-separated-dilations-of-the-original-theta-section.md)。以下保留全部证明正文。

# A Bernoulli difference for all ordinary centers and the separated dilations of the original theta section

Use the nonzero real degree-$90$ theta section $C=s_{225}$ in the additive Néron coordinate, and its rational derivatives $u_n=C^{(n)}(0)$. The section has zero constant and only six-divisible degrees. Fix the good-prime exclusions of the [ordinary order comparison](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md), also removing any fixed primes of nonintegrality of the Hurwitz derivatives. For positive $6\mid n$ put $n_0=n/3^{v_3(n)}$, and use the classical Bernoulli numbers with $B_1=-1/2$. Define
$$
       K_n=\frac{B_n-B_{n_0}}{n},\qquad A_n=u_n K_n^2 .
$$
The [earlier Bernoulli sum](../notes/2026-12-10-one-bernoulli-sum-detecting-the-ordinary-study-primes-in-the-split-class-seven-modulo-twelve.md) isolates the ordinary primes $7\bmod12$ by a geometric factor on the weights $6\bmod12$. The difference here uses all six-divisible weights, including those needed for the primes $1\bmod12$.

**Theorem.** At every rational prime $p\ge5$, the exponent of $p$ in the reduced denominator of $K_n$ is exactly
$$
     \begin{cases}
       1+v_p n,&p\equiv1\bmod3,\ p-1\mid n,\\
       0,&\text{otherwise}.
     \end{cases}                                                        \tag{1}
$$
For a retained split prime write $t_p=v_p(F_p'(0))$ for the integral original trivial-tame series, with $t_p=\infty$ at zero. Division by the unit reference preserves this valuation since the original mass is zero. The whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite exactly when $t_p<\infty$. If $p$ is retained, the reduced denominator of $A_n$ has exponent
$$
     \begin{cases}
       (1+v_p n-t_p)_+,&p\equiv1\bmod3,\ p-1\mid n,\\
       0,&\text{otherwise}.
     \end{cases}                                                        \tag{2}
$$
The formula is exact even before the linear coefficient is visible at the sampled radius.

Let $Q(X)$ be the least common multiple of the reduced denominators of the $A_n$ for $6\mid n\le X$, dropping the fixed exclusions. One has
$$
 Q(X)=\prod_{\substack{p\ {\rm retained\ split}\\ t_p<\infty}}
                 \ \prod_{\substack{j\ge t_p\\(p-1)p^j\le X}}p,\qquad
 \lim_{X\to\infty}\frac{\log Q(X)}{\log X}
       =\#\{p\ {\rm retained\ split}:t_p<\infty\},                       \tag{3}
$$
where the limit may be infinite. Thus a superpolynomial common denominator of this one explicit sequence would suffice. Apart from the possible shallow factor $X+1$ for integer $X$, at most one prime jumps at $X$.

## The cancellation to all required digits

For positive even $h$, the Bernoulli polynomial sum of powers gives
$$
                 B_h=\lim_{a\to\infty}p^{-a}\sum_{x=0}^{p^a-1}x^h
                       \quad\text{in }\mathbf Q_p.
$$
If $p-1\nmid h$, choose a unit $c$ with $c^h-1$ a unit. Multiplying representatives by $c$ permutes their residues. Replacing an integer by a congruent one modulo $p^a$ changes its $h$th power by a multiple of $hp^a$ for $a\ge1$, since $v_p\binom hi\ge v_ph-v_pi$ and $a(i-1)\ge v_pi$. Hence $B_h/h$ is integral. If $p-1\mid h$, we claim
$$
                    B_h-(p-1)/p\ \in\ p^{v_ph}\mathbf Z_p.                \tag{4}
$$
Separate the multiples of $p$ in the sum and expand on the other residue classes to obtain
$$
 (1-p^{h-1})B_h
    =p^{-1}\sum_{c=1}^{p-1}\sum_{i=0}^h
                         \binom hi c^{h-i}p^i B_i .
$$
For $i=0$, every $c^h$ is one modulo $p^{1+v_ph}$. The term $i=1$ has valuation at least $v_ph$. For $i\ge2$ von Staudt–Clausen gives $v_p(B_i)\ge-1$ (the odd Bernoulli numbers after the first are zero). Thus the summands have valuation at least $v_ph+i-2-v_pi\ge v_ph$. Also $v_p(p^{h-1}B_h)\ge h-2\ge v_ph$. This proves (4).

At $p\ne3$ the valuations of $n$ and $n_0$ agree. If $p-1$ divides both, the common polar term in (4) cancels to the required precision. If it divides neither, both terms divided by $n$ are integral. For $p\equiv2\bmod3$, the order $p-1$ is prime to three, so these two cases exhaust the possibilities. At $p\equiv1\bmod3$ the order cannot divide $n_0$. When it divides $n$, (4) gives $v_p(B_n)=-1$, whereas $B_{n_0}/n$ is integral. This proves (1).

At a retained split $p$ with $p-1\mid n$, put $h=1+v_p n$. The true Euler and period factors are units and the original ratio is evaluated at an argument of valuation $h$. With zero constant term, its nonlinear terms have valuation at least $2h$. If $t_p<h$, the linear term has exact valuation $h+t_p<2h$; if $t_p\ge h$, every term has valuation at least $2h$. This proves (2), including $t_p=\infty$. The maximal depth among the positive multiples of $p-1$ up to $X$ is attained at $(p-1)p^j$, with $j=\lfloor\log_p(X/(p-1))\rfloor$ when $X\ge p-1$. This proves the product in (3). Each fixed prime with finite $t_p$ contributes $\log X+O_p(1)$ to $\log Q(X)$. The finite case follows by summation and the infinite case by taking arbitrarily large fixed finite subsets. If two different primes $p<q$ both jumped at positive depth at the same integer, then $q\mid(p-1)p^j$, which is impossible. Equivalently one may use the common denominator of the prefix of partial sums $\sum_{6\mid n,\ n\le Y} A_n$ for $Y\le X$: successive subtraction recovers the terms over $\mathbf Z$. At $Y=(p-1)p^j$ with $j\ge t_p$, the new term has strictly greater denominator exponent at $p$ than any preceding term, so the final partial sum itself realizes $j+1-t_p$ there.

## The entire function and its infinitely many distinct types

Use $D=z\,d/dz$, $\tau(l)=\sum_{d\mid l}1$ and
$$
                 \mathcal F(z)=\sum_{6\mid n,\ n>0}
                                  \frac{A_n}{(n!)^3}z^n .
$$
There is an entire function $E$ of order at most $6/7$ with the exact identity
$$
          D^2\mathcal F(4\pi^2 z)=4\sum_{l\ge1}\tau(l)\,C(z/l)+E(z).
                                                                          \tag{5}
$$
In particular the three-adic index removal in the Bernoulli number affects only an entire function of subunit order. More precisely, let
$$
 \kappa=\limsup_{R\to\infty}R^{-2}\log\max_{|z|\le R}|C(z)| .
$$
This is finite by the actual Gaussian bound and strictly positive. Indeed the zeros of a nonzero positive-degree theta section repeat with their multiplicities over the full period lattice. After removing the zero at the origin, the number of zeros up to $R/2$ is bounded below by a positive constant times $R^2$ for large $R$, and Jensen's formula gives the lower bound. For every integer $b\ge0$ the function
$$
              D^2\mathcal F(4\pi^2 z)-4\sum_{1\le l\le b}\tau(l)C(z/l)
$$
has order two and exact type $\kappa/(b+1)^2$ in this normalization.

To prove (5), use $B_n/n!=2(-1)^{n/2+1}\zeta(n)/(2\pi)^n$. The contribution of $B_n^2$ in $n^2K_n^2$ yields $4\zeta(n)^2 u_n/n!$ after scaling. Expand the square of the zeta value into $\sum_l\tau(l)l^{-n}$. This is normally convergent after the theta substitutions, using $C(z)=O(z^6)$ at zero. For the other terms use
$$
 \log^+|u_n|\le\tfrac12 n\log n+O(n),\qquad
 \log^+|B_{n_0}|\le\tfrac13 n\log n+O(n).
$$
The mixed term containing $B_n B_{n_0}$ after division by $(n!)^3$ and scaling has coefficient of absolute value at most $\exp(-\tfrac76 n\log n+O(n))$. The square of $B_{n_0}$ has the stronger coefficient bound with $11/6$ in place of $7/6$. The coefficient criterion for entire order gives the assertion about $E$. To determine each residual type, for every $\epsilon>0$ use $|C(w)|\ll_\epsilon |w|^6\exp((\kappa+\epsilon)|w|^2)$. All terms with $l\ge b+2$ together have type at most $\kappa/(b+2)^2$, since $\sum_l\tau(l)l^{-6}<\infty$. The nonzero term at $b+1$ has strictly larger type. The triangle inequality in both directions proves the exact value.

## An independent double Bernoulli trace for both tame orders

There is also a single rational number whose *second* denominator layer detects the principal weight at both types. Define $\mathcal V(x^i y^j)=B_i B_j$ by linearity, with coefficient scalars extended to $K=\mathbf Q(\delta)$, $\delta^2=-3$. For positive $r,s$ put
$$
            \beta_{r,s}=\mathcal V\big((x+\delta y)^r(x-\delta y)^s\big).
$$
Conjugation interchanges the two factors. Since all odd Bernoulli numbers after $B_1$ vanish, the possible imaginary part comes only from the term of $y$-degree one. When $r+s$ is even and $r+s\ge4$, its $x$-degree is the odd number $r+s-1>1$, so its Bernoulli evaluation vanishes. Thus $\beta_{r,s}$ is rational in this range.

At $p\ge5$ its denominator has exponent at most two. For each $i\ge0$ one has $pB_i\equiv\sum_{x\in\mathbf F_p}x^i\bmod p$, using von Staudt–Clausen for positive even $i$ and the elementary power sum in the other cases, including $i=0$. Consequently $p^2\beta_{r,s}\bmod p$ is the sum of the displayed polynomial on $\mathbf F_p^2$. At a split place the coordinates $x+\delta y,x-\delta y$ are independent; this residue is nonzero exactly when $p-1$ divides both $r,s$. At an inert place they are $\alpha,\alpha^p$ as $\alpha$ ranges over $\mathbf F_{p^2}$; the residue is nonzero exactly when $p^2-1\mid r+ps$.

For $6\mid n$, $n>0$, take
$$
 L=\operatorname{lcm}\big(\{2n\}\cup\{d-2:d\mid2n,\ d\ge4\}\big),\qquad
                  r=L+n,\quad s=L-n .
$$
Then $s>0$ and $\log L\le (1+\tau(2n))\log(2n)$. In either reduction type a nonzero residue first implies $e_p=p-\chi_{-3}(p)\mid r-s=2n$. In the split case this gives $p-1\mid L$, and the same follows in the inert case from the divisor $d=p+1$ of $2n$. With $p-1\mid L$, the split test reduces exactly to $p-1\mid n$. At an inert prime use $r+ps=(p+1)L-(p-1)n$ to get exactly $p+1\mid n$. Conversely $e_p\mid n$ implies the required divisibility of $L$ and a nonzero residue in the same formulas. We obtain
$$
                 v_p(\operatorname{den}\beta_{L+n,L-n})=2
                            \quad\Longleftrightarrow\quad e_p\mid n.     \tag{6}
$$
Thus the denominator divided by its radical yields, away from $2,3$, precisely the squarefree product of both sorts of principal primes. For example on the fixed [nonzero $H$ progression](../notes/2026-12-12-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md) for $q_n=c_n/v_n$, remove the fixed excluded factors from this squarefree product, call the result $W$, and put $U=W\gcd(n,W^{\lceil\log_2(2n)\rceil})$. Then the exponent of $p\mid W$ in $\gcd(U,\operatorname{den}(q_n/U^2))$ is $(1+v_p n-t_p)_+$, now for both types and with $t_p$ the first coefficient valuation of the corresponding unit-reference series. The clipping does not lose a digit, since the original order is at least one. At a retained $p\nmid W$ the gcd is a unit. Every retained simple center appears on sufficiently deep weights divisible by $H e_p$ with $v_p n\to\infty$, and every detected prime has finite whole usual primary.

Equations (3) and (5) concern the same linear functional of the actual theta derivatives. The dilation expansion proves the asserted sequence of positive archimedean types. An arithmetic lower bound forcing $\log Q(X)/\log X$ to be unbounded for this sequence remains open.
