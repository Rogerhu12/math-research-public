# Three norm-one units at a split opposite pole and a common exponent for every pole

In the [original half-point setting](R2117-the-shared-unit-exponent-at-the-original-prime-and-tested-poles.md), keep $p>37$, $P=p^h$, $u=a^{2P},v=b^{2P}$ and a rational half of $P_-=(-(u^2-v^2),2u(u^2-v^2))$. Its original distinguished factors $XY=b$ satisfy $U-V=2z^2$ for $U=3^jX^{4P}$, $V=Y^{4P}$, $j=1,5$. Put $t=(j-1)/2$ and retain the actual sign $e=(z/3)$ and odd integer $m=2k+1$ of its real quadratic norm equation. The same $m,j,e$ work at every prime dividing $a$. A half of $P_+$ exchanges the roles of $a,b$.

At a prime $q\mid a$ with $q=1\bmod24P$, choose square roots in $\mathbf F_q$ with $i^2=-1,\ s_2^2=2,\ s_3^2=3$ and put
$$
 \theta=i s_2,\quad \eta=s_2s_3,\quad
 g=(1+\theta)/(1-\theta),\quad u_2=3+2s_2,\quad u_6=5+2\eta .
$$
Write $(A,B,C)=([g],[u_2],[u_6])$ in the additive cyclic group $V_P=\mathbf F_q^\times/\mathbf F_q^{\times P}$. The allowed triples satisfy at least one row of the following table; the sign ambiguity makes it independent of the choices of roots:
$$
\begin{array}{c|cc}
\text{opposite reduction}&\text{first norm ratio}&\text{second norm ratio}\\ \hline
 U=9V & A=0 &mC=\pm2B\\
 9U=V &ejA=\pm2B &mC=\pm2A .
\end{array}                                                        \tag{1}
$$
The table holds as a necessary condition from the geometry when $q>5$ simply splits in $\mathbf Q(\mu_{24})$, without assuming $q=1\bmod P$; the latter ensures the displayed quotient has order $P$. The already established opposite requirement that $3$ be a $(4P)$th power and the original scalar Tate condition on $432$ concern rational elements. The three additional classes in (1) may all be prescribed independently after imposing these two rational conditions.

## The two actual norm ratios

In the two quadratic fields in the [global unit calculation](R2117-the-shared-unit-exponent-at-the-original-prime-and-tested-poles.md) take
$$
 \alpha=Y^{2P}+\theta z,\qquad
 \beta=2z+3^t\eta X^{2P}.
$$
Their respective conjugate ratios are $g^{ej}(\gamma/\bar\gamma)^{4P}$ and $-u_6^m(\delta/\bar\delta)^{4P}$. Both are units at every prime above $q\mid a$ since their norms have support on $6b$. At the opposite endpoint the [exact valuation formula](R2117-exact-opposite-pole-valuations-and-simultaneous-power-residues.md) gives exactly one row of (1). The two rational functions are
$$
 \alpha/\bar\alpha=(1+\theta d)/(1-\theta d),\qquad
 \beta/\bar\beta=(r+\eta)/(r-\eta),\qquad
 d=z/Y^{2P},\quad r=2z/(3^tX^{2P}).
$$

For $U=9V$, one has $d=\pm2$ and $r=\pm4/s_3$. Using $1+2\theta=-(1-\theta)^2$ and its conjugate gives $\alpha/\bar\alpha=g^{\pm2}$. Since $ej\pm2$ has absolute value $1,3,7$, all prime to $P$, the first class vanishes. The two possible second ratios are $(4+3s_2)/(4-3s_2)=-u_2^2$ and its inverse. This gives the first row.

For $9U=V$ one has $d=\pm2i/3$ and $r=\pm4i s_3$, since $d^2=(U/V-1)/2=-4/9$ and $r^2=6-6V/U=-48$. The first ratio is $(3+2s_2)/(3-2s_2)=u_2^2$ or its inverse. The second is $(4+\theta)/(4-\theta)=-g^2$ or its inverse, using $4+\theta=-\theta(1+\theta)^2$. The sign $-1$ has zero class modulo odd $P$, giving the second row. Across the proof every denominator is a unit, in particular the norms of $4+\theta,4+3s_2$ are $18,-2$. The displayed table permits both signs whenever the derivation leaves them undetermined; this is a necessary test and does not assert every sign choice is realized by an original half.

## The branches for several primes

Choose a generator of $V_P$ at each $q$. With $m,j$ fixed, the first row gives at most two lines through zero, parameterized by $C$: $A=0,\ B=\pm mC/2$. The second gives at most four more, since $A=\pm mC/2$ and $B=\pm jA/2$. These are free cyclic submodules of $V_P^3$, even when $p\mid m$, because their $C$ coordinate is the parameter. Their union has at most $1+6(P-1)$ points. This count uses the same actual $m$ for every prime. For $n$ independently chosen primes satisfying the baseline conditions below, the proportion of their tuples compatible with one global pair $m,j$ is at most
$$
       \min\{1,\;2P((1+6(P-1))/P^3)^n\}.                          \tag{2}
$$
For one prime with $C$ a generator and either $A\ne0$ or $B\ne0$, (1) already gives at most four candidate values of $m\bmod P$, from $m=\pm2A/C$ or $\pm2B/C$. At all later primes one may use only these values. The probability language in (2) is relative product Chebotarev density for ordered, independently selected primes of the baseline sets. It imposes an upper bound for necessary conditions, without treating actual pole factors as random.

There is a sharper individual bound when the original Tate congruences hold. Set $w=v_p(u_6^{p-(6/p)}-1)$ and $d=\max(0,h+1-w)$. If $d\ge1$, the [original-prime calculation](R2117-the-shared-unit-exponent-at-the-original-prime-and-tested-poles.md) gives $m=\pm c_j\bmod p^d$, where $c_1=1,c_5=3$. In the quotient of order $p^d$, the two rows then give at most six lines for each $j$, since the additional overall sign on $c_j$ is already allowed. Across both $j$ the union has at most $1+12(p^d-1)$ points, giving the individual relative upper bound
$$
              \frac{1+12(p^d-1)}{p^{3d}}.                           \tag{3}
$$
In particular $w=1$ permits $d=h$. At full level $P$ one may instead sum over the at most $\min(P,2p^{h-d})$ lifts of $m$ for either $j$ in (2). No assumption about a Wieferich prime is needed for (1) or (2).

The common $j$ alone can give a two-prime obstruction even when the single-prime version of (3) passes. Prescribe the triples $(A,B,C)=(2,1,4)$ and $(6,15,4)$, respectively, in $V_P^3$ relative to a generator at each prime. In each, $A$ is a unit, so only the second row is possible. At the first prime, $2B/A=1$ and $2A/C=1$, permitting only $j=1$, $m=\pm1$. At the second, $2B/A=5$ and $2A/C=3$, permitting only $j=5$, $m=\pm3$. The two sets of $j$ are disjoint since $p>37$. Either prime alone admits the indicated ordinary original-prime comparison, while a single half cannot realize both. Changing a root sign or a generator preserves the relevant ratios up to sign.

## Kummer independence and one split prime excluding both halves

Put $K=\mathbf Q(\mu_{24P})$. The five elements
$$
                              2,\quad3,\quad g,\quad u_2,\quad u_6
$$
generate a subgroup isomorphic to $(\mathbf Z/P)^5$ in $K^\times/K^{\times P}$. Indeed, given a relation, valuations above $2$ kill the exponent of $2$ modulo $P$: the other four are units and ramification over $2$ is of $2$-power degree. Over the two distinct primes $1+\sqrt{-2},1-\sqrt{-2}$ of $\mathbf Q(\sqrt{-2})$ above three, the valuations of $3$ and $g$ have the same magnitude and have, respectively, equal and opposite signs. The common factors of ramification are powers of two, prime to $P$. Addition and subtraction kill both exponents modulo $P$. The remaining two independent real units have full Kummer degree $P^2$ by the norm-to-quadratic-subfields and non-Galois real-radical proof in the [inert-pole theorem](R2117-norm-one-power-residues-at-both-inert-opposite-poles.md). Thus the claimed full group follows by Kummer theory. The splitting field over $\mathbf Q$ is solvable: $K$ is cyclotomic and the Galois group over $K$ is abelian, with the conjugates of the indicated radicands equal to themselves or their inverses.

As baseline one may require $q$ to split in $K$, in any specified finite Galois $2$-power extension $D$ containing the fixed quartic fields, and on both fixed $p$-division modules $F[p],B[p]$ from the [opposite trace comparison](../notes/2026-12-08-the-five-isogeny-and-the-fourth-power-bound-for-each-original-pole-factor.md). In addition require $2$ and $3$ to be $P$th powers and $3$ to be a fourth power. The latter can be imposed by adjoining the splitting field of $T^4-3$ to $D$. These conditions give the two previous rational-unit tests, including $432$ a $P$th power. Adjoining $D$ over $K$ leaves the full Kummer group unchanged because its degree has no factor $p$. The joint special linear group on the two non-CM fixed $p$-division modules over $\mathbf Q(\mu_p)$ was proved to be the full perfect product in the [inert-pole proof](R2117-norm-one-power-residues-at-both-inert-opposite-poles.md). Its intersection with the entire solvable Galois compositum over $\mathbf Q(\mu_p)$ is trivial. Thus all three unit coordinates are independent uniform coordinates given this baseline. Counting over primes above $K$ or over rational primes gives the same proportions for the conjugacy-invariant tests in (1)–(3); the available root choices introduce only signs and simultaneous scaling by a unit.

For a single-prime test that needs no depth assumption, prescribe $[g]\ne0$ in the order-$p$ quotient and $2[u_2]/[g]\notin\{\pm1,\pm5\}\bmod p$. Each branch of (1) fails, including when $m$ is divisible by $p$. The relative proportion of these prescriptions among the baseline primes is $(p-1)(p-4)/p^2$. They may all also be imposed in a positive-density baseline subset where $H=(6,12)$ on $E':y^2=x^3-12x$ has odd order. If $q\mid a$ then the tested endpoint of a half of $P_+$ would now have $q\mid Y$ by the [exact partition from $H$](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md), whereas its norm equation requires $[g]=0$ for each such tested $Y$ prime. Thus one split prime excludes both halves even after the old simultaneous rational power tests, the two reference modules, the fixed quartic classes and the odd orders of $H$ and its image $G$ all pass.

For the order prescription one can use an explicit Frobenius class if $D$ is the fixed quartic comparison field: the [quartic certificate](R2117-quartic-square-classes-and-reciprocity-at-the-original-poles.md) gives $q_0=327673$ splitting in that field, with $\operatorname{ord}(H)=10205$ odd. Use the finite $2$-power division and $2$-power preimage field for $H$ as in the inert-pole proof to preserve this order parity. It is unramified outside $2,3$. Its Frobenius class at $q_0$ can be chosen together with trivial action on $\mu_P$ since the latter is totally ramified at $p$, and with the specified observations on the quartic field. The independent Kummer and two fixed module arguments still apply. For an arbitrary added $D$, the density assertion without the $H$ prescription always holds; adding $H$ odd uses a compatible finite-order class. All the stated exclusions concern a prime dividing the actual endpoint in a proposed half. The counting supplies compatible prime data and does not assert the existence of a nonsurjective elliptic curve.


## Root verification and the shared global quantifier

The immutable source is commit `8bd657c932ed79120a875b58aee08d25de3f3ca1`, blob `2cf269e2c383d6127540e882fd8440a20e2883b1`. Root read its complete 10,767 characters, checked both rational-function evaluations in each branch, and compared the prerequisites with the complete original-prime and inert-pole proofs.

The bound by six lines is valid over $\mathbf Z/P$, including when $p\mid m$. Each displayed map has its third coordinate equal to the parameter, so it is injective and has exactly $P$ points. The union contains zero and therefore has at most $1+6(P-1)$ points. No division by $m$ is used. In (2) the union is over the same global $j$ and $m$ before the product density is taken; choosing a fresh exponent independently at each prime would be a different, weaker test. In (3), the sign of the original-prime comparison is already among the branch signs, so it does not double the number of lines for a fixed $j$.

The full five-dimensional Kummer calculation is made before imposing the two rational-power conditions. Thus setting their two coordinates to zero leaves the three indicated unit coordinates independent. At the primes above three the valuation vectors for $3$ and $g$ are proportional to $(1,1)$ and $(1,-1)$; their determinant is a unit modulo $P$ because $p>37$. At two only the exponent of $2$ is detected. The remaining two-unit independence is the one proved in the inert-pole theorem. The simultaneous fixed elliptic modules use its full perfect product, ensuring disjointness from the entire solvable Galois compositum.

The condition that $H$ have odd order is imposed only with a compatible finite Frobenius class; the statement does not assert compatibility with an arbitrary added $2$-extension $D$. The explicit fixed quartic baseline in the theorem has the indicated compatible class. The density calculations supply prime data and exclusions conditional on occurrence in an actual endpoint. They do not prove that every endpoint contains one such prime, and do not supply an absolute Serre bound.
