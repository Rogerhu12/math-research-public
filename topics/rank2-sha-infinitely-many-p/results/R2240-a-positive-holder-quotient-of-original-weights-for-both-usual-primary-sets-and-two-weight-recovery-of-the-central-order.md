# R2240 — A positive Hölder quotient of original weights for both usual primary sets and two-weight recovery of the central order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md)。以下保留全部证明正文。

# A positive Hölder quotient of original weights for both usual primary sets and two-weight recovery of the central order

Let $c_j,v_j$ be the full Néron derivatives of the original degree-$90$ sections $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$, and write $q_j=c_j/v_j$. At an ordinary prime put $e_p=p-1$, at an inert prime $e_p=p+1$. Outside fixed exclusions the actual trivial-tame ratio $F_p$ is a nonzero integral series of zero mass with a unit reference. Its order $d_p=\operatorname{ord}_0F_p$ is positive, and $d_p=1$ is equivalent to finiteness of the whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$. We use the [ordinary square](../notes/2026-12-12-the-complete-zero-divisor-and-unit-content-of-the-original-ordinary-unary-measure.md), the [inert signed square](../notes/2026-12-12-the-same-global-scalar-in-the-inert-rubin-quotient-and-every-primitive-wild-tame-angle.md) and their rank-two order tests. The full positive-weight derivatives and their ordinary Euler factors are as in [the additive-shift calculation](../notes/2026-12-12-additive-shift-independence-of-the-actual-theta-ratios-and-many-distinct-unit-tame-centers.md).

Take $m$ sufficiently large, $N=(m+1)!$, $E=m!$, and form just the $m$ rational samples $x_a=q_{aN}$, $1\le a\le m$. They are nonzero: the target has all positive six-divisible derivatives nonzero, and the reference has unit full moments at positive multiples of $l-1$ in any fixed sufficiently large ordinary marking $l$, as soon as $l-1\mid N$. Use the positive integer weights $w_a=(a!)^E$. Define
$$
 A=\sum_{a=1}^m w_a a^E,\qquad B=\sum_{a=1}^m w_a x_a^E,\qquad
 T=\sum_{a=1}^m w_a a^{E-1}x_a,\qquad
 H_m=\frac{T^E}{A^{E-1}B}.                                            \tag{1}
$$

**Theorem.** For all sufficiently large $m$, $0<H_m<1$ as a rational number. For each retained $p\le m$, $H_m$ is $p$-integral. If $d_p>1$ then $v_p(H_m)\ge m!$. In particular a nonzero residue of (1) at any such prime proves its whole usual primary finite. Conversely for every fixed retained prime with $d_p=1$, $H_m\longrightarrow1$ in $\mathbf Q_p$. Thus a single sequence with no local markings in its definition converges at all retained places to the characteristic function of the finiteness set. Writing $\operatorname{num}$ for the reduced integer numerator, the union over sufficiently large $m$ of the retained prime divisors of
$$
 \frac{\prod_{p\le m}p}
      {\gcd\left(\prod_{p\le m}p,\operatorname{num}(H_m)\right)}
                                                                         \tag{2}
$$
is exactly that set. No individual value in (2) has a false positive.

The multiplicity itself has a separate two-weight reading. For the same $N$ put
$$
                  D_m=\frac{q_{N(N+1)}/q_N-1}{N}.                    \tag{3}
$$
At every retained prime, $D_m\longrightarrow d_p\in\mathbf Z_{>0}$. Moreover $d_p\le p/2+O(p/\log p)<p-1$. Hence at each $p$ the least nonnegative residue of (3), when $m$ is sufficiently large for that fixed $p$, equals the actual characteristic-zero multiplicity. The uniform finite-stage implication asserted for (2) uses more than the two weights in (3).

## Initial forms bounded by the first genuine weight

Use $u_p=1+p$ in the ordinary multiplicative coordinate, and $u_p=(1+p\delta)/(1-p\delta)$, $\delta^2=-3$, in the inert norm-one coordinate. These have $v_p(\log u_p)=1$. For positive $e_p\mid n$, put $t_n=u_p^n-1$. At an inert prime $q_n=F_p(t_n)$ by the true angular action in the additive Lie frame. At an ordinary prime the exact formula is
$$
          q_n=F_p(t_n)\frac{1-\beta_{V,p}\lambda_p^n}
                                {1-\beta_{C,p}\lambda_p^n},           \tag{4}
$$
with both $\beta$ units and $v_p(\lambda_p)=1$. This follows by dividing the two actual unit moments in [the connected Euler calculation](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). The extra factor is a unit congruent to one modulo $p^n$.

Set $b_p=v_p(q_{e_p})\ge1$. A fixed integer clears all full Hurwitz denominators of both sections. At $e_p$ the reference is a unit in the ordinary case by its unit mass. In the inert case its valuation is zero by the actual reference formula $v_p(k!)+v_p\binom{(p+1)k}{k}$ at $k=1$. The Gaussian bound for the actual $C$ gives $\log^+|D c_j|\le\tfrac12 j\log(j+1)+O(j+1)$ for the fixed integer denominator $D$. The nonzero integer $Dc_{e_p}$ is divisible by $p^{b_p}$ away from fixed exclusions. Consequently
$$
               d_p\le b_p\le\tfrac12p+O(p/\log p)<p-1               \tag{5}
$$
for all sufficiently large $p$. The first inequality uses (4), integrality of $F_p$, and $v_p(t_{e_p})=1$. Enlarge the fixed exclusions to ensure the strict bound throughout.

Write $F_p=\sum_{i\ge d_p} f_i T^i$ in the unramified integer ring of the local marking. At least one $i_0\ge d_p$ satisfies $v_p(f_{i_0})+i_0\le b_p$, by evaluation at $t_{e_p}$. For every positive $e_p\mid N$ put $k=v_p(t_N)=1+v_p N$. Define
$$
 \nu=\min_i(v_p(f_i)+ki),\qquad
 P_{p,N}(Y)=
   \sum_{v_p(f_i)+ki=\nu}\overline{p^{-\nu} f_i t_N^i}\,Y^i.       \tag{6}
$$
All these valuations are integral in the unramified marking. The displayed polynomial is nonzero, starts in degree at least $d_p$, and has degree at most $b_p$: the one witness $i_0$ gives $\nu\le k b_p$, whereas $ki>k b_p$ beyond that degree. For every positive integer $a$, $q_{aN}$ has valuation at least $\nu$, and
$$
                 p^{-\nu}q_{aN}\equiv P_{p,N}(\bar a)\pmod p.       \tag{7}
$$
Indeed $t_{aN}=(1+t_N)^a-1\equiv a t_N\bmod p^{k+1}$ and the ordinary multiplier in (4) reduces to one. This applies also to multiples of $p$ because the polynomial has zero constant. By (5), the nonzero polynomial is detected somewhere on $\mathbf F_p^\times$. Thus $\nu$ is the actual minimum among the first $p-1$ rational samples, and their reduced values lie in $\mathbf F_p$. If necessary interpolation at these points shows that (6) itself has coefficients in $\mathbf F_p$.

## One finite sum at every retained prime below the window

For $p\le m$ one has $e_p\mid N$ and $p-1\mid E$. The weight $w_a$ reduces to one for $1\le a<p$ and to zero for $a\ge p$. Consequently
$$
 \begin{split}
 \bar A&=-1,\\
 \overline{p^{-E\nu}B}
     &=\#\{y\in\mathbf F_p^\times:P_{p,N}(y)\ne0\}\ne0,\\
 \overline{p^{-\nu}T}
     &=\sum_{y\in\mathbf F_p^\times}y^{-1}P_{p,N}(y)
       =-[Y]P_{p,N}(Y).
 \end{split}                                                         \tag{8}
$$
The count in the second line lies between one and $p-1$. Orthogonality in the third line uses the strict degree bound in (5). In particular $v_p(B)=E\nu$ and $v_p(T)\ge\nu$, proving integrality of (1). Its unit test detects the presence of the linear coefficient of the *whole initial face*, even at a radius at which that face has several terms. A linear term at any radius implies $d_p=1$. If $d_p>1$ there is a whole further factor of $p$ in $T/p^\nu$, proving the factor $p^E$ in $H_m$.

Fix now $d_p=1$ and write $b=f_1\ne0$. Uniformly over all positive integer multipliers $a$, as $m\to\infty$ one has
$$
                        x_a/(b\,t_N)=a+o_p(1).
$$
Indeed $t_{aN}/t_N=a+O(p^k)$ uniformly by the integral binomial coefficients. The nonlinear terms of $F_p$ divided by $b\,t_N$ tend to zero uniformly on this disk; the Euler multiplier in (4) is $1+O(p^N)$ uniformly. All quantities after scaling are integral for large $m$. Taking any positive integer power, even the varying power $E$, does not increase the error between two integral quantities. Nonarchimedean summation does not increase the maximum error. Therefore $T/(b t_N)=A+o_p(1)$ and $B/(b t_N)^E=A+o_p(1)$, with $A$ always a unit by (8). Raising the first quotient relative to $A$ to the $E$th power again preserves convergence to one. This proves the claimed limit for $H_m$ and its eventual unit property.

Over the reals (1) is the power-$E$ Hölder quotient for the two vectors with coordinates $w_a^{1/E}a$ and $w_a^{1/E}x_a$. Thus $0\le H_m\le1$, with equality at one only when $x_a/a$ is constant for all $a$. To check eventual strictness, fix one sufficiently large split place and consider its genuine analytic function $f(s)=F_p(\exp(s\log u_p)-1)$ near $s=0$. It vanishes at zero and is nonzero. It cannot be a nonzero scalar multiple of $s$: such an identity of germs would give $F_p(T)=c\log(1+T)$, whose coefficients are unbounded, contrary to the actual bounded ratio. Therefore $f(2s)-2f(s)$ has a nonzero Taylor leading term of finite degree. At $s=N$, (4) changes this difference by $O(p^N)$ in the sense of divisibility, whereas the leading term has valuation $O_p(1+v_p N)$. For all large $m$ this gives $q_{2N}\ne2q_N$. To exclude $H_m=0$ use the fixed ordinary simple witness $19$. Its bounded unit-reference interpolation and Euler approximation on multiples of $18$ are the [actual witness calculation](../notes/2026-12-12-density-at-the-actual-study-primes-and-exact-local-double-zeros-in-an-order-one-perturbation.md). At this one prime the argument of uniform convergence for $d_p=1$ applies directly for large $m$ without requiring the size bound (5) there. Hence $H_m\to1$ at $19$ and its numerator is eventually nonzero.

## Recovery of the integer multiplicity

For any fixed retained $p$ the germ in the previous paragraph factors as
$$
               f(s)=s^{d_p}h(s),\qquad h(0)\ne0 .
$$
For $s=N$ sufficiently small in $\mathbf Q_p$,
$$
 \frac{f(N+N^2)}{f(N)}
       =(1+N)^{d_p}\frac{h(N+N^2)}{h(N)}
       =1+d_pN+O_p(N^2).
$$
Here $O_p(N^2)$ permits a fixed $p$-adic constant in the bound, and follows from analyticity and $h(0)\ne0$. In the ordinary case dividing the two exact Euler corrections (4) changes the left side by a multiplicative $1+O(p^N)$, negligible even after division by $N$. Thus (3) converges as stated. This also works on any positive sequence $e_p\mid N$, $N\to\infty$ in the real integers and $v_p N\to\infty$.

## Which other primes can divide the denominator

One may use any even multiple $E$ of $m!$ throughout, independently at each $m$. The proofs of (5)–(8) and the real strictness are unchanged. For an exterior prime $l>m$ with $l-1\mid E$, all $a!a$ are $l$-adic units, so $A\equiv m\ne0\bmod l$. Put $z_a=a!x_a$ and divide them by their smallest $l$-power. The sum of their $E$th powers then reduces to the number of unit entries, an integer in $[1,m]$, nonzero modulo $l$. Since $T=\sum (a!a)^{E-1}z_a$, this gives $v_l(H_m)\ge0$. In particular, for an arbitrarily specified $Y_m\ge m$, choosing $E=\lfloor Y_m+1\rfloor!$ removes all possible denominator primes in $(m,Y_m]$ while retaining just $m$ original samples.

At any small excluded prime $l\le m$ there is the unconditional bound $v_l(H_m)\ge-\lfloor\log_l m\rfloor$. Again $A$ is a unit because exactly $l-1$ of the $a!a$ are units. For the normalized $z_a$ let $k_0\in[1,m]$ count the unit entries. An $l$-adic unit raised to $E$ is one modulo $l^{v_l(E)+1}$ by Fermat and lifting powers (the same bound holds at two for $E$ even). Nonunit powers vanish at this precision. Since $l^{v_l(E)+1}>m$, the normalized $B$ has valuation exactly $v_l(k_0)$. This proves the bound using $T$ as above.

For example, under the hypothesis that only finitely many retained primes have finite whole primary group, (8) and the prime number theorem imply
$
              \log\operatorname{den}(H_m)\ge(1-o(1))E m .
$
Indeed the reduced numerator contains $p^E$ for every retained $p\le m$ outside that finite set and the reduced denominator exceeds the positive numerator by real strictness. Only $O(\log m)$ of its logarithm can come from the fixed excluded primes. All its other prime divisors have $l>m$, $l-1\nmid E$, and can be forced beyond any specified $Y_m$ in the indicated variant. An upper bound ruling out this exterior contribution for the true weights would imply the desired infinitude. The real bound in (1) alone does not give it.
