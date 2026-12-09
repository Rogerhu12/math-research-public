# Tamagawa-unit companions with two explicit points and large Sha or analytic rank

Let $E/\mathbf Q$ be non-CM, with invariant $J$, and assume that at least one actual nonsplit Cartan-normalizer prime greater than 37 occurs. For each such prime $p$, write $p^{a_p}$ for its highest attained level and $K_p$ for its rotation field. Set $D=\operatorname{den}J$ and $N_K=\prod_{K_p=K}p^{a_p}$ for a fixed occurring field $K$.

Use the construction and the proven height and saturation estimates of [the two-point theorem](R2119-two-explicit-rational-points-and-the-basic-heegner-indices-of-the-rotation-field-twists.md). In particular

$$
 b=\frac{4(1728-J)}{27J},\quad A=b,\quad B=b^2,\quad c=-B/A,\qquad
 E_0:y^2=x^3+Ax+B,

$$

$$
 X_1=\frac{c(t^4+t^2+1)}{t^2(t^2+1)},\quad
 X_2=t^2X_1,\quad g=X_1^3-\frac{B}{t^2(t^2+1)},\qquad
 C:g y^2=x^3+Ax+B .

$$
The two points are $P_1=(X_1,1)$ and $P_2=(X_2,t^3)$. A fixed rational change of quadratic twist between $E$ and $E_0$ is understood.

## 1. A companion with no coefficient-prime Tamagawa factor

Fix one occurring rotation field $K$, and write $\epsilon_q=\chi_K(q)$ for each $q\mid D$. These primes are unramified in $K$, and $q\equiv\epsilon_q\bmod p^{a_p}$ for every actual $p$ with $K_p=K$. There is a second family in which the two points are independent, span a lattice saturated at every prime at least 13 in their rational span, and have zero local Kummer image at every true pole for every attained level $p^{a_p}$ with $K_p=K$. It has the same lower count $\gg_{E,K}X^{1/7}/\log X$, measured by the absolute squarefree twist multiplier. For every member, $\operatorname{Sel}_{N_K}(C'/\mathbf Q)$ contains $(\mathbf Z/N_K)^2$; the rank/Sha bounds and basic Heegner conclusions of the two-point theorem hold for this $K$. In particular every basic trace under that theorem's hypotheses belongs to $[N_K]C'(H)$. The additional property is that $C'=C^{(\chi_K)}$ is nonsplit multiplicative at **every** true pole. Thus

$$
          \gcd\left(N_K,\prod_v c_v(C')\right)=1 .                    \tag{4a}

$$
Here $c_v$ is the finite Tamagawa number. These new residue choices depend on $K$. The simultaneous family for all rotation fields is the separate construction in the two-point theorem; its stronger local divisibility by all integers coprime to $2q$ is not claimed for this new family. When $D=1$ the additional property already holds without making any local choices.

To prove this, use the original unit model at $q$, its double root $r$, and write $S=t^2$. In the residue field $A=-3r^2,\ B=2r^3,\ c=2r/3$. Exclude the values

$$
         t=0,\quad t^2=1,-1,-2,-1/2.

$$
Then $X_1,X_2$ are nonzero-denominator smooth abscissas and $g$ is a unit. Indeed $X_1-r$ is a unit multiple of $(S-1)(S+2)$, $X_2-r$ is a unit multiple of $(S-1)(2S+1)$, and

$$
             X_1+2r=\frac{2r}{3}\frac{(2S+1)^2}{S(S+1)} .

$$
The nodal model $E_0$ splits according to the squareclass $3r$ of its tangent slope squared. As $g=(X_1-r)^2(X_1+2r)\bmod q$, the split sign of $C$ is

$$
                           \left(\frac{2(t^2+1)}q\right).

$$
Choose this sign to be $-\epsilon_q$. Both signs occur after the exclusions: the quadratic-character sum of $t^2+1$ over the residue field is $-1$, as follows by counting $(y-t)(y+t)=1$. Even after at most two zeros each sign occurs at least $(q-3)/2$ times beforehand, and at most nine values were excluded. Here $q\ge2p-1>70$. The smooth torus on $C$ has order $q+\epsilon_q$, coprime to every $p\mid N_K$. Both rational points thus have strictly zero Kummer image, including if the component group is nontrivial, because they already lie in the identity subgroup. On $C'$ the unramified twist by $\chi_K$ changes the sign to $-1$. Its component group has at most two rational elements. Elsewhere all reductions of $C'$ are good or additive potentially good, with Tamagawa number at most four. This proves (4a).

For the count choose $t\equiv t_q\bmod q$ as above. In the Gaussian construction impose $u+iv\equiv t_q+i\bmod q$ instead of $1+i$. These are units of $(\mathbf Z[i]/q)^\times$, since $t_q^2+1\ne0\bmod q$. The same argument with fixed residue classes works, using $M=\operatorname{rad}D$ here. It gives all the height, saturation and distinctness estimates of §3 of the two-point theorem. In particular $M$ in this construction uses the radical of the denominator.

## 2. The finite Sha consequence

If $C'$ has analytic rank at most one, its rational rank equals its analytic rank and its Tate–Shafarevich group is finite by Gross–Zagier and Kolyvagin. The two transferred classes then force a subgroup $(\mathbf Z/N_K)^2$ of $\Sha(C'/\mathbf Q)$. For rank zero the two classes themselves inject. For rank one there is at least one factor of order $p^{a_p}$ at each $p$, and the alternating perfect Cassels–Tate pairing on the finite odd-primary group gives a second factor of at least that order. This requirement can therefore be tested against a certified smaller group or exponent even in the absence of all coefficient-prime factors in the Tamagawa product. It does not assert analytic rank at most one for any particular member of the family.

## 3. Prescribing either root sign when $J>1728$

When $J>1728$, both global root signs on $C'$ can be prescribed, each with the same order of growth in $X$. Here $-4/27<b<0$; $g(1)=-b^2(4+27b)/8<0$, while $\lim_{t\to\infty}g(t)=(-b)^3>0$. Select two bounded open real intervals of parameters with opposite signs and avoiding the exceptional parameters. Let $S_0$ consist of $2,3$, all true poles, and the other primes of bad reduction of $E_0^{(\chi_K)}$. At the true poles retain the previous unit residue classes. At the other primes in $S_0$ impose fixed small open congruence classes around $t=1$ so that $g(t)/g(1)$ is a local square, which is possible since $g(1)\ne0$. At all primes in $S_0$ the local squareclass of $g$ is then common to both real families. For the small powers at 2 one may represent $t\equiv1$ by $u+iv\equiv1+i$ without this datum being a unit: only $\pi$, which one inverts modulo the enlarged modulus, needs to be a unit. For any chosen $\pi$, constrain the argument of $z\pi$ so that $u/v$ belongs to the required interval. In the prescribed coset of $M\mathbf Z[i]$ choose $z$ within distance $2M$ of a point on a suitable ray of radius $C M$. A sufficiently large constant, depending only on the angular width of the interval, suffices; hence $N(z)=O_{E,K}(1)$ as before.

At $q\notin S_0$ the base has good reduction. Its unramified quadratic twists have local root number $+1$; its ramified quadratic twists have local root number $(-1/q)$. The latter also follows from the product of the two unramified Frobenius factors twisted by the same quadratic character and the quadratic Gauss-sum identity. See [Rohrlich, Compositio Math. 100 (1996), Proposition 8(i), p. 332](https://www.numdam.org/item/CM_1996__100_3_311_0/). For two parameters with identical prescribed local data the ratio of their multipliers is a square at every place of $S_0$. Its squarefree representative $d_0$ is therefore odd, prime to $S_0$ and $1\bmod 4$. The ratio of the global root numbers is $\prod_{q\mid |d_0|}(-1/q)$, equal to the sign of $d_0$. Thus the two sign classes of real multipliers have opposite root numbers and each is constant on the chosen local data.

Consequently in the negative-root family either the companion central zero has order at least three or it has order one and $\Sha(C'/\mathbf Q)$ contains $(\mathbf Z/N_K)^2$ with (4a). In the positive-root family either the central zero has order at least two or the central value is nonzero and the same group occurs. The alternatives do not choose between nonvanishing and extra order of vanishing.

The construction gives necessary divisibility and analytic alternatives for each occurring rotation field. No nonvanishing theorem for a member of this restricted family, no bound on its Tate–Shafarevich group, and no absolute bound on the original exceptional prime is supplied here.
