# Simultaneous signs at the compulsory small contacts of a rational half

Let $u=a_0^2,v=b_0^2$ be distinct coprime positive squares prime to $6$. Put $S=u^2-v^2$, $D=u^2+v^2$ and $C:y^2=x^3-3S^2x+2DS^2$. Suppose the non-CM negative-square invariant $J=-432(S/(uv))^2$ has a first exceptional prime $p>37$ in the nonsplit Cartan normalizer. Its Cartan and two-division sign fields are both $\mathbf Q(\sqrt{-3})$ and $p\equiv2\bmod3$. Consider its actual points $P_-=(-S,2uS)$ and $P_+=(S,2vS)$.

A rational half of either point requires a **single** sign $\epsilon\in\{1,-1\}$ such that
$$
 a_0\equiv\epsilon b_0\pmod {21\,296\,275},
 \qquad 21\,296\,275=25\cdot7\cdot11\cdot13\cdot23\cdot37.             \tag{1}
$$
For $u=a^{2P}$, $v=b^{2P}$, $P=p^h$, (1) holds for $a,b$ themselves with the same sign. This comparison includes contacts at which the actual valuation is a multiple of three. Within each of $\{5,13,37\}$ and $\{7,11,23\}$ the same simple or triple branch occurs. In particular $v_5(S)\ge2$, with $v_5(S)\ge6$ on the triple branch. In the marked family, failure of (1) gives two independent rational two-descent classes, and hence $4\mid h(\mathbf Q\sqrt[3]{(u+v)/(u-v)})$ when this field is cubic and $v_2(S)\ge8$. In the matched case both classes enter the original positive rational two-Selmer group when $v_2(S)\ge9$, by the [individual-class descent](2026-12-07-the-two-individual-descent-classes-in-the-matched-pure-cubic-field.md) and the explicit half calculation below.

There is a separate test using a pole of reduction order divisible by the designated $p$. Suppose an even principal-series or an either-parity cuspidal system in the [prime-index theorem](2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md) lacks its specified augmentation rank over the original cubic. For $148$ of the $192$ invertible classes modulo $1560$ with $p\equiv2\bmod3$, the half of $P_-$ is impossible as soon as **one** prime $q\mid v$ has $p\mid\operatorname{ord}_{E(\mathbf F_q)}G$, where $E:Y^2=X^3+3X$, $G=(1,2)$. Use $q\mid u$ for $P_+$. This includes all $p\equiv5,11\bmod24$, imposes no elliptic Wieferich condition at $p$, and permits arbitrary other pole and contact support. The exact class predicate is given below.

## The rational point on the fixed parameter curve

The [odd index and global generator](2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) give one point $Q=mG+\tau$ of $E(\mathbf Q)$, with $\tau=O$ or $T=(0,0)$ and $N=2m+1$. Fix the global sign of its ordinate so that $f(Q)=b_0/a_0$ on testing $P_-$; interchange $a_0,b_0$ for $P_+$. The function $t=(f-1)/(f+1)$ [has the expression and divisor](2026-12-08-the-size-of-two-original-endpoints-with-a-rational-half.md)
$$
 t(Q)=\frac{1-X(Q+G)}{X(Q)-1},\qquad
 \operatorname{div}t=3(O)+(-2G)-3(-G)-(G).                          \tag{2}
$$
These identities hold on the good reduction at every $q\ge5$. The addition map and $X$ are defined on the smooth group, and $O,-2G,-G,G$ remain distinct since $2G$ and $3G$ are finite there and $G$ is not two-torsion. The reduction of (2) has exactly the displayed zeros and poles. At $q\mid u-v$ a positive sign $f(Q)=1\bmod q$ therefore places $\bar Q$ at $O,-2G$, and a negative sign at $-G,G$. At $q\mid u+v$, necessarily $q\equiv1\bmod4$ and $f(Q)^2=-1\bmod q$. The earlier [Gaussian contact calculation](2026-12-08-the-order-of-a-fixed-rational-point-on-both-original-contact-factors.md) gives $[N]G=\pm[i]G$ or $\pm[3i]G$, where $i^2=-1$ in the residue field, as well as the actual possible abscissas $X(Q)=\pm i,\,4\pm3i$.

The [rational three-kernel source](2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md) gives $7\cdot13\cdot37\mid S$. For the outside-Cartan primes $5,11,17,23$, the Tate condition excludes a pole; if $r=u/v$ there and $r^2\ne1$, the original equation has good reduction with trace zero. Indeed its trace is divisible by $p$ and has absolute value at most $2\sqrt q<p$. The fixed sums for the model $y^2=x^3-3(r^2-1)^2 x+2(r^2+1)(r^2-1)^2$ leave only $r=\pm1$ in these four fields, so all four primes divide $S$. The [separate-factor calculation](2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md) gives the first three sums. All four are reproduced below.

At $7$ the sum $u+v$ cannot vanish, since $-1$ is not a square. Equation (2) gives $\bar Q\in\langle G\rangle$. Here $G$ has order four and $2G=(2,0)\ne T$. It follows that $\tau=O$ **over $\mathbf Q$**. In particular the index $m$ at every subsequent place is for $Q=mG$. More generally, at every $q\mid u-v$ where the order of $G$ is even, one now has $f(Q)\equiv(-1)^m\bmod q$.

Here is the complete residue calculation. Write $d_q=\operatorname{ord}_{E(\mathbf F_q)}G$. The column headed $u-v$ lists the possible $m\bmod d_q$ using the representatives $0,-2$ for a positive sign and $-1,1$ for a negative one. The last column lists any additional $m$ from $q\mid u+v$.

| $q$ | $d_q$ | $u-v$ | $u+v$ |
|---|---:|---|---|
|5|5|$0,-2,-1,1$|none|
|7|4|$0,-2,-1,1$|none|
|11|6|$0,-2,-1,1$|none|
|13|10|$0,-2,-1,1$|none|
|17|13|$0,-2,-1,1$|$2,5,7,10$|
|23|12|$0,-2,-1,1$|none|
|37|10|$0,-2,-1,1$|none|

At $13$ the abscissas in $\langle G\rangle$ are $\infty,0,1,3,10,12$, disjoint from the four candidates $5,8,2,6$ for the sum. At $37$, $5G=(16,0)$ while $[i](5G)=(-16,0)$ is a different point of order two. For odd $N$ neither Gaussian contact equality can hold. This works where $3\mid v_{37}(S)$, and the integer order $10$ itself divides one of $N^2+1,N^2+9$ in suitable classes. The two-torsion position gives the stronger test. At $5$ the additional class $m=2$ has $Q+G=-Q$ and $X(Q)=4$, hence $t=-1$ and $f=0$. At $17$ the four additional values of $f$ are $4,4,-4,-4$ in the listed order.

The five even orders away from $17$ make the sign $(-1)^m$ at $7,11,13,23,37$. At $5$ its order divides the order ten at $13$, and the four representatives $0,-2,-1,1$ from the latter place remain distinct modulo five. The sign therefore agrees at $5$ as well. Within the first group $C_1=\{5,13,37\}$ the largest order is ten, and within $C_2=\{7,11,23\}$ it is twelve. Every order in the relevant group divides that largest order, and all four integers $0,-2,-1,1$ remain distinct modulo each individual order. Hence there is one integer $j_C$ among the four representatives for an entire group. Set $e_C=3$ for $j_C=0,-1$ and $e_C=1$ for $j_C=-2,1$. With $B_n$ the positive square root of the reduced denominator of $X(nG)$, equation (2) and the formal group give
$
 v_q(a_0-\epsilon b_0)
   =e_C\left(v_q(B_{d_q})+v_q\left(\frac{m-j_C}{d_q}\right)\right),
 \qquad q\in C.                                                     \tag{4}
$
Indeed translation by $-j_C G$ sends $Q$ into the kernel of reduction; the local expansion of $t$ or $1/t$ has unit leading coefficient and exact order $e_C$. The formal parameter of $d_qG$ has valuation $v_q(B_{d_q})$. On the good formal group at these odd primes the logarithm preserves valuation. Its multiplication by $(m-j_C)/d_q$ gives (4). Equality $m=j_C$ would give $a_0/b_0=\pm1$ in $\mathbf Q$, excluded here. Doubling and addition on $E$ give $X(5G)=169/225625$, so $B_5=475=25\cdot19$. The six starting valuations in the order $5,7,11,13,23,37$ are $2,1,1,1,1,1$ as checked below. This proves (1), including its modulus $25$. Raising to $P$ is bijective on the unit groups for these prime powers because $p>37$; the same sign therefore descends to $a,b$. In particular either an incompatible pair of signs or the single condition $v_5(S)=1$ excludes both rational halves.

## The residue classes of the designated prime

Suppose $p$ divides $d_q$ at a pole of the endpoint tested. Reduction of the actual half gives $d_q\mid N$. Under the stated missing-rank hypothesis the prime-index theorem gives $|N|=r$ or $3r$ with $r>3$ prime, whence $|N|=p$ or $3p$. The residue calculation gives
$$
 \begin{array}{c|c}
 \text{modulus}&N\text{ belongs to}\\ \hline
 24&\{\pm1,\pm3\}\\
 20&\{\pm1,\pm3\}\\
 26&\{\pm1,\pm3,\pm5,\pm11\}.
 \end{array}                                                       \tag{3}
$$
Conversely these three sets give exactly the table restrictions on $N$, since the other $d_q$ divide $12$ or $10$. Reject a class of $p$ if neither $p$ nor $3p$ meets (3). The numbers of rejected classes among the $48$ possibilities above each of $p=5,11,17,23\bmod24$ are respectively $48,48,32,20$. These are counts of invertible residue classes, independent of any unproved assertion on the order of $G$ at primes. When both endpoints carry a marked pole, a missing rank in these classes excludes both halves. When $p\equiv11\bmod12$ and the supersingular-order criterion of the [division-polynomial unit calculation](2026-12-08-a-division-polynomial-unit-at-the-designated-prime-of-an-original-rational-half.md) holds, that calculation gives $N=-ps$ with $s=\pm1,\pm3$ directly. Thus the same rejected classes need no marked pole under that extra order criterion.

The following standard-library Python checks the finite fields and class count. The variable in the final sum runs over residue classes modulo a fixed integer.

```python
from math import gcd

def add(P, R, q):
    if P is None or R is None:
        return R if P is None else P
    x, y = P
    z, w = R
    if x == z and (y + w) % q == 0:
        return None
    if x == z:
        slope = (3*x*x + 3) * pow(2*y, -1, q) % q
    else:
        slope = (w-y) * pow(z-x, -1, q) % q
    j = (slope*slope - x-z) % q
    return j, (slope*(x-j)-y) % q

for q in (5, 11, 17, 23):
    squares = {x*x % q for x in range(q)}
    possible = []
    for r in range(1, q):
        s, d = r*r-1, r*r+1
        rhs = [(x**3 - 3*s*s*x + 2*d*s*s) % q for x in range(q)]
        if s % q == 0 or sum(0 if y == 0 else
                              (1 if y in squares else -1) for y in rhs) == 0:
            possible.append(r)
    assert possible == [1, q-1]

orders, extra = [], []
for q in (5, 7, 11, 13, 17, 23, 37):
    pts, P, G = [], None, (1, 2)
    while not pts or P is not None:
        pts.append(P)
        P = add(P, G, q)
    d = len(pts)
    orders.append(d)
    sums = []
    for m, P in enumerate(pts):
        if m in {0, 1, d-1, d-2}:
            continue
        R = add(P, G, q)
        t = (1-R[0]) * pow(P[0]-1, -1, q) % q
        if t == 1:
            continue
        f = (1+t)*pow(1-t, -1, q) % q
        if (f*f+1) % q == 0:
            sums.append((m,f))
    extra.append(sums)
assert orders == [5,4,6,10,13,12,10]
assert extra == [[],[],[],[],[(2,4),(5,4),(7,13),(10,13)],[],[]]

from fractions import Fraction
from math import isqrt

Q, G = None, (Fraction(1),Fraction(2))
B = {}
for n in range(1,14):
    if Q is None:
        Q = G
    else:
        x,y = Q
        slope = (3*x*x+3)/(2*y) if Q == G else (y-2)/(x-1)
        z = slope*slope-x-1
        Q = z,slope*(x-z)-y
    B[n] = isqrt(Q[0].denominator)
    assert B[n]**2 == Q[0].denominator
def val(x,q):
    v = 0
    while x % q == 0:
        x //= q
        v += 1
    return v
assert [val(B[d],q) for d,q in zip(orders,(5,7,11,13,17,23,37))] == [2,1,1,1,1,1,1]
assert 25*7*11*13*23*37 == 21296275

def admissible(n):
    return all(any((n-s) % m == 0 or (n+s) % m == 0 for s in allowed)
               for m, allowed in [(24,(1,3)), (20,(1,3)), (26,(1,3,5,11))])

residues = [t for t in range(1560) if gcd(t,1560)==1 and t % 3 == 2]
assert len(residues) == 192
assert [sum(not admissible(t) and not admissible(3*t)
            for t in residues if t % 24 == j)
        for j in (5,11,17,23)] == [48,48,32,20]

```

## Residue choices at actual endpoint primes

For a fixed $p>37$ with $p\equiv2\bmod3$ one can realize the discrepancy in (1) with each compulsory prime on $u-v$. For example, impose $a/b=1\bmod13$ and $a/b=-1\bmod37$; at $5,7,11,17,23$ take the positive sign. Lift the chosen congruences at $13,37$ to give exactly valuation three at each in $a^P-\epsilon_q b^P$, with its chosen local sign $\epsilon_q$. The derivative is a unit since $p>37$. Thus both of these contacts are inactive in the test using only valuations prime to three. The compulsory supports and their individual signs at either place remain permitted by the order-$10$ group viewed separately.

Another choice keeps the same positive sign at all six places while prescribing $a/b=1+5\bmod25$. Since $p>37$, this gives $v_5(S)=1$ and already excludes both halves by (4). The same independent choices of endpoint primes realize this variant.

Take each of $a,b$ to be a product of two distinct primes avoiding all the other bases and markings. At every prime factor prescribe complete splitting in the fixed Gaussian and Eisenstein CM $p$-torsion, $\mathbf Q(\zeta_{24p})$, and $\mathbf Q(\zeta_p,\sqrt[p]{432})$. One can also meet both of the necessary pole types from the prime-index theorem on each endpoint. In its notation choose one prime with odd order for $H=(6,12)$ on $Y^2=X^3-12X$, the other with odd order for $H+(0,0)$. The prescribed finite Frobenius classes can be taken in fields ramified only at $2,3,p$: as in the prime-index theorem the odd-order conditions are unions of finite open conditions on $2$-division and Kummer fields of the fixed good-away-from-six curve. Positive density of each condition over the initial splitting field supplies a finite subcondition of that type. To prescribe the indicated residues of $a/b$ use the cyclotomic factors at the seven test primes; they are jointly disjoint from this finite Galois field, since those primes are unramified in the field and their inertia groups generate the entire product of the cyclotomic groups. Choose the other endpoint prime residues freely to obtain the desired products. All base primes can be taken arbitrarily large.

One can impose high dyadic depth by taking the same two initial Frobenius classes on the two sides, then prescribing $v_2(a-b)=T$ beyond the stabilization of the intersection with the $2$-power cyclotomic tower. This gives $v_2(S)=T+2$ and $v_2((u+v)/(u-v))=-T$; take $T\ge7$ with $3\nmid T$ for a genuine cubic. On this family the two rational halves are excluded by the incompatible compulsory signs. With $P=p$ the pole exponents of the reduced $J$ are exactly $4p$, so any original exceptional prime above $37$ would have to be this $p$. The arithmetic nondivisibility and its class group consequences hold on the curves themselves: the fixed finite-field proof applies because we have imposed the required contact data directly.

For the rank alternative one may instead prescribe matching positive signs at all the compulsory places, with simple branches allowed. For each endpoint require in addition that one of its primes, split in $E[p]$, have nonzero Frobenius translation on $[p]^{-1}G$. The [fixed-point Kummer construction](2026-12-08-the-order-of-a-fixed-rational-point-on-both-original-contact-factors.md) gives the full translation module over the two CM $p$ fields and preserves it after adjoining $\sqrt[p]{432}$. Further division and Kummer fields for the two fixed points at $2$ have $2$-power degree here: their curve already has two-division field inside $\mathbf Q(\zeta_{24})$. The intersection over the common base with the $p$-translation extension is trivial. Thus one can combine the nonzero translation, the two pole types and the desired independent residues at the compulsory contacts. Such a prime has $p\mid d_q$ since its reduction of $G$ is not $p$-divisible. This exhibits the pole-order hypothesis for variable endpoints in each rejected class of (3). It does not presume that an exceptional curve actually occurs in the constructed families.

## The exact depths at two and three

The following local calculations apply already to unequal coprime positive square endpoints prime to six whenever a rational half exists. Put $w=v_2(S)$ and $s_3=v_3(S)$. For any positive odd integer $n>3$, define $n^\sharp$ to be the unique one of $n,-n$ congruent to $1\bmod4$, and put
$$
      W(n)=3v_2(n^\sharp-1)+v_2(n^\sharp+3).
$$
For the actual odd index $N$ above one has
$$
 \begin{split}
 w&=W(|N|),\qquad
 a_0\equiv(-1)^m b_0\pmod {2^{w-2}},\\
 s_3&=
 \begin{cases}
  3v_3(N-1),& N=1\bmod3,\\
  3v_3(N+1),& N=-1\bmod3,\\
  |v_3(N+3)-v_3(N-3)|,&3\mid N .
 \end{cases}                                                     \tag{5}
 \end{split}
$$
In particular $9\nmid N$ without any rank hypothesis. The previously identified four degenerate indices $N=\pm1,\pm3$ give no half of unequal positive endpoints prime to six.

At three the displayed equation of $E$ is minimal, with reduction $Y^2=X^3$. The point $G$ has nonsingular reduction and the rational two-torsion point $T$ has singular reduction. If $\tau=T$ then both $Q$ and $Q+G$ reduce to the singular point, since the points with nonsingular reduction form the subgroup $E_0(\mathbf Q_3)$. Their abscissas vanish modulo three. Thus (2) gives $t\equiv-1\bmod3$ and $f=(1+t)/(1-t)\equiv0\bmod3$, contradicting that both endpoints are three-adic units. This proves $\tau=O$ already over $\mathbf Q$ for all the stated endpoints.

In the smooth locus at three $G$ has order three on the special fibre, and the reduced denominator of $X(3G)=121/9$ gives exact formal depth one. Consequently the formal parameter of $kG$ for $3\mid k$ has valuation $v_3(k)$, by the formal logarithm at three. Translation by $G$ or $-G$ makes $X-1$ a local parameter with unit leading coefficient there, since $2Y(G)=4$. If $m=0\bmod3$, (2) now gives $v_3t=3v_3(m)$. Replacing $m$ by $-1-m$ interchanges $t$ with $1/t$, giving the case $m=-1\bmod3$. For $m=1\bmod3$, $Q$ is in the disk of $G$, and $Q+G$ is in the disk of $-G$. The denominator of (2) has valuation $v_3(m-1)$ and its numerator has valuation $v_3(m+2)$. This proves (5) because exactly one of $a_0-b_0$ and $a_0+b_0$ is divisible by three, while $a_0^2+b_0^2$ is a three-adic unit. If $9\mid N$, both $N+3$ and $N-3$ have valuation one, which would give $s_3=0$.

At two let $\psi_k$ be the usual division polynomial at $G$ in the given short equation, with $\psi_1=1$ and $\psi_{-k}=-\psi_k$. The multiplication formula for abscissas gives an identity over $\mathbf Q$:
$$
               t(mG)=-\frac{\psi_{m+2}\psi_m^3}
                                {\psi_{m-1}\psi_{m+1}^3}.
$$
For odd $k$, $v_2(\psi_k)=(k^2-1)/4$ by the [normalized division-polynomial calculation](2026-12-08-a-division-polynomial-unit-at-the-designated-prime-of-an-original-rational-half.md). Here $2G$ has $X=1/4$ and formal depth one. Doubling a parameter of positive depth raises its valuation by one, since the formal doubling series has leading term $2z$ and its quadratic coefficient vanishes for this short equation. Odd multiplication preserves depth. Thus for even $k$, $v_2(Y(kG))=-3v_2(k)$. For odd $k$, $kG$ is $G$ translated by a formal point; either by the addition formula or reduction on the minimal regular model, its abscissa is an odd two-adic unit. Then $v_2(Y(kG))=1$ from $Y^2=X(X^2+3)$. The composition identity $\psi_{2k}=\psi_k^4\,2Y(kG)$ gives
$$
                v_2(\psi_k)=k^2/4+v_2(k)\quad (2\mid k)
$$
by induction on $v_2(k)$. In the quotient for $t$ all quadratic terms cancel. For even $m$ this gives $v_2 t=1+3v_2(m)+v_2(m+2)>0$. For odd $m$ use the reciprocal with $-1-m$. Writing $l=m$ for even $m$ and $l=-1-m$ otherwise, one has $w=3+|v_2(t)|=4+3v_2(l)+v_2(l+2)$. This is $W(|N|)$ and gives the stated sign modulo $2^{w-2}$. In particular $w\ge9$. Some small-depth nondivisibility cases also follow directly from the earlier individual dyadic descent; (5) specifies exact depths and determines the common sign.

In the exceptional setting of (1), the common representative $j_{C_2}$ for $7,11,23$ determines whether $3\mid N$. On their shared triple branch $j_{C_2}=0,-1$, one has $3\nmid N$, $4\mid l$, $w=5+3v_2(l)$ and $3\mid s_3$. On their shared simple branch $j_{C_2}=-2,1$ one has $3\parallel N$. If $w\not\equiv2\bmod3$ or $3\nmid s_3$, only the latter branch is possible. All six compulsory sign primes in (1) have sign $(-1)^m$, as does the dyadic congruence. Thus their common modulus can be multiplied by $2^{w-2}$, in particular by $128$.

For the marked-pole rank alternative assume $p\mid d_q$ on the tested side and one of the systems in (3) lacks its prescribed rank. Set $e=v_3(p+1)$. Since $|N|=p$ or $3p$ and $p=-1\bmod3$, formula (5) gives the two simultaneous alternatives
$$
      (w,s_3)=\bigl(W(p),3e\bigr)
            \quad\hbox{or}\quad
      (w,s_3)=\bigl(W(3p),e\bigr).                                \tag{6}
$$
The first pair belongs only to $|N|=p$, the second only to $|N|=3p$. Consequently the specific respective $N$ must pass (3); testing (3) on the other index does not suffice. The supersingular unit-order criterion giving $|N|=p$ or $3p$ yields the same alternatives without the pole marking. This test applies in every allowed residue class of $p$. With marked poles on both sides, if (6) fails then either every specified augmentation rank occurs or both indicated classes are nontrivial and independent. The fixed class-field and matched Selmer consequences above apply with their stated hypotheses.

For every fixed designated $p$ one can enforce the failure $s_3>3e$ in the marked-pole construction while all six compulsory signs agree and the mod-$25$ condition holds. Prescribe the same finite Frobenius classes for the two types of endpoint primes in $a$ and in $b$. After fixing the dyadic depth as above, the finite marking field intersects the $3$-power cyclotomic tower in a fixed finite layer. Above it, the identical classes admit independent lifts to any higher $3$-power layer. Choosing the same lifts in each product except at a single factor gives $v_3(a-b)=T_3>3e$ arbitrarily large. Then $s_3=v_3(a^{4P}-b^{4P})=T_3$, because $3\nmid4P$. This realizes the local obstruction under the prior pole prescriptions and does not require a hypothesis on the elliptic order at the original $p$.

## A quadratic character of the original power roots

Retain the actual first-prime assumptions, with $u=a^{2P}$ and $v=b^{2P}$, $P=p^h$. Write $\chi_M=\chi_{-3}$ and $\chi_{12}=\chi_{-4}\chi_M$, and $d_p=\operatorname{ord}_{E(\mathbf F_p)}G$. If either original point is twice a rational point, then
$$
                 \gcd(d_p,10)>1\quad\Longrightarrow\quad
                 \chi_{12}(ab)=+1.                                 \tag{7}
$$
This condition uses the positive power roots $a,b$. The quadratic character of $uv$ itself is trivial for square endpoints. Formula (7) holds independently of the rank of any modular system and of the orders at denominator primes.

Indeed at each prime $q\mid ab$ the actual first-layer Tate condition gives $q\equiv\chi_M(q)\bmod p$. Such a prime differs from $p$. Multiplication with the true exponents gives
$$
        f(Q)=b^P/a^P\equiv\chi_M(ab)\pmod p,\qquad
        f(Q)\equiv\chi_M(ab)\pmod3.                                \tag{8}
$$
The reciprocal ratio on testing the other point has exactly the same signs. In particular $p\mid u-v$; these two congruences use only the original mod-$p$ Tate condition. If $d_p$ is even, the four points of (2) give $f(Q)\equiv(-1)^m\bmod p$. At two, (5) gives $(-1)^m=\chi_{-4}(ab)$ because $w\ge9$ and $P$ is odd. If $5\mid d_p$, the integer representative from the contact at $p$ coincides modulo five with the representative at $5$, since both describe $m$. The four choices are distinct modulo five and the latter contact already has sign $(-1)^m$. This proves (7). If $13\mid d_p$, then $d_{17}=13$ gives the same fixed representative at $17$; the four additional sum-contact indices in the table are disjoint from the four difference-contact indices. Hence necessarily $17\mid u-v$ and $a/b\equiv\chi_M(ab)\bmod17$. Descent from $a^P/b^P$ uses $\gcd(P,16)=1$. More generally, if $\chi_{12}(ab)=-1$, then any remaining half requires the simple branch throughout $C_2=\{7,11,23\}$ and $3\parallel N$. On the triple branch, $j_{C_2}=0$ gives positive $v_3(t)$ and even $m$, while $j_{C_2}=-1$ gives negative $v_3(t)$ and odd $m$. Both would identify the sign at three with $(-1)^m$, contradicting (8). For odd $d_p$ divisible by three the contact at $p$ must also be simple in this case: $m=1\bmod3$ precludes $m=0,-1\bmod d_p$.

Here is a family that passes the two separate pole-order tests in the prime-index theorem on the nontrivial endpoint. Fix $p>37$ with $p=2\bmod3$ and $d_p$ even. The same construction applies when $13\mid d_p$ by imposing the positive sign at $17$. Take $a=1$ and $b=q_1q_2q_3$ with three distinct primes such that
$$
 q_1=17\bmod24,\qquad q_2=q_3=5\bmod24,\qquad
 q_i=-1\bmod p.
$$
Each is inert in $M$ and split in $\mathbf Q(i)$. On the fixed parameter curve $E$ only one nonidentity two-torsion point is rational modulo any of these primes, since $-3$ is nonsquare. Its rational two-Sylow is cyclic. The endomorphism $[i]$ is defined over the residue field and squares to negation. A cyclic group of order divisible by four admits no such action, so this two-Sylow has order two. The two preimages of $G$ under the dual two-isogeny are $H=(6,12)$ and $H+T'=(-2,4)$ on $E':Y^2=X^3-12X$. Exactly one of $6,-2$ is a square, since their product is $-12$. By the ordinary two-isogeny descent criterion exactly one of these two points is in the image of $E(\mathbf F_q)$ under the forward isogeny. Consequently $G$ is twice a point of $E(\mathbf F_q)$ and has odd order at all three primes. At a $17\bmod24$ prime, $6$ is nonsquare, so $H$ itself is not in the image of the forward isogeny and cannot have odd order. Its order is twice the odd order of $G$. At a $5\bmod24$ prime it is $-2$ that is nonsquare; hence $H+T'$ has even order, and $H$ has odd order, since the two-primary part of $H$ lies in the order-two kernel of the dual isogeny and $H+T'$ has nonzero two-primary part. This proves the two required types on one endpoint. The residue of $432$ is automatically a $p$th power at these inert poles, since $p\nmid q_i-1$.

Yet $\chi_{-4}(b)=+1$ and $\chi_M(b)=-1$, so (7) excludes the half tested on $v$ if $\gcd(d_p,10)>1$. When $13\mid d_p$, the independent positive residue at $17$ likewise contradicts the forced sign there. The unit endpoint excludes the switched half by the prime-index source. The classes on the true cubic field follow as above. The endpoint primes vary in ordinary arithmetic progressions: for example one can make $b=+1$ modulo $25\cdot7\cdot11\cdot13\cdot17\cdot23\cdot37$ and prescribe $v_2(b-1)=T$, $v_3(b+1)=L$ independently with $T\ge7$, $L\ge1$. The fixed residues have product $1\bmod8$ and $-1\bmod3$, so these prescriptions lift by the Chinese remainder theorem and Dirichlet's theorem, avoiding repeated or designated primes. One may take $3\nmid T$ to ensure the cubic field is genuinely cubic. They realize the same permissible positive sign at every compulsory finite contact in (1) and at two, before the comparison with the designated prime. For $P=p$ the denominator prime valuations are exactly $4p$ and $p$ is the sole possible exceptional prime above $37$. The requisite local reductions and the exclusion of rational halves on these curves hold without an assertion that $p$ is exceptional: $p\mid u-v$ with the negative square-root sign is imposed by the congruences on $q_i$.

One can also let both endpoints grow, keeping both pole-order types on each endpoint. Choose $a$ as a product of two further distinct primes split in $\mathbf Q(\zeta_{24p},\sqrt[p]{432})$ and the old Eisenstein and Gaussian CM $p$ fields, one with odd order for $H$ and one with odd order for $H+T'$, as in the preceding construction. The two conditions give the required complementary types. Choose the three inert primes in $b$ afterwards, imposing the congruences on $b/a$ by the same Chinese remainder argument. For the prescribed case $13\mid d_p$ keep $b/a=+1\bmod17$. The equality $\chi_M(ab)=-1$ is unchanged. At an inert pole of $v$ here $(3/q)=-1$, so the original component test also detects the class of $P_+$ directly. The primes in both endpoints can be arbitrarily large. Additional pairs of distinct primes split in all the fixed fields may be inserted before choosing the last three residue classes. This permits unbounded support on both sides while keeping the same designated prime.

There are infinitely many possible designated primes in (7), with positive density in all primes. To see this directly, the compulsory auxiliary prime $11$ already gives $d_{11}=6$ and $\#E(\mathbf F_{11})=12$. In a sufficiently high fixed $2$-power division and Kummer field of $G$ and $E$, the Frobenius conjugacy class of $11$ certifies the same valuation of $\#E(\mathbf F_p)$ (via $\det(1-\mathrm{Frob})$ modulo eight), and the same divisibility of $G$ by four in $E(\mathbf F_p)$ (via its four-preimages). At $11$, $G$ has nontrivial two-primary component and is not four-divisible. At any such Frobenius class a point of odd order would be four-divisible, so $d_p$ is even. Adjoin $\mathbf Q(\zeta_{24})$ to prescribe $p=11\bmod24$. The extension is unramified at $11$, and Chebotarev gives the assertion using only this fixed auxiliary reduction.

At $p=11\bmod24$ the condition $2\mid d_p$ has the single quadratic-residue description
$$
              \left(\frac{-1+\sqrt{-2}}p\right)=-1.                \tag{9}
$$
Here $E$ is supersingular of trace zero (also immediate by pairing $X$ with $-X$), so its rational two-Sylow is cyclic of order four. Of the two lifts $H,H+T'$ only $H+T'$ is in the image of the forward isogeny, as $6$ is nonsquare and $-2$ square. Its abscissa is $-2$, and the formula $X\longmapsto X+3/X$ gives precisely the abscissas of the two halves of $G$ as $-1\pm\sqrt{-2}$. Their product is $3$, a square. For any of these two points, having square abscissa is equivalent to lying in the dual-isogeny image, which equals $2E(\mathbf F_p)$: both subgroups have index two since $E$ has only one rational point of order two. Thus $G$ is four-divisible precisely when the symbol in (9) is positive, and in a cyclic two-Sylow of order four this is equivalent to $d_p$ odd. The choice of square root does not affect (9). For $p=23\bmod24$ the lift is instead $H$, giving abscissas $3\pm\sqrt6$. A negative symbol again suffices for $d_p$ even; the two-Sylow can now have order greater than four. When $p=1\bmod4$ and $p=2\bmod3$, the cyclic two-Sylow argument above gives $d_p$ odd.

The condition $13\mid d_p$ holds on a separate positive-density set with $p=17\bmod24$. The compulsory calculation gives $\operatorname{ord}G=13$ over $\mathbf F_{17}$; Lagrange's theorem and Hasse's bound, or direct point counting, give $\#E(\mathbf F_{17})=26$. Thus $G$ is not thirteen-divisible in that finite group. The Frobenius class at $17$ in the fixed field of its thirteen-preimages and $E[13]$, together with $\mathbf Q(\zeta_{24})$, preserves that failure of divisibility and therefore forces $13\mid d_p$. It is unramified at $17$. Both positive-density statements use previously compulsory auxiliary reductions of the fixed curve. They give tests for specified families. The comparison (7) alone leaves the case $\chi_{12}(ab)=+1$ open.
