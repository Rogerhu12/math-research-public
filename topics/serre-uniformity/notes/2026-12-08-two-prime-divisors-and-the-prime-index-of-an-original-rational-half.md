# Two prime divisors and the prime index of an original rational half

Let $u,v$ be unequal coprime positive squares prime to $6$, put $S=u^2-v^2$, $D=u^2+v^2$ and consider the points $P_-=(-S,2uS)$, $P_+=(S,2vS)$ on $C:y^2=x^3-3S^2x+2S^2D$. A rational half of $P_-$ requires $v>1$ and distinct prime divisors $q_x,q_y$ of $v$ satisfying
$$
                  (-2/q_x)=1,\qquad (6/q_y)=1.                    \tag{1}
$$
Every prime divisor of $v$ must meet one of these two tests. The switched conditions are necessary at $u$ for a half of $P_+$. In particular one prime power as the tested endpoint rules out that half, even when the prime is $1\bmod24$ and the other endpoint is arbitrarily large. A nontrivial endpoint $v$ all of whose prime divisors are $17\bmod24$ excludes both halves. Both statements concern the rational points themselves.

There is a restriction at an actual first exceptional prime $p>37$ for the negative-square family with $K=k=\mathbf Q(\sqrt{-3})$. Write $u=a^{2P}, v=b^{2P}$, $P=p^h$. Suppose an even principal-series system or a depth-zero cuspidal system of either parity, with parameter of order $>4$ as in R2111 and R2113, lacks the specified new Mordell–Weil rank over the cubic two-division field $F_C$. A rational half of $P_-$ then forces a common prime $r$ with
$$
 \sqrt{6P\log p}<r<p\sqrt{\log p},\qquad
        \operatorname{ord}_{E(\mathbf F_q)} G\in\{r,3r\}
                    \quad\text{for every }q\mid v,                 \tag{2}
$$
where $E:Y^2=X^3+3X$ and $G=(1,2)$. The actual odd index $|N|$ of this half is $r$ or $3r$. The conclusion applies to the first layer, including large variable contact conductor. For $h\ge2$ with a nontrivial endpoint, the original denominator alone already exceeds the one-system bound.

## A quartic Pell equation at every divisor of the index

On $E_*:Y_*^2=X_*^3+243X_*$ take $G_*=(9,54)$. Scaling by $(9,27)$ identifies $G_*$ with $G$. Write $B_d$ for the positive square root of the reduced denominator of $X_*([d]G_*)$, $d\ne0$. A half of $P_-$ gives $B_N=\sqrt v$ at the same odd $N$ as in the [fixed-point denominator calculation](2026-12-08-a-quartic-residue-at-the-other-endpoint-of-an-original-half-point.md). At every nonzero multiple of $G_*$ the abscissa is a positive rational square, since the rational two-isogeny homomorphism sending a point to the square class of its abscissa takes $G_*$ to $[9]=1$. Thus, writing $B=B_d$, we have positive integers $A,B,C_0$ with
$$
 X_*=(A/B)^2,\qquad Y_*=\pm A C_0/B^3,\qquad
               C_0^2=A^4+243 B^4,\qquad (A,B)=1.                  \tag{3}
$$
The last equation proves integrality of the indicated rational square root.

Whenever $(B,6)=1$, reduction modulo $16$ shows $A$ odd and $C_0$ even. Also $t=v_3(A)$ is zero or one: if it exceeded one the right side of (3) would have odd valuation five. For $t=1$ one has $v_3(C_0)=2$. Put $j=5-4t$, $z=A/3^t$. The positive odd integers $L=(C_0-A^2)/3^{2t}$ and $U=(C_0+A^2)/3^{2t}$ are coprime. A common odd prime would divide both $z$ and $3^jB^4$, and $(z,3B)=1$. Their product is $3^jB^4$ and their difference is $2z^2$. Necessarily $3\mid U$, as otherwise $U$ would be a fourth power and the difference modulo three would be $1$. Consequently
$$
       U=3^j x^4,\quad L=y^4,\quad B=xy,\quad
       3^j x^4-y^4=2z^2,\qquad (x,y)=1.                           \tag{4}
$$
For $B>1$, both $x,y$ exceed one. Indeed $x=1$ would give $y^4<243$, hence $y=1$ since $y$ is prime to six. For $y=1$, equation (4) gives $3X^4-2z^2=1$ with $X=3^{(j-1)/4}x$. Bumby's theorem gives $X=1$ or $3$, which again forces $x=1$. Primes of $x$ and primes of $y$ satisfy respectively the first and second quadratic-residue conditions in (1), by reduction of (4). At $17\bmod24$ the second symbol is negative, and the opposite half already fails the square-endpoint test since $q\equiv1\bmod4$ and $(3/q)=-1$. The older [three-form bounds](2026-12-08-the-three-quadratic-forms-at-an-original-half-point.md) give the individual allowed residue conditions and the size estimate when the first set is empty. Equation (4) forces two distinct primes even when both individual residue conditions are met at a single prime. [R. T. Bumby, *Math. Scand.* 21 (1967), 144–148, Theorem 2, p. 148](https://www.mscand.dk/article/download/10854/8875).

For $B=1$, factor $(C_0-A^2)(C_0+A^2)=243$. The three potential factor pairs $(1,243),(3,81),(9,27)$ give only $A=11$ and $A=3$. The corresponding points are precisely $\pm3G_*$ and $\pm G_*$, so
$$
                    B_d=1\quad\Longleftrightarrow\quad |d|=1,3.   \tag{5}
$$
In particular if $v=1$ the half has $2Q+G=NG$ on $E$ for $Q=mG+\tau$, $N=2m+1$, $\tau=O$ or $(0,0)$, and $m=-2,-1,0,1$. The [fixed rational function](2026-12-08-the-size-of-two-original-endpoints-with-a-rational-half.md) giving $\sqrt{v/u}$ has values $1$ at $O,-2G$ and $-1$ at $-G,G$. On the four translates by $(0,0)$ in order of increasing $m$ it gives $9/13,3,-3,-9/13$. These follow by substituting $\lambda=(Y-2)/(1-X)$ into $(2X-\lambda^2+1)/(\lambda^2-3)$. None equals the reduced positive ratio $1/\sqrt u$ with $u>1$ prime to six.

For any positive $d\mid N$, a prime of $B_d$ divides $B_N$: a point in the formal group stays there under multiplication by $N/d$, also at $2,3$. Thus $(B_d,6)=1$. Equations (4) and (5) show that **each** $d\mid N$ with $d\ne1,3$ has at least two distinct primes dividing $B_d$. For different primes $r\ne3$ dividing $N$, those of $B_r$ give disjoint sets, as the reduction orders at primes of $B_r$ equal $r$. If $9\mid N$, those of $B_9$ have order $9$ by (5). In particular
$$
  \#\{q:q\mid v\}\ \ge\ 2\,\#\{r\ne3:r\text{ prime},\ r\mid N\}
                                     +2\,{\bf 1}_{9\mid N}.
$$
This last count uses neither the image of the original curve nor a restriction on the augmentation rank.

## A single large prime in the index

Let $n=(uv)^2$ be the reduced denominator of the original $J$. In the missing-rank case of the statement the one-system inequality gives
$$
 \log n\le\frac{p(p-1)}4\log\!\left(\frac{p(p+1)}{p-1}\right).
$$
The [index and height calculation](2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) gives $N^2<6\log v+27\le3\log n+27$. Therefore $|N|<p\sqrt{\log p}$, since $\log(1+2/(p-1))\le2/(p-1)$ and $1.5p+27<(p^2/4)\log p$ for $p\ge41$. The actual first-layer Tate congruence puts each odd prime $q\mid v$ at $q\ge2p-1$.

Take $d\mid |N|$ positive, $d\ne1,3$, and two distinct primes $q_1,q_2$ of $B_d$ obtained from (4). At each, the good formal group gives $v_q(B_d)=v_q(B_N)-v_q(N/d)\ge P-v_q(N/d)$. The two contributions of the last term, weighted by $\log q$, add to at most $\log|N|$. At $q\ge5$ scaling from $E_*$ to $E$ preserves the denominator valuations. Consequently the fixed estimates $\widehat h(G)<0.29$ and $\widehat h(dG)\ge\tfrac12 h(X(dG))-\log(81)/6$ imply
$$
     0.29\,d^2>2P\log(2p-1)-\log|N|-\log(81)/6,\qquad
                  d^2>6P\log p.                                  \tag{6}
$$
Indeed $\log|N|<2\log p$, $\log(81)/6<\log p$ and $2P-3>1.74P$ for $p\ge41$.

By (5), $|N|>3$. It is odd, and (6) excludes $9\mid N$. Two prime factors other than $3$, counted with multiplicity, would make $|N|>6P\log p$, contrary to its upper bound. Thus $|N|$ is $r$ or $3r$ for a single prime $r$ to exponent one. Each reduction order at $q\mid v$ divides $N$ and cannot be $1$ or $3$, since $G$ and $3G$ are integral at $q\ge5$. This proves (2). In particular the integer $\gcd_{q\mid v}\#E(\mathbf F_q)$ has a divisor $r$ in the specified interval. The reduction-order condition (2) is stronger.

If (1) or the unit-endpoint test excludes each of the two halves and $F_C$ is cubic, the established independent individual descent classes give $4\mid h(F_C)$ at $v_2(S)\ge8$ and two independent rational two-Selmer classes on the matched target at $v_2(S)\ge9$. The same conclusions apply using (2) when a system has the indicated rank deficiency. The rank alternative uses the same $F_C$ in the [principal-series result](../results/R2111-original-two-isogeny-packets-over-the-true-cubic-field.md) and the [depth-zero cuspidal result](2026-12-07-the-norm-circle-at-a-pole-and-the-entire-cuspidal-two-neighbor-packet.md).

## The two orders on the fixed isogenous curve

Write $E':Y^2=X^3-12X$, let $H=(6,12)$, $T'=(0,0)$, and take the dual two-isogeny $\psi:E'\to E$. Its kernel is $\{O,T'\}$, and $\psi H=G$: the formulas are $X(\psi R)=Y(R)^2/(4X(R)^2)$ and $Y(\psi R)=Y(R)(1+12/X(R)^2)/8$. For the integral scaling of (3) put $E'_*:Y^2=X^3-972X$, and let $H_*=(54,324)$ be the corresponding point. The other fixed lift is $H+T'=(-2,4)$ in the unscaled coordinates.

For an actual half and its odd $N$, the two abscissas above $[N]G_*$ are the roots $2(A^2\pm C_0)/B^2$. The point $H_*$ is on the identity component of $E'_*(\mathbf R)$, the unbounded component with positive abscissas; the other lift is on the bounded component with negative abscissas. The component of $[N]H_*$ therefore selects the positive root over $\mathbf Q$, simultaneously at every pole. As $N$ is odd, the other root belongs to $[N](H_*+T')$. Using (4) gives the exact coordinates
$$
       X_*([N]H_*)=2\cdot3^{\,5-2t}x^2/y^2,\qquad
       X_*([N](H_*+T'))=-2\cdot3^{\,2t}y^2/x^2.                 \tag{7}
$$
Thus the reduced denominator square roots at these two fixed points are exactly $y,x$, respectively. In particular, for $v=b^{2P}$ the two nontrivial factors are themselves two relatively prime $P$th-power terms at the **same** index in the two fixed elliptic divisibility sequences.

At $q\mid x$, (7) shows that $[N]H$ reduces to the nonidentity kernel point $T'$: its abscissa has strictly positive valuation and the smooth reduction equation gives ordinate zero. At $q\mid y$ it reduces to $O$. In either case the order of $\psi H=G$ modulo $q$ divides $N$ and is odd. Consequently the partition of the endpoint in (4) is uniquely determined from reduction:
$$
 \begin{aligned}
 q\mid x &\quad\Longleftrightarrow\quad
    \operatorname{ord}_{E'(\mathbf F_q)}H=2\operatorname{ord}_{E(\mathbf F_q)}G,\\
 q\mid y &\quad\Longleftrightarrow\quad
    \operatorname{ord}_{E'(\mathbf F_q)}H=\operatorname{ord}_{E(\mathbf F_q)}G.
 \end{aligned}                                                     \tag{8}
$$
In particular a rational half requires both parities among the orders of $H$ at primes of the tested endpoint: the even order must occur at a prime with $(-2/q)=1$, and the odd order at one with $(6/q)=1$. Each assertion is independent of the size of the other endpoint and all contact primes.

For example, fix any finite Galois extension $K/\mathbf Q$, enlarging it to contain $\zeta_{24}$. There is positive density of rational primes completely split in $K$ at which $H$ has odd order. Indeed Perucca's Main Theorem 1 for the nontorsion point $H$ over $K$, with one prime $2$ and prescribed order valuation zero, gives positive density of prime ideals there. Degree-one primes account for that density, and complete splitting over $\mathbf Q$ preserves their reduction orders. The same statement for $H+T'$ supplies primes where $G$ has odd order and $H$ has order twice an odd integer. Take arbitrarily many distinct primes of the first set for both endpoints, or take arbitrarily many in the second set for both. All reduction orders of $G$ are odd, and the individual quadratic symbols in (1) are positive at every prime. Nevertheless (8) excludes both original halves. Full splitting prescriptions in any finite list of CM torsion, cyclotomic or radical fields may be incorporated in $K$. This concerns compatibility of the indicated local conditions; the rational nondivisibility follows independently of whether the resulting curve has exceptional image. [A. Perucca, *J. Number Theory* 129 (2009), 469–476, Main Theorem 1](https://arxiv.org/pdf/0712.2812).

For each fixed original prime $p>37$ one can take $u=a^{2p},v=b^{2p}$, where $a,b$ are disjoint products of such split primes, and arrange $v_2(S)\ge9$ with $F_C$ genuinely cubic. Impose complete splitting in $\mathbf Q(\zeta_{2^T})$ with $T\ge9$ and $3\nmid T$. To see that one may make $v_2(a-b)$ not divisible by three, it suffices to use the **odd-order** set for $H$. It contains a positive-density Chebotarev subset with the required conditions on $H$: a completely split degree-one prime of good odd reduction with odd order of $H$ furnishes some finite $2$-power torsion and division level certifying this. Specifically take $2^e$ killing the $2$-part of the reduced group, a fixed $2^e$-preimage of $H$ over the residue field, and one further torsion level sufficient to preserve $v_2(\#E'(\mathbf F_q))$ by the determinant. The corresponding Frobenius conjugacy class in the compositum with $K$ certifies odd order at every prime of that class. Its intersection with the $2$-power cyclotomic tower stabilizes. For arbitrarily large $T$ not divisible by three, two lifts of the same admitted residue class modulo $2^T$ to distinct classes modulo $2^{T+1}$ occur. Take equal numbers of primes in $a,b$, all in one lift except one in the other lift on the $b$ side. Then $v_2(a-b)=T$, $v_2(S)=T+2$, and the $2$-valuation of $(u+v)/(u-v)$ equals $-T$, proving that $F_C$ is cubic. At every pole the reduced denominator has valuation $4p$. The two ordinary unramified classes and the matched two-Selmer conclusion above thus apply to these actual parameters at the first prime.
