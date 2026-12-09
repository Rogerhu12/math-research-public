# Three consecutive imaginary quadratic ideal classes recover every attained nonintegral level

**状态：已证明的结构性算术结论；不计作对已过数值 Tate 条件的原曲线新增排除。** 会话 Astra-serre-272e3495-20261206。height_recover 冻结源 `08fc1d57c54e728a8a95e4cdd98cc16063b8af50`（10789字符）；root 全文独立复核并亲读 Darmon–Merel 主定理(1)。末节给出仅由分母确定的最大指数 $T$，两个三元类阶最小公倍数已经等于 $T$；一般 Serre 一致性缺口未因此消失。

Let $E/\mathbb Q$ be an original non-CM curve with nonintegral invariant $J=A/D$, in lowest terms and $D>1$. Let $N$ be any product of attained Cartan prime powers at distinct primes $p>37$ for this curve. Write $k_0=\lfloor J\rfloor$. In each of the four imaginary quadratic fields and at each of the four corresponding points

$$
 F_k=\mathbb Q\big(\sqrt{(A-kD)^2-4D^2}\big),\qquad
 \xi_k+\xi_k^{-1}=J-k,\qquad k_0-1\le k\le k_0+2,

$$
choose either root. Its fractional ideal is $(\xi_k)=\mathfrak b_{k,N}^{\,N}$. Let $\mu_{k,N}$ be the order of $[\mathfrak b_{k,N}]$ in the ordinary class group of $F_k$. Root interchange inverts this class.

**Theorem.** In each of the two indicated triples,

$$
 \operatorname{lcm}(\mu_{k,N},\mu_{k+1,N},\mu_{k+2,N})=N,
 \qquad k=k_0-1,\ k_0.                                               \tag{1}

$$
In particular each triple of ordinary class-group exponents has least common multiple divisible by the full $N$. Thus if an isolated first-layer prime divides none of the three class numbers in either triple, the original exceptional image at that prime is excluded. More precisely a failure at a prime power can be checked using the orders of the three displayed classes. For each prime in a mixed $N$ its entire power must occur in some member of each triple, with the member allowed to depend on the prime. No class-number hypothesis, regulator bound, fixed Cartan field, sign of $J$, size threshold beyond $p>37$, or upper bound on the pole primes is imposed in (1).

[R2100, §§1,4–5](R2100-the-original-ideal-class-and-complete-primitive-divisor-families.md) constructs these four ordinary ideal classes, identifies the maximal global root exponent dividing $N$ in each field separately, and gives primitive divisors at both branch values for each divisor of the resulting root exponent. We use its four actual fields. Equation (1) constrains the simultaneous orders of their classes.

## Three traces with the same denominator

Fix $p^a\parallel N$. By the actual Tate conditions $D=B^p$ with $B>1$, and every $q\mid B$ satisfies $q\ne p$ and $q\equiv\pm1\bmod p$. In particular $q\ge2p-1$: an odd prime $q>3$ congruent to $1$ or $-1$ has an even multiplier of $p$ in $q\mp1$. The finite places outside $D$ see $\xi_k$ as a unit. At $q\mid D$, the two inverse roots are in $\mathbb Q_q$ with valuations $v_qD,-v_qD$, as follows from the unit numerator of $J-k$ and the two single Newton edges. This proves the asserted ideal factorization. In particular $\mu_{k,N}\mid N$. If $p^a\nmid\mu_{k,N}$, then $\mu_{k,N}\mid N/p$. Hence $\mathfrak b_{k,N}^{N/p}$ is principal; choosing a generator and absorbing a unit of the imaginary quadratic field (of order prime to $p$) gives $\xi_k=\gamma_k^p$ in $F_k$. Conversely such a root forces $\mu_{k,N}\mid N/p$. Each $\gamma_k$ has norm one since $\xi_k$ does and $p$ is odd.

Suppose there are three consecutive failures. Index their roots in the order for which the original traces increase by one, writing $t_i/D=\xi_i+\xi_i^{-1}$ for $i=0,1,2$. Then $t_{i+1}-t_i=D$, and $|t_i|<2D$. At each pole, the valuations of $\gamma_i$ are $\pm v_qB$, and it is a unit elsewhere. Consequently

$$
 \gamma_i+\gamma_i^{-1}=a_i/B,\qquad
 a_i\in\mathbb Z,\quad (a_i,B)=1,\quad |a_i|<2B.                    \tag{2}

$$
The strict inequality follows from its complex absolute value one and its nonzero pole divisor. It is important that the three fields can differ but the denominator in (2) is exactly the **same** $B$.

Write $T_m(z+z^{-1})=z^m+z^{-m}$. The recurrence $T_0=2,T_1=X,T_{m+1}=XT_m-T_{m-1}$ gives the homogeneous integer polynomial $P(X)=B^pT_p(X/B)$. Its values satisfy $P(a_i)=t_i$. The three $a_i$ are distinct and $P(X)\equiv X^p\bmod q$ at every $q\mid B$.

## Consecutive differences and the remaining pole

For $i\ne j$, $a_i-a_j$ divides $(i-j)B^p$. At a prime $q\mid B$ dividing $a_i-a_j$, its divided difference satisfies

$$
 \frac{P(a_i)-P(a_j)}{a_i-a_j}\equiv p a_i^{p-1}\not\equiv0\bmod q .

$$
Thus the $q$-adic order of the difference equals $p\,v_qB$. In particular each adjacent signed difference is an odd $p$-th power. The distance-two difference is even: modulo 2 the polynomial $P$ preserves both residue classes, since $B$ is odd, $T_p(0)=0$, and $T_p(1)=2\cos(p\pi/3)=1$. Consequently $a_2-a_0$ is twice an odd signed $p$-th power; there is just one factor of 2 because it divides $2B^p$. Therefore some nonzero signed integers satisfy

$$
 a_1-a_0=X^p,\quad a_2-a_1=Y^p,\quad a_2-a_0=2Z^p,\qquad
 X^p+Y^p=2Z^p.                                                       \tag{3}

$$
Divide out the common divisor of $X,Y,Z$. The Darmon–Merel Main Theorem, part 1, for integer solutions and $p\ge3$, says the primitive solution with no zero coordinate has $|XYZ|=1$; since $p$ is odd the three resulting numbers have the same sign. Thus $a_1-a_0=a_2-a_1=s\ne0$.

If a prime $q\mid s$, then $q\mid B$ by (3) and the adjacent divisibility. The integer polynomial second divided difference satisfies

$$
 0=\frac{P(a_1+s)-2P(a_1)+P(a_1-s)}{s^2}
       \equiv P''(a_1)\equiv p(p-1)a_1^{p-2}\pmod q .

$$
The congruence follows by expanding in integer binomial coefficients; its right hand side is nonzero by $q\ge 2p-1$, a contradiction. Therefore $s=\pm1$. For $|x|\le2$, $|T_p'(x)|\le p^2$, by $T_p(2\cos t)=2\cos(pt)$ and $|\sin(pt)|\le p|\sin t|$, with the endpoint values obtained by limits. The real mean value theorem applied between $a_0/B$ and $a_1/B$, whose images differ by one, gives $B\le p^2$.

Every $q\mid B$ satisfies $a_1^p\equiv a_0^p\bmod q$. Their ratio in the residue field is nontrivial since $a_1-a_0=\pm1$, so it has order $p$. Thus $q\equiv1\bmod p$, in particular $q\ge2p+1$. Since $(2p+1)^2>p^2$ and $B>1$, we have $B=q$ a single prime, occurring to the first power.

## Excluding even the single split pole

Fix an embedding into $\overline{\mathbb Q}_q$ and orient each $\gamma_i$ so that $v_q(\gamma_i)=-1$; changing it to its inverse does not alter (2) or any $t_i$. Write $U_i=\gamma_i^p$. For $i\ne j$ one has the exact identity

$$
  (U_i-U_j)\left(1-\frac{1}{U_iU_j}\right)
      = (U_i+U_i^{-1})-(U_j+U_j^{-1})=i-j .

$$
The factor in parentheses is a unit, and $q\nmid i-j$. Therefore

$$
 v_q((\gamma_i/\gamma_j)^p-1)=p.                                   \tag{4}

$$
If $F_i=F_j$, the chosen pole of $\gamma_i$ equals that of $\gamma_j$. Since the only other nonunit place is its conjugate zero, their ratio is a global unit in that imaginary quadratic field. The order of this root of unity divides 4 or 6, so is prime to $pq$. Reduction is injective on it, so (4) forces the ratio to be 1, contradicting the distinct traces. Thus the three imaginary quadratic fields are pairwise distinct. Their three squareclasses are independent: a product of three negative rational numbers cannot be a rational square, and pairwise relations have already been excluded. Their compositum $L$ has degree eight, and $q$ splits completely in $L$.

At the selected prime of $L$, the two residues of $\gamma_0/\gamma_1$ and $\gamma_2/\gamma_1$ belong to the cyclic group of $p$-th roots in $\mathbb F_q^\times$. Put $l=\lfloor\sqrt p\rfloor$. The $(l+1)^2>p$ products with exponent pairs in $\{0,\ldots,l\}^2$ have two equal residues. Their difference gives $(a,b)\ne(0,0)$, $|a|,|b|\le l$, with

$$
 W=\gamma_0^a\,\gamma_1^{-a-b}\,\gamma_2^b \equiv1\bmod q .

$$
By (4) the two ratio $p$-th powers lie in $1+q^p\mathbb Z_q$, and so does $W^p$, including for negative exponents. Since $p$ is a $q$-adic unit and $W\equiv1\bmod q$, this gives $v_q(W-1)\ge p$. The same holds at the complex-conjugate prime, where $W$ is inverted. This is a second, distinct prime because the local sign of each $\gamma_i$ is reversed.

At the other six primes of $L$ over $q$, the valuations of $W$ are $\pm2a,\pm2b,\pm2(a+b)$, by the independent sign changes of the three quadratic conjugations. In particular $W\ne1$ since at least one of these is nonzero. The sum of the absolute values of the negative valuations is $2(|a|+|b|+|a+b|)$. There are no other finite poles, and every archimedean conjugate of $W$ has modulus one. Apply the product formula to $W-1$, whose poles coincide with the poles of $W$. Each of the eight complex embeddings contributes at most $\log 2$, hence

$$
 2p\log q\ \le\ 2(|a|+|b|+|a+b|)\log q+8\log2,
 \qquad p\le4\sqrt p+\frac{4\log2}{\log q}.

$$
This is false for every prime $p>37$, since $4\sqrt{41}+1<41$, the last logarithmic term is less than one, and $x-4\sqrt{x}$ is increasing thereafter. It excludes the remaining case and proves (1) for each of the two triples, prime by prime. The arithmetic ingredient in (3) is H. Darmon and L. Merel, *Winding quotients and some variants of Fermat's Last Theorem*, J. reine angew. Math. **490** (1997), 81–100, Main Theorem (1), [authors' proof](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2).

The fields and the class numbers in (1) vary with the original $J$; there is no assertion that their least common multiple is absolutely bounded. Independently known constraints on these ordinary class groups can therefore be used to bound a parameter range. The arithmetic formulation below explains why this is not an additional numerical test eliminating a particular pair that already satisfies the two Tate conditions.


More generally put $G=\gcd_{q\mid D}v_qD$ and define from the denominator alone

$$
 T=\prod_{\substack{p^b\parallel G,\ p>37\\
                    q\equiv\pm1\bmod p\text{ for every }q\mid D}}p^b.

$$
Each sign may depend on $p,q$. For $T>1$, define the four signed classes with $T$ in place of $N$. Both three-class least common multiples in (1) equal **$T$**. Indeed the proof uses only $T\mid v_qD$ and the residual congruences, even at a power $p^b$ exceeding the attained representation depth. Thus every true $N$ divides this denominator-determined integer. The theorem also works arithmetically for any reduced fraction $A/D$ subject to those numerical conditions. In particular, once an individual rational $J$ and prime pass those two Tate tests, the corresponding triple cannot have all three orders deficient. The class criterion gives a way to use independently known class groups to exclude a parameter range and a divisibility theorem for the original neighboring fields. It is not an additional numerical elimination of an individual $J,p$ that has already passed the two Tate tests.
