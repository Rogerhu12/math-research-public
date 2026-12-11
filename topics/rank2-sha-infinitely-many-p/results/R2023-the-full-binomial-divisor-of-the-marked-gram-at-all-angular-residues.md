# R2023 — The full binomial divisor of the marked Gram at all angular residues

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-full-binomial-divisor-of-the-marked-gram-at-all-angular-residues.md)。以下保留全部证明正文。

# The full binomial divisor of the marked Gram at all angular residues

Use the [original individual projection](../notes/2026-12-11-the-moving-split-sphere-theta-eigenvector-and-the-actual-hurwitz-quotient-for-the-marked-cm-projection.md) and the [actual two curvature identities and positive anchor](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). Thus for positive $6\mid n$ we use
$$
 X_n=[q]P_nH_{1,n}=\frac{D_*}{\delta}
 \frac{u_n(C)\overline{u_n(S)}}{\mathcal G_n},
 \quad
 \mathcal G_n=\sum_s\sum_{i+j=n}\binom ni
        |\partial_1^i\partial_2^j V_s(0,0)|^2 .
$$
Here $C=a_{225}$, $V_s=\rho(s^{-1})(C\otimes R)$ with $R=a_{22500}/a_{22500}(O)$, and $S$ is the fixed contracted unary section. A squared absolute value means a product with the algebraic conjugate before taking the valuation. At an inert $p\ge1000$ outside the fixed old exclusions, let
$$
 r=p+1,\quad c=(p-1)!,\quad B=p[z^r]90\log(\sigma(z)/z),\quad
 n=rd+b,\qquad b\in\{0,6,\ldots,p-5\}.
$$
Use the unramified coefficient ring and $v(p)=1$. The scalar $B$ is a unit. Define
$$
 A_b(d)=\frac{p^d\mathcal G_n}{n!(B\bar B)^d},\qquad
 T_b(d)=\frac{A_b(d)}{c^d\binom{n+1}d}.
$$

**Claim.** For $d>0$ set $t=v(d)$. Then
$$
               T_b(d)\equiv\mathcal G_b/b!\pmod{p^{1+t}}                    \tag{1}
$$
unless for some integer $h\ge1$ one has
$$
 a_0=ph-b-1\le d,\qquad
 d\equiv-h\pmod {p^{\lceil 3a_0/5\rceil-1}}.                                 \tag{2}
$$
There is no bound on the number of carries in the binomial. In particular (1) holds if $\log_p(n+1)<3(p-b-1)/5$. If $p\mid n+1$, it suffices that $\log_p(n+1)<3(p-1)/5$, uniformly in $b$. Over all $p>P$ together the upper density of positive indices allowed to be exceptional by (2) is $O(\sum_{p>P}p^{-3})$.

For $b>0$ with $\mathcal G_b$ a unit this gives outside (2)
$$
                (n+1)X_n\equiv(b+1)X_b\pmod{p^{1+t}}.                       \tag{3}
$$
For $b=0$ outside (2) the stronger normalization is
$$
 \frac{n+1}{pd}X_n\equiv \frac{2}{p}X_r\pmod p,\qquad
 v(X_n)=1+t+v(N_p(d))-v(n+1),                                                \tag{4}
$$
where $N_p$ denotes the original restricted unary Newton function. For a separate unconditional conclusion there is **one fixed** $b\in\{6,12,\ldots,96\}$ such that for all sufficiently large inert $p$ and **every** $j\ge1$
$$
           p^{2j}X_{(b+1)p^{2j}-1}\equiv X_b\pmod p,\qquad v(X_b)=0.           \tag{5}
$$
In particular the reduced denominator at $p$ has exact exponent $2j$. There is no test (2) in this assertion.

## The kernel at a general residue

Use the full two-variable Newton expansion of [the complete Gram](../notes/2026-12-11-the-complete-native-gram-at-every-weight-and-the-digital-unit-locus-of-the-original-projection.md) and the operators in [the overconvergent kernel argument](../notes/2026-12-11-one-overconvergent-kernel-and-arbitrarily-long-consecutive-carries-in-the-original-marked-gram.md). For clarity we give the precise generalization needed here. For $0\le i,j<r$ put
$$
 W^s_{ij}(k,l)=k!l!(p/B)^{k+l}[z^{rk+i}w^{rl+j}]V_s(z,w),\qquad
 L_i(k)=\frac{(rk+i)!}{p^k(k!)^2}.
$$
Dividing each summand of $\mathcal G_n$ by the specified normalization and separating the two possible sums of residues gives
$$
 A_b(d)=\sum_{e=0}^1 \left(\frac p{B\bar B}\right)^e
       \sum_s\sum_{i+j=b+er}\sum_{k+l=d-e}
         L_i(k)L_j(l)\,W^s_{ij}(k,l)\overline W^s_{ij}(k,l).                  \tag{6}
$$
All residue sums keep the indicated bounds $0\le i,j<r$, and $k,l\ge0$. This includes residue $p$.

For the scaled logarithm estimate of the complete Gram, the coefficient of total falling-factorial degree $m$ in each Newton summand has valuation at least $m-\lfloor (m+2)r/(5(p-1))\rfloor$, since $i+j<2r$. Consequently every $W$ and its conjugate converge with norm at most one on the bidisk of radius $p^{5/8}$. Indeed subtract $5m/8$ from that lower bound. For $m=0,1,2$ the floor is zero and for $m\ge3$ use $3m/8-0.201(m+2)>0$.

The factorial unit $U(k)=(pk)!/(p^k k!c^k)$ has the same bound on the disk of radius $p^{5/8}$. In the logarithm expansion over the $k$ complete blocks of units, the summand of index $m\ge1$ is
$$
 \frac{(-1)^{m+1}p^m}{m}\sum_{i=1}^{p-1}i^{-m}
     \sum_{j=0}^{k-1}j^m.
$$
The last polynomial has degree $m+1$ with denominator loss at most $\lfloor\log_p(m+1)\rfloor$ by the falling-factorial formula. For $m=1,2$ the middle sum supplies at least one additional digit by summing over the nonzero residue field. For $m\ge3$ the Gauss valuation is at least $m-2\log_p(m+1)-5(m+1)/8>1/(p-1)$, increasing to infinity (check $m=3$ at $p=1000$ and differentiate in $m$). The same strict bound holds at $m=1,2$, so exponentiation proves the assertion. In particular $U(d)\equiv1\bmod p^{1+t}$ by $U(0)=1$ and the integral valuations of its positive power coefficients.

Put $z=u/(1+u)^r$ and $T=1+u$. As in the cited operator proof, the generating function of $L_i(k)/(c^kU(k))$ is
$$
 T^{i+1}\prod_{j=1}^i(p\theta_{i+1}+j)(1-pu)^{-1},\qquad
 \theta_m=\frac{u(1+u)}{1-pu}\partial_u+\frac{mu}{1-pu}.
$$
This follows by extracting $\binom{rk+i}k$ from $T^{i+1}/(1-pu)$ by the coefficient residue, then multiplying by the rising factors. The operators $\theta_m$ have norm at most $p^{3/5}$ on the disk of radius $p^{3/5}$, so the factor remaining after $T^{i+1}$ has norm at most one. On the pair of such remaining factors apply $U(k)U(l)W^s_{ij}(k,l)\overline W^s_{ij}(k,l)$ evaluated at the independent conjugated Euler operators $\theta_{i+1},\theta_{j+1}$. This converges because $3/5<5/8$. Identifying the two variables gives a series $h^s_{ij}(u)$ of norm at most one. The conjugation means that restoring the two extracted powers gives exactly the required weights on the two $z$-monomials. Finally $dz/z=(1-pu)du/(uT)$ and $r(d-e)+i+j+1=n+1$ in (6). Thus
$$
 \begin{split}
 A_b(d)&=c^d[u^d](1+u)^{n+1}R_b(u),\\
 R_b(u)&=(1-pu)\sum_{e=0}^1\left(\frac{pu}{cB\bar B}\right)^e
                   \sum_s\sum_{i+j=b+er}h^s_{ij}(u).
 \end{split}                                                               \tag{7}
$$
In particular $v(R_a)\ge3a/5$ for $R_a=[u^a]R_b(u)$, with $b$ implicit. At $d=0$ this gives $R_0=\mathcal G_b/b!$.

## Dividing through arbitrary carries

Divide (7) by the entire binomial, over the fraction field. We obtain the finite identity
$$
        T_b(d)=R_0+\sum_{a=1}^d R_a\frac{(d)_a}
                                    {(pd+b+2)\cdots(pd+b+a+1)} .            \tag{8}
$$
As usual $(d)_a$ denotes the falling factorial. Its valuation is at least $t+v((a-1)!)$ because it equals $d(a-1)!\binom{d-1}{a-1}$. The product of any $a$ consecutive positive integers has valuation at most $v((a-1)!)+M$, where $M$ is the maximum valuation among them. At each power $p^i$ through $p^M$ there are at most $1+\lfloor(a-1)/p^i\rfloor$ multiples. So a term can fail the claimed precision only if some $pd+i$, $b+2\le i\le b+a+1$, has valuation at least $\lceil3a/5\rceil$. Then $i=ph$, $a\ge a_0=ph-b-1\ge4$, and (2) follows. Since $pd+i\le n+1$, the logarithmic test follows too. If $p\mid n+1$ then (2) requires $h\equiv b+1\bmod p$, hence $a_0\ge(p-1)(b+1)$, giving the uniform test.

For the density assertion set $e=\lceil3a_0/5\rceil-1\ge2$. At a given $p$, $a_0$ determines both $h$ and $b$ uniquely. Also $h\le a_0+1$ and $a_0\le5(e+1)/3$. Thus $p^e\le d+h$, so $d\ge p^e/2$. For $n\le X$ this bounds $p\le(2X)^{1/3}$ and $a_0=O(\log X)$. Each such progression contains at most $X/((p+1)p^e)+1$ integers. The rounding errors sum to $O(X^{1/3}\log X)$, and summing $p^{-e}$ over $a_0\ge4$ gives $O(p^{-2})$. This proves the upper density statement.

## Numerator and the unbounded translated sequence

Let $M_{F,b}(d)=d!(p/B)^d[z^{rd+b}]F$. The one-variable Newton expansion gives
$$
 M_{F,b}(d)\equiv u_b(F)/b!\pmod{p^{1+t}}.
$$
Indeed all positive falling-factorial terms contain $d$ and their coefficients are divisible by $p$ by the scaled logarithm bound. In the conjugate factor use $\bar B$. At every index the exact quotient is
$$
 (n+1) X_n T_b(d)=\frac{D_*}{\delta}
    U(d)\left(\prod_{i=1}^{b+1}(pd+i)\right)
                     M_{C,b}(d)\overline M_{S,b}(d).                         \tag{9}
$$
It follows by canceling $L_b(d)$ against $c^d\binom{n+1}d$. In particular for $b>0$ the right side is congruent to $(b+1)X_b\,\mathcal G_b/b!$ modulo $p^{1+t}$ even when $\mathcal G_b$ is a nonunit. This proves (3) under its hypotheses. At $b=0$ the identity $M_{C,0}(d)=(p/B)dN_p(d)$, the unit $S(0)$ and the constant reduction of $N_p$ give (4) by comparison with $d=1$.

There is also a uniform estimate before division, with $K=v(n+1)$:
$$
           A_b(d)\equiv c^d\binom{n+1}d R_0\pmod {p^{K+1}}.                  \tag{10}
$$
For $a\ge1$, $v(R_a)>v(b+1+ra)$. This is immediate unless $a\ge p-b-1\ge4$, when $3a/5>\log_p((p+1)(a+1))$ suffices. If $v(d-a)<K$, the latter valuation $v(b+1+ra)$ equals $v(d-a)$ and $\binom{n+1}{d-a}$ has valuation at least $K-v(d-a)$ by extracting $(n+1)/(d-a)$. If $v(d-a)\ge K$, including $a=d$, then $R_a$ already has valuation at least $K+1$. This proves (10) term by term in (7).

Choose $b$ from the positive anchor of the cited curvature theorem, so both derivatives and $\mathcal G_b$ are nonzero. Discard the fixed finitely many further primes making them nonunits. For $n=(b+1)p^{2j}-1$ one has $d=(b+1)(p^{2j}-1)/(p+1)<p^{2j}$. Every one of the low $2j$ digits of $n$ is $p-1$, so $\binom nd$ is a unit. The factor $(n+1)/(pd+b+1)$ in $\binom{n+1}d/\binom nd$ has valuation $2j$. Consequently (10) gives $T_b(d)\equiv R_0\bmod p$ unconditionally, and (9) proves (5). At $b=0$ the vanishing constant of the actual $C$ instead leaves the divided scalar in (4). The fixed positive shift does not decide nonvanishing of $N_p(0)$ at varying primes.
