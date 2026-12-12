# R2313 — One binomial normalizes both types and linear forms in the target alone read all depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-binomial-normalizes-both-types-and-linear-forms-in-the-target-alone-read-all-depths.md)。以下保留全部证明正文。

# One binomial normalizes both types and linear forms in the target alone read all depths

Let $C=s_{225}$ be the original rational degree-$90$ section on $E_1:y^2=x^3+1$ in its additive Néron coordinate. Fix $D$ clearing its Hurwitz denominators, and use just the integers
$$
                       c_n=D C^{(n)}(0).
$$
For sufficiently large integer $X$ take all integers $X<a\le 2X$ prime to six, and write
$$
 \begin{gathered}
    \chi(a)=\chi_{-3}(a),\qquad e_a=a-\chi(a),\\
    h_a=\binom{(a-1)/2}{e_a/6},\qquad
    b_a=\begin{cases}h_a&\chi(a)=1,\\90h_a&\chi(a)=-1.\end{cases}  \tag{1}
 \end{gathered}
$$
The same combinatorial row gives both the ordinary normalization of the moments and the normalization after removing the supersingular factorial. We use it to eliminate all reference derivatives from a linear weight window.

Write $t_p=v_p(F_p'(0))$ for the first coefficient valuation of the [actual two-type principal ratio](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md). The value infinity is allowed. For a retained prime the entire usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite exactly when $t_p<\infty$.

**Theorem.** For every positive integer $M$, the explicit integers $A_a$ and nonnegative exponents $m_a$ below satisfy
$$
     \boxed{\quad \operatorname{den}\left(
           \sum_{\substack{X<a\le2X\\(a,6)=1}}
                A_a\left(\frac{(a-1)!}{a}\right)^{m_a}\right)
                      =\prod_{X<p\le2X}p^{(M-t_p)_+} .\quad}      \tag{2}
$$
Each $A_a$ is a linear form in the single sequence $c_n$ with integer coefficients. The maximum derivative index is at most
$$
              (2X+1)(5/4+O(1/X))M ,
$$
and on $\chi(a)=1$ the $5/4$ can be replaced by $1$. The log height of each entire summand of (2) is $O(XM\log(2XM))$, uniformly even as $M$ tends to infinity at fixed $X$. Squaring each summand first gives a nonnegative variant with the square of (2) as full denominator. This retains the depth-linear scale of the [two-section window](../notes/2026-12-12-linear-weight-precision-for-the-entire-two-type-band-and-a-sharp-sampling-bound.md) while replacing products of many distinct true reference values by integers from (1) and factorials.

## Split normalization

Use $L,B,H,\mathcal R,w_r$ of (3) of the two-section window. Thus $B=\lceil L/(X-1)\rceil$, $L$ is least with $L-\lfloor\log_X(L+B)\rfloor\ge M$, $\mathcal R=[B,B+L-1]\cap\mathbf Z$, $H=\operatorname{lcm}(1,\ldots,B+L-1)$. Equivalently with $\eta=\sum_{i=B}^{B+L-1}1/i$ and $R=B+L-1$,
$$
 \sum_{r\in\mathcal R}w_rY^r
    =H Y^B\left[(1+Z)^{-B}(\eta+\log(1+Z))\right]_{<L}\big|_{Z=Y-1}.
$$
For $\chi(a)=1$ take
$$
     A_a=\sum_{r\in\mathcal R}w_r b_a^{R-r} c_{r e_a},\qquad
     m_a=M+1+\max\{j\ge0:a^j\le R\}.                               \tag{3}
$$

For $a=p$ prime, put $e=p-1$. The Hasse coefficient in the given coordinate is
$$
        [x^{p-1}](x^3+1)^{(p-1)/2}
                   =\binom{(p-1)/2}{e/6}=b_p\bmod p .
$$
Indeed the complementary index to $(p-1)/3$ is $e/6$. By the [ordinary connected measure](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) and [the period comparison](../notes/2026-12-12-the-common-translation-ideal-of-the-genuine-bernoulli-table-and-its-exact-local-periods.md) we have a bounded integral measure $\mu$ on $\mathbf Z_p$ of mass zero with
$$
      c_{r e}=D\Omega^{-re}
                  \frac{\displaystyle\int (1+p)^{re x}\,d\mu(x)}
                       {1-\beta\lambda^{re}},\qquad
       \Omega^{-e}\equiv b_p\bmod p,\quad v_p\lambda=1,\quad
       v_p\int x\,d\mu(x)=t_p .
$$
Here $\beta$ is the Euler unit. The last equality uses that the original principal numerator has zero constant and the reference has unit constant. The period congruence follows also by taking the ratio of the two positive principal reference moments at $2e,e$: their separated unit moments agree and are units modulo $p$, and the curvature recurrence gives the Hasse scalar on the full derivatives.

Dividing by $b_p^r$ thus replaces the character in the integral by $Y(x)^r$ with
$$
             Y(x)=\frac{\Omega^{-e}}{b_p}(1+p)^{e x}\in1+p\mathcal O.
$$
The constant part of $\log Y(x)$ integrates to zero. The uniform polynomial estimate of the two-section window gives
$$
      b_p^{-R} A_p \equiv D H e\log(1+p)\int x\,d\mu(x)
                               \pmod{p^{v_p(H)+M+1}} .              \tag{4}
$$
In detail the harmonic shift kills the degree-$L$ error, and the omitted terms after division by $H$ have valuation at least $L+1-\lfloor\log_X(L+B)\rfloor=M+1$. The Euler error is divisible by $p^{1+B(p-1)}$ since the measure has zero mass. These are the same estimates for the whole disk $Y\in1+p\mathcal O$ as before. Thus $(m_p-v_p(A_p))_+=(M-t_p)_+$ on this half.

## Inert normalization and a polynomial interpolation at zero

For $\chi(a)=-1$ use the different integer window
$$
   \alpha=1-\frac{X+1}{5(X-1)},\qquad R'=\lfloor M/\alpha\rfloor,
       \qquad H'=\operatorname{lcm}(1,\ldots,R').
$$
Write
$$
    d_a(r)=\frac{(r e_a)!}{(e_a!)^r r!},\qquad U_a=(R'e_a)! .
$$
Here $d_a(r)$ counts partitions into $r$ unordered blocks of size $e_a$ and divides $U_a$ for $1\le r\le R'$. Take
$$
 \begin{aligned}
  A_a &=\sum_{r=1}^{R'}(-1)^{r-1}\binom{R'}r
               \frac{H'}r\,\frac{U_a}{d_a(r)}
                    b_a^{R'-r} c_{r e_a},\\
  m_a &= M+1+\max\{j\ge0:a^j\le R'\}
                     +\sum_{i\ge1}\left\lfloor\frac{R'e_a}{a^i}\right\rfloor .
                                                                    \tag{5}
 \end{aligned}
$$

Let now $a=p$ inert and $e=p+1$. Use the [supersingular curvature and corrected sigma estimate](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md) in the degree-$90$ frame itself. Put
$$
      \beta=90p[z^e]\log(\sigma(z)/z),\qquad
      w_j=[z^j]\exp(-\beta z^e/p) C(z).
$$
Since the coordinate curve has $c=1$ in $y^2=x^3+c$, that estimate gives
$$
       \beta\equiv-90\binom{(p-1)/2}{(p-2)/3}
                 =-b_p\bmod p,\qquad
       v_p(w_j)\ge-\left\lfloor\frac{j}{5(p-1)}\right\rfloor .
$$
The complementary index to $(p-2)/3$ is $(p+1)/6$. This is why (1) uses the same binomial on both halves. In this application $C$ is the unshifted reduced section with a regular integral algebraic factor after extracting the degree-$90$ sigma frame, outside the fixed exclusions. The estimate for a general degree uses precisely these hypotheses. Its use does not require pulling the section into a higher-degree chart.

For $(x)_i=x(x-1)\cdots(x-i+1)$ define
$$
     T_C(x)=\sum_{i\ge0}(x)_i(p/\beta)^i w_{ei}.
$$
Its constant is zero. The Gauss valuation of the $i$-th summand is at least $\alpha i$, so every coefficient of degree $j$ has valuation at least $\alpha j$. At every positive integer $r$ the coefficient identity gives
$$
      T_C(r)=r!(p/\beta)^r\,\frac{c_{re}}{D(re)!}.
$$
Apply the same formula to the normalized reference $V$ to obtain $T_V$ with $T_V(0)=1$ and $T_V(x)\equiv1\bmod p$ on $\mathbf Z_p$. The ratio $T_C(r)/T_V(r)$ at positive integers is the true positive derivative ratio, hence equals $F_p(u_p^{er}-1)$ by inert interpolation. As $r$ approaches zero through powers of $p$, division by $r$ and passage to the limit give
$$
                      v_p(T_C'(0))=1+t_p .                         \tag{6}
$$
This uses the zero constant of $T_C$ and $v_p(e\log u_p)=1$. In particular the auxiliary reference is used only to justify the interpretation of the slope.

Wilson's congruence gives $e!/p\equiv-1\bmod p$, so $\theta=\beta e!/(p b_p)$ is in $1+p\mathcal O$. Put $G(x)=D\theta^x T_C(x)$. Direct substitution gives
$$
        G(r)=\frac{c_{re}}{d_p(r)b_p^r},\qquad
        v_p(G'(0))=1+t_p,\qquad v_p([x^j]G)\ge\alpha j .
$$
Indeed the $j$-th coefficient of the exponential $\theta^x$ has valuation at least $j-v_p(j!)\ge (1-1/(p-1))j\ge\alpha j$ for the primes under consideration.

The scalar operator
$$
       \mathcal D f=\sum_{r=1}^{R'}(-1)^{r-1}\binom{R'}r f(r)/r
$$
returns the derivative at zero on polynomials of degree at most $R'$ with zero constant. This follows from the binomial differences of powers of degrees zero through $R'-1$. Moreover it takes **integer** values on every higher monomial, because the division by $r$ removes one power. Applying it to the convergent series $G$ gives
$$
                \mathcal D G\equiv G'(0)\pmod {p^{M+1}},
$$
since $\alpha(R'+1)>M$ and coefficient valuations are integral in the unramified ring. No factorial loss occurs in this differentiation, even when $R'\ge p$. By (5), $A_p=H'U_p b_p^{R'}\mathcal D G$ where $U_p=(R'e)!$ in the notation for the integer multiplier. Legendre's formula accounts for the last sum in $m_p$, and (6) proves $(m_p-v_p(A_p))_+=(M-t_p)_+$.

## Size and the complete denominator

For composite $a$ every summand of (2) is integral. A prime term can have a pole only at its own prime. At that prime its pole order was computed in (4) and (5), proving (2) and the assertion on squares.

We have $R\le (1+O(1/X))M$ on the split half by the window bound, and $R'\le(5/4+O(1/X))M$ on the inert half. The sizes in (1) cost $O(X)$ logarithmically. The coefficient norm in (3) costs $O(R\log(2R))$ in the logarithm by expanding the two polynomials and using $H\le R!$. In (5), $U_a$ costs $O(XM\log(2XM))$ and $H'\le R'!$. Both exponents $m_a$ are $O(M)$ by the geometric series bound on the floors. Thus the factorial multipliers in (2) cost $O(XM\log(2X))$. Finally $\log^+|c_n|\le\frac12n\log(n+1)+O(n+1)$ by the Gaussian bound on $C$. This gives the claimed uniform height bound after taking the indicated sums.

For all depths the forms use only the original $c_n$ and explicit integer coefficients. An arithmetic obstruction to integrality of their sum in (2) on unbounded bands is still needed to prove the desired infinitude.
