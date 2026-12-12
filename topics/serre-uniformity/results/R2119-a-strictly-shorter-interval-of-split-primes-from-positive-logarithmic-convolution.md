# A strictly shorter interval of split primes from positive logarithmic convolution

**Theorem (proved).** Fix $b>1$. There exists a constant $0<\delta<1/2$ depending only on $b$ such that for every sufficiently large negative fundamental discriminant $-D$ there is a dyadic interval $(T,2T]$ contained in
$$
                       [D^{(b+\delta)/4},D^{(b+1-\delta)/4}]
$$
containing at least $T D^{-o(1)}$ rational primes split in $K=\mathbf Q(\sqrt{-D})$. Here and below the limit is uniform over discriminants for fixed $b$. In particular at $b=2$ the lower endpoint exceeds $\sqrt D$ by a fixed power and the upper endpoint is below $D^{3/4}$ by a fixed power. The constants in the proof are ineffective.

## 1. Logarithmic measures

Write $\chi=\chi_K$, $H=L(1,\chi)$, $L=(\log D)/4$, $a=1*\chi$. Use the two positive measures on $[0,\infty)$
$$
 \mu_D=\frac1{HL}\sum_{n\ge1}\frac{a(n)}n\,\delta_{\log n/L},
 \qquad
 \nu_D=\frac1L\sum_{n\ge1}\frac{\Lambda(n)(1+\chi(n))}n\,\delta_{\log n/L}.
$$
Here $\Lambda$ is the rational von Mangoldt function. Logarithmically differentiating $\zeta(s)L(s,\chi)$ gives the **exact** identity of measures
$$
                              t\mu_D=\mu_D*\nu_D.                    \tag{1}
$$
The estimate $\sum_{n\le x}\Lambda(n)/n=\log x+O(1)$ implies that the $\nu_D$ are locally bounded and every vague limit has the form $\psi(t)\,dt$ with $0\le\psi\le2$ almost everywhere. This estimate also follows by summing $\log n=\sum_{d\mid n}\Lambda(d)$ with the elementary Chebyshev bound for the floor errors.

For each fixed $\epsilon>0$, the Burgess hyperbola estimate in [the common value theorem, §1](R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md) with the cut as in [the three-eighths theorem, §2](R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md) gives
$$
             \sum_{n\le x} a(n)=Hx+O_\epsilon(xD^{-c_\epsilon})
                  \quad (x\ge D^{1/4+\epsilon})
$$
for some $c_\epsilon>0$. In fact use the cut $D^{1/4+\epsilon/2}$ and a sufficiently large Burgess parameter. Also $H=D^{o(1)}$ in the two-sided sense by Siegel and the elementary upper bound. Partial summation gives $\mu_D\to dt$ on compact subintervals of $(1,\infty)$. Set
$$
                         M_D=1+\mu_D([0,2]).
$$
Then $M_D\le D^{o(1)}$ by the divisor bound or by $\sum_{n\le x}a(n)/n\ll\log^2(2x)$.

We prove that for some $\eta>0$ and $c>0$ depending only on $b$,
$$
                       M_D\,\nu_D([b+\eta,b+1-\eta])\ge c            \tag{2}
$$
for all sufficiently large $D$. If false, take $D\to\infty$ such that $M_D\nu_D(I)\to0$ on every compact interval $I\subset(b,b+1)$, by using an increasing exhaustion and a diagonal choice. Pass to subsequences with vague limits as needed. On the nonnegative half-line, convolution of locally uniformly bounded positive measures passes to vague limits since the arguments contributing to a compactly supported test function range over a fixed compact square.

## 2. Bounded initial mass and the two ends of a gap

First let $M_D$ stay bounded. We obtain a locally finite measure $\mu$ equal to Lebesgue measure on $(1,\infty)$, with
$$
                   t\mu=\mu*(\psi\,dt),\qquad \psi=0
                              \ \text{a.e. on }(b,b+1).
$$
The convolution is locally absolutely continuous. Thus $\mu=m\delta_0+g(t)\,dt$ for $m\ge0$, $g$ locally integrable and $g=1$ almost everywhere above $1$. Extend $g,\psi$ by zero to negative arguments. For almost every $t>0$ we have
$$
                  t g(t)=m\psi(t)+\int_0^t g(u)\psi(t-u)\,du.       \tag{3}
$$
The integral on the right is continuous in $t>0$ by translation continuity in $L^1$ of the locally truncated $g$ and boundedness of $\psi$.

If $m=0$, (3) makes $g$ continuous near $1$ after modification on a null set, so $g(1)=1$. If $m>0$, (3) makes $\psi$ continuous on $(1,\infty)$ after such a modification, since $g=1$ there. Then $\psi(b)=0$ since $b>1$ and the gap starts at $b$.

For almost every $t\in(b,b+1)$ close to $b+1$, (3) reads
$$
             t=\int_0^b\psi(v)\,dv+
                            \int_{t-b}^1 (g(u)-1)\psi(t-u)\,du .   \tag{4}
$$
Indeed the atom term vanishes, and in the integral with $u<1$ the argument $t-u$ must be at most $b$ for a nonzero contribution. The last integral tends to zero as $t$ increases to $b+1$, so the first is $b+1$. Writing $t=b+1-s$ gives
$$
                s=\int_{1-s}^1(1-g(u))\psi(b+1-s-u)\,du .
$$
For $m=0$ the absolute value on the right is $o(s)$ by continuity of $g$ at $1$. For $m>0$ the right side is **at most** $s\sup_{[b-s,b]}\psi=o(s)$ by $g\ge0$ and continuity at $b$. Both contradict the identity for almost every small positive $s$.

## 3. Unbounded initial mass

If $M_D\to\infty$, take limits $\mu_D/M_D\to\sigma$, $\nu_D\to\psi\,dt$. The first limit is a probability supported on $[0,1]$ since above $1$ the original masses on compact intervals stay bounded. By (1),
$$
                          t\sigma=\sigma*(\psi\,dt).
$$
This forces $\psi=0$ almost everywhere: any positive point of its measure support added to the largest support point of $\sigma$ gives a support point beyond that largest point by positivity. Consequently $\sigma=\delta_0$.

For every compact interval $J\subset(1,\infty)$ one has
$$
                            \nu_D(J)\ll_J 1/M_D .                   \tag{5}
$$
Indeed restrict (1) to $J+[0,\epsilon]$ for small fixed $\epsilon>0$. The left mass is bounded, and the right mass is at least $\mu_D([0,\epsilon])\nu_D(J)$ with the first factor asymptotic to $M_D$.

Choose a fixed interval $[v,w]\subset(b,b+1)$ with $v>2$, possible since $b>1$, and $\epsilon>0$ so small that $v-\epsilon>b$ and $v-1-\epsilon>1$. Compute the mass of $\mu_D*\nu_D$ on $[v,w]$ by splitting its first variable $u$.

* For $0\le u\le\epsilon$ it is $o(1)$ since $M_D\nu_D([v-\epsilon,w])\to0$.
* For $\epsilon<u\le1+\epsilon$ the first measure has mass $o(M_D)$ there and the second contributes $O(1/M_D)$ by (5) on $[v-1-\epsilon,w]$.
* For $1+\epsilon<u\le w$ the first measure has bounded mass and $\nu_D([0,w])=o(1)$.

This contradicts (1) since the mass of $t\mu_D$ on that interval tends to $(w^2-v^2)/2>0$. This proves (2) without a lower bound of constant size for $H\log D$.

## 4. Rational split primes

At the lower cutoff in (2), prime powers of exponent at least two contribute a power-saving error by the elementary reciprocal prime-power tail. Ramified primes do likewise since there are $O(\log D)$ of them. The remaining contributions are exactly $2\log q/(qL)$ at rational split primes $q$. Thus their reciprocal sum is at least $D^{-o(1)}$. Use $O_b(\log D)$ intervals of the dyadic partition meeting the interval in (2) in the original norm variable. Even the two boundary intervals fit in the claimed range on taking $\delta=\eta/2$ and $D$ sufficiently large. One interval gives the assertion.
