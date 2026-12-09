# A nonempty opposite endpoint and two forced twists of an original half

Let $p>37$ be an original exceptional prime with signed Cartan field $M=\mathbf Q(\sqrt{-3})$, and take the genuine negative-square parameter with a rational half of $P_-$. Write $u=a^{2P},v=b^{2P}$, $P=p^h,\ h\ge1$, with $a,b$ positive and coprime to one another and to six. The [ordered factorization](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md) gives $b=XY$, with $X,Y>1$ and coprime, and $j=1+4e_3$ with $e_3=0$ or $1$. For a half of $P_+$, interchange $a,b$ everywhere below.

**Theorem.** There is a signed integer $w$ such that

$$
                       w^2+2a^{2P}=3^{1+2e_3}X^{4P}.                  \tag{1}

$$
In particular $a>1$, for all original $p>37$ and every half index. Furthermore the twist of the fixed curve $y^2=x^3-6x$ by $3^{e_3}a$ has positive Mordell–Weil rank over $\mathbf Q$. In the rational two-isogeny descent on this twist the positive square class $3$ is represented by a point of infinite order.

To check (1), take the [actual same-index normalization](R2119-the-same-mordell-weil-index-at-both-endpoints-of-an-original-rational-half.md). Equivalently these are the original binary forms and the $2,3$ normalization of R2117. With coprime $c,d$, write

$$
 \begin{split}
  A&=c^2+2cd+3d^2=2^{e_2}3^{2e_3}X^{2P},\\
  B&=c^2-2cd-5d^2=2^{e_2}Y^{2P},\\
  L&=c^2-3d^2,\qquad |L|=2^{e_2}3^{e_3}a^P .
 \end{split}

$$
The identity of binary quartics

$$
  3A^2-2L^2=(c^2+6cd+3d^2)^2,\qquad c^2+6cd+3d^2=4L-3B

$$
shows that $w=(4L-3B)/(2^{e_2}3^{e_3})$ is an integer. Indeed both terms are divisible by the specified denominator, including when $e_3=1$. Division gives (1), with the further exact sign $w=4\,\operatorname{sgn}(L)a^P-3^{1-e_3}Y^{2P}$.

Suppose $a=1$. The fourth-powerfree part of $w^2+2$ is exactly $3$ or $27$, since $1+2e_3$ is one or three. De Weger's Theorem 1 says that any integer whose square plus two has fourth-powerfree part at most $100$ has absolute value at most $59$. Applying it to $|w|$ gives $3X^{4P}\le59^2+2$. This contradicts $X>1,\ P\ge41$. Thus the original endpoint opposite the tested factorization contains a prime as well. This argument gives the unconditional exclusion at the opposite endpoint; the earlier [square-endpoint theorem](R2117-no-square-endpoint-at-any-original-half-index.md) excludes a square on the tested endpoint, namely $b$ in this orientation.

The primary input is B. M. M. de Weger, *On the fourth-powerfree part of $x^2+2$*, Glasgow Math. J. 40 (1998), 299–310, Theorem 1 on p. 300. Its complete list includes both possible fourth-powerfree parts here. [Author's paper](https://math.deweger.net/papers/%5B26%5DdW-Fourth-GlssgMJ%5B1998%5D.pdf)

For the rank assertion put $Z=3^{1+2e_3}$. Equation (1) gives the rational point

$$
             Q=(ZX^{2P},\,ZX^P w)
       \quad\text{on}\quad y^2=x^3-2Za^{2P}x .

$$
This is the twist of $y^2=x^3-6x$ by $3^{e_3}a^P$. Since $P$ is odd it is rationally isomorphic to the indicated twist by $3^{e_3}a$; the scaling factor $a^{(P-1)/2}$ divides the $x,y$ coordinates by its square and cube, respectively. For any prime $q\mid X$ the displayed model has good reduction since $q\nmid6a$. Its points $Q$ and $T=(0,0)$ have the same reduction there. They are distinct over $\mathbf Q$. Therefore $Q-T$ is a nonzero point in the kernel of reduction over $\mathbf Q_q$. As $q\ge5$, the formal logarithm is injective on that kernel, so $Q-T$ has infinite order. The two-isogeny square-class map sends $Q$ to $[x(Q)]=[3]$. This class and the class $[-6]$ of $T$ are distinct and independent in $\mathbf Q^\times/\mathbf Q^{\times2}$. In particular a rank-zero calculation for **both** twists with parameters $a$ and $3a$ excludes the given orientation without choosing $e_3$ in advance. This uses the true opposite endpoint; the possible ranks of these twists still vary with its square class.

## Two simultaneous twist conditions and a bounded squarefree part at the opposite endpoint

Write $a=A_0d_0^2$ with $A_0$ positive and squarefree. Set $D=3^{e_3}A_0,\ s=\operatorname{sgn}(L)$, and form the rational numbers

$$
       t=\frac{d_0 a^{(P-1)/2}}{Y^P},
       \qquad x=3^{e_3}\Big(\frac XY\Big)^P .

$$
Expanding the previous binary quartic identity with $w=4s a^P-3^{1-e_3}Y^{2P}$ gives

$$
                           x^4=6D^2t^4-8sDt^2+3.                      \tag{2}

$$
In addition to the point above on the CM twist by $D$, there is an infinite-order point of square class $6$ on a specified twist of the fixed non-CM curve
$E^\sharp:y^2=x^3-8x^2+18x$. More precisely,

$$
      R=(6D^2t^2,\,6D^2t x^2)
       \quad\text{lies on}\quad
      (E^\sharp)^{(sD)}:y^2=x^3-8sD x^2+18D^2x .

$$
Substitution gives exactly (2). Every $q\mid Y$ is prime to $6D$ and the discriminant of this equation; at each such prime $v_q(x(R))=-2P v_q Y$. Thus $R$ is a nonzero formal point over $\mathbf Q_q$, and is nontorsion. In the rational two-isogeny descent the class $[6]$ of $R$ and the class $[18]=[2]$ of $(0,0)$ are independent. This gives two simultaneous rational-rank conditions for the same $D$, also when its prime divisors vary. If preferred, the sign of the second twist is determined by $A_0,e_3$ at three: $L/(2^{e_2}3^{e_3})=s a^P$; (2) gives $s=(A_0/3)$ when $e_3=0$, and $s=-(A_0/3)$ when $e_3=1$. For the second assertion divide (2) by $3$, substitute $x=3(X/Y)^P,\ D=3A_0$, and reduce modulo three; $t$ is a unit there. The notation $(A_0/3)$ denotes the quadratic character of $\mathbf F_3^\times$.

For each fixed $A_0$, there are finitely many of these original $a,b,X,Y,p,h,N$, including when $A_0=1$ and the prime divisors of $a$ can vary. Indeed (2), with fixed $D,s$, is a smooth plane quartic after homogenization: its points at infinity have two nonzero coordinates and nonzero $x$-derivative, and the binary quartic $6D^2T^4-8sDT^2+3$ has four distinct nonzero roots (its quadratic discriminant in $T^2$ is $-8D^2$). Its genus is three. [Faltings' finiteness theorem](https://doi.org/10.1007/BF01388432) (Invent. Math. 73 (1983), 349–366, with the [1984 erratum](https://link.springer.com/content/pdf/10.1007/BF01388572.pdf)) gives finitely many rational $x,t$. For an actual point, the positive reduced rational $x/3^{e_3}=(X/Y)^P$ is different from one, so some nonzero prime valuation is divisible by $P$. Every such point therefore permits only finitely many $P,X,Y$, since $X,Y$ are coprime. Recover $a>0$ from $a^P=A_0 t^2Y^{2P}$, then $b=XY$ and the rational abscissa of $[N]H$ on the fixed curve in the normalization. Since $H$ is nontorsion, each abscissa gives at most two indices. Taking $A_0=1$, all sufficiently large original $p$ thus force the opposite endpoint to have a prime of odd exponent, in addition to the unconditional such prime on the tested endpoint from the square-endpoint theorem. Each of the two primes is at least $2p-1$ by the original signed pole congruences. This last finiteness argument gives no numerical threshold. The assertion $a>1$ proved above applies to every $p>37$.
