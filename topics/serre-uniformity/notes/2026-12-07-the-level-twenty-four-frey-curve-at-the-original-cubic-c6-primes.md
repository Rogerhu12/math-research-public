# The level-24 Frey curve at the primes of the original cubic-$c_6$ locus

Let $E/\mathbf Q$ be non-CM, $c_6(E)\in\mathbf Q^{\times3}$ and $p>37$ exceptional for $E$. Let $K$ be the original quadratic Cartan field and $J=m/n$ in lowest terms, $n>0$. Then:

* $p\equiv2\bmod3$. If $m$ is a signed cube then $p\equiv11\bmod12$.
* $5,7,11,13$ split in $K$ and $3$ does not remain inert. The ideal class of either prime of $K$ above $5$ has order at least $6$. In particular the entire locus with $h_K\le5$ has surjective mod-$p$ image for every $p>37$.
* $n>1$. There is an actual congruence with the unique weight-two eigenform of level $24$ for a Frey curve determined by the same $J$. Below we give the remaining $2,3$ valuations and the constraints from the symplectic type of that congruence.

All numerators and denominators are allowed. In the first bullet the condition on the prime by itself excludes every $c_6$-cube input with $p\equiv1\bmod3$.

## Factorization and integral endpoints

Use the factorization of the [original cubic-$c_6$ point](2026-12-07-the-split-prime-at-three-and-supersingular-specializations-for-an-original-cube-c6.md). Write $(J-1728)/J=(b/a)^3$ with coprime nonzero integers $a,b$, and put
$$
 X=a-b,\qquad W=a+b,\qquad Q=a^2+ab+b^2,\qquad J=\frac{1728a^3}{XQ},\qquad 3W^2=4Q-X^2.
$$
The actual Tate theorem for $E$ makes $n=B^p$, $(B,6p)=1$, and every prime divisor of $B$ is congruent to $1$ or $-1\bmod p$. With $i=v_2(XQ)$ and $j=v_3(XQ)$ one has $0\le i\le6$, $j\in\{0,2,3\}$. The preceding proof by Bennett–Skinner Theorems 1.1 and 1.2 excludes $j=0$ when $B>1$. If $B=1$, then $Q=1$ or $3$. Indeed $Q$ is odd and $v_3(Q)=1$ when $3\mid X$, zero otherwise. The identity $4Q=(2a+b)^2+3b^2$ lists the nonzero coprime pairs, omitting $a=b$. They give exactly $J=864,192,1536$. For each use the rational model
$$
 y^2+xy=x^3-\frac{36x+1}{J-1728}.
$$
Its discriminant is $J^2/(J-1728)^3$. Each of $J,J-1728$ is supported on $2,3$, so for these representatives the projective representation is unramified outside $2,3,p$. The Cartan field is unramified also at $p$ by R15. The four imaginary quadratic possibilities $\mathbf Q(\sqrt{-d})$, $d=1,2,3,6$, are all inert at $23$. Direct point counts at $23$ give respectively $4,-8,6$ for $J=864,192,1536$. These can be checked as the negative sum over $x\bmod23$ of the quadratic symbol of $x^2+4(x^3-(36x+1)/(J-1728))$. None can be the trace of an element of the outer Cartan coset modulo $p$. Twisting preserves the projective representation. This disposes of the entire integral boundary.

For $j=2,3$ write
$$
 X=2^i3^{j-1}u^p,\quad Q=3v^p,\quad (u,v)=1,\quad(uv,6)=1,\quad |u|v=B>1.
$$
Here $u$ is signed and $v>0$. The original local argument in the preceding note gives $3$ ramified in $K$ for $j=2$ and split for $j=3$. If $m$ is a signed cube, inspection of the valuations of $m=\operatorname{sgn}(X)1728 a^3/(2^i3^j)$ gives $j=3$, $i=0,3,6$.

## All possible residual systems at the same point

The row $i=1$ would give $v_2(J)=5$ since $a,b$ are then odd. We justify its exclusion directly for any exceptional $E$. If a potentially good $2$-adic elliptic curve has $v_2(J)>0$ prime to $3$, the identity $v_2(\Delta)=3v_2(c_4)-v_2(J)$ shows its good-reduction ramification index is divisible by $3$. Its projective inertia thus contains a three-cycle and embeds both in the projective supersingular automorphism group $A_4$ and in a dihedral group. Such a subgroup is $C_3$: $A_4$ has no subgroup $S_3$ and is not a subgroup of a dihedral group. The full finite inertia on a prime-to-two Tate module is therefore $C_3$ or $C_6$ (the preimage of a $C_3$ in the binary tetrahedral group is cyclic). The character projecting to its possible central order-two factor is invariant under the decomposition group. It extends to the decomposition group by the vanishing of $H^2(\widehat{\mathbf Z},\mathbf Z/2)$, and a quadratic twist removes it. Over the completed maximal unramified field the twist therefore acquires good reduction in ramification index $3$. In its good equation $v_2(a_1)>0$ by supersingularity. The identity
$$
 c_4=a_1^4+8a_1^2a_2+16a_2^2-24a_1a_3-48a_4
$$
shows $v_2(J)=4,8,$ or at least $12$ according as $v_2(a_1)=1/3,2/3,$ or at least $1$, with the valuation normalized by $v_2(2)=1$. This excludes $5$.

For $i=0$ use $3^{2j-3}(-u^2)^p+4v^p=W^2$. For $i\ge2$ use
$$
 v^p+2^{2i-2}3^{2j-3}(-u^2)^p=(W/2)^2 .
$$
In either equation the signed power variables and their coefficients satisfy the pairwise primitivity of Bennett–Skinner §2. In fact any common odd divisor of $W$ and $X$ or $Q$, other than $3$, would divide both $a,b$; $W$ is a unit at $3$, and the square variable $W$ or $W/2$ is odd in the respective rows. The condition $|u|v>1$ gives absolute irreducibility. Since $p\nmid6$, Corollary 3.1 and Lemmas 3.2–3.3 give weight two and trivial nebentypus, including the condition at $p$. The odd part of the lowered level is $3$.

| $i$ | even coefficient and its variable | case in §2 | possible residual levels |
|---|---|---|---|
| $0$ | $4$, $v$ | (iii) | $12$ for $v\equiv-1\bmod4$, $24$ for $v\equiv1\bmod4$ |
| $2$ | $4\,3^{2j-3}$, $-u^2$ | (iii) | $24$ since $-u^2\equiv3^{2j-3}\bmod4$ |
| $3$ | $16\,3^{2j-3}$, $-u^2$ | (iv) | $24$ |
| $4$ | $64\,3^{2j-3}$, $-u^2$ | (v) | $3$ |
| $5,6$ | $2^{2i-2}3^{2j-3}$, $-u^2$ | (v) | $6$ |

These entries use the additional factor $2$ from $\operatorname{rad}(AB)$ in the authors' level formula. Levels $3,6,12$ have zero cusp space. At level $24$ the dimension is one, and the optimal curve is
$$
 A:\ y^2=(x-1)(x-2)(x+2).
$$
For instance this is the rational isogeny class of $X_0(24)$, with [curve 24a1](https://www.lmfdb.org/EllipticCurve/Q/24a/). The formulas and level lowering are [Bennett–Skinner, §2, Lemmas 2.1, 3.2–3.3, Proposition 4.1](https://doi.org/10.4153/CJM-2004-002-2).

There is one convenient model for comparisons at all odd primes different from $3$:
$$
 G:\ y^2=x\left(x^2+Wx-X^2/12\right).
$$
If $i=2,3$, the authors' $E_2$ has $a_2=\pm W/2$, $a_4=-X^2/48$, so $G$ is its twist by $2$ or $-2$. If $i=0$, $E_2$ has $a_2=\pm W$, $a_4=v^p$; quotienting by $(0,0)$ gives $a_2=\mp2W$, $a_4=W^2-4v^p=-X^2/3$, a twist of $G$ by $2$ or $-2$. Thus at every $q\nmid6pXQ$ the trace of $G$ is congruent up to sign to $a_q(A)$ modulo $p$. The identification with $A[p]$ before these twists and this $2$-isogeny is that of the respective Bennett–Skinner Frey curve.

## The three comparison primes and the original $7$-discriminant

Let $q=5,7,11$. They are all prime to $XQ$ since $q<p-1$. If $q\mid ab$, then $X^2\equiv W^2\bmod q$, with $W$ a unit. Hence $G$ has good reduction equal to a quadratic twist of
$$
 H:\ y^2=x(x^2+x-1/12).
$$
The two fixed curves have the following traces, obtained by the finite sum $-\sum_{x\in\mathbf F_q}(\frac{f(x)}q)$ for each displayed cubic $f$.

| $q$ | $5$ | $7$ | $11$ |
|---|---:|---:|---:|
| $a_q(A)$ | $-2$ | $0$ | $4$ |
| $a_q(H)$ | $0$ | $4$ | $0$ |

The squared traces differ modulo every $p>37$. Thus $(ab,5\cdot7\cdot11)=1$. At all three primes the original $J$ is different from $0$ and $1728$ modulo $q$, and its displayed rational model has good reduction. It is ordinary at all three primes. Indeed for $y^2=x^3+Ax+B$ in characteristic $q$, the Hasse invariant is the coefficient of $x^{q-1}$ in $(x^3+Ax+B)^{(q-1)/2}$. For $q=5,7,11$ these coefficients are respectively $2A,3B,20AB$. Its integral Frobenius trace is then nonzero and has absolute value at most $2\sqrt q<p$. The projective representation is unramified, and an outer Cartan element has trace zero. Hence all three primes split in $K$.

At $7$ the nonzero ratio $b/a$ has cube $-1$, since its cube differs from $1$. Therefore $J\equiv864\equiv3\bmod7$. Counting in the good model above gives $a_7=-1$ (quadratic twisting can change the sign). The Frobenius discriminant is $1-28=-27$. Its nonzero trace puts it in the nonsplit Cartan, and its discriminant is nonzero modulo $p$. A non-scalar element of this Cartan has irreducible characteristic polynomial. It follows that $(-3/p)=-1$, which is $p\equiv2\bmod3$. This uses the residual congruence only for the auxiliary curve and the nonsplit-Cartan condition only for the original curve.

At $13$ the same Hasse coefficient is $20A^3+15B^2$, giving exactly one supersingular invariant, $J\equiv5$. This invariant would give $(J-1728)/J\equiv9\bmod13$, whereas the nonzero cubes modulo $13$ are $1,5,8,12$. Thus the original $J$ is ordinary even when its reduction is $0$ or $1728$. To include these possible stacky reductions in the splitting conclusion, suppose $13$ does not split in $K$. If $K$ is inert, any degree-one lift of Frobenius is outer, and if $K$ is ramified one can multiply a Frobenius lift by inertia to make it outer. Choose such a lift $g$. Modulo the kernel of inertia on a prime-to-$13$ Tate module, inertia is finite by potential good reduction. The closure generated by $g$ maps isomorphically to the residual $\widehat{\mathbf Z}$: its powers give the continuous section taking $1$ to $g$. Its preimage is an open subgroup giving a finite totally ramified extension on which the curve has good reduction by the Néron–Ogg–Shafarevich criterion. The chosen $g$ is a degree-one Frobenius of that good model over $\mathbf F_{13}$. Its ordinary trace is nonzero of absolute value at most $2\sqrt{13}$, a contradiction. This establishes splitting at $13$.

## A verified class-group consequence

Write $K=\mathbf Q(\sqrt{-d})$ with $d>0$ squarefree. If a prime $\mathfrak l\mid5$ has order $e\le5$ in the ideal class group, let $\mathfrak l^e=(\alpha)$. Its conjugate is a different prime power, so $\alpha\notin\mathbf Q$ and $5\nmid t=\operatorname{Tr}(\alpha)$. Then $1\le|t|<2\sqrt{5^e}$ and
$$
 d=\operatorname{sf}(4\cdot 5^e-t^2).
$$
The following finite integer certificate includes square divisors of the raw trace discriminant. Each entry is the set of distinct $d$ remaining after the conditions at $3,7,11$, before testing $13$.

| $e$ | positive $|t|$ bounded above by | $d$ after $3$ noninert, $7,11$ split |
|---:|---:|---|
| 1 | 4 | none |
| 2 | 9 | $6$ |
| 3 | 22 | none |
| 4 | 49 | $6,41$ |
| 5 | 111 | $12491,761,8531,5939,1361,131$ |

One verification takes each nonmultiple $t$ of $5$ in the displayed interval, divides $4\cdot 5^e-t^2$ by all its square factors, discards $d\equiv1\bmod3$, and retains $-d\bmod7$ in $\{1,2,4\}$ and $-d\bmod11$ in $\{1,3,4,5,9\}$. Neither $-6$ nor $-41$ is a square modulo $13$. For $e=5$ the test at $13$ leaves precisely $d=8531,1361,131$, obtained from $|t|=63,84,102$. Their elimination uses the contact comparison below.

## Symplectic signs at $2$ and $3$ in the same Frey curve

For the surviving rows the model $E_2$ used above has minimal discriminant valuations
$$
 (v_2(\Delta),v_3(\Delta))=
 \begin{cases}
 (4,2j-3)&i=0,\\
 (4,4j-6)&i=2,\\
 (8,4j-6)&i=3 .
 \end{cases}
$$
Indeed the discriminant in Bennett–Skinner Lemma 2.1(a) is $B_0^2 A_0(xy^2)^p$ in their case $E_2$, where $A_0,B_0$ are the coefficients in the appropriate primitive equation. Both valuations are less than $12$ and the integral model is minimal at these places. At $3$ the reduction is multiplicative. For $A=24a1$ the corresponding valuations are $(8,2)$ with multiplicative reduction at $3$.

The $2$-adic inertial field of $A[p]$ has group $\mathrm{SL}_2(\mathbf F_3)$ for all these $p$. Indeed $v_2(\Delta(A))=8$ forces divisibility of the good-reduction ramification index by $3$. A subgroup of the binary tetrahedral group with three-part has order $3,6$ or $24$: an order-$12$ subgroup would have index two, although the abelianization is $C_3$. If the order were $3$, inertia would be tame and the conductor exponent would be $2$. If it were $6$, its central quadratic character extends locally as above. After removing it, the representation would be tame. The Swan conductor of the original representation would consequently be twice that of the scalar quadratic character, an even integer; its conductor exponent would again be even, since the order-three inertia has no invariant line. Both possibilities contradict $v_2(N(A))=3$. The global isomorphism $E_2[p]\simeq A[p]$ gives the same local inertial field. By [Freitas, Theorem 4 and Lemma 1](https://ems.press/content/serial-article-files/43415#page=2), the unique symplectic sign of this isomorphism at $2$ is $(2/p)$ for $i=0,2$ and $+1$ for $i=3$. The criterion uses equality of the valuations modulo $3$ when $(2/p)=-1$. The multiplicative criterion of [Freitas–Kraus, Theorem 13](https://doi.org/10.1090/memo/1361) gives the sign $(v_3(\Delta(E_2))/2\,/p)$ at $3$, where the numerator denotes the indicated element of $\mathbf F_p^\times$. Both discriminant valuations are nonzero modulo $p$. The multipliers at the two places belong to one global isomorphism, so these signs agree. Consequently $j=3$, $i=0,3$ requires $(3/p)=+1$; $j=2$, $i=2$ requires $(2/p)=+1$; and $j=3$, $i=2$ requires $(6/p)=+1$. When $m$ is a signed cube the only surviving rows are $j=3$, $i=0,3$, hence $(3/p)=+1$ and $(-3/p)=-1$ simultaneously. This is exactly $p\equiv11\bmod12$.

## A mandatory ramified prime in the original cubic contact

There is a prime $q\ge17$, $q\ne p$, ramified in $K$ at which $v_q(b)>0$ is odd. Indeed an imaginary quadratic field supported on $2,3$ is one of $\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-6})$. The first has inert $3$, the second and third have inert $5$, and the fourth has inert $13$. All are excluded above. Also $K$ is unramified at $p$ and split at $5,7,11,13$.

For any odd ramified $q\ge5$, potential multiplicative reduction would have projectively unipotent inertia, which vanishes in the prime-to-$p$ normalizer. Thus $q\nmid XQ$ and the reduction is potentially good. The projective inertia is cyclic in this residue characteristic; containing a reflection, it is generated by that involution. On the good special fiber this requires $j=1728$ and an automorphism of order $4$ before quotienting by the center. Its action on $E[2]$ is a transposition: on $y^2=x^3+cx$ it fixes the point with $x=0$ and exchanges the other two. Thus the actual two-division sign field, the square class of $J-1728$, is ramified at $q$. Since $J-1728=1728b^3/(XQ)$, $v_q(b)$ is positive and odd. The reduction of $G$ there is the quadratic twist of $H$ calculated above; in particular $a_q(A)^2\equiv a_q(H)^2\bmod p$ at every such $q$.

Take now any integral short model $y^2=x^3+A_0x+2v_0^3$ with nonzero discriminant and non-CM invariant. Here $c_6=(-12v_0)^3$, and the reduced ratio $b/a$ above is $-3v_0^2/A_0$. At the ramified prime just proved, this gives
$$
 q\mid\gcd(A_0,v_0),\qquad v_q(A_0)\text{ is odd},\qquad 0<v_q(A_0)<2v_q(v_0).
$$
Consequently every such short curve with $\gcd(A_0,2v_0^3)=1$ has full mod-$p$ image for every $p>37$, with arbitrary support of $v_0$. The same conclusion holds when no common prime $q\ge17$ and $q\ne p$ meets the two valuation conditions. The constant term $2$ was already covered without a coprimality hypothesis by the separate primitive-divisor argument; here the constant term $2v_0^3$ may vary.

## A quadratic-size ramified contact for every surviving cube numerator

At every $q\mid ab$ with $q\nmid 6p$ the same specialization gives $a_q(A)\equiv\pm a_q(H)\bmod p$. Both good traces are even since both curves have a rational point of order two. Thus $2p$ divides the chosen signed difference. If $q<p^2/4$, the Hasse bounds give equality up to sign over the integers. The order-eight rational torsion subgroup of $A=24a1$ injects at odd primes of good reduction. The quotient of $H$ by $(0,0)$ has equation $y^2=x(x^2-2x+4/3)$, which becomes $y^2=x^3+8/27$ after translation. This is a quadratic twist of $E_0:y^2=x^3+1$. If $q\equiv2\bmod3$, the trace of $H$ is zero, so $8\mid q+1$ and $q\equiv23\bmod24$. If $q\equiv1\bmod3$, the Frobenius on $E_0$ is an Eisenstein integer $\pi$ of norm $q$. The trace comparison gives $8\mid q+1\pm\operatorname{Tr}\pi=N(\pi\pm1)$ for some sign. Since $2$ is inert in the Eisenstein field, this forces $4\mid\pi\pm1$, hence $q\equiv1\bmod4$. Thus every such small contact prime belongs to $\{1,13,23\}\bmod24$ and in particular $(3/q)=+1$. For $q\equiv2\bmod3$ the same conclusion $q\equiv23\bmod24$ already holds for $q<p^2$, since one of the two traces is zero and the other is even. This completes the class-group calculation: $8531=19\cdot449$, and $19$ is ramified, congruent to $7\bmod12$, and smaller than $p^2/4$. For $d=1361$ or $131$ the respective prime itself ramifies, is $17$ or $11\bmod24$, and is smaller than $p^2$ for every prime $p>37$. In each case the ramified prime must divide $b$, contradicting the small-contact rule.

Now assume $m$ is a cube. The remaining rows have $j=3$, $i=0$ or $3$. If $i=3$, then $a,b$ are odd and $v_2(J)=3$. If $i=0$, survival at level $24$ gives $v\equiv1\bmod4$, so $Q=3v^p\equiv3\bmod4$ and exactly one of $a,b$ has $2$-adic valuation one. When $a$ is even we have $v_2(J)=9$. When $b$ is even we have $v_2(J)=6$ and $v_2(J-1728)=9$. In this last case write the actual local cube root of $J$ as $s=4u_2$. Then $v_2(u_2^3-27)=3$, so $u_2\equiv3\bmod8$. In all three cases R2102 gives the actual ramified local field $K_2=\mathbf Q_2(\sqrt{-3(s^2+12s+144)})$. For $v_2(s)=1,2,3$ the quadratic polynomial in this formula has respectively valuation $2,4,4$: write $s=2w,4w,8w$ with $w$ odd and cancel the indicated power of $2$. Therefore in $K=\mathbf Q(\sqrt{-d})$ the squarefree $d$ is odd. Ramification at $2$ gives $d\equiv1\bmod4$, while splitting at $3$ gives $d\equiv2\bmod3$. In particular $d\equiv5\bmod12$ and $(3/d)=-1$.

Choose a prime $q\mid d$ with $(3/q)=-1$. It is an actual ramified prime of $K$, different from $2,3,p$, and by the preceding section $v_q(b)$ is positive and odd. The small-contact rule just proved forces $q\ge p^2/4$. If $q\equiv2\bmod3$, then $q\ge p^2$. This lower bound concerns an individual ramified prime in the actual cubic contact. In particular it excludes the entire cube-numerator locus when every such contact prime is below $p^2/4$.
