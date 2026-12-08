# R2119 — At most one simple large-prime divisor of the actual Mordell point for integral j

Let $E/\mathbf Q$ be a non-CM elliptic curve having an actual prime $p>37$ at which the residual representation is contained in the normalizer of a nonsplit Cartan. Suppose its invariant $J=j(E)$ is an integer. For any rational Weierstrass equation with invariants $c_4,c_6,\Delta$, the original point
$$
 (c_4,c_6)\ \in\ B_{-1728\Delta}(\mathbf Q),\qquad B_d:y^2=x^3+d,
$$
has infinite order by [R2119, on the common Mordell curve](../results/R2119-all-original-neighbor-characters-on-one-mordell-curve.md). Use a rational sixth-power scaling to give it coordinates $R=(x_R,y_R)$ on $B_D$, where $D$ is a nonzero sixth-power-free integer. Then
$$
                          J=-1728x_R^3/D.                         \tag{1}
$$
Let $m$ be the greatest positive integer composed of primes at least $41$ that divides the class of $R$ in $B_D(\mathbf Q)/B_D(\mathbf Q)_{\rm tors}$. This integer is finite. Then
$$
                      m=1\quad\text{or}\quad m\ \text{is prime}.   \tag{2}
$$
In particular every prime greater than $37$ except possibly one sees a nonzero residue of this *same rational point* modulo multiplication by that prime. Even the potential exceptional divisor of the point occurs just once. The assertion about the point does not bound the number of nonsplit-normalizer primes of the original curve. For all its actual primes it nevertheless determines the division extensions of this point up to a single loss of one layer, as described below.

## 1. Finite coordinates of the original point

The proof uses only that $R$ is nontorsion and satisfies (1) with integral $J$. At a place $r$ where $v_r(x_R)<0$, the integral equation gives $2v_r(y_R)=3v_r(x_R)$, hence $v_r(x_R)\le-2$. By (1) this is impossible at $r\ge3$. At $2$ it is possible only when
$$
 v_2(D)=0,\qquad v_2(x_R)=-2,\qquad v_2(y_R)=-3,\qquad v_2(J)=0.
                                                                    \tag{3}
$$
Thus if $R$ does not have integral coordinates on this short equation, (3) is its sole failure.

The rational torsion of a Mordell curve has order dividing six, by the rational torsion classification for this family (Ghadermarzi, Lemma 2.3). Thus divisibility of the free class by an integer composed of primes at least $41$ gives actual rational divisibility, after correcting the division point by a torsion point. If $ab\mid m$, choose $S\in B_D(\mathbf Q)$ with $[ab]S=R$ and set $Q=[b]S$. A point with negative $x$ valuation on an integral Weierstrass model belongs to its formal group at the identity and all its multiples stay in that group. This also holds for a nonminimal integral equation, using the formal parameter $-x/y$ at its smooth identity. In particular $S,Q$ are integral at every place where $R$ is integral.

If $R$ itself is integral on $B_D$, suppose $m$ were divisible by two possibly equal primes $a\le b$. Then $S,[b]S,[ab]S$ are all integral. The last two points are two multiples of $S$ at different indices at least $41$. Ghadermarzi's Theorem 1.2 gives at most one integral multiple at indices $n\ge29$ of any nontorsion integral point on this quasi-minimal short equation. This proves (2) in this case. In fact Lemma 4.4 of the same paper excludes an integral multiple at any composite index $n>10$.

Source: A. Ghadermarzi, *Multiples of integral points on Mordell curves*, Acta Arith. **211** (2023), 121–159, [publisher](https://doi.org/10.4064/aa220822-3-8), [author text, Theorem 1.2 and Lemmas 4.2–4.4](https://arxiv.org/pdf/2204.10950).

## 2. A division-polynomial estimate with a fixed denominator two

Suppose (3) and take two prime factors $41\le a\le b$ as above, including repetition. At $2$ the short equation is minimal, since $v_2(-432D^2)=4<12$. The quotient of $B_D(\mathbf Q_2)$ by the formal group has order at most $4(2+1+2\sqrt2)<24$; this follows from potentially good reduction, its Tamagawa number at most four, and the order of the smooth connected group over $\mathbf F_2$ in any reduction type. Since $ab$ is prime to that order, $S,Q$ are also formal at $2$. Multiplication by an odd integer preserves the positive valuation of the formal parameter. Consequently all three points have $2$-adic formal parameter of valuation one; $x(S)$ and $x(Q)$ both have denominator exactly four in lowest terms, globally.

Use $v_r(r)=1$ on each algebraic closure. Write $\psi_a$ for the odd division polynomial with leading term $a x^{(a^2-1)/2}$. At the point $Q$, its leading term has $2$-adic valuation $1-a^2$. Since $a$ is odd, the other coefficients are integral and all terms of smaller degree have greater valuation. At each odd prime $r$ take $\alpha^6=D$ and change from $B_D$ to $B_1$ by $x=\alpha^2 x_1,\ y=\alpha^3y_1$. This already gives good reduction at $r>3$. At $r=3$ make the further change $x_1=\zeta^2 X-1,\ y_1=\zeta^3Y,\ \zeta^4=3$. The resulting equation
$$
               Y^2=X^3-(3/\zeta^2)X^2+X
$$
has nonsingular reduction. Thus the total change to a good model has $x=u^2 X+r_0$, where $r_0$ is integral and
$$
                v_r(u)=v_r(D)/6+\mathbf1_{r=3}/4.
$$
For a point $Z$ on the good model put $d(Z)=\max(0,-v_r(X(Z))/2)$. If the original point is integral, its image on the good model has $d(Z)\le v_r(u)$, because $X=(x-r_0)/u^2$.

The division-polynomial identity on a model of good reduction is $v_r(\psi_a(Z))=d([a]Z)-a^2d(Z)$. It also holds at $r=a$. Indeed on the quotient by negation the homomorphism $[a]$ has good reduction on the projective $X$-line. An integral pair giving this morphism on the projective line has unit resultant. The standard homogeneous pair of degree $a^2$ is given by the numerator $\phi_a$ (monic) and the homogenized $\psi_a^2$, with the extra factor of the homogeneous denominator coordinate required for degree $a^2$. These two pairs differ by a scalar over the fraction field. The standard pair is integral with a monic numerator, so the scalar is a unit. This also works in residue characteristic $a$, as multiplication on the good elliptic scheme gives a morphism of degree $a^2$ on each quotient fiber, including its inseparable degree. Thus on integral primitive homogeneous coordinates it remains primitive, proving the identity also for input with negative valuation. Under the change of model the odd division polynomial scales by $u^{a^2-1}$, by its roots and leading coefficient in characteristic zero. With $Z$ the image of $Q$ and $[a]Q=R$ integral at $r$, this gives
$$
 v_r(\psi_a(Q))=(a^2-1)v_r(u)+d([a]Z)-a^2d(Z)\ \le\ a^2 v_r(u).
$$
The product formula for the nonzero rational number $\psi_a(Q)$ yields
$$
        |\psi_a(Q)|\le 2^{1-a^2}3^{a^2/4}|D|^{a^2/6}.             \tag{4}
$$

Every nonidentity complex $a$-torsion point $T$ has $|x(T)|<a^2|D|^{1/3}/7$, by Ghadermarzi's Lemma 4.2. Factor $\psi_a(Q)=a\prod_{T/\{\pm1\}}(x(Q)-x(T))$ over the nonzero torsion. Some factor has absolute value at most $(|\psi_a(Q)|/a)^{2/(a^2-1)}$. By (4) this last bound is at most $|D|^{1/3+1/(3(a^2-1))}$, since $3^{a^2/(2(a^2-1))}<4$. Combining the two bounds gives
$$
                 |x(Q)|\le a^2|D|^{1/3+1/(3(a^2-1))}.             \tag{5}
$$
Here the rational absolute logarithmic height is $h(x(Q))=\log(4\max(1,|x(Q)|))$, because the denominator is exactly four.

## 3. The two height estimates are incompatible

Write $\widehat h$ for the canonical height normalized to differ from $h(x)/2$ by a bounded quantity on a fixed elliptic curve. On a sixth-power-free short Mordell curve, the following uniform bounds hold for its non-torsion rational points:
$$
 \widehat h(S)>\frac{\log|D|}{36}-.227,\qquad
 -\frac{\log|D|}{6}-.299
 <\frac12 h(x(Z))-\widehat h(Z)
 <\frac{\log|D|}{6}+.510.                                        \tag{6}
$$
The first is the uniform consequence (2.3) in Ghadermarzi of Voutier–Yabuta's Tamagawa cases. The second pair follows from Voutier–Yabuta, Theorem 1.3, for both signs of $D$. In particular the upper error here is less than $\log|D|/6+(\log2)/3+(\log3)/4+.004$. [P. Voutier and M. Yabuta, Acta Arith. **173** (2016), 197–224, publisher](https://doi.org/10.4064/aa7761-2-2016), [author text](https://arxiv.org/pdf/1305.6560).

Since $\log 2+.299<1$ and $1/3+1/(6(a^2-1))<.334$, the equality $\widehat h(Q)=b^2\widehat h(S)$ and (5) give
$$
 b^2\left(\frac{\log|D|}{36}-.227\right)
            < \widehat h(Q) \le \log a+.334\log|D|+1.              \tag{7}
$$
This forces $\log|D|<8.4$. Indeed if $\log|D|\ge8.4$ the difference between the left and right sides increases with $\log|D|$. At $8.4$ it is already positive for $a=b=41$, as $41^2(8.4/36-.227)>\log41+.334(8.4)+1$. The left coefficient is positive, and $a^2(8.4/36-.227)-\log a$ increases for $a\ge41$.

At $2$, multiplication by $2$ takes a formal parameter of depth $j\ge1$ to one of depth at least $j+1$, by the integral formal power series with linear term $2t$. Thus $[8]S$ has formal depth at least four. In particular $\frac12 h(x([8]S))\ge4\log2$. Applying the upper height error in (6) gives
$$
 \widehat h(S)>\frac{4\log2-8.4/6-.510}{64}>.013.
$$
But (7) would then imply $.013 b^2<\log a+3.806$. Already at $a=b=41$ the reverse inequality holds, and $.013a^2-\log a$ increases thereafter. This excludes the pair of prime factors also under (3), proving (2).

## 4. Consequence on a single division field

For the original $E$, take
$$
 X=\mathbf Q(E_{\rm tors})\prod_{L/\mathbf Q\ {\rm quadratic}} L^{\rm ab}.
$$
Every torsion point of $B_D$ is defined over $X$, by complex multiplication over $\mathbf Q(\sqrt{-3})$, including the sixth-root twisting factor there. For every actual $p>37$ and every $h\ge1$, the group obtained by adjoining to $X$ the $p^h$-division points above $R$ is
$$
      p^{e_p} B_D[p^h],\qquad e_p=v_p(m)\in\{0,1\}.               \tag{8}
$$
By (2), at most one prime in this formula has $e_p=1$, even if the actual primes have different Cartan fields. Indeed if $e_p=0$ the class is nonzero modulo $p$ on the rational curve, and the joint Kummer theorem gives the full translation group at each level. If $e_p=1$, write $R=[p]S_p$ with $S_p$ rational and nonzero modulo $p$; application to $S_p$ and multiplication by $p$ gives (8). The actual primes are unramified in the Mordell CM order. The finite-layer fields for distinct $p$ have pairwise coprime prime-power degrees and their compositum over $X$ has the product of the displayed groups, by induction on the number of primes. [Kummer extensions on the original division field and the quadratic abelian fields, §§1–2](./R2119-original-prime-saturation-and-joint-kummer-images.md).

Here the input to (2) is integral $J$. The earlier pole-divisor estimates concern nonintegral $J$. Neither estimate by itself rules out an exceptional prime for $E$.

## Root review and exact scope

The frozen source is blob `87b569e83870622aee724504ad734126febce1b1`, 10,814 characters. Root and height_recover independently read its complete proof. Root directly checked the author texts of Ghadermarzi, Theorem 1.2, (2.3), Lemma 2.3 and Lemmas 4.2–4.4, and Voutier–Yabuta, Theorems 1.2–1.3. In particular the latter theorem states the two uniform height-error constants used here for both signs of the coefficient. Root also read the complete existing joint Kummer theorem and the nontorsion proof for the original point, including its integral-j case.

The denominator-two case is proved here, rather than included without justification under an integral-point theorem. The good-model multiplication map on the projective line retains its full degree also at the prime equal to the multiplication index. At that prime the division-polynomial valuation identity therefore remains valid. At two, the formal group and the bound on the quotient by it justify taking the same exact denominator for both division points. The numerical inequalities have positive margins: at 41 the two sides of the first test at log|D|=8.4 are respectively greater than 10.646 and less than 7.520; the small-coefficient formal-group lower bound is greater than 0.013477; and the final comparison is 21.853>7.520.

This result bounds the rational divisibility of one specified original point. It does not assert that an original exceptional prime must divide that point, or that full Kummer image excludes such a prime. The original absolute Serre-uniformity assertion remains open in this work.
