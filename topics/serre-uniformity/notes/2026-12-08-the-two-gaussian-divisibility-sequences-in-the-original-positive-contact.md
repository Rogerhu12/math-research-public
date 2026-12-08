# Two Gaussian divisibility sequences in the original positive contact

Let $u=a^{2p},v=b^{2p}$ with $a,b$ coprime, positive, unequal and prime to $6$. Put $L=\max(a,b)$, $U=u+v$ and $S=u^2-v^2$. Use the original curve $C:y^2=x^3-3S^2x+2(u^2+v^2)S^2$. Assume one of $P_+=(S,2vS)$ and $P_-=(-S,2uS)$ has a rational half, and let $p>37$ be a first exceptional prime with $K=k=\mathbf Q(\sqrt{-3})$ as in the original negative-square family. Set
$$
 Z=\Phi_{4p}(a,b)=\frac{a^{2p}+b^{2p}}{a^2+b^2}.
$$
There are absolute constants $c,C>0$ with the following property when $p\log L$ is sufficiently large. **Each of the two branches** of $U$ contributes a product of prime powers dividing $Z$ whose logarithm is at least $\tfrac14 p\log L$. Every prime in these products satisfies
$$
 \operatorname{ord}_q(a/b)=4p,\qquad
 q\ge \frac{c\,p\log L}{(\log(2+p\log L))^C}.                       \tag{1}
$$
The prime supports for the two branches are disjoint. On one branch every contact valuation is three times its Gaussian denominator valuation. On the other it equals that valuation. A valuation on the latter branch can itself be divisible by three. There are also two distinct primes of $U$, one on each branch, exceeding $c\,p\log L$ and primitive at the respective full Gaussian indices below. Those two primes can divide the bottom factor $a^2+b^2$.

For sufficiently large inputs the lcm of the ordinary orders of the fixed rational point at **all** primes of $U$ recovers the complete $|N|$ by the two square tests in (8) below.

These conclusions concern the actual positive contact of every input admitting a half, with either sign of $\chi_{12}(ab)$ and with unrestricted conductor. In particular, if $\Phi_{4p}(a,b)$ has fewer than two distinct primes above (1), or if either **measured** branch carries less than the stated mass there, neither original point can have a rational half. A smoothness test on the entire $\Phi_{4p}$ needs no candidate half or branch assignment.

## The exact two factors

On $E:Y^2=X^3+3X$ take $G=(1,2)$ and the real rational point $Q=mG$ of the half-point parametrization, using the switched endpoints for the other half. In fact the rational two-torsion translate is excluded by the original three-adic calculation. Write $N=2m+1$. Over $I=\mathbf Q(i)$ let $[i](X,Y)=(-X,iY)$, $\mathcal O=\mathbf Z[i]$, and put
$$
 H=(i,1+i),\quad (i-1)H=G,\quad \bar H=-iH,\quad
 2H=(-2i,-1-i),\quad (2+i)H=(4+3i,-7-9i).
$$
These identities follow from the chord and tangent law. For example $H+[i]H=(-1,-2i)=-[i]G$. In particular $H$ has infinite order.

Let $\lambda=(Y(Q)-2)/(1-X(Q))=c/d$ in lowest terms. With $A=c^2+2cd+3d^2$, $B=c^2-2cd-5d^2$, $L_0=c^2-3d^2$, one has $AB/L_0^2=v/u$ or $u/v$ and
$$
              AB+L_0^2=2(c+d)^3(c-3d).
$$
Every odd $q\mid U$ is $1\bmod4$ and prime to $6ab$. At such a prime $A,B,L_0$ are units, and precisely one of $\lambda=-1,3$ occurs modulo $q$. For $\lambda=-1$ the two moving points on the line through $G$ are $H,\bar H$. For $\lambda=3$ they are $(2+i)H$ and its conjugate. This follows by inserting these values into $X(Q)=(\lambda^2-1+y)/2$, $y^2=\lambda^4-6\lambda^2-16\lambda-15$. The two discriminant values are $-4,-36$ respectively. Thus $\lambda-\lambda_0$ is a local parameter with a unit leading coefficient on each of the four disks for $q\ge5$. Equivalently, implicit differentiation with $2y$ a unit gives an étale graph above the $\lambda$-line there. At these points $1-X(Q)$ is a unit. [Original rational half-point cover](2026-12-08-global-half-point-bounds-for-the-original-negative-square-poles.md) · [Reductions on both contact factors](2026-12-08-the-order-of-a-fixed-rational-point-on-both-original-contact-factors.md) · [The choice $Q=mG$ at three](2026-12-08-simultaneous-signs-at-the-compulsory-small-contacts-of-an-original-rational-half.md)

Define the Gaussian indices
$$
  \gamma_1=(i-1)m-1,\quad \gamma_3=(i-1)m-(2+i),\qquad
  n_1=\mathrm N(\gamma_1)=\tfrac12(N^2+1),\quad
  n_3=\mathrm N(\gamma_3)=\tfrac12(N^2+9).
$$
The integers $n_1,n_3$ are odd and coprime, their difference being four. For nonzero $\alpha\in\mathcal O$ let $B_\alpha(H)$ be the square root of the denominator ideal of $X([\alpha]H)$, and let $b_\alpha$ denote the ordinary norm of its part away from $2,3$. For either orientation of the half there is the exact equality
$$
                    \frac{u+v}{2}=b_{\gamma_1}^{\,3} b_{\gamma_3}.          \tag{2}
$$
The two factors are relatively prime. Indeed $[\gamma_1]H=Q-H$ and $[\gamma_3]H=Q-(2+i)H$. A prime ideal in the corresponding denominator away from $6$ puts $Q$ in that specific disk. The abscissa of $Q$ reduces to $i$ or $4+3i$, so the rational prime below it splits in $I$. Since $Q$ is rational and the conjugate centers have different abscissas in residue characteristic at least five, exactly one of the two primes above $q$ contributes for a given branch. Its denominator valuation is exactly $v_q(\lambda-\lambda_0)$, by the unit local parameter just proved. Conversely every $q\ge5$ of $U$ gives this unique denominator prime above it for the indicated branch. Finally $v_2(U)=1$, $v_3(U)=0$, giving (2). This also proves that even *nonprimitive* denominator primes on the two branches cannot coincide.

The two sizes share a normalization. From $t=(f-1)/(f+1)$, with $f(Q)=(b/a)^p$ or its reciprocal, one has $\operatorname{div}_\infty t=3[-G]+[G]$. Heights of the degree-one divisors $[R]$ may be evaluated as $\tfrac12h(X(Q-R))+O(1)=\widehat h(Q-R)+O(1)$ for the two fixed $R$. Additivity of divisor heights, functoriality for the rational map $t$, and the fixed linear fractional change of coordinates give
$$
       p\log L=h(f(Q))=\big(3(m+1)^2+(m-1)^2\big)\widehat h(G)+O(1)
                   =(N^2+3)\widehat h(G)+O(1).                          \tag{3}
$$
The error is absolute and uniform in the inputs. Also $\widehat h(H)=\tfrac12\widehat h(G)$ by the degree-two endomorphism $i-1$. [Fixed divisor of the half-point parameter](2026-12-08-the-size-of-two-original-endpoints-with-a-rational-half.md)

## Gaussian primitive divisors

For an ideal $\mathfrak a\subset\mathcal O$ let $D_{\mathfrak a}$ be the primitive part of the denominator of the $\mathfrak a$-multiple of $H$, retaining its full valuation. At a good prime $\mathfrak q$ above $q\ge5$, membership is equivalent to
$$
   \operatorname{Ann}_{\mathcal O}(H\bmod\mathfrak q)=\mathfrak a.
$$
Indeed denominator divisibility means that a generator of the principal ideal sends $H$ into the identity disk. The annihilator is the first ideal with this property under divisibility. Each of the finitely many primes above $2,3$ can be primitive at at most one index, so they are absent for sufficiently large $\mathrm N\mathfrak a$.

Streng's proof of the Main Theorem gives, for this maximal order and any $\eta>0$,
$$
     \log\mathrm N D_{\mathfrak a}
       =2\widehat h(H)\,\varphi_{\mathcal O}(\mathfrak a)
                                  +O_\eta((\mathrm N\mathfrak a)^\eta),
 \qquad
 \varphi_{\mathcal O}(\mathfrak a)
   =\mathrm N\mathfrak a\prod_{\mathfrak l\mid\mathfrak a}
                  (1-1/\mathrm N\mathfrak l).                         \tag{4}
$$
In his formula (3.24), $\|D\|=(\mathrm N D)^{1/2}$ and $\|\mathfrak a\|=(\mathrm N\mathfrak a)^{1/2}$ in the present Gaussian case; the factor two in (4) comes from the first normalization. The theorem uses $H$ on the curve defined over $I$ with its full ring of endomorphisms. [M. Streng, *Algebra & Number Theory* 2 (2008), 183–208, Theorem 3.21 and formula (3.24), pp. 202–204](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-s.pdf)

For either $\gamma=\gamma_j$ and $\mathfrak a\mid(\gamma)$, every good prime in $D_{\mathfrak a}$ divides $B_\gamma(H)$, since the formal subgroup is stable under Gaussian multiplication at good reduction. By (2) it lies above a split rational prime $q$ on the specified branch. The injection of $\mathcal O/\mathfrak a$ as the module generated by $H\bmod\mathfrak q$ in $E(\mathbf F_q)$ gives
$$
                 q\ge(\sqrt{\mathrm N\mathfrak a}-1)^2.                  \tag{5}
$$
Taking $\mathfrak a=(\gamma_j)$, Streng's Main Theorem gives at least one primitive divisor for every sufficiently large $n_j$. Equations (3) and (5) prove the absolute $c p\log L$ bound on the two distinct full-index primes.

## Recovering the original odd index from the full contact

Let
$
       D=\mathop{\rm lcm}_{q\ge5,\ q\mid u+v}
                          \operatorname{ord}_{E(\mathbf F_q)}G
$
with the empty lcm equal to one. The same $D$ is computed before testing either half. For **every** half,
$
      D\mid \frac{(N^2+1)(N^2+9)}{4\gcd(3,N)}.                       \tag{7}
$
For all sufficiently large $|N|$ equality holds. In that range put $g=\gcd(3,D)$. Then an original half forces
$
               \sqrt{\,4gD+16\,}-5=N^2.                              \tag{8}
$
Both square tests in (8) are tests in ordinary integers. Thus the given full contact determines $|N|$ uniquely. One may check the exact two- and three-adic contact depths at this value, and the two points $mG$ with $m=(\pm|N|-1)/2$ against the actual ratio $b^p/a^p$ or its reciprocal. This inverse test does not require a missing modular rank or any upper bound on the contact support. Below the finite primitive-divisor threshold the assertion is the divisibility (7); equality there can also be checked directly when the full-index prime divisors are known.

For the proof, a denominator prime for the $j$th branch has annihilator $\mathfrak a\mid(\gamma_j)$. The norm of $(\gamma_j)$ is odd. Multiplication by $i-1$ is invertible on $\mathcal O/\mathfrak a$, so $G=(i-1)H$ and $H$ have the same ordinary additive order. That order divides the positive generator of $(\gamma_j)\cap\mathbf Z$. At a primitive prime for $(\gamma_j)$ it equals the generator. If $\gamma=x+iy\ne0$, the generator is $\mathrm N\gamma/\gcd(|x|,|y|)$, by writing $d/\gamma=d(x-iy)/\mathrm N\gamma$. For $\gamma_1$ the gcd is one, since the coordinates are $-(m+1),m$. For $\gamma_3$ the coordinates are $-(m+2),m-1$, with gcd $\gcd(3,m-1)=\gcd(3,N)$. The two resulting ordinary orders are coprime because $n_1,n_3$ are. This proves (7), and a primitive prime for each full index gives equality.

When $3\nmid N$, both $n_1,n_3$ are prime to three. When $N=3r$, $n_1$ is a three-adic unit and $n_3/3=3(r^2+1)/2$ has valuation exactly one, for every integer $r$. Under equality in (7) this reads $\gcd(3,N)$ from $D$. The identity $(N^2+1)(N^2+9)=(N^2+5)^2-16$ proves (8). The older least common multiple on *active* primes of $U$, meaning $3\nmid v_q(S)$, is drawn only from the simple branch and still divides $N^2+9$. Here the lcm defining $D$ also includes the entire triple branch. In particular **every** $q\ge5$ dividing $u+v$ has $d_q$ odd at a half, including the primes with $3\mid v_q(S)$. [Active-contact order bound and its hypotheses](../results/R2117-simultaneous-orders-on-both-original-contact-factors.md)

## A positive proportion at indices close to the full index

Fix $\mathfrak j=(\gamma)$ of norm $n$. Give each divisor $\mathfrak a$ weight $\varphi_{\mathcal O}(\mathfrak a)/n$. These weights sum to one: they count the possible annihilators of a uniformly distributed element of the cyclic $\mathcal O$-module $\mathcal O/\mathfrak j$. If $\mathfrak l^e\Vert\mathfrak j$, the probability that $\mathfrak l^r\mid\mathfrak j/\mathfrak a$ equals $(\mathrm N\mathfrak l)^{-r}$ for $1\le r\le e$. Consequently
$$
  \mathbb E\log\mathrm N(\mathfrak j/\mathfrak a)
     \le\sum_{\mathfrak l\mid\mathfrak j}
                 \frac{\log\mathrm N\mathfrak l}{\mathrm N\mathfrak l-1}
     \ll\log\log(3n).
$$
For the last estimate the prime ideals above rational primes at most $\log(3n)$ contribute $O(\log\log(3n))$ by the elementary Chebyshev bound and partial summation. The remaining terms are $O(1)$ since the sum of their logarithmic norms is at most $\log n$. Markov's inequality with a fixed sufficiently large absolute $C$ shows that at least $3/4$ of the weight satisfies $\mathrm N\mathfrak a\ge n/(\log(3n))^C$.

Sum (4) over these divisors of each of $(\gamma_1),(\gamma_3)$. There are $O_\eta(n^\eta)$ divisors by the ordinary divisor bound in $\mathbf Z[i]$ (also from the rational divisor bound applied to $n$, squared). Taking $\eta=1/8$, the total error is $O(n^{1/4})$. All selected ideals have large norm, so all primes counted are good. Prime ideals having different annihilators are disjoint. The sum of their logarithmic norms on each branch, including the valuations in (4), is at least
$$
        \tfrac34\,2\widehat h(H)n_j-O(n_j^{1/4})
                       =\tfrac38 p\log L-O((p\log L)^{1/4}+1).          \tag{6}
$$
Their rational primes exceed the bound in (1) by (3) and (5). For each such prime the valuation counted by (4) is at most its valuation in $U$, by (2). For the triple branch it is at most one third of that valuation.

The denominator $a^2+b^2$ in $Z$ has log at most $2\log L+\log 2$. Also $p\nmid a^2+b^2$, since all true poles $q\mid ab$ obey $q\equiv\pm1\bmod p$, and hence $a^2,b^2\equiv1\bmod p$. The prime two does not divide $Z$, and an odd $q\ne p$ dividing $a^2+b^2$ does not divide $Z$, by reduction of the quotient or the lifting-the-exponent identity. Thus removing the entire bottom factor from each branch in (6) costs at most $2\log L+\log2$. With $p\ge41$ the remainder is at least $\tfrac14p\log L$ for all sufficiently large $p\log L$, uniformly in $p$. Each remaining $q$ has exact order $4p$ on $a/b$, by the cyclotomic factorization of $a^{2p}+b^{2p}$ and $q\nmid4pab$. This proves (1) with the stated logarithmic mass on both branches.

Failure of the two-prime consequence excludes both rational halves. If $F_C=\mathbf Q(\sqrt[3]{(u+v)/(u-v)})$ is cubic and $v_2(S)\ge8$, the two original unramified classes then give $4\mid h(F_C)$. For matched two-division and $v_2(S)\ge9$ they give two independent classes in the rational two-Selmer group of the genuine cubic twist. The size and branch identities hold independently of either rank or class-number conclusions. [Original unramified classes and transfer](2026-12-07-the-two-individual-descent-classes-in-the-matched-pure-cubic-field.md)
