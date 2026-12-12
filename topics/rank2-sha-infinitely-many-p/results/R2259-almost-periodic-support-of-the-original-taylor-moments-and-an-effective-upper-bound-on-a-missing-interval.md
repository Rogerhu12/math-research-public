# R2259 — Almost periodic support of the original Taylor moments and an effective upper bound on a missing interval

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-almost-periodic-support-of-the-original-taylor-moments-and-an-effective-upper-bound-on-a-missing-interval.md)。以下保留全部证明正文。

# Almost periodic support of the original Taylor moments and an effective upper bound on a missing interval

Let $q_n=c_n/v_n$ be the full ratios of the original sections $s_{225}$ and $a_{5625}/a_{5625}(0)$. Fix a retained ordinary or inert prime $p$. Use its genuine integral trivial-tame measure $\mu$ on $\mathbf Z_p$, with Amice transform $F_p(T)$, marked generator $u$ with $v_p(\log u)=1$, and $e=p-\chi_{-3}(p)$. Write
$$
 d=\operatorname{ord}_0 F_p,\qquad b=v_p(q_e),\qquad
 M_n=\int_{\mathbf Z_p}s^n\,d\mu(s),\qquad
 F_p(\exp(z\log u)-1)=\sum_{n\ge d}\frac{(\log u)^n M_n}{n!}z^n .
 \tag{1}
$$
We take $v_p(p)=1$ in the unramified marking. The original comparison gives $1\le d\le b<p-1$ away from fixed exclusions, with $b\le p/2+O(p/\log p)$. The full usual primary group is finite exactly at $d=1$. These are the hypotheses supplied by the [positive-weight test](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md).

For $D\ge d$ put $t_*(D)=\min\{n>D:M_n\ne0\}$. It is the first negative power in the [reciprocal Hankel calculation](../notes/2026-12-12-a-reciprocal-hankel-determinant-of-the-original-weights-and-the-exact-contribution-of-a-multiple-center.md). We prove two controls of this index.

1. For fixed $p$ there is a nonempty set $I_p\subset\mathbf Z/(p-1)$ such that outside $I_p$ all positive $M_n$ vanish. Within $I_p$ at most $O_p(1+\log^* X)$ of the positive indices $n\le X$ are missing. For every $D$, $t_*(D)=D+O_p(1)$. Except for $O_p(1+\log^* X)$ indices $D\le X$, the offset $t_*(D)-D$ is precisely the distance to the next member of $I_p$ in cyclic order, counting the next period if necessary. Here $\log^* X$ counts the real logarithm iterations required to fall below a fixed threshold greater than one.
2. There are $i,w$ with $d\le i\le b$, $w=v_p M_i\le b-i$. Put $r=\lfloor w/i\rfloor$. For every $D\ge b$ there is an index $t$ satisfying
$$
 \begin{split}
    D<t&\le p^r\big(D+O(p(b+1))\big),\\
    v_p M_t&\le w+r(t-i),\qquad
    r\le\lfloor b/d\rfloor-1.
 \end{split}                                                        \tag{2}
$$
The implicit constant in (2) is absolute. In particular (2) uses no local zero locations, Weierstrass degrees or unknown first derivative. An explicit bound with all constants is given in (8).

## Tame classes within the additive measure

Decompose $\mathbf Z_p\setminus\{0\}$ into the annuli $p^j\mathbf Z_p^\times$, $j\ge0$. Rescale the restriction of $\mu$ to the $j$th annulus by $s=p^j x$ to obtain the bounded integral measure $\mu_j$ on $\mathbf Z_p^\times$. For a residue $a\bmod p-1$ and the Teichmüller factorization $x=\omega(x)\langle x\rangle$, set
$$
 g_{j,a}(z)=\int_{\mathbf Z_p^\times}\omega(x)^a
                  \exp(z\log\langle x\rangle)\,d\mu_j(x).
$$
These are restricted analytic on the closed unit disk, since the coefficients are bounded by the absolute values of $p^n/n!$. Let $I_p$ comprise the $a$ for which some $g_{j,a}$ is not identically zero. At positive $n\equiv a\bmod p-1$ the series $\sum_jp^{jn}g_{j,a}(n)$ equals $M_n$. Indeed the remaining integral over $p^J\mathbf Z_p$ has valuation at least $Jn$; this also takes care of a possible mass at zero. Thus $d\bmod p-1$ belongs to $I_p$ by (1). For $a\in I_p$ take the least such $j_a$ and put $g_a=g_{j_a,a}$. We obtain
$$
                         p^{-j_a n} M_n=g_a(n)+O(p^n).
 \tag{3}
$$
The error in this display has valuation at least $n$. The classes here concern multiplication of the coordinate of the genuine additive measure by a root of unity. The original measure throughout is the fixed principal tame branch.

Prepare $g_a$ on the closed disk. The Gauss unit factor has constant absolute value there. If the prepared polynomial has degree $\lambda>0$, a zero $M_n=0$ in the indicated residue class forces one of its roots $\alpha$ to satisfy
$$
                        v_p(n-\alpha)\ge (n-C_a)/\lambda
 \tag{4}
$$
with a constant $C_a$ independent of $n$. In degree zero there are no such exceptions at large $n$. Each root supports at most $O_p(1+\log^* X)$ exceptions up to $X$. Indeed if $n<n'$ point to the same root, then $v_p(n'-n)\ge(n-C_a)/\lambda$, forcing the positive real difference to be at least $p^{(n-C_a)/\lambda}$. Iteration has at least exponential growth in the preceding integer. This gives the iterated-logarithm count, for instance by rescaling $n$ by a sufficiently small fixed positive constant so that each next rescaled integer is at least its predecessor's exponential. Summation over the finitely many roots and classes proves the count in part 1.

For the uniform-in-$D$ gap assertion at this fixed $p$, let $J$ be the total number of these roots over the active classes, counted with multiplicity. Beyond a fixed threshold, each interval of $(p-1)(J+1)$ consecutive positive integers contains at most one exceptional index assigned to each root, by (4). It contains at least $J+1$ indices in active classes. At least one corresponding moment is nonzero. Finally, each omitted index can affect only a bounded number of preceding offsets because of this gap bound. This proves the asserted cyclic rule up to the stated exceptions.

In particular the exact local depth slope of the primitive reciprocal Hankel determinant divided by $D$ tends to $d-1$ as $D$ grows, with an $O_p(1/D)$ error. Here the slope at each $D$ is taken first at arbitrarily deep common scales and equals $(d-1)(t_*(D)-d)$. A finite set of primes can use the same density-one set of $D$ in the cyclic rule.

## A quantitative polynomial supported at high degrees

The positive sample at $e$ has the same valuation as $\int\exp(es\log u)\,d\mu(s)$; at an ordinary place the genuine Euler correction is a unit. Since $M_0=0$, expansion gives a term of valuation at most $b$. If $n\ge p$, then $n-v_p(n!)\ge p-1$, by the base-$p$ digit formula. For $b<n<p$ the factorial is a unit. Thus the term may be taken at $d\le i\le b$ with $w=v_p M_i\le b-i$. Fix this $i$ and put $B=w+1$ and $r=\lfloor w/i\rfloor$. The polynomial $s^i$ already vanishes modulo $p^B$ on $p^{r+1}\mathbf Z_p$.

For $0\le j\le r$ set
$$
              A_j(s)=\prod_{a=1}^{p^j-1}(1-s/a),\qquad A_0=1.
$$
This polynomial is integer-valued on $\mathbf Z_p$. For $v_p(s)=h<j$ one has $v_p A_j(s)\ge j-h$. Indeed $\prod_{a=0}^{p^j-1}(s-a)/(p^j)!$ is integer-valued, and removing the factor $s$ proves the bound. At all $h\ge j$ one has $A_j(s)\equiv1\bmod p$, since $v_p(a)\le j-1$ for every factor.

Choose a positive multiple $E$ of $p-1$ with
$$
 \max(D+1-i,B)\le E<\max(D+1-i,B)+p-1,\qquad
 C=(B-1)(p-1)+B.
$$
For an integer $m\ge1$ use the truncation
$$
           U(Z,m)=\sum_{\ell=0}^{B-1}{m+\ell-1\choose\ell}(1-Z)^\ell .
$$
At $Z\in1+p\mathbf Z_p$, $Z^mU(Z,m)\equiv1\bmod p^B$ by the binomial series. Now put $X_j=(s/p^j)^{p-1}$ and define
$$
 W_j(s)=(s/p^j)^E A_j(s)^{E+C}
                U(X_j,E/(p-1))U(A_j(s),E+C).
 \tag{5}
$$
At $v_p(s)=j$ both corrected powers are one modulo $p^B$. At $v_p(s)>j$ all other factors are integral and the first factor has valuation at least $E\ge B$. At $h=v_p(s)<j$ the first two factors together have valuation at least $C(j-h)$. The first truncation can lose at most $(B-1)(p-1)(j-h)$, and the second truncation is integral. Consequently (5) agrees modulo $p^B$ on the entire disk with the indicator of its single annulus. It also vanishes at zero.

It follows that the rational polynomial
$$
                              P(s)=s^i\sum_{j=0}^r W_j(s)
 \tag{6}
$$
agrees with $s^i$ modulo $p^B$ throughout $\mathbf Z_p$. In particular $\int P\,d\mu\equiv M_i\bmod p^B$. Every monomial in (6) has degree at least $i+E>D$. Furthermore its degree-$t$ coefficient satisfies
$$
                         v_p([s^t]P)\ge-r(t-i).
 \tag{7}
$$
Indeed each occurrence of $s$ in $A_j$ has denominator valuation at most $j-1$, and occurrences in $X_j$ or the first power have denominator valuation at most $j$. Addition and multiplication preserve the corresponding weighted coefficient inequality. We conclude that at least one $t$ has $v_p M_t\le w+r(t-i)$ and
$$
       D<t\le i+E+(p^r-1)(E+C+B-1)+(p-1)(B-1).
 \tag{8}
$$
This gives (2) also when $r=0$. In that case the width is $O(p(b+1))$ independently of $D$.

## The cost of a bound using only the first visible moment

The scale factor in (2) is close to necessary among bounded integral measures, even with the specified order and first sample valuation. This comparison describes which restrictions on (2) can arise from the local moment information used in its proof.

Fix $r,d\ge1$ with $(r+1)d<p-1$. For each sufficiently large integer $H$, start with the point $x=p^r$ and let $A$ be the set $1\le a\le mp^r$ with $p^r\nmid a$, where $m=\lfloor(p-1)(H-\sqrt H)/p\rfloor$. Write $K=m(p^r-1)$, let $L_a$ be the degree-$(K-1)$ Lagrange cardinal polynomials on $A$, and set
$$
        \nu=\delta_x-\sum_{a\in A}(x/a)^H L_a(x)\delta_a .
 \tag{9}
$$
Interpolation gives zero moments at all $H,\ldots,H+K-1$. The correcting coefficients tend uniformly to zero $p$-adically. To check this explicitly, put $s=v_p a<r$ and let $t\in\{0,\ldots,m-1\}$ label $a$ within its nonzero residue class modulo $p^r$. Then
$$
 v_p(L_a(x))=-(r-s)(m-1)-v_p(t!(m-1-t)!).
$$
In the product defining $L_a(x)$ count matching residues modulo $p^\ell$. At $\ell\le s$ the two counts agree. At $s<\ell\le r$ the zero class has $(p^{r-\ell}-1)m$ members and the class of $a$ has $p^{r-\ell}m-1$ other members, giving $1-m$. Beyond $r$ only the other $m-1$ points of its own class occur in the denominator. Multiplication by $(x/a)^H$ therefore gives valuation at least $H-m+1-(m-1)/(p-1)$, which grows at least as $\sqrt H$.

Choose an integer $u_0$ primitive modulo $p$ and apply $\prod_{k=0}^{d-1}([u_0]_* -u_0^k)$ to (9), where $[u_0]_*$ pushes forward by $s\mapsto u_0s$. This multiplies the $n$th moment by $\prod_{k=0}^{d-1}(u_0^n-u_0^k)$. Hence the resulting integral measure has exact central order $d$, and its $d$th moment has valuation $rd$ for all large $H$. Its sample at a unit integer $e$ with the same marked generator has valuation $(r+1)d$. Indeed the corrected mass contributes $O(p^{\sqrt H})$ to that sample. For the orbit of the initial point, the term at $d$ has valuation $(r+1)d$, those with $d<n<p$ have larger valuation, and $n-v_p(n!)\ge p-1$ for $n\ge p$. All $K$ consecutive high moments still vanish. Thus, with the small data $i=d$, $w=rd$, examples can require a successor after $D=H-1$ of size at least
$$
                   \big(1+(1-1/p)(p^r-1)-o(1)\big)D .
$$
These comparison measures vary with $H$. For a single true measure part 1 gives bounded additive gaps, with a constant depending on the prime. The uniform estimate (2) does not imply that infinitely many genuine primes have $d=1$.
