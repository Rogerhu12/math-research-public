# The small-prime cubic contacts on the whole original Cartan level

Let $E/\mathbf Q$ be non-CM, $J=j(E)=A/B$ in lowest terms with $B>0$, and $H=\log\max(|A|,B)$. Take any actual product $N=\prod_{p>37}p^{a_p}>1$ of attained nonsplit-normalizer levels on this same curve, and put $s=\omega(N)$. With $v_\ell(\ell)=1$, define the two numbers

$$
 L_2=\begin{cases}
 v_2J-9,&v_2J>12,\ 3\nmid v_2J,\\0,&\text{otherwise};
 \end{cases}
 \qquad
 L_3=\begin{cases}
 v_3J-9/2,&v_3J\ge5,\ 2J\notin\mathbf Q_3^{\times3},\\
 0,&\text{otherwise}.
 \end{cases}

$$
The condition at 3 includes every $v_3J\ge5$ prime to three and also the noncube-unit case when $3\mid v_3J$. Write

$$
 X=\sum_{\substack{q\ge5,\ q\nmid N,\ v_qJ>0\\3\nmid v_qJ}}
                         v_qJ\log q .

$$
Use the notation of the [full-level positive-contact determinant](R2119-positive-contact-masses-and-uniformity-for-power-free-original-numerators.md):

$$
 d_N=2\Big\lfloor(N/\sqrt2-2)/2\Big\rfloor,\qquad
 G_N=(d_N-2)/4,\qquad C(H,d)=H/12+C_0+\log(d+H+20),

$$
where $C_0$ is effective absolute. Then

$$
 \boxed{\quad G_N\{X+L_2\log2+L_3\log3\}
                    \le 3\cdot2^{s-1}C(H,d_N).\quad}                  \tag{1}

$$
The terms at 2 and 3 can be used simultaneously with every old term in $X$. If either new term occurs, every selected $p$ is $2\bmod3$. For every fixed $\delta>0$, the condition $X+L_2\log2+L_3\log3\ge\delta H$ gives an effective bound for the entire attained product depending only on $\delta$, including integral invariants and primes not dividing their numerator.

The preceding determinant covered the terms at $q\nmid6N$. Its squarefree or cube-free remainders record only bounded exponents at 2 and 3. Here it is the full positive valuation, up to the displayed absolute loss, that pays for a graph congruence. No condition on the number of positive contacts, on the two-division discriminant, on a Cartan field, or on the other coefficients of $E$ is imposed.

## The integral comparison at two

Work locally and suppose $v=v_2J>12$ and $3\nmid v$. There is a rational 2-adic element $z$ with

$$
 J=\frac{z(z-24)^3}{z-27},\qquad v_2(z)=v-9 .

$$
Indeed put $z=8Z$. The power series $Z(Z-3)^3/(8Z-27)$ has integral coefficients and unit derivative at zero, with value zero there. Hensel's lemma applied to $J/2^{12}\in2\mathbf Z_2$ gives a unique $Z\in2\mathbf Z_2$ and $v_2 Z=v-12$.

Take $a^3=z$. The equation

$$
 E_a:\ y^2+axy+y=x^3

$$
has $\Delta=a^3-27$ and $c_4=a(a^3-24)$, so is smooth over the local integers and has invariant $J$. Its rational descent is $y_0^2+x_0y_0+z^{-1}y_0=x_0^3$, using $(x,y)=(a^2x_0,a^3y_0)$. The rational descent and the given curve differ at most by a quadratic twist. Over a strictly henselian unramified base containing $\zeta=\zeta_3$, the extension by $a$ is cyclic, totally ramified of degree three, since $3\nmid v_2(z)$. Choose a lift $\sigma$ of $a\mapsto\zeta a$ in inertia. For the descended curve, acting on point coordinates in the displayed model consists of coefficient action followed by $(x,y)\mapsto(\zeta x,y)$ from $E_{\zeta a}$ to $E_a$. Modulo the ideal of elements of valuation at least $v_2(a)=(v-9)/3$, these two equations both agree with $E_0:y^2+y=x^3$. The coordinate automorphism on the latter is defined over the unramified base and has order three even on the special fibre. This construction concerns the elliptic curve with its zero section, not just the coarse invariant.

## The integral comparison at three

Now suppose $v=v_3J\ge5$. Put

$$
    z=\frac{27J}{4(1728-J)},\qquad a^3=z,\qquad v_3(z)=v .

$$
The rational number $z/(J/256)=(1-J/1728)^{-1}$ is a cube in $\mathbf Q_3$, since $1+9\mathbf Z_3$ consists of cubes (the 3-adic logarithm identifies the cube of $1+3\mathbf Z_3$ with $1+9\mathbf Z_3$). Also $(J/256)/(2J)=1/512=1/8^3$. Thus $z$ is a noncube exactly under the displayed condition defining $L_3$.

Let $K_0$ be the maximal unramified 3-adic base with $u^4=3$ adjoined. It contains $\zeta_3$, since $i$ is unramified and $i u^2=\sqrt{-3}$. If $z\notin\mathbf Q_3^{\times3}$, the extension $\mathbf Q_3(a)/\mathbf Q_3$ has degree three and is ramified. Otherwise it would be unramified cyclic, whereas its irreducible defining cubic has nonsquare discriminant $-27z^2$. It is therefore wildly ramified, and $a$ cannot belong to the tame extension $K_0$. Consequently $K_0(a)/K_0$ is cyclic totally ramified of degree three. One can work in the strict henselization throughout, or in finite extensions containing the relevant torsion sections and cube roots.

On $Y^2=X^3+aX-1$, which has invariant $J$, the substitution $X=a^2X_0,\ Y=a^3Y_0$ gives the rational descent $Y_0^2=X_0^3+z^{-1}X_0-z^{-2}$. Next use

$$
             X=1+u^2 x,\qquad Y=u^3 y.

$$
The good equation is

$$
       y^2=x^3+u^2 x^2+(1+a/u^4)x+a/u^6.                             \tag{2}

$$
In fact $v_3(a)=v/3>3/2$; its special fibre $y^2=x^3+x$ in characteristic three is smooth. Modulo the ideal of valuation at least $v/3-3/2$, (2) agrees with the same good elliptic model obtained by putting $a=0$, defined over $K_0$. A lift $\sigma$ fixing $K_0$ and sending $a$ to $\zeta a$ acts on points of the reference equation by coefficient action followed by

$$
                x\longmapsto\zeta x+(\zeta-1)/u^2,\qquad
                y\longmapsto y .

$$
These are integral formulas because $v_3(\zeta-1)=1/2$. They give an automorphism on the reference equation, originating in $X\mapsto\zeta X$. Its reduction is a nontrivial translation in the affine $x$-coordinate and fixes the point at infinity. Thus it has order three on the special fibre, including at residue characteristic three. On the original curve a possible quadratic twist contributes a single simultaneous sign.

## Evaluation on the actual graph

Here are the details allowing either local calculation to be inserted in the existing determinant. At $q=2,3$ in the stated ranges, take the lift $\sigma$ fixing the base of the reference good model as above. Its square kills the possible quadratic-twist sign and still acts by a generator $\alpha$ of the order-three reference automorphisms after the coefficient action. Choose a common finite extension containing the marked sections, the local comparisons, and the twist isomorphism. Let $e_q$ be its ramification index and write $\varpi$ for a uniformizer. The two good equations coincide modulo $\varpi^k$, with the positive integer $k=e_q L_q/3$. On the reference model the $N$-torsion sections are defined over the strict henselian base by finite étaleness; $\sigma$ fixes their coordinates there. Each such residue section has a unique lift as an $N$-torsion section modulo $\varpi^k$. Hence the graph of the actual matrix $\gamma=\rho_{E,N}(\sigma^2)$ on these reduced sections is the graph of $\alpha$, over the entire quotient by $\varpi^k$. Inverting both maps gives the corresponding equality for $\gamma^{-1}$. The good model for the given twist may be identified with the displayed good model after the finite extension; this transports the graph and the rigidified bundle used in the determinant.

The action of $\alpha$ on every $p$-power factor has characteristic polynomial $x^2+x+1$. Indeed the reference order-three automorphism is nonidentity as an endomorphism and satisfies $(\alpha-1)(\alpha^2+\alpha+1)=0$, giving $\alpha^2+\alpha+1=0$ in the elliptic endomorphism ring up to isogeny. Its determinant on torsion is one because it preserves the Weil pairing. Its reduction modulo any selected $p>37$ is nonscalar: the two possible scalar determinant-one elements have order at most two, and neither satisfies $x^2+x+1=0$ at $p>3$. The same assertions hold for the actual matrix, since equality of actions on the special fibre identifies every finite étale $p^{a_p}$-torsion module. Thus in each actual normalizer the matrix belongs to the Cartan (its order is three), and in its norm-one part the two possible generators are inverse. This also forces $3\mid p+1$.

For clarity, the local estimate used from the positive-contact theorem is its equation (6), applied on a proper good model to a pair of automorphism graphs agreeing on all marked sections modulo $\varpi^k$. It bounds the sum of the Smith valuations of the full evaluation matrix from below by $k d_N^2 G_N$. Its proof uses the graph as a Cartier divisor on the special fibre and its truncated lift, and vanishing for the corresponding ample line bundles. The proof is valid in characteristics two and three, with $N$ invertible there. The global inequality (5) in that paper normalizes the lower bound by $e_q d_N^2$. Each place therefore gives $G_N L_q\log q/3$ times its normalized local degree, for its own unordered pair $\{\gamma,\gamma^{-1}\}$. At the old primes $q\ge5$ the quoted proof supplies $v_q J$ in place of $L_q$. There are at most $2^{s-1}$ unordered simultaneous pairs in the specified product of Cartans; use one global evaluation map per pair exactly as in §4 there. This proves (1), retaining the same $\alpha$ and $\gamma$ throughout all factors at each place.

The existing bound $p^{a_p}\ll1+H$ gives $\log N\ll1+H$ by the elementary least-common-multiple estimate in the positive-contact theorem. Thus $C(H,d_N)\ll1+H$, $G_N\gg N$, and $2^s\le N^{\log 2/\log41}$. These facts prove the stated uniform bound when the mass is at least $\delta H$, including bounded heights.

## An entire moving family of two-division fields

Let $t=6^{3k+1}$, $k\ge1$. For every non-CM rational curve with integral $J$ and two-division cubic $F_t=\mathbf Q(\theta)$, $\theta^3+t\theta^2-t=0$, the full product of its attained nonsplit-normalizer levels at $p>37$ is bounded by one effective absolute constant independent of $k$. The coefficient need not divide $t$.

Indeed $4t^2-27$ is nonsquare, since $t>7$ and $(2t-1)^2<4t^2-27<(2t)^2$. The [integral uniqueness theorem](R2119-the-unique-integral-invariant-in-a-moving-cubic-field-with-smooth-parameter.md) applies with $\mathcal S=\{2,3\}$. Its dyadic premise is automatic because $v_2t=3k+1$ is not a multiple of three. That theorem already bounds the whole product for all noncanonical integral invariants, with effective constants depending on this fixed set only.

On the canonical branch $J=256t^2$, the two valuations and the full height are

$$
 v_2J=6k+10,\quad v_3J=6k+2,\quad
 H=(6k+10)\log2+(6k+2)\log3.

$$
Both valuations are prime to three and in the stipulated ranges. Consequently

$$
 L_2\log2+L_3\log3=H-9\log2-\tfrac92\log3.

$$
Equation (1) bounds the entire attained product for all sufficiently large $k$. The finitely many smaller canonical invariants are covered by $p^{a_p}\ll1+H$ and the same least-common-multiple argument. No first-layer prime is assumed to divide $t$.

The [earlier single-prime CM-contact theorem](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md) already bounds a single contact carrying almost all the height. In particular the canonical families $t=2^n$, $t=3^n$, and $t=5\cdot3^n$ with one dominating contact are previous coverage and are not counted again. For the new displayed family, the two individual asymptotic fractions are $\log2/\log6$ and $\log3/\log6$, both below its $j_*=0$ threshold $2\sqrt2/3$. That paper's §5 explicitly retains a separate orbit for each rational contact prime. Here the true order-three inertia puts every selected component in its original Cartan, allowing the common list of only $2^{s-1}$ unordered pairs and the simultaneous inequality (1). We do not claim that every other older test fails on every member of the family.

More generally, for a canonical invariant $J=256t^2$, the criterion applies whenever the displayed noncubic contacts carry a fixed positive fraction of its full height. The dyadic term itself is absent when $t=2^n$ and $n\equiv2\bmod3$, because $v_2J=8+2n$ is then a multiple of three; this is a limitation of that particular term, although the just cited old single-prime theorem covers the one-contact canonical family. No general absolute bound is asserted when the detected mass is small compared with $H$.
