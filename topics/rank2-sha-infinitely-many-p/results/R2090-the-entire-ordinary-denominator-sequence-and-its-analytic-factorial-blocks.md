# R2090 — The entire ordinary denominator sequence and its analytic factorial blocks

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-entire-ordinary-denominator-sequence-and-its-analytic-factorial-blocks.md)。以下保留全部证明正文。

# The entire ordinary denominator sequence and its analytic factorial blocks

Take the two rational series $P_b$ and $P_b^{-1}$ of [the fixed ordinary series](../notes/2026-12-11-a-fixed-rational-power-series-with-decaying-complex-coefficients-and-the-first-denominator-at-each-ordinary-study-prime.md), with $b\ge1$ fixed. Denote either by $P=\sum_{i\ge0}a_iX^i=\exp\sum_{n\ge1}B_n X^n/n$, changing the sign of all $B_n$ for the inverse. Use the same strong ordinary ray $\pi\equiv1\bmod720\mathcal O_K$ of $p=\pi\bar\pi$, outside the fixed finite exclusions, including the divisors of $6b$. Denote this set by $\mathcal P$. As there $t_p=v_p(\Lambda_p^*)$ is finite exactly at the primes where the usual $p$-primary of $E_{225}/\mathbf Q$ is finite.

Take such a finite $t_p$ and put
$$
             N=N_p=p^{2+t_p},\qquad
             \lambda_p=\frac{B_N-B_{N/p}}{N}.
$$
Then $v_p(\lambda_p)=-1$. For **every** $0\le j<N$, there is a power series $D_j\in\mathbf Z_p[[z]]$, converging on a disk of radius strictly larger than one, with
$$
       D_j(m)=\frac{m!}{\lambda_p^m}a_{mN+j}\quad(m\ge0),
            \qquad D_j(z)\equiv a_j\bmod p                           \tag{1}
$$
coefficientwise. More precisely it has an expansion in the falling factorial polynomials $(z)_d=z(z-1)\cdots(z-d+1)$ whose coefficients have valuation at least $d(1/2-1/(p-1))$. Thus the same initial block controls all later blocks, even when some of its entries vanish. In particular
$$
 v_p(a_{mN})=-m-v_p(m!),\qquad
 v_p(a_{mN+j})\ge -m-v_p(m!).                                      \tag{2}
$$
Equality in the latter holds if and only if $a_j$ is a unit. We use $v_p(0)=+\infty$.

## Separating an integral factor without changing the low coefficients

Recall from (1), (2), (5) of the fixed ordinary series that $B_n\in\mathbf Z_p$ and, if $p\nmid l$,
$$
     B_{p^r l}-B_{p^{r-1}l}\in
                       p^{\min(r,t_p+1)}\mathbf Z_p\qquad(r\ge1).     \tag{3}
$$
For clarity this includes arbitrarily high $r$. In the quotient $M_{p^rl}/M_{p^{r-1}l}$ each exponent at $G_{p^rd}$ is divisible by $p-1$, so the finite-order part is killed. By the repeated-shell congruence the logarithm is zero modulo $p^{\min(r,t_p+1)}$ because the normalized logarithm of $Z_{p^r}$ equals $u_B^r\Lambda_p^*$ modulo $p^{r-1}$. This proves (3) on taking the rational anti-invariant difference defining $B_n$. For $l=1$ and $p^r=N$ equality of the valuation with $t_p+1$ is (7) of that result; this proves the assertion on $\lambda_p$.

Freeze the input coefficients past $p$-exponent $t_p+1$ by setting
$$
     C_{p^r l}=B_{p^{\min(r,t_p+1)}l}\qquad(p\nmid l),\qquad
     I(X)=\exp\left(\sum_{n\ge1}C_n X^n/n\right).
$$
The successive differences for $C$ vanish at all higher exponents, and at earlier ones are divisible by $p^r$. Consequently $I\in1+X\mathbf Z_p[[X]]$. Indeed $p\log I(X)-\log I(X^p)$ has all coefficients in $p\mathbf Z_p$ and no constant. Exponentiating and using induction in $I(X)^p-I(X^p)$ gives the assertion, as in the ordinary series proof. Moreover $B_n=C_n$ unless $N\mid n$, and the difference is always divisible by $p^{t_p+1}$, by telescoping (3). We have the exact factorization
$$
   P(X)=I(X)\exp(\lambda_p X^N)\,R(X^N),\qquad
      R(Y)=\exp\left(\sum_{i\ge2}\frac{c_i}{p i}Y^i\right),
           \quad c_i=\frac{B_{Ni}-C_{Ni}}{p^{t_p+1}}\in\mathbf Z_p .  \tag{4}
$$
In particular the linear exponential in (4) is specified by actual rational inputs. A lower bound just for the first denominator would not justify (4).

Write $R_h=[Y^h]R$. An exponential term contributing to $R_h$ with multiplicities $m_i$ has valuation at least
$$
     -\sum_{i\ge2}\big(m_i(1+v_p(i))+v_p(m_i!)\big)
                    \ \ge\ -h\left(\tfrac12+\frac1{p-1}\right).       \tag{5}
$$
Indeed $\sum i m_i=h$, $\sum m_i\le h/2$, $v_p(i)\le(i-1)/(p-1)$ and $v_p(m_i!)\le m_i/(p-1)$. For $0\le j<N$ set $U_{d,j}=[X^{dN+j}]I(X)R(X^N)$. Only $R_h$ with $h\le d$ occur, so (5) gives the same lower bound with $h$ replaced by $d$ for $U_{d,j}$. Now define
$$
                  D_j(z)=\sum_{d\ge0}
                              \lambda_p^{-d} U_{d,j}(z)_d .           \tag{6}
$$
The claimed coefficient bound follows. The polynomials have integral coefficients and degree $d$, hence (6) converges on each closed disk of radius less than $p^{1/2-1/(p-1)}$. The term $d=0$ is $a_j$, and every $d>0$ term has positive integral valuation in its multiplier. At $z=m\ge0$ only $d\le m$ survive, with $(m)_d=m!/(m-d)!$. This gives (1) exactly by the linear exponential in (4). It proves (2) since $a_0=1$.

## Denominators and a criterion solely in terms of their jumps

Let $H_n$ be the part supported on $\mathcal P$ of the least common denominator of $a_0,\ldots,a_n$ in lowest terms. Then for both series it is exactly
$$
 H_n=\prod_{\substack{p\in\mathcal P\\t_p<\infty}}
          p^{m_p+v_p(m_p!)},\qquad m_p=\lfloor n/N_p\rfloor .         \tag{7}
$$
This follows from (2) and the integral case of the fixed ordinary series. All products at a finite index are finite since $N_p\ge p^2$. In particular the two choices of sign give identical integers. The exponential rate also exists:
$$
  \lim_{n\to\infty}\frac{\log H_n}{n}
       =\sum_{\substack{p\in\mathcal P\\t_p<\infty}}
                      \frac{p\,\log p}{(p-1)N_p}.                     \tag{8}
$$
For a fixed $p$ apply Legendre's formula. The summands before taking the limit are bounded by $p\log p/((p-1)p^2)$ and this majorant is summable.

Define $J(n)$ to be the number of distinct prime divisors of $H_n/H_{n-1}$. The following are equivalent.

1. There are infinitely many $p$ on the indicated ray with finite usual primary for the fixed curve.
2. $J(n)$ is unbounded.
3. $\sum_{n\ge1}J(n)z^n$ has the unit circle as a natural boundary.

In fact an individual exponent in (7) jumps exactly at multiples of $N_p$, by $1+v_p(n/N_p)$ there. Taking a common multiple for any finite set of such primes proves the equivalence of 1 and 2. For $|z|<1$ this gives an absolutely convergent expression
$$
       \sum_{n\ge1}J(n)z^n
                =\sum_{\substack{p\in\mathcal P\\t_p<\infty}}
                            \frac{z^{N_p}}{1-z^{N_p}} .             \tag{9}
$$
With finite support this is rational. Otherwise take any $N_p$th root of unity $\zeta\ne1$. Multiplying (9) at $z=r\zeta$ by $1-r$ and passing to $r\uparrow1$ gives precisely $1/N_p$. Only the one term survives, since the distinct $N_p$ are pairwise coprime. The bound $(1-r)r^a/(1-r^a)\le1/a$ for $a\ge1$ justifies the interchange. These radial singularities are dense, proving 3. This is a criterion on the actual denominators of the one rational series. Neither the existence of the rate (8) nor the complex decay of the original coefficients decides whether (9) has infinitely many summands.
