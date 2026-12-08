# R2117 supplement: compulsory contact signs and the same original rational-half index

**Status: proved, with the rank and local hypotheses explicitly retained below.** The tests act on the original two rational points. Failure excludes their rational halves and gives the already defined ordinary-class or matched-Selmer conclusions only with their stated hypotheses. It does not by itself exclude every exceptional elliptic curve. The original designated prime is not scanned. All finite calculations use the seven compulsory fixed primes or residue classes modulo the fixed integer 1560.


Let $u=a_0^2,v=b_0^2$ be distinct coprime positive squares prime to $6$. Put $S=u^2-v^2$, $D=u^2+v^2$ and $C:y^2=x^3-3S^2x+2DS^2$. Suppose the non-CM negative-square invariant $J=-432(S/(uv))^2$ has a first exceptional prime $p>37$ in the nonsplit Cartan normalizer. Assume also that its actual Cartan quotient field is $\mathbf Q(\sqrt{-3})$. The two-division sign field is then the same field, and $p\equiv2\bmod3$. Consider its actual points $P_-=(-S,2uS)$ and $P_+=(S,2vS)$.

A rational half of either point requires a **single** sign $\epsilon\in\{1,-1\}$ such that
$$
 a_0\equiv\epsilon b_0\pmod {21\,296\,275},
 \qquad 21\,296\,275=25\cdot7\cdot11\cdot13\cdot23\cdot37.             \tag{1}
$$
For $u=a^{2P}$, $v=b^{2P}$, $P=p^h$, (1) holds for $a,b$ themselves with the same sign. This comparison includes contacts at which the actual valuation is a multiple of three. Within each of $\{5,13,37\}$ and $\{7,11,23\}$ the same simple or triple branch occurs. In particular $v_5(S)\ge2$, with $v_5(S)\ge6$ on the triple branch. In the marked family, failure of (1) gives two independent rational two-descent classes, and hence $4\mid h(\mathbf Q\sqrt[3]{(u+v)/(u-v)})$ when this field is cubic and $v_2(S)\ge8$. In the matched case both classes enter the original positive rational two-Selmer group when $v_2(S)\ge9$, by the [individual-class descent](../notes/2026-12-07-the-two-individual-descent-classes-in-the-matched-pure-cubic-field.md) and the explicit half calculation below.

There is a separate test using a pole of reduction order divisible by the designated $p$. Suppose an even principal-series or an either-parity cuspidal system in the [prime-index theorem](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md) lacks its specified augmentation rank over the original cubic. For $148$ of the $192$ invertible classes modulo $1560$ with $p\equiv2\bmod3$, the half of $P_-$ is impossible as soon as **one** prime $q\mid v$ has $p\mid\operatorname{ord}_{E(\mathbf F_q)}G$, where $E:Y^2=X^3+3X$, $G=(1,2)$. Use $q\mid u$ for $P_+$. This includes all $p\equiv5,11\bmod24$, imposes no elliptic Wieferich condition at $p$, and permits arbitrary other pole and contact support. The exact class predicate is given below.

## The rational point on the fixed parameter curve

The [odd index and global generator](../notes/2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) give one point $Q=mG+\tau$ of $E(\mathbf Q)$, with $\tau=O$ or $T=(0,0)$ and $N=2m+1$. Fix the global sign of its ordinate so that $f(Q)=b_0/a_0$ on testing $P_-$; interchange $a_0,b_0$ for $P_+$. The function $t=(f-1)/(f+1)$ [has the expression and divisor](../notes/2026-12-08-the-size-of-two-original-endpoints-with-a-rational-half.md)
$$
 t(Q)=\frac{1-X(Q+G)}{X(Q)-1},\qquad
 \operatorname{div}t=3(O)+(-2G)-3(-G)-(G).                          \tag{2}
$$
These identities hold on the good reduction at every $q\ge5$. The addition map and $X$ are defined on the smooth group, and $O,-2G,-G,G$ remain distinct since $2G$ and $3G$ are finite there and $G$ is not two-torsion. The reduction of (2) has exactly the displayed zeros and poles. At $q\mid u-v$ a positive sign $f(Q)=1\bmod q$ therefore places $\bar Q$ at $O,-2G$, and a negative sign at $-G,G$. At $q\mid u+v$, necessarily $q\equiv1\bmod4$ and $f(Q)^2=-1\bmod q$. The earlier [Gaussian contact calculation](../notes/2026-12-08-the-order-of-a-fixed-rational-point-on-both-original-contact-factors.md) gives $[N]G=\pm[i]G$ or $\pm[3i]G$, where $i^2=-1$ in the residue field, as well as the actual possible abscissas $X(Q)=\pm i,\,4\pm3i$.

The [rational three-kernel source](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md) gives $7\cdot13\cdot37\mid S$. For the outside-Cartan primes $5,11,17,23$, the Tate condition excludes a pole; if $r=u/v$ there and $r^2\ne1$, the original equation has good reduction with trace zero. Indeed its trace is divisible by $p$ and has absolute value at most $2\sqrt q<p$. The fixed sums for the model $y^2=x^3-3(r^2-1)^2 x+2(r^2+1)(r^2-1)^2$ leave only $r=\pm1$ in these four fields, so all four primes divide $S$. The [separate-factor calculation](../notes/2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md) gives the first three sums. All four are reproduced below.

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
Conversely these three sets give exactly the table restrictions on $N$, since the other $d_q$ divide $12$ or $10$. Reject a class of $p$ if neither $p$ nor $3p$ meets (3). The numbers of rejected classes among the $48$ possibilities above each of $p=5,11,17,23\bmod24$ are respectively $48,48,32,20$. These are counts of invertible residue classes, independent of any unproved assertion on the order of $G$ at primes. When both endpoints carry a marked pole, a missing rank in these classes excludes both halves. When $p\equiv11\bmod12$ and the supersingular-order criterion of the [division-polynomial unit calculation](../notes/2026-12-08-a-division-polynomial-unit-at-the-designated-prime-of-an-original-rational-half.md) holds, that calculation gives $N=-ps$ with $s=\pm1,\pm3$ directly. Thus the same rejected classes need no marked pole under that extra order criterion.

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

For the rank alternative one may instead prescribe matching positive signs at all the compulsory places, with simple branches allowed. For each endpoint require in addition that one of its primes, split in $E[p]$, have nonzero Frobenius translation on $[p]^{-1}G$. The [fixed-point Kummer construction](../notes/2026-12-08-the-order-of-a-fixed-rational-point-on-both-original-contact-factors.md) gives the full translation module over the two CM $p$ fields and preserves it after adjoining $\sqrt[p]{432}$. Further division and Kummer fields for the two fixed points at $2$ have $2$-power degree here: their curve already has two-division field inside $\mathbf Q(\zeta_{24})$. The intersection over the common base with the $p$-translation extension is trivial. Thus one can combine the nonzero translation, the two pole types and the desired independent residues at the compulsory contacts. Such a prime has $p\mid d_q$ since its reduction of $G$ is not $p$-divisible. This exhibits the pole-order hypothesis for variable endpoints in each rejected class of (3). It does not presume that an exceptional curve actually occurs in the constructed families.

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
For odd $k$, $v_2(\psi_k)=(k^2-1)/4$ by the [normalized division-polynomial calculation](../notes/2026-12-08-a-division-polynomial-unit-at-the-designated-prime-of-an-original-rational-half.md). Here $2G$ has $X=1/4$ and formal depth one. Doubling a parameter of positive depth raises its valuation by one, since the formal doubling series has leading term $2z$ and its quadratic coefficient vanishes for this short equation. Odd multiplication preserves depth. Thus for even $k$, $v_2(Y(kG))=-3v_2(k)$. For odd $k$, $kG$ is $G$ translated by a formal point; either by the addition formula or reduction on the minimal regular model, its abscissa is an odd two-adic unit. Then $v_2(Y(kG))=1$ from $Y^2=X(X^2+3)$. The composition identity $\psi_{2k}=\psi_k^4\,2Y(kG)$ gives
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


## Appendix A: the exact endpoint denominator, both pole types and the prime-index theorem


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

On $E_*:Y_*^2=X_*^3+243X_*$ take $G_*=(9,54)$. Scaling by $(9,27)$ identifies $G_*$ with $G$. Write $B_d$ for the positive square root of the reduced denominator of $X_*([d]G_*)$, $d\ne0$. A half of $P_-$ gives $B_N=\sqrt v$ at the same odd $N$ as in the [fixed-point denominator calculation](../notes/2026-12-08-a-quartic-residue-at-the-other-endpoint-of-an-original-half-point.md). At every nonzero multiple of $G_*$ the abscissa is a positive rational square, since the rational two-isogeny homomorphism sending a point to the square class of its abscissa takes $G_*$ to $[9]=1$. Thus, writing $B=B_d$, we have positive integers $A,B,C_0$ with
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
For $B>1$, both $x,y$ exceed one. Indeed $x=1$ would give $y^4<243$, hence $y=1$ since $y$ is prime to six. For $y=1$, equation (4) gives $3X^4-2z^2=1$ with $X=3^{(j-1)/4}x$. Bumby's theorem gives $X=1$ or $3$, which again forces $x=1$. Primes of $x$ and primes of $y$ satisfy respectively the first and second quadratic-residue conditions in (1), by reduction of (4). At $17\bmod24$ the second symbol is negative, and the opposite half already fails the square-endpoint test since $q\equiv1\bmod4$ and $(3/q)=-1$. The older [three-form bounds](../notes/2026-12-08-the-three-quadratic-forms-at-an-original-half-point.md) give the individual allowed residue conditions and the size estimate when the first set is empty. Equation (4) forces two distinct primes even when both individual residue conditions are met at a single prime. [R. T. Bumby, *Math. Scand.* 21 (1967), 144–148, Theorem 2, p. 148](https://www.mscand.dk/article/download/10854/8875).

For $B=1$, factor $(C_0-A^2)(C_0+A^2)=243$. The three potential factor pairs $(1,243),(3,81),(9,27)$ give only $A=11$ and $A=3$. The corresponding points are precisely $\pm3G_*$ and $\pm G_*$, so
$$
                    B_d=1\quad\Longleftrightarrow\quad |d|=1,3.   \tag{5}
$$
In particular if $v=1$ the half has $2Q+G=NG$ on $E$ for $Q=mG+\tau$, $N=2m+1$, $\tau=O$ or $(0,0)$, and $m=-2,-1,0,1$. The [fixed rational function](../notes/2026-12-08-the-size-of-two-original-endpoints-with-a-rational-half.md) giving $\sqrt{v/u}$ has values $1$ at $O,-2G$ and $-1$ at $-G,G$. On the four translates by $(0,0)$ in order of increasing $m$ it gives $9/13,3,-3,-9/13$. These follow by substituting $\lambda=(Y-2)/(1-X)$ into $(2X-\lambda^2+1)/(\lambda^2-3)$. None equals the reduced positive ratio $1/\sqrt u$ with $u>1$ prime to six.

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
The [index and height calculation](../notes/2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) gives $N^2<6\log v+27\le3\log n+27$. Therefore $|N|<p\sqrt{\log p}$, since $\log(1+2/(p-1))\le2/(p-1)$ and $1.5p+27<(p^2/4)\log p$ for $p\ge41$. The actual first-layer Tate congruence puts each odd prime $q\mid v$ at $q\ge2p-1$.

Take $d\mid |N|$ positive, $d\ne1,3$, and two distinct primes $q_1,q_2$ of $B_d$ obtained from (4). At each, the good formal group gives $v_q(B_d)=v_q(B_N)-v_q(N/d)\ge P-v_q(N/d)$. The two contributions of the last term, weighted by $\log q$, add to at most $\log|N|$. At $q\ge5$ scaling from $E_*$ to $E$ preserves the denominator valuations. Consequently the fixed estimates $\widehat h(G)<0.29$ and $\widehat h(dG)\ge\tfrac12 h(X(dG))-\log(81)/6$ imply
$$
     0.29\,d^2>2P\log(2p-1)-\log|N|-\log(81)/6,\qquad
                  d^2>6P\log p.                                  \tag{6}
$$
Indeed $\log|N|<2\log p$, $\log(81)/6<\log p$ and $2P-3>1.74P$ for $p\ge41$.

By (5), $|N|>3$. It is odd, and (6) excludes $9\mid N$. Two prime factors other than $3$, counted with multiplicity, would make $|N|>6P\log p$, contrary to its upper bound. Thus $|N|$ is $r$ or $3r$ for a single prime $r$ to exponent one. Each reduction order at $q\mid v$ divides $N$ and cannot be $1$ or $3$, since $G$ and $3G$ are integral at $q\ge5$. This proves (2). In particular the integer $\gcd_{q\mid v}\#E(\mathbf F_q)$ has a divisor $r$ in the specified interval. The reduction-order condition (2) is stronger.

If (1) or the unit-endpoint test excludes each of the two halves and $F_C$ is cubic, the established independent individual descent classes give $4\mid h(F_C)$ at $v_2(S)\ge8$ and two independent rational two-Selmer classes on the matched target at $v_2(S)\ge9$. The same conclusions apply using (2) when a system has the indicated rank deficiency. The rank alternative uses the same $F_C$ in the [principal-series result](R2111-original-two-isogeny-packets-over-the-true-cubic-field.md) and the [depth-zero cuspidal result](../notes/2026-12-07-the-norm-circle-at-a-pole-and-the-entire-cuspidal-two-neighbor-packet.md).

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


## Appendix B: the normalized division-polynomial unit at the designated prime


Put $E:Y^2=X^3+3X$, $G=(1,2)$, and use the standard division polynomials $\psi_n$ on this equation, with $\psi_1=1,\ \psi_2=2Y,\ \psi_{-n}=-\psi_n$. Write $W_n=\psi_n(G)$ and, for $n\ne0$,
$$
                         U_n=2^{\,1-n^2}W_n^4.
$$
Let $p>37$ be the designated first exceptional prime of the negative-square family with common Cartan and quadratic resolvent field $\mathbf Q(\sqrt{-3})$. Take unequal coprime positive square powers $u=a^{2P},v=b^{2P}$ prime to six, $P=p^h$. Let $S=u^2-v^2$, $D=u^2+v^2$, and consider $P_-=(-S,2uS)$, $P_+=(S,2vS)$ on $C:y^2=x^3-3S^2x+2S^2D$. The same calculation works with the first-layer Tate residue conditions in place of exceptionality.

Write $d=\operatorname{ord}_{E(\mathbf F_p)}G$ and $A_p=v_p(B_d)$, where $B_m$ is the positive square root of the reduced denominator of $X([m]G)$ on the displayed equation for $E$. Set
$$
 T_p=\min_{m=d-1,d+1} v_p(U_m^{\,p-1}-1).
$$
Both arguments of the valuation are nonzero. The two integers $A_p,T_p$ can be evaluated with division polynomials on one fixed curve at $p$. No reduction orders at the possibly much larger conductor primes enter them.

Take $k=h+1$ under the first-layer Tate congruences $q\equiv\pm1\bmod p$ at all $q\mid ab$. More generally, $k=h+e$ works if all these congruences hold modulo $p^e$, $e\ge1$. If $P_-$ has a rational half, the odd index $N$ for that half and its branch label $s\in\{\pm1,\pm3\}$ in the [original order calculation](../notes/2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) satisfy
$$
 \begin{split}
  v_p(N^2-s^2)&\ \ge\
  \max\{0,\ k-A_p,\ \min(k,A_p)-T_p\},\\
  p\mid \operatorname{ord}_{E(\mathbf F_q)}G\quad(q\mid v)
       &\ \Longrightarrow\quad \min(A_p,T_p)\ge k.             \tag{1}
 \end{split}
$$
The second conclusion also holds if $p$ divides this order at any $q\ge5$ dividing $u+v$. The switched half has the same necessary condition with $u,v$ interchanged. This adds a division-polynomial unit test when the point itself already lifts to the full required order modulo $p^k$.

## The normalization at two and three

For every nonzero odd $n$ one has the exact equality
$$
                 |W_n|=2^{(n^2-1)/4} B_n,\qquad v_3(B_n)=v_3(n).       \tag{2}
$$
At every odd prime, $G$ is integral and nonsingular on the reduced Weierstrass model. This includes the cusp model at three, since the ordinate of $G$ is a unit there. There is zero common valuation of $\phi_n(G)$ and $\psi_n(G)^2$ in $X([n]G)=\phi_n(G)/\psi_n(G)^2$. Consequently $v_q(W_n)=v_q(B_n)$. One may apply Proposition 3.9 of [*Common valuations of division polynomials*](https://doi.org/10.1017/prm.2024.7), on this minimal equation (the discriminant valuations at $2,3$ are below twelve). At three the order of the reduction is three in the nonsingular locus; $X(3G)=121/9$ gives depth one. The formal logarithm is an isometry at positive integral depth over $\mathbf Q_3$, proving $v_3(B_n)=v_3(n)$.

At two, $2G$ has abscissa $1/4$ and lies in the kernel of reduction. All odd multiples of $G$ reduce to the same singular point in the Weierstrass model: they differ from $G$ by a point in the formal group. Equivalently they are in its coset, and translation by a formal point preserves the reduction of the affine integral coordinates of $G$. This last assertion also follows directly by the formal addition formulas, expanded in $-X/Y$ at the identity. Thus $X(nG)$ is odd and $Y(nG)$ has valuation one, by $X(nG)^2+3\equiv4\bmod 8$. In particular $v_2(B_n)=0$. For odd positive $n$, the leading coefficient $n$ of the polynomial $\psi_n(X)$ is odd and its degree is $(n^2-1)/2$. Hence $v_2(\psi_n(2G))=-(n^2-1)$. The two evaluations of the composition identity at $2n$ give
$$
        \psi_2(nG)\,W_n^4=\psi_n(2G)\,W_2^{n^2}.
$$
Here the two $\psi_2$ values have valuation two. This proves the missing valuation in (2), also for negative $n$ by the sign convention.

The actual half has reduced denominator $\sqrt v$ on the model $E_*:Y^2=X^3+243X$, $G_*=(9,54)$ at the same index $N$. On $E$ its reduced denominator is $B_N=3^j\sqrt v$, where $j\in\{0,1\}$ and $s=\pm3^j$ on the same branch. For completeness the only change of abscissa is $X_*=9X$, and $B_N$ has valuation at most one at three since $\sqrt v$ is prime to three. Equation (2) makes $j=v_3(N)$. For verification, the coprime chord parameters $c,d_0$ give $AB/(c^2-3d_0^2)^2=v/u$, with $A=c^2+2cd_0+3d_0^2$, $B=c^2-2cd_0-5d_0^2$ and $X(NG)=(c^2+4cd_0+d_0^2)^2/(AB)$. When $3\mid c$, the denominator $AB$ has valuation two and its displayed numerator is a unit. When $3\nmid c$, $AB$ is a unit. These are the same branches used at the designated prime. The two cases give $[N]G\equiv[s]G\bmod p^k$. In particular $9\nmid N$ for any square endpoint prime to six.

## A second scalar from the same multiple

Every prime factor of $b$ is $\pm1\bmod p^e$, so $b^P\equiv\pm1\bmod p^{h+e}$. Since $B_1=1$, $B_3=3$, (2) gives
$$
              (W_N/W_s)^4 \equiv 2^{\,N^2-s^2}\pmod {p^k}.          \tag{3}
$$
Put $j_0=\min(k,A_p)$ and take $m=d+1$ or $d-1$, so $[m]G\equiv G$ or $-G$ modulo $p^{j_0}$. In both cases $\psi_N(mG)\equiv W_N$ and $\psi_s(mG)\equiv W_s$ because $N,s$ are odd and their division polynomials are even as functions of a point. The affine coordinates used here are integral at $p$, since the reduced points are nonzero. The numbers $W_m,W_s,W_N$ are $p$-units: $d>3$ because $G,2G,3G$ are all affine at $p>37$. Evaluating
$$
         \psi_m(nG)W_n^{m^2}=\psi_n(mG)W_m^{n^2}
$$
first for $n=N$ and then $n=s$, and using $[N]G\equiv[s]G\bmod p^{j_0}$, gives
$$
                (W_N/W_s)^{m^2-1}\equiv W_m^{N^2-s^2}\pmod{p^{j_0}} .
$$
The common $\psi_m(sG)$ is a $p$-unit since the reduction of $[ms]G$ equals $\pm[s]G\ne O$. Taking fourth powers and applying (3) yields the exact constraint
$$
                U_{d-1}^{N^2-s^2}\equiv U_{d+1}^{N^2-s^2}
                            \equiv1\pmod {p^{j_0}}.                \tag{4}
$$
The valuations defining $T_p$ are finite. For even $m$, $v_2(U_m)\equiv1\bmod4$ so $U_m\ne1$. For odd $m=d\pm1$, (2) gives $U_m=B_m^4$. The scaled model has integral multiples only at $|m|=1,3$ by (5) in the [prime-index calculation](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md). Scaling preserves integrality in the direction $E\to E_*$, and $B_3=3$. Since $m\ge3$, this excludes $B_m=1$. All $U_m$ are positive and so cannot be other rational roots of unity.

Raising (4) to the power $p-1$ and applying the ordinary unit lifting formula gives the last term in the first inequality of (1). The other term follows from $d\,p^{\max(0,k-A_p)}\mid N-s$. For $q\mid v$, reduction gives $d_q=\operatorname{ord}_{E(\mathbf F_q)}G\mid N$. For $q\mid u+v$, the [two contact relations](../notes/2026-12-08-the-order-of-a-fixed-rational-point-on-both-original-contact-factors.md) give $d_q\mid N^2+1$ or $d_q\mid N^2+9$, including the triple branch. If $p\mid d_q$, these give $N^2\equiv0,-1$, or $-9\bmod p$, each distinct from $s^2\equiv1,9$. The first inequality therefore gives $A_p\ge k$ and then $T_p\ge k$. This conclusion requires one prime on the tested endpoint or one on the sum, with its reduction order divisible by $p$. It imposes no condition on the size of the remaining supports and asserts no distribution of the two valuations as $p$ varies.

## A bound on the integer index at a supersingular designated prime

Suppose $p\equiv11\bmod12$. Use the original cubic field and assume one of the even principal-series or either-parity cuspidal systems in the prime-index calculation lacks its specified new Mordell–Weil rank. For a half at a nontrivial endpoint it follows there that $|N|<p\sqrt{\log p}$ and $|N|>3$. Since $p\equiv3\bmod4$, the bijection $X\mapsto-X$ on $\mathbf F_p$ cancels the nonzero terms in the character sum for $E$ and gives $\#E(\mathbf F_p)=p+1$. Define computable integers
$$
 c=(p+1)/d,\quad M=\left\lfloor(p\sqrt{\log p}+3)/d\right\rfloor,\qquad
 o=\operatorname{lcm}_{t=d-1,d+1}\operatorname{ord}_{\mathbf F_p^\times}(U_t).
$$
Then $N=s+md$ for some $0<|m|\le M$, and
$$
                              o\mid 4m(m+sc).                      \tag{5}
$$
Indeed (4) gives $o\mid N^2-s^2=md(md+2s)$. Multiplication by $c^2$ and reduction modulo $o\mid p-1$ replaces $cd=p+1$ by $2$, giving (5).

In particular $o>4M(M+3c)$ forces $m=-sc$, hence $N=-ps$. The same conclusion follows if $o$ has an odd prime factor exceeding $M+3c$. In this case the existence of any half under the rank hypothesis forces $\min(A_p,T_p)\ge k$ **without choosing a pole of prescribed order**. In fact $G$ at every prime of the tested endpoint has order dividing $|ps|$, and that order cannot divide $3$. Hence $p$ divides each order and (1) applies. The integer sign in $N=-ps$ is relative to the same $s$ as in the original calculation.

When the stated order condition holds, it also gives a finite test at just this prime, independent of both endpoint sizes. For a half of $P_-$, form the four integers $N\in\{\pm p,\pm3p\}$, take $Q=[(N-1)/2]G+\tau$ for $\tau=O,(0,0)$, and evaluate
$$
 f(Q)=\frac{2X(Q)-\lambda^2+1}{\lambda^2-3},\qquad
 \lambda=\frac{Y(Q)-2}{1-X(Q)} .
$$
Its positive finite values give at most eight reduced ratios $\sqrt{v/u}$; the coprimality and positivity conditions recover each ordered pair $(u,v)$ uniquely. The divisors of exceptional chart points do not cause ambiguity here: the poles of the slope are $G$ and $-G$, and the chart $O$ is excluded by $|N|\ge p$. Also $\lambda^2=3$ has no rational slope. For $P_+$ interchange the endpoints. This computation is conditional on the displayed multiplicative-order criterion at $p$, whose distribution is not needed.


## Appendix C: the two individual descent classes and their actual transfer


Let \(u,v\) be distinct coprime positive integers prime to \(6\); put \(S=u^2-v^2,D=u^2+v^2,U=u+v,V=u-v\). In the original exceptional setting \(J=-432S^2/(uv)^2,\ w=v_2 S\ge5\), and \(t=U/V\) is not a rational cube. Write \(z^3=t,\ F=\mathbf Q(z)\) and \(C:y^2=x^3-3S^2x+2DS^2\). Its points \(P_+=(S,2vS)\) and \(P_-=(-S,2uS)\) have full two-descent classes
\[
         \xi_+=z^2+z+1,\qquad \xi_-=z^2-z+1
                       \quad\text{in }F^\times/F^{\times2}.                 \tag{1}
\]
Indeed the abscissa of a two-point is \(e=-S(z+z^{-1})\), and \(S/z=V^2z^2\). The odd-degree polynomial descent \(P\mapsto x(P)-e\) has kernel \(2C(\mathbf Q)\), also after any extension using the full étale cubic algebra. The global sign of the square root is irrelevant. See [Schaefer, *2-Descent on the Jacobians of Hyperelliptic Curves*](https://www.sciencedirect.com/science/article/pii/S0022314X8571044X).

The [sum-of-points calculation, §§5–7](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) proves that \(\xi_+\xi_-\ne1\) **for all the stated parameters**. It also identifies its quadratic extension with the block-interchange extension in the first escaping dyadic \(S_4\), whose relative discriminant has norm \(\operatorname{sf}(uv)^2\). Here \(\operatorname{sf}\) denotes positive square-free part. We use that result for the sum, and distinguish what each of the two individual points supplies.

## Detecting the individual classes

Any of the following certifies \(\xi_+\ne1\). Interchange \(u,v\) for the assertion about \(\xi_-\).

* A prime occurring in \(v\) to odd exponent.
* A prime \(q\mid v\) with \((3/q)=-1\).
* A prime \(q\mid u\) congruent to \(7\) or \(13\bmod24\).
* A prime \(q\mid D\) congruent to \(5\bmod8\). This same prime certifies **both** individual classes.

The first assertion follows directly from the odd valuations computed below. For the second, at \(q\mid v\) the equation is minimal multiplicative with double root \(S\bmod q\), and the tangent cone has splitting character \((3/q)\). Its geometric component group is cyclic of order \(2v_q(v)\), with Frobenius acting as \(-1\) in the nonsplit case. The rational component group has order two; since \(P_+\) specializes to the node, its nonzero component cannot be twice another rational component.

For the third assertion write \(T=u/v\). If \(P_+\) has a half over \(\mathbf Q_q\), the tangent at that half meets \(-P_+\); its finite slope \(m\), with \(k=m/v\), satisfies
\[
         (k^2-3(T^2-1))^2=16k(T^2-1).
\]
Put \(s=(k^2-3(T^2-1))/(4k)\), permissible since \(k=0\) would give \(S=0\). Then \(k=3s^2+4s\) and \(T^2=(s+1)^2(3s^2-2s+1)\). As \(q\ge5\) and \(q\mid T\), the leading term forces \(s\in\mathbf Z_q\). If \(s\equiv-1\bmod q\), the square \( (T/(s+1))^2\) has residue \(6\); the rational value \(s=-1\) gives \(T=0\) and is excluded. Otherwise \(3s^2-2s+1\) vanishes modulo \(q\), forcing \(-8\) to be a square. Both alternatives fail in the two stated congruence classes. This argument also detects a class at certain split multiplicative poles.

Finally for \(q\mid D,\ q\equiv5\bmod8\), \(t^2\equiv-1\bmod q\); \(-t\) is a simple root of \(X^3-t\) modulo \(q\). Use this one degree-one place of \(F\). The two residues of (1) are \(z\) and \(-z\), both nonsquares since \(z\) has order four and \(q\equiv5\bmod8\). Whenever both classes are individually detected, they are independent: their product was proved nontrivial over \(F\). This last step does not assert that the two local characters at a single witness are independent.

## Relative discriminants and ordinary class groups

For every \(q\mid v\), the place with \(z\equiv1\) has \(\xi_+\) a unit. On the remaining places, of total residue degree two, \(v_{\mathfrak q}(\xi_+)=v_q(v)\), by \((z-1)\xi_+=2v/V\). The cubic algebra is unramified at \(q\) and \(\xi_-\) is a unit throughout. For \(q\mid u\) interchange the roles and use \(z=-1\). At places over \(S\), including all places above three, \(z\) or \(z^{-1}\) is in the maximal ideal; after dividing by a square each \(\xi_\pm\) is congruent to one and hence is a local square at odd characteristic. At all other odd places the classes are units. At infinity both quadratics in (1) are positive.

At two the change \(z\mapsto z^{-1}\) preserves each square class. Take \(v_2(z)=(w-2)/3>0\) with \(v_2(2)=1\) on every completion. When \(w\ge8\), the individual units lie in \(1+4\mathcal O\). Such a square root yields at most an unramified quadratic extension, by the étale equation \(Y^2+Y=(\xi_\pm-1)/4\). Thus, for each nontrivial individual class at \(w\ge8\),
\[
 N\mathfrak d_{F(\sqrt{\xi_+})/F}=\operatorname{sf}(v)^2,\qquad
 N\mathfrak d_{F(\sqrt{\xi_-})/F}=\operatorname{sf}(u)^2.                 \tag{2}
\]
In particular if both coordinates are squares and both individual classes are detected, then the ordinary class group of \(F\) has two independent quadratic characters. For example, a nonsplit multiplicative pole on each side, one dividing \(u\) and another dividing \(v\), detects the two classes by the component calculations above. For the displayed representative these are poles with \((3/q)=-1\). The separate test using a \(5\bmod8\) divisor of \(D\) applies to general parameters only. Indeed when \(u=a^2,v=b^2\), every odd \(q\mid D=a^4+b^4\) has \((a/b)^4=-1\bmod q\), whence \(8\mid q-1\). The field here is the cubic field of a nonzero two-point, not the separate cubic resolvent of the three-division partition. Formula (2) is an arithmetic property of the parameters when its stated hypotheses hold; by itself it is not a new exceptional-prime exclusion.

## Transfer to the actual CM two-Selmer group

Suppose an original full-depth comparison \(C[p^h]\simeq A[p^h]\) is attained on \(A:y^2=x^3+b^2\), \(b>0\) cube-free, as in the [marked comparison](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md). In this section assume its actual two-division field equals that of \(C\). Then \([b]=[t]^{\pm1}\) in rational cube classes. Identify the étale cubic algebra of \(A\) with \(F\) using its real root and hence identify their norm-square cohomology groups. For every \(w\ge6\), if \(v\) is a square then \(\xi_+\in\operatorname{Sel}_2(A/\mathbf Q)\); if \(u\) is a square then \(\xi_-\in\operatorname{Sel}_2(A/\mathbf Q)\). At every \(w\ge5\) both coordinates square suffice for their nontrivial product to belong to \(\operatorname{Sel}_2(A/\mathbf Q)\).

At odd primes dividing \(6b\) each indicated class is already a local square: the odd divisors of \(b\) divide \(3S\). At every other odd prime \(A\) has good reduction and the Kummer image for 2 is the unramified subgroup. The above valuations are even under the claimed square-coordinate assumptions. Here one may use the split injection \(A[2]\to\operatorname{Res}_{F/\mathbf Q}\mu_2\) and the same split norm at each local place. Every real condition is trivial by positivity. It remains to check the true dyadic Kummer image; the residue characteristic is two.

For \(w>5\), \(\xi_+\xi_-\in1+z^2\mathcal O\) at normalized positive \(z\), and \(v_2(z^2)>2\). The product is a local square. For \(w\ge9\) each individual class is a square for the same reason. For \(w=5,8\), \(3\mid w-2\); rational dyadic units are cubes, so the matched \(b\) is a dyadic cube and \(F\otimes\mathbf Q_2=\mathbf Q_2\times\mathbf Q_4\), where \(\mathbf Q_4\) denotes the unramified quadratic completion. On the identified curve \(A_1:y^2=x^3+1\), the genuine point \(x=4,\ y=\sqrt{65}\) gives \(5\) and \(4+\zeta_3\). The latter is a square times \(1+4\zeta_3^2\) and generates the unramified quadratic extension of \(\mathbf Q_4\), since \(\mathrm{Tr}_{\mathbf F_4/\mathbf F_2}(\bar\zeta_3^2)=1\). The former gives the unramified quadratic extension of \(\mathbf Q_2\). These are the sole possible simultaneous nontrivial unramified components of a norm-square class: norm of the unramified unit class of \(\mathbf Q_4\) is the nontrivial unramified unit class of \(\mathbf Q_2\), as can also be checked on these representatives. The product at \(w=5\) and the individual classes at \(w=8\) lie in this image.

For \(w=6,7\) let \(\pi^3=2\) and \(L=\mathbf Q_2(\pi)=F\otimes\mathbf Q_2\). The normalized positive \(z\) is \(\pi^{w-2}a\) for \(a\in\mathbf Z_2^\times\). Write \(U_i=1+\pi^i\mathcal O_L\). At \(w=7\) each \(\xi_\pm\) is in \(U_5\) with nonzero image in \(U_5/U_6\). At \(w=6\), dividing each by \((1+\pi^2)^2=1+\pi^4+\pi^5\) gives the same assertion. Their norms are squares. There is at most one nontrivial norm-square square class of this form: \(U_7\) consists of squares, \(U_5/U_6\) has order two, and the sole nontrivial class from \(U_6\) is the unramified unit class of \(5=1+\pi^6\), whose norm \(5^3\) is not a square. The nonzero grade-five elements cannot be squares, since a unit congruent to \(1\) modulo \(\pi\) with initial increment of valuation \(1\) or \(2\) has square of initial increment valuation \(2\) or \(4\), and an increment of valuation at least \(3\) squares into \(U_6\).

Here the matching condition gives \(v_2 b\equiv\pm(w-2)\bmod3\), and the original marked local comparison gives \(v_2b+1\equiv\pm(w+2)\bmod3\). Their intersection forces \(v_2b=1\) at \(w=6\) and \(v_2b=2\) at \(w=7\). At \(w=6\) use the dyadically isomorphic \(y^2=x^3+4\) and its point \(x=5,\ y=\sqrt{129}\); its square class \(5+\pi^2\) divided by \((1+\pi+\pi^2)^2=5+\pi^2+\pi^5+\pi^7\) has nonzero grade five. At \(w=7\) the corresponding point on \(y^2=x^3+16\) has \(x=1,\ y=\sqrt{17}\); its class \(1+\pi^4\) divided by \((1+\pi^2)^2\) again has nonzero grade five. These true points supply the required norm-square class in both completions. This completes the local transfer rather than inferring it merely from isomorphic two-torsion.

Consequently, when \(u,v\) are squares, \(w\ge6\), and the tests above detect both points, every matched comparison has \(\dim_{\mathbf F_2}\operatorname{Sel}_2(A/\mathbf Q)\ge2\). If this Selmer dimension is at most one for a genuine candidate \(A\) with the marked local data, that candidate cannot have matched two-division; for an attained comparison the [fourth-power bound](../notes/2026-12-07-a-fourth-power-positive-contact-bound-from-the-two-actual-two-division-fields.md) then applies. In analytic rank zero or one, the matching condition and the two independent classes force \(4\mid\#\Sha(A/\mathbf Q)[2^\infty]\): finiteness and equality of algebraic and analytic rank in these two cases, trivial \(A[2](\mathbf Q)\), and the alternating Cassels pairing give the assertion. Selmer dimension alone does not produce points on the comparison curve.

## Root verification and remaining scope

The entire contact source is ae62211900ff045bf792539327b7c259d3205f36 / blob eb369db65f76a6228370242d0eb352c8074cc905. The complete three dependency texts above have blobs 2033e5f77d197c3cb553d440e71ed2670a57ae5c, 1d68c909c10e301c3827f29cb3966ac4dfe7ab2e and 160c54653a7f23655c9920c5fe35dc9f7672b6c6. Root read each entire text, rechecked the two-adic composition identity and the actual three-adic smooth/formal disks, and independently executed finite-field addition, character sums, rational addition with exact integer fractions, and the residue-class predicate in V8.

The independent outputs were: zero-trace-or-contact ratios exactly {1,−1} at 5,11,17,23; orders of G at 5,7,11,13,17,23,37 exactly 5,4,6,10,13,12,10; extra sum-contact indices only 2,5,7,10 at 17 with values 4,4,−4,−4; initial denominator depths 2,1,1,1,1,1,1; B_5=475; and rejected counts 48,48,32,20 among the four sets of 48 invertible classes. The source code in the main proof is retained as a reproducible certificate for the same fixed computations.

The primary statements used here were checked in Bumby's paper on 3x^4−2y^2=1 (Math. Scand. 21 (1967), 144–148, whose positive solutions are (1,1),(3,11)), Perucca's Main Theorem 1 (arXiv:0712.2812v4) for arbitrary finite base extension and a nontorsion point on a connected elliptic curve, and Naskręcki–Verzobio's Proposition 3.9 (DOI 10.1017/prm.2024.7) on the vanishing common denominator valuation at a nonsingular integral point. A current publisher copy of Bumby is [here](https://journals.msp.org/mscand/article/download/2474/2473/2505).

The missing-rank assumption is made on one of the same actual principal-series or depth-zero cuspidal systems over the original cubic field; it is never replaced by a system over a separately chosen field. The predicate modulo 1560 excludes 148 classes only under that hypothesis and the marked-pole hypothesis, or the explicitly stronger designated-prime unit-order criterion. The character test itself has no missing-rank hypothesis. The positive-density constructions certify compatible original parameters, not exceptional images. All local signs, large supports and actual ranks can still satisfy these necessary conditions simultaneously; those inputs remain in the original open problem.
