# R1806 — The common rational Cartier profile at both types of prime of the fixed squared Hermite series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-common-rational-cartier-profile-at-both-types-of-prime-of-the-fixed-squared-hermite-series.md)。以下保留全部证明正文。

# The common rational Cartier profile at both types of prime of the fixed squared Hermite series

Use the original section $C=\sigma^{90}P_{225}(x^3)$ on $E_1$, its Néron derivatives $h_n=D^nC(0)$, and the fixed rational series
$$
                  Q(T)=\sum_{n\ge0}\frac{h_n^2}{n!}T^n .
$$
Fix a sufficiently large study prime $p$ outside the exceptions of [the original split and inert interpolations](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). Write $\chi=1$ for split and $\chi=-1$ for inert, and $r=p-\chi$. Then $Q$ has exact $p$-adic radius $p^{-1/r}$. After passing to its native component at that radius, put
$$
 \mathcal Q_p(X)=\sum_{m\ge0}q_m X^m,\qquad
          q_m=(-\chi p)^m h_{rm}^2/(rm)! .
$$
These coefficients are rational. The common Cartier operator in this coordinate is $\mathcal C(\sum b_mX^m)=\sum b_{pm}X^m$. All limits below on bounded series use the supremum norm of the entire sequence of coefficients.

Let $A_p(t)$ be the genuine original scalar on the native component in the index $t$. At an inert prime this is $M_{p,0}(t)$ of the full residue-class interpolation. At a split prime use the original unit measure, with
$$
 A_p(t)=\int_{\mathbf Z_p^\times}(x^r)^t\,d\nu(x),\qquad
            A_p(m)=(1-\kappa\alpha^{rm})\Omega^{rm} h_{rm}
             \quad(m\ge1),
$$
where $\Omega$ is the unit Igusa period, $\kappa$ the true Euler scalar, and $v_p(\alpha)=1$ in the connected choice. In both cases $A_p(0)=0$. The series is analytic near $\mathbf Z_p$ and is not identically zero, either by the original interpolation or because some six-divisible $h_{rm}$ is nonzero. Write $e=\operatorname{ord}_0 A_p\ge1$ and $a_e=[t^e]A_p$. The comparison with the original usual group gives $e=1$ exactly at a finite usual $p$-primary group. Multiplying the angular coordinate by a nonzero scalar changes $a_e$, and the displayed definitions fix that scalar here.

There are explicit nonzero rational $p$-adic factors $B_\chi(m)$ depending only on $p,m$, with $B_\chi(pm)=B_\chi(m)$, and a root $\lambda_p\in\mu_{p-1}$, such that
$$
   \lim_{h\to\infty}\sum_{m\ge0}
       \frac{p^{-2eh} q_{p^hm}}{B_\chi(m)\lambda_p^m}X^m
          =a_e^2\,\Theta^{2e}\frac1{1-X},\qquad \Theta=X\,d/dX .      \tag{1}
$$
The right hand side is a single characteristic-zero rational function up to the original scalar and order. In particular replacing $p^{-2eh}$ on the left by $p^{-2h}$ gives the zero function if $e>1$ and $a_1^2 X(1+X)/(1-X)^3$ if $e=1$. Division by $B_\chi(m)$ is admissible on the actual coefficients in (1); a bounded inverse multiplier on all bounded power series is unnecessary. Before this division the two residue-characteristic kernels both have vector field $y(y-1)d/dy$ on the fixed projective line.

## Universal factorial units

Put $L_p(m)=(pm)!/(p^m m!)$ for $m\ge0$. This is the product of the integers prime to $p$ through $pm$, with $L_p(0)=1$, and
$$
             L_p(p^j m)\equiv(-1)^m\bmod p^{j+1}
$$
uniformly in $m$. Each block of length $p^{j+1}$ contributes the product of all units modulo $p^{j+1}$, which is $-1$ since $p$ is odd. Thus
$$
   G(m)=\prod_{j\ge0}\frac{(-1)^{p^j m}}{L_p(p^jm)}
$$
is a uniformly convergent product of units. It extends to an analytic unit of constant one on the integral disk. For a direct argument, expand
$$
        L_p(m)=((p-1)!)^m
              \prod_{i=1}^{p-1}\prod_{b=0}^{m-1}(1+pb/i).
$$
After division by $(-1)^m$ the first factor is $(-(p-1)!)^m$, an analytic principal unit. In the logarithm of the other factors the $k$-th terms have coefficients divisible by $p^k/k$ times the coefficients of the power-sum polynomial $\sum_{b=0}^{m-1} b^k$. Expanding $b^k$ in falling factorials with integral coefficients shows that the latter coefficients have valuations at least $-\lfloor\log_p(k+1)\rfloor$, since summing a falling factorial of degree $j$ divides the next one by $j+1$. This gives an integral restricted logarithm with zero constant and coefficients in $p\mathbf Z_p$ for the large primes in question. Substitution $m\mapsto p^j t$ makes its norm $O(p^{-j-1})$; summing and exponentiating proves the assertion. In particular
$L_p(m)=(-1)^m G(pm)/G(m)$.

The required factors, with $B_\chi(0)=1$, are
$$
 \begin{aligned}
 B_+(m)&=\lim_{h\to\infty}\frac{(-p)^{p^h m}}{((p-1)p^h m)!}
          =\frac{(-p)^m}{((p-1)m)!}\,G((p-1)m),\\
 B_-(m)&=\lim_{h\to\infty}\binom{(p+1)p^h m}{p^h m}
          =\binom{(p+1)m}{m}\frac{G(m)G(pm)}{G((p+1)m)} .
 \end{aligned}                                                       \tag{2}
$$
For the first formula divide consecutive factorials using $r=p-1$; the quotient is $(-1)^{rp^h m}/L_p(rp^h m)$. For the second the successive quotient is $L_p((p+1)p^h m)/(L_p(p^h m)L_p(p^{h+1}m))$. Thus convergence in each product relative to its nonzero initial value is uniform in $m$, with the tail after $h$ in $1+p^{h+1}\mathbf Z_p$. Dropping the first term from the limiting subsequence gives $B_\chi(pm)=B_\chi(m)$.

## Exact division of the physical coefficients

At an inert prime the source interpolation states, for every $0\le b<r$,
$$
       h_{rm+b}=(rm+b)!\gamma^m M_{p,b}(m)/m!,\qquad v_p(\gamma)=-1,
       \qquad M_{p,b}\bmod p=h_b/b!\bmod p .
$$
Let $u=p^2\gamma^2$. In the native class this gives the following two exact formulas, with the split one written for $m>0$:
$$
 \frac{q_m}{B_-(m)}
      =(-u)^m M_{p,0}(m)^2\,\frac{G((p+1)m)}{G(m)^2},\qquad
 \frac{q_m}{B_+(m)}
      =\frac{\Omega^{-2rm} A_p(m)^2}
            {(1-\kappa\alpha^{rm})^2 G(rm)}.                         \tag{3}
$$
They use only the original scalar on the native component. In particular the first identity uses $(rm)!/(p^m(m!)^2)=\binom{rm}{m}L_p(m)$. The zero coefficient is zero in both cases.

Write the unit in the exponential in (3), namely $-u$ or $\Omega^{-2r}$, as its Teichmüller factor $\lambda$ times its principal unit. After removing $\lambda^m$, the non-Euler part on the right of (3) is one analytic function $R_p(t)$ near zero evaluated at $t=m$. Its leading coefficient is $a_e^2$ in degree $2e$. For any sufficiently large $h$, along $t=p^h m$, its Taylor expansion holds uniformly for all nonnegative integers $m$. On this subsequence the remaining split factor differs from one by $O(p^{-r p^h})$ uniformly for $m\ge1$. The statement remains valid at coefficient zero by its actual vanishing.

Initially take $h$ divisible by the residue degree of $\lambda$, so $\lambda^{p^h}=\lambda$. Formula (3) gives $p^{-2eh}q_{p^hm}/B_\chi(m)\to a_e^2m^{2e}\lambda^m$ uniformly after accounting for the unit phase. Taking $m=1,2$, the left limits are rational $p$-adic numbers since $q_m,B_\chi(m)\in\mathbf Q_p$. Both are nonzero. Their ratio shows $\lambda\in\mathbf Q_p$ and then $a_e^2\in\mathbf Q_p$. Thus $\lambda=\lambda_p\in\mu_{p-1}$ and the result holds along every $h$. This proves (1). More generally, after subtracting any finite number of Taylor terms in $p^h$ from the left prior to the scaling in (1), the successive coefficients are $[t^j]R_p(t)\cdot\Theta^j(1-X)^{-1}$. This follows directly by the uniform Taylor expansion; the split Euler error is smaller than every fixed power of $p^{-h}$. It identifies the whole collection of eigenfunctions without asserting that their scalar coefficients are independent.

## The boundary in residue characteristic

At a split prime $v_p(h_n)\ge0$, so a parameter $\varpi$ with $\varpi^{p-1}=-p$ gives integral coefficients for $Q(\varpi T)$ by Legendre's formula. The radius claimed above is exact: along $n=(p-1)p^j+6$ the true unit moment recurs the unit sixth moment modulo $p$. The multiplying Igusa and connected Euler factors are units, and the digit sum of $n$ is bounded for large $j$. At an inert prime take $\varpi^{p+1}=p$. For $n=rm+b$ one has
$$
 [T^n]Q(\varpi T)=\varpi^b u^m
    \binom{(p+1)m}{m}L_p(m)
       \prod_{j=1}^{b}((p+1)m+j)\, M_{p,b}(m)^2.                    \tag{4}
$$
This is integral. On $b=6,\ m=p^j$ with $j\ge1$, the binomial has no carry, the six consecutive factors are units, and $M_{p,6}\equiv35$; thus the coefficient valuation is exactly $6/(p+1)$. This proves the claimed radius at inert primes as well.

The universal unit-root factors in (2) have particularly simple reductions. At an inert prime $\overline{B_-(m)}=\binom{(p+1)m}{m}\bmod p$. Hence $\sum_m\overline{B_-(m)}X^m=y$, where $y(0)=1$ and $y=1+Xy^{p+1}$. Indeed Lagrange inversion gives $\binom{(p+1)m}{m}/(pm+1)$ before reduction. At a split prime $v_p(B_+(m))=s_p((p-1)m)/(p-1)$ with $s_p$ the base-$p$ digit sum. For $m>0$, division by $p$ and reduction leaves just indices for which $n=(p-1)m$ has digit sum $p-1$. At such $n$, with digits $n_i$, $B_+(m)/p\equiv-1/\prod n_i!$: successively peeling off each $p$-block gives the unit factorial $n!/p^{v_p(n!)}\equiv(-1)^{v_p(n!)}\prod n_i!$. Thus with $X=z^{p-1}$
$$
 \sum_{m>0}\overline{B_+(m)/p}\,X^m
     =\left(\sum_{j\ge0}z^{p^j}\right)^{p-1}=1-y,
                    \qquad y=z/\left(\sum_{j\ge0}z^{p^j}\right).
$$
The multinomial coefficients on the left have no carrying and $(p-1)!\equiv-1$; the identity with $1-y$ follows from the Artin–Schreier equation for the inner sum.

Both covers now read
$$
     X=\chi(1-y)y^{\chi p-1},\qquad
            \Theta=y(y-1)\,\frac{d}{dy}.                              \tag{5}
$$
The rational expression for $\Theta$ follows by differentiating in characteristic $p$. Consequently before factorial division in (1), after stripping the Teichmüller twist and the original scalar, the first residue kernel at slope $2e$ is $-\chi\,(y(y-1)d/dy)^{2e}y$; at the split primes the universal factor $p$ in the positive-index coefficients is removed first. The order $e$ itself is read in characteristic zero by (1); different orders can have the same Euler powers modulo $p$.

For comparison the very first nonzero piece of the entire inert series $Q(\varpi T)$ is already explicit. In (4) only multiples $b$ of six occur; the native $b=0$ has $M_{p,0}\equiv0$, hence contributes nothing after division by $\varpi^6$ and reduction. Formula (4) for $b=6$ gives
$$
    \varpi^{-6}Q(\varpi T)\bmod\varpi
      = (h_6^2/6!)\,T^6\, y(-\bar u T^{p+1})^7 .                    \tag{6}
$$
Indeed the six ordinary factors become $\prod_{j=1}^6(\Theta+j)y=6!y^7$, by (5), and $M_{p,6}\equiv h_6/6!$. This known nonzero piece belongs to the sixth angular class. The coefficient of the native characteristic-zero cubic pole in (1) is the square of the actual tangent. Proving its nonvanishing at infinitely many primes remains a separate arithmetic question.


## One full Euler primitive at the critical radius

Use the integration operator $\Theta^{-1}$ with constant term zero. At every sufficiently large inert prime all coefficients of $\Theta^{-1}Q(\varpi T)$ are integral. To see the full angular statement write $n=(p+1)m+b$ with $0<b<p+1$ in a nonzero sixfold class. The digit-sum valuation of (4) equals
$$
 \frac b{p+1}+
 \frac{b+2s_p(m)-s_p(n)}{p-1}
                  +2v_p(M_{p,b}(m)).
$$
For $h=v_p(n)$, write $m=m_0+p^h m_1$ with $0\le m_0<p^h$ and $(p+1)m_0+b=cp^h$. Here $c=b$ for even $h$ and $c=p+1-b$ for odd $h$, by reduction modulo $p+1$. The digit sum of $m_0$ is $h(p-1)/2$ for even $h$, and $(h-1)(p-1)/2+p-b$ for odd $h$. The cases $h=0,1$ start the induction. Replacing $h$ by $h+2$ adds $c(p-1)p^h$ with no shared digits and $s_p(c(p-1))=p-1$. Since $s_p(n)\le 2s_p(m_1)+c$, the displayed valuation is at least $h+b/(p+1)+2v_p(M_{p,b}(m))$. For $b=0$, (4) is integral and the zero constant of the integral $M_{p,0}$ supplies valuation at least $2v_p(m)=2h$.

At $n=6p^{2j}$ the inequality is an equality with valuation $2j+6/(p+1)$. In fact $m_1=0$, $b=c=6$, and the true $M_{p,6}$ is a unit. Thus the second full Euler primitive has unbounded denominators. At a split prime $n=6p^j$ instead gives valuation $6/(p-1)$ already before integration. The unit-ball moments at these indices have the same reductions as the sixth moment, and the period and connected Euler factors are units. Consequently the first full primitive already has unbounded denominators on that side. In each calculation the selected indices lie in the actual nonnative part. The deeper divisibility on the native part is given separately by (1).
