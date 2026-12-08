# The shared real-quadratic unit exponent at the original prime and both endpoints

Let $p>37$ be an actual exceptional prime for the original negative-square parameter with signed field $M=\mathbf Q(\sqrt{-3})$. Take $P=p^h$, $h\ge1$, $u=a^{2P},v=b^{2P}$, and assume a rational half of $P_-=(-(u^2-v^2),2u(u^2-v^2))$. The positive unequal coprime bases are prime to six. Exchange $a,b$ for the other point. Every prime $q\mid ab$ satisfies the original signed congruence $q=(-3/q)\bmod p$, hence $q\ne p$, $q\ge2p-1$. The stronger congruence modulo $P$ will only be used when separately stated.

Use $XY=b$, $X,Y>1$, $(X,Y)=1$, and $3^jX^{4P}-Y^{4P}=2z^2$ at the original half; $j=1$ or $5$ and $(z,6XY)=1$. Put $t=(j-1)/2$, $\eta=\sqrt6$, $u_6=5+2\eta$, $\theta=\sqrt{-2}$, $g=(1+\theta)/(1-\theta)$, and $e=(z/3)$. The two global identities from the [norm equations](2026-12-08-norm-one-power-residues-at-both-classes-of-inert-opposite-poles.md) are
$$
 Y^{2P}+\theta z=(1+e\theta)^j\gamma^{4P},\qquad
 \beta=2z+3^t\eta X^{2P}=(2+\eta)u_6^k\delta^{4P},\quad (-1)^k=e,   \tag{1}
$$
with algebraic integers in the respective quadratic fields. There is one integer $m=2k+1$ shared by all the primes of both endpoints. Changing the generator of the fourth-power ideal changes $k$ by a multiple of $4P$.

For a quadratic algebra of discriminant prime to $q$, let $T_{D,q}$ denote the norm-one units modulo $q$ for $\sqrt D$. This cyclic group has order $q-(D/q)$, including when the algebra is split. For $A=g,u_6$ put $D_A=-2,6$ respectively and
$$
 w_A(p)=v_p(A^{p-(D_A/p)}-1)\ge1 ,
$$
in the quadratic algebra unramified at $p$, with $v_p(p)=1$. For norm-one elements the two components in the split case give the same valuation. The following restrictions involve the given prime and actual distinguished factors.

1. At every $q\mid Y$, $g\in T_{-2,q}^{p}$; at every $q\mid X$, $u_6^m\in T_{6,q}^{p}$. In both cases the group order is divisible by $p$. The corresponding statements with the given endpoint exponent $P$ also hold as power-class identities even when the group order has smaller $p$-part.
2. Write $c_1=1,c_5=3$. There is a sign $s\in\{1,-1\}$ with $z=s\bmod p^{h+1}$ for $j=1$ or $z=11s\bmod p^{h+1}$ for $j=5$. Then
$$
             m\equiv s c_j\bmod p^{\max(0,h+1-w_{u_6}(p))}.         \tag{2}
$$
If $w_g(p)<h+1$, then $s=e$ for $j=1$ and $s=-e$ for $j=5$. In particular when $w_{u_6}(p)=1$ every $q\mid X$ has $u_6\in T_{6,q}^{P}$, and the opposite $11\bmod24$ unit-slope condition uses one of the four specific residues $\pm1,\pm3\bmod P$.
3. If $p\mid m$, then $(3/p)=1$ and $w_{u_6}(p)\ge h+1$. More precisely if $p^l\mid m$, $1\le l\le h$, then $X$ is a product of at least $l+1$ pairwise coprime factors greater than one. Its primes in these factors have exact norm-one orders $1,p,\dots,p^l$ for the integral generator identified below. Thus a prime power $X$ already excludes $p\mid m$ unconditionally within the original family. When $p=5\bmod12$, or $\omega(X)=1$, or $w_{u_6}(p)<h+1$, every $q\mid X$ must have $u_6\in- T_{6,q}^{4P}$, in particular $u_6\in T_{6,q}^P$. Indeed $m$ is then odd and prime to $P$, so its class exponent is invertible modulo $4P$ with odd inverse.

## At the tested factors

If $q\mid Y$, then $(6/q)=1$ by the original primitive equation. The first left member in (1) reduces to $\theta z$, whose ratio with its conjugate is $-1$. Neither factor vanishes in the relevant quadratic algebra: $q\nmid 2z$. The ratio on the other side is $g^{ej}(\gamma/\bar\gamma)^{4P}$. As $j=1,5$ is prime to $P$ and $-1$ is a $P$th power, $g$ is a $P$th power in $T_{-2,q}$. The exact class modulo $(4P)$th powers satisfies $g^{ej}=-1$ there. Since $ej$ is invertible modulo $4P$ and has odd inverse, this yields $g\in- T_{-2,q}^{4P}$.

If $q\mid X$, then $(-2/q)=1$. Now $\beta$ reduces to the rational unit $2z$. Its conjugate ratio is $1$, whereas (1) gives $-u_6^m(\delta/\bar\delta)^{4P}$. This puts $u_6^m$ in $T_{6,q}^{P}$ with class $-1$ modulo $(4P)$th powers. In either case the corresponding $\gamma/\bar\gamma$ or $\delta/\bar\delta$ is a unit because the norm of the corresponding generator is a unit here. At $q\mid Y$ the two signs $(-2/q),(-3/q)$ agree because $(6/q)=1$; at $q\mid X$ the same holds for $(6/q),(-3/q)$ because $(-2/q)=1$. Thus the order of the relevant group is divisible by $p$ from the original Tate sign.

## At the original prime itself

Since every prime dividing $XY$ is $\pm1\bmod p$, both $X,Y$ are $\pm1\bmod p$. Raising to $2P$ gives $X^{2P}=Y^{2P}=1\bmod p^{h+1}$. Therefore $z^2=(3^j-1)/2\bmod p^{h+1}$. The right side is $1$ or $121$, with the two simple roots claimed above since $p>37$. The elements $\beta,\bar\beta,\delta,\bar\delta$ are all $p$-adic units, as are the two members and the generators in the other norm equation.

For $j=1$, the ratio $\beta/\bar\beta$ at this precision is that of $2s+\eta$, namely $-u_6^s$. For $j=5$, it is that of $22s+9\eta$, namely $-u_6^{3s}$ since $22+9\eta=(2+\eta)u_6$. By (1) this gives $u_6^{m-sc_j}(\delta/\bar\delta)^{4P}=1\bmod p^{h+1}$. Take the power $n=p-(6/p)$ to kill the residue of the norm-one unit $\delta/\bar\delta$. Its $4Pn$th power is then $1\bmod p^{h+1}$. For every nonzero integer $d$, the unit $u_6^n=1+O(p)$ satisfies
$$
 v_p(u_6^{nd}-1)=w_{u_6}(p)+v_p(d)
$$
by binomial lifting in an unramified algebra at the odd prime $p$. This proves (2), including when the exponent difference is zero. Only the power $n$ kills the residue part of the arbitrary unit. The analogous ratio on the left of the first equation (1) is $g^s$ for $j=1$ and $g^{-5s}$ for $j=5$, using $(1+\theta)^5=1-11\theta$. Applying the same argument to $\gamma/\bar\gamma$ shows that a mismatched sign would give $p^{h+1-w_g(p)}\mid 2j$, impossible if $w_g(p)<h+1$.

If $w_{u_6}(p)=1$, (2) makes $m$ prime to $p$, so the tested-factor identity above yields the full $P$th power of $u_6$. More generally $p\mid m$ forces $w_{u_6}(p)\ge h+1$ because $c_j=1,3$ is a unit. These statements use only the first-level signed congruences of the pole primes. If a true signed Cartan containment modulo $P$ gives all primes of $XY$ congruent to $\pm1\bmod P$, the two ordinary integer powers $X^{2P},Y^{2P}$ are even $1\bmod p^{2h}$. The unknown $4P$th power of the norm-one unit in (1) still has only the automatic $h+1$ precision after its residue is killed, so (2) is asserted at the proved precision.

## The integral descent when $p$ divides $m$

Suppose $1\le l\le h$ and $p^l\mid m$. For $0\le i\le l$ put
$$
 \Gamma_i=(2+\eta)u_6^{(m/p^i-1)/2}\delta^{4P/p^i}
          =x_i+y_i\eta\ \in\mathbf Z[\eta] .
$$
All unit exponents are integers, also for negative $m$, since $m/p^i$ is odd. Since $(2+\eta)^2=2u_6$ and $N(\delta)=\pm Y$, one obtains
$$
 \Gamma_0=\beta,\quad \Gamma_i^p=2^{(p-1)/2}\Gamma_{i-1},\quad
 N(\Gamma_i)=-2Y^{4P/p^i}.
$$
The assertion about $N(\delta)$ follows by taking norms in (1), since $N(2+\eta)=-2$ and $N(u_6)=1$. At the real embedding $\eta>0$ the element $\Gamma_i$ is positive and at the other embedding it is negative, so $y_i>0$. Each $x_i$ is even and $y_i$ odd by the norm modulo two and four. No odd prime ideal can divide both $\Gamma_i$ and $\bar\Gamma_i$: raising to $p^i$ would make it divide both $\beta$ and $\bar\beta$, whose norm factorization in (1) has no such divisor. In particular, whenever an odd rational prime divides $y_i$, both $\Gamma_i,\bar\Gamma_i$ are units at its prime ideals.

Define $A=\Gamma_i/\sqrt2=(x_i/2)\sqrt2+y_i\sqrt3$ and $B=\bar\Gamma_i/\sqrt2$, algebraic integers. Their product is $-Y^{4P/p^i}$, and $(A+B)^2=2x_i^2$. The exact difference identity is
$$
 L_i=\frac{A^p-B^p}{A-B}=\frac{y_{i-1}}{y_i}
    =\sum_{r=0}^{(p-1)/2}\binom{p-1-r}{r}
       (2x_i^2)^{(p-1)/2-r}Y^{4Pr/p^i}.                            \tag{3}
$$
Indeed the polynomial quotient obeys $U_n=(A+B)U_{n-1}-AB U_{n-2}$ with $U_1=1,U_2=A+B$. The displayed integer expansion follows by induction and its constant term in $x_i$ is $Y^{2P(p-1)/p^i}>1$. Thus $L_i>1$ and every $y_i$ divides $y_0=3^tX^{2P}$ with positive quotient. This already shows $p\nmid y_i L_i$ since $p\nmid X$.

For any odd $q\mid y_i$, $A=B$ modulo each prime over $q$ and both are units. Hence $L_i=pA^{p-1}\ne0\bmod q$, since $q\ne p$. The same applies at three regardless of whether it divides $y_i$, because $A-B=2y_i\sqrt3$ vanishes modulo the prime above three and $A,B$ are units by their product. At two $L_i$ is odd since $y_i,y_{i-1}$ are odd. It follows that $(y_i,L_i)=1$, $3\nmid L_i$. Induction from $y_0=3^tX^{2P}$ gives
$$
 \begin{split}
 &y_i=3^t W_i^{2P},\qquad L_i=Z_i^{2P},\qquad
 W_0=X,\quad W_{i-1}=W_iZ_i,\quad (W_i,Z_i)=1,\\
 &3^j W_i^{4P}-Y^{4P/p^i}=2(x_i/2)^2.                            \tag{4}
 \end{split}
$$
The second line is the norm equation for $\Gamma_i$. Here $Z_i>1$. Also $W_i>1$: otherwise the second line would give $Y^{4P/p^i}\le3^j\le243$, whereas $Y>1$ is prime to six, so $Y\ge5$. This gives $l+1$ pairwise coprime nontrivial factors $W_l,Z_l,\dots,Z_1$ of $X$.

For $q\mid Z_i$, all generator ratios $\Gamma_d/\bar\Gamma_d$ are units in the quadratic algebra at $q$, since $q\mid X$ implies $q\nmid 6Y$. The ratio for $d=i-1$ is $1\bmod q$ and that for $d=i$ is not $1$, since $q\mid y_{i-1}$ and $q\nmid y_i$. Successive $p$th powers give the preceding ratios. Thus $\Gamma_l/\bar\Gamma_l$ has **exact** order $p^{l-i+1}$ at every $q\mid Z_i$, while its order is one at every $q\mid W_l$. Each step also gives the exact valuation $v_q(L_i)=2P v_q(X)$ at $q\mid Z_i$.

Finally reduce (3) modulo the original $p$. The polynomial identity $A^p-B^p=(A-B)^p$ in characteristic $p$ gives
$$
  L_i=(A-B)^{p-1}=(12y_i^2)^{(p-1)/2}=(3/p)\bmod p.
$$
On the other hand all primes of $Z_i$ are original pole primes in $X$, congruent to $\pm1\bmod p$. Thus $L_i=Z_i^{2P}=1\bmod p$. This proves $(3/p)=1$ whenever $p\mid m$. In particular, on the actual $p=5\bmod12$ branch the quadratic character excludes this divisibility without a depth hypothesis or computation. The proof of (3)–(4) uses no primitive-divisor theorem.

## Consequences for one prime and for two endpoints

At a prime $q=23\bmod24$ dividing $a$, an opposite half $P_-$ requires $g\in T_{-2,q}^{4P}$ by the [inert opposite-pole theorem](2026-12-08-norm-one-power-residues-at-both-classes-of-inert-opposite-poles.md). For $P_+$ the same prime is on its tested endpoint and must divide its distinguished $Y$, since $(-2/q)=-1$ excludes $X$. The tested condition $g\in- T_{-2,q}^{4P}$ is the very same condition here: $8\mid q+1$ implies $-1$ is a $(4P)$th power in this cyclic group because $P$ is odd. Thus a single prime failing the full $(4P)$th-power test excludes both halves even without a reduction-order witness for $G$. At $q=5\bmod24$ the opposite half already fails $(3/q)=1$ and the tested half again requires $g\in- T_{-2,q}^{4P}$. These two implications use the two geometric norm equations and the indicated primes.

At every $q=11\bmod24$ dividing $a$ the opposite half gives $u_6^m=u_2^{\pm2}$ modulo $T_q^{4P}$, $u_2=3+2\sqrt2$. This is the very same $m$ as at every tested $r\mid X$. For example, if a prime $r=11,17\bmod24$ of $b$ has $u_6\notin T_{6,r}^{p}$, it must divide $X$ because $(6/r)=-1$, and the tested condition forces $p\mid m$. Consequently $u_2$ must be a $p$th power at every opposite $q=11\bmod24$, since $m$ is divisible by $p$ and $2$ is invertible modulo $p$. If each endpoint contains a prime $11\bmod24$ where both $u_6,u_2$ are non-$p$th powers, neither half exists, by applying the same contradiction in both directions. These cross-endpoint statements use the one integer in (1) for a proposed half; they impose no identity between exponents belonging to different halves.

Suppose now $w_{u_6}(p)<h+1$. In the cyclic order-$p$ quotient at an opposite prime $q=11\bmod24$ with $q=-1\bmod p$ and $[u_6]\ne0$, the locally computed slope $2[u_2]/[u_6]$ must lie in $\{\pm1,\pm3\}\bmod p$ by (2). On the tested side of the other half this same prime must divide $X$, and $[u_6]\ne0$ is impossible since $p\nmid m$. Thus a single such prime with slope outside this four-element set excludes both halves, independently of the parity of the order of $G$. For a fixed $p$ with the depth hypothesis these primes have positive relative density, and can have both reference Frobenii of eigenvalues $1,-1$, by the two independent unit characters in the [inert-pole calculation](2026-12-08-norm-one-power-residues-at-both-classes-of-inert-opposite-poles.md). Odd order of $G$ can also be imposed throughout a positive-density realization: in the order-prescription proof there use the Frobenius class of $5498099$ on the fixed $2$-power division and preimage fields. The certified odd order supplies a rational $2^e$-preimage for $e=v_2(q_0+1)$ and the fixed next torsion level preserves $e$. This field is unramified outside two and three, so the disjointness proof applies with the new class as well. The single-class exclusions on both endpoints, or the pair of cross-endpoint witnesses, supply the two independent unramified quadratic classes under the established cubic-field and dyadic hypotheses $F_C$ cubic, $v_2(u^2-v^2)\ge8$. For the matched rational two-Selmer conclusion use $v_2(u^2-v^2)\ge9$.

For the individual example $p=41$ one has $(6/41)=-1$ and
$$
 (5+2\sqrt6)^{42}=1+1312\sqrt6\bmod 41^2,
$$
so $w_{u_6}(41)=1$. Either one of $5498099,10522403$ in $a$ suffices to exclude both halves in the original family. The certified slopes of the previous note are $\pm36$ and $\pm23$, respectively, both disjoint from $\{\pm1,\pm3\}\bmod41$. At each prime the order of $G$ is odd and both good traces for $F,B$ are zero modulo $41$. These arithmetic examples concern the specified prime tests. No scan over exceptional primes is used in the theorems.

The single original-prime calculation is reproducible with the following integer arithmetic.

```javascript
let a=5n,b=2n,r=1n,s=0n,e=42,n=1681n;
while(e) {
  if(e%2) [r,s]=[(r*a+6n*s*b)%n,(r*b+s*a)%n];
  [a,b]=[(a*a+6n*b*b)%n,(2n*a*b)%n];
  e=Math.floor(e/2);
}
if(r!==1n || s!==1312n) throw Error('local norm-one depth');
```
