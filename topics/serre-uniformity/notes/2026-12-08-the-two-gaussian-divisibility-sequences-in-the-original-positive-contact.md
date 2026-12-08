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


## The two rational contact factors recover the signed index

Write $A_\pm=|a^p\pm b^p|$ and set $D_\pm=\operatorname{lcm}_{q\ge5,\ q\mid A_\pm}d_q$, where $d_q$ is the order of $G$ in $E(\mathbf F_q)$ and an empty lcm equals one. Write $D_U$ for $D$ in (7). Take $m$ so that $f(mG)=(b/a)^p$ for the tested point, switching $a,b$ on testing the other. Both tests use the same $A_+,A_-$ and $D_U$. For all sufficiently large $|m|$, put $e_\pm=2$ if $D_\pm$ is even and $1$ otherwise. Then
$$
 \begin{split}
 D_-&=\frac{|m(m+2)|}{\gcd(m,2)},\qquad
 D_+=\frac{|m^2-1|}{\gcd(m-1,2)},\\
 N&=e_-D_--e_+D_+,\qquad
 4e_-D_-=(N-1)(N+3),\quad 4e_+D_+=(N-3)(N+1).
 \end{split}                                                        \tag{9}
$$
In particular the two measured orders determine the sign of $N$. Their common divisor is $g=\gcd(3,N)$. Together with (8) they satisfy
$$
 4gD_U+16=(N^2+5)^2,\qquad
 \gcd(D_U,\operatorname{lcm}(D_-,D_+))=g\cdot
 \begin{cases}5&5\nmid N,\\1&5\mid N.\end{cases}                  \tag{10}
$$
These involve all odd good places on each indicated factor, including those whose contact valuation is divisible by three.

To prove (9), write $B_j$ for the positive denominator square root of $X(jG)$ over $\mathbf Q$, with $B_{-j}=B_j$. Write $[z]_{6'}$ for the part of a positive integer prime to six. The parameter $t$ has reduction divisor $3(O)+(-2G)-3(-G)-(G)$ at every $q\ge5$. Indeed $t=(1-X(Q+G))/(X(Q)-1)$, and the four indicated centers are distinct since $G,2G,3G$ have integral abscissas at all these primes. Their ordinates or the formal parameter at $O$ show that the leading coefficient of the indicated local power is a unit, alternatively by taking divisors on the smooth good model in the displayed quotient. Evaluating $t=\pm(a^p-b^p)/(a^p+b^p)$ therefore gives the exact good parts
$$
 [A_-]_{6'}=[B_{m}^3B_{m+2}]_{6'},\qquad
 [A_+]_{6'}=[B_{m+1}^3B_{m-1}]_{6'}.                              \tag{11}
$$
The two factors on each right hand side have disjoint prime supports away from six. On a denominator prime of $B_j$ one has $d_q\mid j$. For each of the four indices $j=m,m+2,m+1,m-1$ sufficiently large in absolute value, the ordinary primitive-divisor theorem gives a prime with $d_q=|j|$. One may equally apply Streng's Main Theorem above over $\mathbf Q(i)$ to $G$ and the ideal $(j)$, then take the rational prime below the primitive ideal. Each removed prime above $2,3$ is primitive at at most one ideal, so none affects these assertions for large indices. This proves the lcm assertions. The even-index pair has lcm divisible by four, and the odd pair has odd lcm. Subtraction in (9) now gives $2m+1$ with its sign for $|m|>2$.

Among the four cross-pair gcds between $m,m+2$ and $m-1,m+1$, only $\gcd(m+2,m-1)=\gcd(3,m-1)$ can exceed one. For (10), an odd prime common to $D_U$ and the lcm in (9) divides one of $N^2+1,N^2+9$ and one of $N\pm1,N\pm3$. At any common prime power evaluate the quadratic at that linear root. The only possible odd factors divide $10$ or $18$. When $3\mid N$, the $3$-part of $D_U$ is exactly three by (7) with equality; both $D_\pm$ then contain three. When $5\nmid N$, $N=\pm1$ or $\pm3$ modulo five. In the first case five is on the simple branch of $U$ and the triple branch of the rational contacts, and in the second case on their opposite branches. In either case its exponent in the gcd is exactly one because the common power divides $10$. In the exceptional-curve setting the required contacts at $13$ and $37$ have $d_q=10$ and divide $a^{2p}-b^{2p}$. Thus $5\nmid N$ and (10) forces an actual prime of $u+v$ at which $5\mid d_q$, complementary to its rational contact branch. [The compulsory contacts and their signs](2026-12-08-simultaneous-signs-at-the-compulsory-small-contacts-of-an-original-rational-half.md)

## An upper height from a single prime of the tested endpoint

For $P_-$ let $B$ be the largest prime divisor of $b$, setting $B=1$ if $b=1$. For $P_+$ switch $a,b$ throughout this paragraph. Put $n=|N|$. For all sufficiently large $n$ there is a prime $q\mid b$ for which the following statements hold **simultaneously**:
$$
 \begin{gathered}
 d_q=n=\max_{\ell\mid b}d_\ell,\qquad q\nmid n,\qquad
 v_q(B_{d_q})=p\,v_q(b),\\
 q\equiv\chi_{-4}(q)\pmod n,\qquad
 q\ge(n-1)^2\quad\text{if }q\equiv1\bmod4 .
 \end{gathered}                                                      \tag{12}
$$
At inert $q$ the integer $(q+1)/n$ is divisible by four. In particular, uniformly in both endpoints, in their exponents and in all contact primes,
$$
 p\log L\le \widehat h(G)(\sqrt B+1)^4+O(1),                         \tag{13}
$$
with $(\sqrt B+1)^2$ in place of $(\sqrt B+1)^4$ if every prime of $b$ splits in $\mathbf Q(i)$. Thus the size of the largest pole on the tested side bounds the logarithmic height of **both** original endpoints. For any fixed $c>0$, if $|\log(a/b)|\ge c$, David's bound on the same real point yields
$$
 p\ll_c \log(2B)\,(\log\log(10B))^4 .                                \tag{14}
$$
This condition allows the number of primes and all their valuations to vary. For example, for each $\epsilon>0$ and all sufficiently large $p$, the separated-root family with the largest prime on each side at most $\exp(p/(\log p)^{4+\epsilon})$ admits neither half.

Indeed the chord formula in the [fixed-point lifting calculation](2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) gives
$$
 X(NG)=\frac{(c_0^2+4c_0d_0+d_0^2)^2}{A_0B_0},
 \qquad |A_0B_0|=\delta^2 b^{2p},\quad\delta\mid6,
$$
where $c_0,d_0$ are the coprime slope coordinates and $A_0,B_0$ their two quadratic forms. Thus a prime $q\ge5$ outside $b$ cannot enter the denominator. At every $q\mid b$ the same chord calculation gives formal depth exactly $v_q(v)/2=pv_q(b)$, since the two intersection points have abscissas differing to that depth and at their common reduction the ordinate is nonzero. Consequently $[B_N]_{6'}=b^p$ exactly; the equality uses no formula for the discarded valuations at $2,3$.

Use now the **Gaussian** primitive-divisor theorem at the rational point $G$ and the ideal $n\mathbf Z[i]$. It gives a good prime $\mathfrak q$ for which $G\bmod\mathfrak q$ generates a copy of $\mathbf Z[i]/(n)$; in particular its ordinary order is $n$. All endomorphisms are defined over the residue field of $\mathfrak q$. If $q\mid n$, the generated group contains a copy of $(\mathbf Z/q)^2$ in geometric characteristic $q$, impossible because a geometric elliptic curve in that characteristic has at most $q$ geometric points of order dividing $q$. Thus $q\nmid n$ and the module is the entire geometric $E[n]$. The rational prime below $\mathfrak q$ divides $b$ by the preceding good-part identity. The point $G$ is rational and all other orders at $b$ divide $n$. At split $q$ this gives $E[n]\subset E(\mathbf F_q)$, hence $q=1\bmod n$ by the Weil pairing and $q\ge(n-1)^2$ by Hasse. At inert $q$ the trace of $E$ is zero by pairing $X$ with $-X$ in the point count, so $n\mid q+1$; since $n$ is odd and $4\mid q+1$, the asserted extra factor four follows. This proves (12). In both cases $n\le(\sqrt B+1)^2$. Substitute in (3) to get (13), absorbing the finitely many small indices by the absolute error. For (14) the real-place estimate for $f(mG)$ and its inverse gives $p|\log(a/b)|\ll \log(2+n)(\log\log(10+n))^4$ directly. [Published elliptic-logarithm input and fixed real functions](2026-12-08-the-size-of-two-original-endpoints-with-a-rational-half.md)

There is a stronger bound on the actual first layer when the designated prime gives a nontrivial order lift. Write $a_p=v_p(B_{d_p})$ in the preceding fixed-point notation. If $a_p=1$ and $p$ is sufficiently large, then the **same** $q$ in (12) satisfies
$$
       B\ \ge q\ \ge\frac{p-2}{3}(p d_p-3)-1,\qquad
       d_p\ge \sqrt{\frac{\log p-(\log81)/6}{\widehat h(G)}} .       \tag{15}
$$
Here and in (13) $B$ refers to a prime, regardless of its multiplicity in the input. In particular, for every $\epsilon>0$, throughout the range in which each pole is at most $p^2(\log p)^{1/2-\epsilon}$, neither original point has a rational half for all sufficiently large $p$ with $a_p=1$. This holds even if $a/b$ tends to one, with either value of $\chi_{12}(ab)$ and without a rank hypothesis. If $F_C$ is cubic and $v_2(S)\ge8$ it gives the same $4\mid h(F_C)$ conclusion, and in the matched case with $v_2(S)\ge9$ it gives the two independent classes stated above.

For the proof, the first-layer Tate congruences at the poles, applied separately to the three coprime slope forms, give a single $s\in\{-3,-1,1,3\}$ with
$$
     \operatorname{ord}_{E(\mathbf Z/p^2\mathbf Z)}G\mid N-s .
$$
The separate form congruences are needed on the triple branch. [Original three-form calculation at $p$](2026-12-08-the-three-quadratic-forms-at-an-original-half-point.md) · [Order lift and canonical height at $p$](2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md)

Here $p\nmid d_p$: rational two-torsion makes $\#E(\mathbf F_p)$ even, while Hasse excludes every even multiple of $p$ for $p>37$. For $a_p=1$ the lifted order is $p d_p$. Once $n>3$ this yields $n\ge p d_p-3$ and $n\equiv s'$ modulo $p$ for some $s'=\pm1,\pm3$. For large $p$, (3) and $L\ge2$ ensure that $n$ exceeds every fixed exceptional index of the primitive-divisor theorem, and that $n>3$. At a split $q$ the estimate $(n-1)^2\ge(p-2)n/3-1$ follows already from $n\ge p-3$. At inert $q$ put $l=(q+1)/n$. The original mod-$p$ Tate condition gives $ls'=0$ or $2\bmod p$. Since $4\mid l$, neither of these is an equality of integers. Thus $3l\ge p-2$, proving (15). Finally the denominator $p^2\mid B_{d_p}^2$ and the fixed canonical height comparison give the displayed lower bound on $d_p$.

More generally, at $p$ itself the root-contact disk in (11) has a multiplicity $e$ equal to $1$ or $3$. Put $k=v_p(S)/e$, an integer in that disk. Formula (11) and the formal logarithm give $\operatorname{ord}_{E(\mathbf Z/p^k\mathbf Z)}G\mid m-j$ for the center $j=0,-2,-1,1$ of this disk. If $k>a_p$, this strengthens $n\ge p d_p-3$ to $n\ge p^{k-a_p}d_p-3$ and the same argument gives (15) with that stronger factor. In particular the actual inequality $v_p(S)>3a_p$ suffices even when $a_p\ge2$. Without an order lift divisible by $p$, the argument for the extra factor $(p-2)/3$ does not follow from the original congruences at $p$ alone.

The sufficient size clauses refer only to the primitive-divisor thresholds for the two fixed pairs $(E,H)$ and $(E,G)$ over $\mathbf Q(i)$, and the two discarded residue characteristics. More precisely it suffices that the two ideals $(\gamma_j)$ and the five ideals $(m),(m+2),(m+1),(m-1),(N)$ lie beyond their respective finite exceptional sets (and $|m|>2$). The divisibility assertions and (11) hold without these thresholds whenever the indicated nonzero multiples are defined. For the bounded remaining indices one can evaluate the fixed multiples and the two rational ratios directly. The bounds do not assert that an arbitrary integral generator has only finitely many perfect-power denominators.


## The second scalar at the designated prime

Retain the same $q,n,s$ and the first-layer hypotheses used in (15). For the normalized division-polynomial units
$$
 U_j=2^{\,1-j^2}\psi_j(G)^4,\qquad
 T_p=\min_{j=d_p\pm1}v_p(U_j^{p-1}-1)
$$
the two values of $U_j$ are $p$-units. Assume now that $a_p\ge2$ and $T_p=1$. The exact second-scalar comparison proves $d_p\mid N-s$ and $p\mid N^2-s^2$, using $k=2$ in its equation (1). Consequently $n\equiv s'$ modulo $p$ for a signed $s'=\pm1,\pm3$, and $n\ge p-3$ for $n>3$. The proof of (15) at its single primitive prime therefore gives, without a rank or sign assumption,
$$
                B\ge q\ge \frac{p-2}{3}(p-3)-1.                    \tag{16}
$$
In particular every sufficiently large designated $p$ for which $\min(a_p,T_p)=1$ permits neither half if all poles satisfy $q\le(1/3-\epsilon)p^2$, for any $\epsilon>0$. [Division-polynomial comparison, equations (1) and (4)](2026-12-08-a-division-polynomial-unit-at-the-designated-prime-of-an-original-rational-half.md)

The signed congruences $N=s\bmod d_p$ and $N=\pm s\bmod p$ need not use the same sign. In the first sign case $p d_p\mid N-s$ and (15) holds as written. For $p\equiv11\bmod12$ the fixed curve has $d_p\mid p+1$. In the opposite sign case write $N=-s+pk$. Reduction modulo $d_p$ gives $k=-2s\bmod d_p$. Thus either
$$
     n\ge p(d_p-6)-3\qquad\hbox{or}\qquad N=-s(2p+1).
$$
Let $o$ be the lcm of the multiplicative orders of $U_{d_p-1},U_{d_p+1}$ modulo $p$. The second-scalar equation (4) also gives $o\mid N^2-s^2$. At the displayed exceptional index this is $4s^2p(p+1)$, so $o\mid8s^2$ because $o\mid p-1$. In particular $o\nmid72$ eliminates that index. For these designated primes the lower bound $B\gg p^2\sqrt{\log p}$ follows once again from (15)'s lower bound on $d_p$ and $q\ge(p-2)n/3-1$. The hypotheses and the finite primitive-divisor convention in the preceding section still apply.
