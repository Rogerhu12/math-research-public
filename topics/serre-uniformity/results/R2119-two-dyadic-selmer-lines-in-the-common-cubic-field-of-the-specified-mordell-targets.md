# A common two-descent on the two specified reciprocal Mordell targets at an original prime

Let $E/\mathbf Q$ be non-CM, with nonintegral $J=j(E)$, and let $p>37$ be an actual nonsplit-normalizer prime with $p\equiv2,4,5,7\bmod9$. Write $d_K$ for the squareclass of its actual quadratic rotation field, and $d_2=[J-1728]$ for the sign class of $E[2]$. Let

$$
 e=\begin{cases}1&p\equiv1\bmod3,\\-1&p\equiv2\bmod3,\end{cases}
 \quad j=\begin{cases}2&p\equiv2,7\bmod9,\\1&p\equiv4,5\bmod9,\end{cases}
 \quad b=2p^j J^{e},\qquad F=\mathbf Q(\sqrt[3]{b})\subset\mathbf R.

$$
Put $D_3=d_K^{[p\equiv2\bmod3]}$, $D_6=d_2D_3$, with signed squarefree integer representatives. The subscripts on these two classes refer to the two cusp widths divided by $p$. Set $b_6=b,\ b_3=b^{-1}$.

**Theorem.** Suppose that
* $3\nmid v_2(b)$, and $b\notin\mathbf Q_3^{\times3}$;
* each odd rational prime dividing the integer $|D_3D_6|$ has just one prime above it in $F$. This means the union of the prime supports of the two signed squarefree representatives; common primes are not cancelled by multiplying their squareclasses.

At the dyadic place define, for $s=3,6$,

$$
 u_s=2^{-v_2(D_s)}D_s,\qquad
 i_s\equiv 2v_2(b_s)+3v_2(D_s)\pmod 6,\quad i_s\in\{1,2,4,5\}.

$$
Assign the value

$$
 c_s=\begin{cases}
 1&i_s=1,\ \text{or }i_s=2\ \text{and }u_s\equiv3\bmod4,\\
 5&i_s=4,5,\ \text{or }i_s=2\ \text{and }u_s\equiv1\bmod4 .
 \end{cases}                                                     \tag{1}

$$
If $c_3\ne c_6$, then either $2\mid h(F)$ or

$$
       \log\operatorname{den}J\le L(p)
                 =\frac{p(p-1)}2\log\frac{p(p+1)}{p-1}.        \tag{2}

$$
In particular an odd ordinary class number gives attained depth one, no pole of order divisible by $p^2$, and $N/p<(p-1)/2$ for the product $N$ of all attained large prime powers of the original curve. Equivalently, under the local hypotheses, any one such double-depth pole forces a nontrivial unramified quadratic extension of the specified moving pure cubic field $F$. An ordinary Hilbert class extension splits at the real place. The field in this conclusion is defined by the actual parameter $b=2p^jJ^e$, with any cancellations by rational cubes retained. Replacing it by $\mathbf Q(\sqrt[3]{J})$ generally changes the test.

**Two original dyadic branches.** Each of the following implies $3\nmid v_2(b)$ and $c_3\ne c_6$, without an extra character or sign choice.

1. $v_2(J)=0$ and $J\equiv3\bmod4$, for any of the four residue classes of $p$ in the theorem. For $p\equiv4,7\bmod9$, the odd-prime hypothesis then involves only $d_2$; in particular it places no condition on the class number, size or ramified primes of $K$.
2. $v_2(J)=9,\ p\equiv2,5\bmod9$. Here the existing dyadic table also requires $p\equiv3\bmod4$.

In these branches the condition at 3 is equivalently $J\notin\mathbf Q_3^{\times3}$ since $2p^j\equiv\pm1\bmod9$. All the primes dividing the cubic parameter, besides 2 and 3, can be tested without imposing an a priori bound on their product or number.

## Why the two actual curves have a common descent algebra

The [two rational Mordell twists theorem](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md) uses $s_6=2p^j,\ s_3=4p^{3-j}$. Its exponents on $J$ are $e$ and $-e$, respectively. Since $s_6s_3=(2p)^3$, the two curves in that theorem are rationally isomorphic to

$$
                  E_s\colon y^2=x^3+b_s^2D_s^3,\qquad s=3,6.

$$
Above the denominator threshold both of these individual curves have positive rational rank. This simultaneous assertion is at a single original prime. The selected character for each curve is the one dictated by its local types and by $E$; no additional exceptional prime is used. In particular for $p\equiv1\bmod3$ the width-$3p$ target is untwisted, and the width-$6p$ target is twisted by the actual two-division sign class.

Write $\beta=\sqrt[3]{b}$ for the real cube root. In the usual cubic-algebra 2-descent the Kummer representatives on the two curves are $x+D_6\beta^2$ and $x+D_3\beta^{-2}$ in the *same* squareclass group of $F$, each with norm $y^2$. The conditions at two imply that this field is cubic and that both cubics are locally irreducible at two. Over $\mathbf Q$ both curves have trivial rational two-torsion.

## The global valuation and unit conditions

For a Selmer class on either curve the valuation at every prime of $F$ is even. At a rational prime with a unique prime above it this follows from square norm and the odd residue degree (one or three). This argument includes 2, because $3\nmid v_2b$, and 3, because $b$ is not a cube in $\mathbf Q_3$. It includes every prime dividing $D_s$ by hypothesis, and every prime with $3\nmid v_q(b)$, regardless of $D_s$. The latter primes are totally ramified, since the valuation of $\beta$ has denominator three.

At a remaining prime $q$, one has $q\ge5,\ q\nmid D_s,\ 3\mid v_q(b)$. Scale the coordinates by a rational local square and cube to replace $b_s$ by a $q$-adic unit. The cubic then has unit discriminant. With $v_q(x)<0$ the common valuation is even, and with $x$ integral it can have positive valuation at at most one prime, of residue degree one: a reducing root equal to $x$ is a unique simple rational root at that residue value. The square norm gives even valuation there too. This applies to the entire local Kummer image by continuity, including the point at infinity and possible reductions at a zero of the cubic. At the unique real embedding the square norm forces positivity. These are precisely the elementary cubic-descent arguments used in [the two-descent in the source cubic resolvent](R2119-two-descent-on-actual-neighbors-in-the-original-cubic-resolvent.md), §1, now applied to the reciprocal *target* cubics.

If $h(F)$ is odd, the square root ideal of any such principal ideal is principal. Division by the square of a generator leaves a totally positive unit. The field has signature $(1,1)$, unit rank one and a negative unit $-1$; its totally positive units modulo squares have order two. Let $\varepsilon$ represent their nonidentity element. Its image at the sole dyadic place is nonsquare. Otherwise $F(\sqrt\varepsilon)/F$ would split at that place and at the real place, and would be unramified at every odd finite place, since $\varepsilon$ is a unit. This would yield a nontrivial quadratic quotient of the ordinary class group, contrary to oddness. Consequently both Selmer groups lie inside the same global line, and its localization at two is injective.

## The two local lines in the same dyadic field

Let $\theta^3=2$ and normalize $v(\theta)=1$. Cubing is bijective on the odd dyadic units, so $F\otimes\mathbf Q_2=\mathbf Q_2(\theta)$; for $b=2^w t^3,\ t$ an odd dyadic unit, the real cube generator corresponds locally to $t\theta^w$, and its inverse corresponds to $t^{-1}\theta^{-w}$. The identification is unique since this cubic local field contains no primitive cube root of unity. After scaling by a rational square, the indicated Kummer map on either curve has the local model

$$
      y^2=x^3+2^i u^3,\qquad x\longmapsto x+u\theta^i,

$$
with $u=u_s,\ i=i_s$. Indeed the factors $t^{\pm2}$ and $\theta^{6a}=2^{2a}$ are rational squares, including for negative $a$. The compact local elliptic group has a rank-one formal open subgroup over $\mathbf Z_2$, and the locally irreducible cubic gives no rational two-torsion, so its quotient by 2 has order two. A single nonsquare Kummer value determines the whole local line.

A unit first differing from 1 at depth one or five is nonsquare: if $v(z)=1,2$, then $v((1+z)^2-1)=2v(z)$, and if $v(z)\ge3$ it is at least six. The residue field is $\mathbf F_2$. A depth-one representative and a depth-five representative cannot have equal squareclass, since their ratio has first departure at one. The following explicit points give the values in (1).

* For $i=1$, choose an odd $x\equiv1-2u^3\bmod8$. Its right side is a square unit, and $x+u\theta$ has first departure at one.
* For $i=5$, take $x=1$. The right side is a square unit and $1+u\theta^5$ has first departure at five.
* For $i=4$, take $x=1$ and divide $1+u\theta^4$ by $(1+\theta^2)^2=1+\theta^4+\theta^5$. The difference of numerator and denominator has valuation five, since $u-1$ is even.
* For $i=2,\ u\equiv3\bmod4$, take $x=2X$ with $X$ odd and $X\equiv(1-u^3)/2\bmod4$. Then $2X^3+u^3\equiv1\bmod8$, so the right side is four times a square unit. Division by $\theta^2$ gives $u+X\theta$, of first departure one.
* For $i=2,\ u\equiv1\bmod4$, take $x=5$. Its right side is a square unit. Put $w=(1+\theta)(1+\theta^2)$; expanding $w^2=(1+\theta^2+\theta^4)(1+\theta^4+\theta^5)$ shows $5+u\theta^2-w^2$ has valuation exactly five. Equivalently $w=3+\theta+\theta^2$, so $w^2=13+8\theta+7\theta^2$ and the difference is $(u-7)\theta^2-8-8\theta$. Since $u\equiv1\pmod4$, its first summand has valuation five and the last two have valuations nine and ten. Thus division by $w^2$ gives depth five.

When the two assigned values differ, the two local lines intersect trivially, and they cannot both contain the nonzero image of the same global $\varepsilon$. Thus if $h(F)$ is odd at least one actual rational target has zero 2-Selmer group and rank zero. Applying the original threshold gives (2). For the full level $N$, each actual pole $q$ has $N\mid-v_qJ$ and $q\ge2p-1>p(p+1)/(p-1)$; hence $\log\operatorname{den}J\ge N\log q$ gives the strict stated product bound.

## The stated branches on the actual source

For $v_2J=0$, [R2102's full table](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) gives $K$ split at two (and retains the separate necessary condition $(-7/p)=-1$). Thus $D_3$ is locally a square. If $J\equiv3\bmod4$, $J-1728$ is an odd unit congruent to 3 modulo 4; $D_6$ has the same odd-unit residue modulo four. One has $v_2b=1$, giving $i_6=2,\ c_6=1$ and $i_3=4,\ c_3=5$. This branch is consistent with the older $p\equiv1\bmod3$ dyadic cube requirement on the valuation: it has $v_2J=0$, while the dyadic valuation of the *target* cubic parameter is one. The separate character $(-7/p)=-1$ is compatible with either residue condition $p=4,7\bmod9$ by the Chinese remainder theorem. These are comparisons of necessary conditions.

For $v_2J=9$, the dyadic cube root of $J$ is $8t$ with $t$ odd. In R2102 the local field $K$ has squareclass

$$
      -3\big((8t)^2+12(8t)+144\big)
           \sim -3(4t^2+6t+9)\equiv3\bmod4

$$
after discarding the square 16. Also $J-1728=2^6(8t^3-27)$ is represented by $5\bmod8$. For $p=2\bmod3$, $D_3=d_K$ and $D_6=d_2d_K$, both odd at two, and $D_6\equiv3\bmod4$. Since $v_2b=1-9\equiv1\bmod3$, the same two different indices apply. An even ordinary class number, a prime of $D_3D_6$ with more than one place above it, or coincident local lines can still occur. No upper bound on an odd class number is needed for the theorem. Integral invariants and a lone actual first layer of small denominator remain unresolved by this argument.