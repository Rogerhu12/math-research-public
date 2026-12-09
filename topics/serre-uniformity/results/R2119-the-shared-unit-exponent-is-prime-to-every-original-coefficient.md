# The shared unit exponent is prime to every original coefficient

Use the same genuine Eisenstein half as in the [shared unit exponent theorem](R2117-the-shared-unit-exponent-at-the-original-prime-and-tested-poles.md). For the half of $P_-$, $u=a^{2P}$, $v=b^{2P}$, $P=p^h$, and $X,Y>1$ are the relatively prime ordered factors of $b=XY$, prime to six. The coefficient $p>37$ is original: every $q\mid ab$ satisfies $q\equiv(-3/q)\bmod p$. No stronger signed pole congruence is required. The half of $P_+$ uses the switched endpoints. Write $j=1+4e_3$ with $e_3\in\{0,1\}$. The associated nonzero odd index $N$ gives

$$
   x([N]H)=6\cdot 3^{2e_3}\frac{X^{2P}}{Y^{2P}}
       \quad\hbox{on } C:y^2=x^3-12x,\qquad H=(6,12).

$$
Here “index” means the integer multiplier of $H$; its sign is immaterial. The shared exponent is the one odd integer $K=2k+1$ in the real quadratic norm factorization

$$
 2z+3^{2e_3}\sqrt6\,X^{2P}
       =(2+\sqrt6)\,(5+2\sqrt6)^k\delta^{4P},
 \qquad 3^j X^{4P}-Y^{4P}=2z^2 .

$$
Its residue modulo $p$ is independent of generator choices.

**Theorem.** If $p\mid K$, then the nontrivial integer $Y$ on this same half satisfies

$$
                         Y^{\,P-P/p}\mid N .                            \tag{1}

$$
In the actual missing-rank range $|N|<p\sqrt{\log p}$, (1) is impossible for every $p>37$, with no threshold or condition at the fundamental unit. Without the missing-rank hypothesis, (1) first gives effective absolute bounds for both $|N|$ and $P$. The elementary largest-prime argument below rules out (1) for **every** original $p>37$ and every index $N$. Consequently the fixed Lucas test for **every prime of the entire tested endpoint $b$** holds throughout the entire half branch. In particular this compulsory endpoint is nonempty even when $a=1$.

Assume $p\mid K$. Use $i=1$ in equation (4) of the integral descent in the cited shared unit exponent theorem. It gives an integer $W>1$ dividing $X$ and an integer $z_1$ with

$$
               3^j W^{4P}-Y^{4P/p}=2z_1^2 .                           \tag{2}

$$
The exponent $P$ remains intact at $W$; only the exponent at $Y$ has been divided by $p$. Since $W\mid X$, it is coprime to $Y$. Construct the following **second rational point on the very same elliptic curve**:

$$
  x(Q)=6\cdot3^{2e_3}\frac{W^{2P}}{Y^{2P/p}},\qquad
  y(Q)=12\cdot3^{e_3}\frac{W^P z_1}{Y^{3P/p}} .

$$
Indeed $x(Q)^2-12=12(3^j W^{4P}/Y^{4P/p}-1)=24z_1^2/Y^{4P/p}$. The positive abscissa places $Q$ on the identity component of $C(\mathbf R)$. Its denominator in lowest terms has primes over $Y>1$. In particular $Q\ne O,(0,0)$.

For completeness $C(\mathbf Q)\cap C(\mathbf R)^0=\mathbf ZH$. The rational two-isogeny $\psi:C\to E:y^2=x^3+3x$ has kernel $\{O,T=(0,0)\}$, takes $H$ to $G=(1,2)$ and has abscissa $y^2/(4x^2)$ for $x\ne0$. The fixed-generator theorem gives $E(\mathbf Q)=\mathbf ZG\oplus\{O,(0,0)\}$. The point $(0,0)$ of $E$ is not in $\psi(C(\mathbf Q))$: its rational preimage outside the kernel would have $y=0,x^2=12$. Hence the rational image is exactly $\mathbf ZG$ and the rational points of $C$ are $\mathbf ZH+\{O,T\}$. On the real curve the component of $O$ has $x\ge\sqrt{12}$ at its finite points, and the other component contains $T$. Thus $Q=[N_1]H$ for a nonzero integer $N_1$. Changing the sign of either point does not affect the valuations below.

Take any $q\mid Y$, so $q\nmid6p$ and the model is good. The two reduced rational abscissas above have exact valuations $-2P v_qY$ and $-2(P/p)v_qY$, respectively. For a point reducing to $O$, the good parameter $t=-x/y$ has $v_qt=-v_qx/2$. Let $m_q=\operatorname{ord}_{C(\mathbf F_q)}(H\bmod q)$. Both $N$ and $N_1$ are divisible by $m_q$ since both points have positive formal depth. At $q\ge5$ the formal logarithm is an isometry on the formal group above $q\mathbf Z_q$; its value on $[m_q]H$ is nonzero since $H$ is non-torsion. It follows for every nonzero integer multiple $s$ of $m_q$ that

$$
 v_q t([s]H) = v_q t([m_q]H)+v_q(s/m_q).

$$
Subtracting the two exact-depth identities, retaining all factors of $m_q$ on both sides, gives

$$
          v_q(N)-v_q(N_1)=(P-P/p)v_q(Y).

$$
In particular $v_q(N)\ge(P-P/p)v_qY$, for every $q\mid Y$ simultaneously, proving (1). No restriction on $q\mid m_q$, on elliptic Wieferich primes, or on the prime factors of $N_1$ was used.

Every $q\mid Y$ is at least $2p-1$: $q$ and $p$ are odd, $q\equiv\pm1\bmod p$ and $q\ne p$. Therefore (1) implies

$$
 |N|\ge (2p-1)^{P-P/p}\ge(2p-1)^{p-1}
       >p\sqrt{\log p}\qquad(p>37).

$$
For the last inequality $p-1\ge2$ and $p>\sqrt{\log p}$ suffice. This gives the assertion for the missing-rank range. More generally $P\log Y=N^2\widehat h(H)+O(D(N))$ from [the real-size estimate for the ordered factors](R2119-the-real-sizes-and-mixed-gaps-of-the-original-ordered-half.md), with $D(N)=\log(3+|N|)\log\log(8+|N|)$ and effective absolute constants. Taking logarithms of (1) now gives

$$
  (1-1/p)N^2\widehat h(H) \ \le\ \log |N|+O(D(N)).

$$
The height is a fixed effectively computable positive number. Since $1-1/p\ge 1/2$, this inequality bounds $|N|$ absolutely and effectively: beyond a computable cutoff $N^2/D(N)$ is increasing and tends to infinity. Then $Y\ge2$ and (1) bound $P$ effectively as well.

Finally, when $p\nmid K$ the actual $q\mid X$ all satisfy $(5+2\sqrt6)^{C_q}=1$ in their residue norm-one groups, and every $q\mid Y$ satisfies $\rho^{C_q}=1$ for $\rho=(1+\sqrt{-2})/(1-\sqrt{-2})$, where $C_q=(q-(-3/q))/p$. Thus $q\mid V_{C_q}$ on $X$, and $q\mid U_{C_q}$ on $Y$, with the fixed nonzero rational integers of [the whole-endpoint Lucas test](R2119-fixed-lucas-divisors-on-an-entire-endpoint-of-every-original-eisenstein-half.md). This forces all primes in the tested endpoint $b=XY$ onto the fixed divisors for every original $p>37$, by the argument below. It does not assert that a pole satisfying the two tests is realized, or exclude the possible case $p\nmid K$ in general.


## Removing the effective cutoff for all indices

Here is a direct contradiction to (1) which avoids evaluating an elliptic-logarithm constant or testing a list of primes. Write $D_m$ for the positive square root of the reduced denominator of $x([m]H)$. For $m\ne0$ we have $D_m=D_{-m}$, and $D_N=Y^P$. Let $q$ be the largest prime dividing $Y$, so $q\ge 2p-1\ge81$. From (1), $q^3\mid N$, as $P-P/p\ge p-1>3$. We show that

$$
                         D_q=D_{q^2}=D_{q^3}.                           \tag{3}

$$
Indeed a prime $w$ in any of these denominators occurs also in $D_N$. If a point on our integral equation has negative abscissa valuation then it is in the formal group at $w$, also at a prime of bad reduction, and all its nonzero multiples stay there. Here the multiplier to $N$ is an integer and the original rational point is non-torsion. Thus every $w$ in question divides $Y$, is at most $q$, and in particular is a good prime at least five. Its reduction order $m_w=\operatorname{ord}_{C(\mathbf F_w)}H$ divides $q^i$ for some $i\le3$, and Hasse gives

$$
                     m_w\le (\sqrt w+1)^2 \le(\sqrt q+1)^2<q^2.

$$
Consequently $m_w=1$ or $q$; the first case is impossible since the integral affine point $(6,12)$ does not reduce to $O$. For $w=q$ even the second case is impossible: the group has even order by its rational two-torsion, and the only possible positive multiple of $q$ in its Hasse interval is $q$ for $q\ge81$. Therefore $w<q$ and $m_w=q$. It appears already in $D_q$, and its exponent remains exactly the same in $D_{q^2}$ and $D_{q^3}$, by the good formal logarithm and $w\nmid q$. This proves (3), including the possibility that the common denominator is one.

We give numerical uniform bounds on the height sufficient to contradict (3). Write $h(x)=\log\max\{|A|,B\}$ for $x=A/B$ in lowest terms, $B>0$. The duplication formula gives

$$
       x(2P')=\frac{(A^2+12B^2)^2}{4AB(A^2-12B^2)}

$$
for the non-torsion points in this proof. The maximum of the absolute numerator and denominator before reduction is between $\max(|A|,B)^4$ and $169\max(|A|,B)^4$. Their common divisor divides $2^8 3^2=2304$. At a prime $w>3$, a divisor of $A^2+12B^2$ is prime to $AB$ and cannot divide $A^2-12B^2$. If $3\mid A$, the 3-valuation of $A^2+12B^2$ equals one, and otherwise it is zero. If $A$ is odd it is a 2-unit; if $4\mid A$ its 2-valuation equals two. When $A=2a$ with $a$ odd, $B$ is odd and $a^2+3B^2\equiv4\bmod8$, giving 2-valuation four before squaring. Thus

$$
    -\log2304\ \le\ h(x(2P'))-4h(x(P'))\ \le\ \log169 .

$$
Telescoping the duplication limit proves

$$
       |h(x([m]H))-m^2 L_H|\le C_0=(\log2304)/3<2.59,
       \qquad L_H=2\widehat h(H).

$$
One has $x(2H)=4$, $x(4H)=49/4$; hence $L_H\ge(\log49-C_0)/16>0.08$.

Each nonzero multiple of $H$ is on the real identity component and has abscissa at least $\sqrt{12}>1$. With denominators equal as in (3) the difference of the two heights is exactly the difference of the logarithms of the positive real abscissas. In particular, writing $x_2=x([q^2]H)$, we obtain

$$
 \log x_2\ge (q^4-q^2)L_H-2C_0
            >2\log(10q)\qquad(q\ge81).

$$
For example $0.08(q^4-q^2)-5.18>q^2$ and $q^2>2\log(10q)$ throughout this range. On the real identity component the distance in the signed elliptic logarithm from the origin, along either branch near the origin, is

$$
 U(x)=\int_x^\infty\frac{dt}{2\sqrt{t^3-12t}},\qquad
        x^{-1/2}\le U(x)\le2x^{-1/2}\quad (x\ge5).

$$
The positive real arc is parametrized by $U(x)$ with origin at zero; on the opposite arc use $-U(x)$. The invariant differential gives addition in this parameter modulo the real period. Since $x_2>(10q)^2$, $qU(x_2)<1/5<1/\sqrt5\le U(5)$, so multiplication by $q$ remains on the same chosen arc between the origin and abscissa 5. Its absolute distance from the origin increases strictly, by the factor $q$. The strictly decreasing inverse $x(U)$ therefore gives $x([q^3]H)<x([q^2]H)$. On the other hand, the equality of denominators in (3) and the height bounds force

$$
       \log\frac{x([q^3]H)}{x([q^2]H)}
                     \ge(q^6-q^4)L_H-2C_0>0 .

$$
This contradiction proves that $p\mid K$ is impossible at every $p>37$. It strengthens the shared-unit theorem on the original local conditions, including $p\equiv11\bmod12$, arbitrarily deep fundamental-unit Wieferich behavior, and a tested factor $X$ divisible by many distinct primes. The argument rules out divisibility of the common unit exponent; it does not prohibit $p$ itself when that exponent is a unit.
