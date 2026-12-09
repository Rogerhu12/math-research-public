# Two cube-sum tests and a two-descent on the specified original rational Mordell targets

Let $E/\mathbf Q$ be non-CM, $J=j(E)$ nonintegral, $D_J=\operatorname{den}(J)>1$, and let $p>37$, $p\equiv2\bmod3$, be an actual nonsplit-normalizer prime of $E$. Write $K=K_p$ for its actual rotation field, $d_K$ for its quadratic class and $d_2=[J-1728]_2$ for the quadratic class of the sign of $E[2]$. In this note $[\,]_2$ and $[\,]_3$ without specification of a local field denote **global** rational square and cube classes. Put $\delta=d_2d_K$. Write $A_b\colon y^2=x^3+b^2$. Define

$$
       L(p)=\frac{p(p-1)}2\log\frac{p(p+1)}{p-1}.

$$
Each of the criteria below implies $\log D_J\le L(p)$. In particular no pole has order divisible by $p^2$, and the attained Cartan depth at $p$ is exactly one. The conclusion about depth here uses nonintegrality. More generally, if $N$ is the product of any selected attained exceptional powers above 37 on this same curve and includes $p$, then $N/p<(p-1)/2$. In part 1 the stronger bound is $N/p<(p-1)/12$. The other powers may belong to different actual Cartan fields. In particular any prime meeting one of these criteria is strictly larger than every other exceptional prime above 37.

**1. Three fixed original cube classes.** Suppose $p\equiv2,5\bmod9$, $\delta\in\{1,-3\}$ in the rational squareclass group, and

$$
                       [J]_3\in\{[2]_3,[4]_3,[12]_3\}.

$$
Then the conclusion holds. There is neither a bound on the discriminant nor a class-number assumption on $K$. In particular the two-division field and the actual rotation field are allowed to vary together. For these fixed classes every pole outside 2 and 3 has order divisible by three; the actual pole theorem excludes 2 and 3. Also every actual $K$ is unramified at the poles (up to a scalar quadratic twist the Tate inertia is trivial at an attained layer), so under the displayed condition the order of *each* pole is even. Thus $D_J=B^{6p}$, $B$ a positive integer, and $\log B\le L(p)/(6p)$.

**2. An unbounded quadratic twist test, including $p\equiv8\bmod9$.** Take one of the following entries of the table. For $p\equiv2,5\bmod9$ set $j=2,1$, respectively.

| $p\bmod9$ | cubic parameter $b$ | quadratic class $D$ |
|---|---|---|
| $2,5$ | $2p^j/J$ | $d_2d_K$ |
| $2,5$ | $4p^{3-j}J$ | $d_K$ |
| $8$ | $p/J$ or $p^2/J$, each individually | $d_2d_K$ |

Use the unique signed squarefree integer representing $D$ (including $D=1$). Let $F=\mathbf Q(\alpha)$, $\alpha^3=2$, $\alpha>0$, and require every prime dividing $|D|$ to have exactly one prime above it in $F$. This always holds at 2 and 3; for $q\ge5$ it says $q\equiv1\bmod3$ and 2 is not a cube in $\mathbf F_q$. Each of the following is sufficient:

$$
\begin{split}
  [b]_3=[2]_3&\quad\hbox{and}\quad(2\mid D\ \hbox{or}\ D\equiv1\bmod4);\\
  [b]_3=[4]_3&\quad\hbox{and}\quad 2\nmid D.
\end{split}                                                     \tag{1}

$$
The proof gives zero rational 2-Selmer group on the very target belonging to the chosen row. Since its cubic is irreducible, its rational two-torsion is zero, and the Kummer injection into this Selmer group implies rational rank zero. The size, sign and number of prime factors of $D$ are unrestricted subject to the indicated tests. The $D=d_K$ row imposes no equality involving the sign $d_2$. For instance, for $p=2,5\bmod9$ and $[J]_3=[p^j]_3$, both rows can be read on the same original input: apply the first line of (1) to $D=d_2d_K$ or independently the second line to $D=d_K$. When the shown cubic identity forces $v_p(J)$ nonzero modulo three, it is a test at the *actual coefficient prime*. Good reduction of $E$ or of the auxiliary modular curve $A_s$ at $p$ is not assumed.

## The original inputs to the rank implication

The [two rational Mordell twists theorem](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md) gives the table above for $p\equiv2\bmod3$. More precisely its width-$6p$ invariant line has quadratic character $d_2d_K$, and its cubic parameter on the original point is $s/J$. The width-$3p$ line has character $d_K$ and parameter $sJ$. At $p$ that theorem uses the actual cubically ramified local type of the modular elliptic curve of conductor $(dp)^2$, where $d=3$ or 6 denotes the width divided by $p$. The scalar at the cusp is accounted for by the same cyclotomic norm at every actual denominator prime. Its single-row assertion is

$$
         \operatorname{rank}_{\mathbf Q} A_b^{(D)}=0
                  \ \Longrightarrow\ \log D_J\le L(p).        \tag{2}

$$
In (2) the indicated character is fixed by $E$, $p$ and the row. The rational cubic and quadratic parameters cannot be chosen after testing ranks. If $p^2\mid -v_qJ$ at just one pole, $q\ge2p-1$ and $p^2\log(2p-1)>L(p)$. An attained second layer implies this divisibility at every pole. The first-layer assertion includes the case where only one order happens to be a multiple of $p^2$.

## Evaluating the first set of rational ranks

The plane cubic $X^3+Y^3=2b$ with its rational point at infinity is rationally isogenous to $A_b$. Indeed the curve for $X^3+Y^3=c$ has short equation $v^2=u^3-432c^2$; at $c=2b$ the coefficient is $-1728b^2=2^6(-27b^2)$. The usual quotient of $A_b$ by its rational order-three subgroup generated by $(0,b)$ has coefficient $-27b^2$. This is also the quadratic twist by $-3$, so both choices of $\delta$ in part 1 have the same rational rank. Rational cubes multiplying $b$ give isomorphic $A_b$.

In the width-$6p$ row the cube-sum parameter is $2b=4p^j/J$. For $[J]_3=[2]$ it is $2p^j$ up to a rational cube. In Cai–Shu–Tian, Theorem 1.2(1), $p^\ast=p$ for $p=2\bmod9$ and $p^\ast=p^{-1}$ for $p=5\bmod9$; hence $p^j$ represents $(p^\ast)^{-1}$ in both cases. Their rank-zero assertion applies to the curve $X^3+Y^3=2(p^\ast)^{-1}$. Their complementary rank-one curve is a different cubic class. For $[J]_3=[4]$ and $[12]$, the respective cube-sum parameters are $p^j$ and $9p^j$ modulo cubes, because $1/3$ and $9$ have the same cube class. The classical Pépin–Lucas–Sylvester rank-zero result for $p,p^2,9p,9p^2$ gives (2) in these two cases. See [Cai–Shu–Tian, Theorem 1.2 and the opening of their constructions](https://arxiv.org/pdf/1412.1950#page=1), *Amer. J. Math.* 139 (2017), 785–816, [DOI](https://doi.org/10.1353/ajm.2017.0021), and Jha–Kundu–Majumdar, *Hilbert's 10th problem via Mordell curves*, [arXiv:2412.04253v2, Theorem 1.1(a)](https://arxiv.org/pdf/2412.04253#page=2), where the four ranks are stated explicitly; the published version is *Canad. Math. Bull.* 68 (2025), 939–949, Theorem 2.1(a), [DOI](https://doi.org/10.4153/S0008439525000219). These four classical rank-zero statements are used only for $p\equiv2,5\pmod9$.

## Two explicit local 2-Selmer obstructions over the pure cubic field

Consider $V_{i,D}\colon y^2=x^3+(2^i)^2D^3$, $i=1,2$. This is $A_{2^i}^{(D)}$. Its cubic root in $F$ is $-D\alpha^{2i}$. Over any field the ordinary cubic-algebra 2-descent sends a nonexceptional point to the class of $x+D\alpha^{2i}$, of norm $y^2$. It sends the point at infinity to 1; at exceptional local points use continuity. The cubic is irreducible over $\mathbf Q$ and over $\mathbf Q_2$ since $3\nmid 2i$. In particular there are no nontrivial rational two-torsion points. The 2-Selmer group embeds in the kernel of squareclass norm $F^\times/F^{\times2}\to\mathbf Q^\times/\mathbf Q^{\times2}$, with these local Kummer conditions. The same cubic descent in an original but different representation appears in [two-descent in the original cubic resolvent](R2119-two-descent-on-actual-neighbors-in-the-original-cubic-resolvent.md), §1. Here $F$ comes from the specified target, and need not be the cubic resolvent $\mathbf Q(\sqrt[3]J)$ of the source.

The integers of $F$ are $\mathbf Z[\alpha]$. The discriminant of this order is $-108$. At 2, $\alpha$ is an Eisenstein uniformizer; at 3, $\alpha+1$ has Eisenstein polynomial $(X-1)^3-2$. In each case the local ring of integers of the totally ramified cubic is generated by that uniformizer. All other primes avoid the index by the discriminant. The Minkowski bound $(4/\pi)(3!/3^3)\sqrt{108}<3$ leaves just ideals of norm 2 to be checked; the unique prime of norm 2 is $(\alpha)$. Thus $h(F)=1$.

Every Selmer class has even ideal valuations at every prime of $F$. At 2, 3 and each $q\mid D$ there is one prime, of odd residue degree 1 or 3, so the norm condition gives this directly. At any remaining $q$ the target has good reduction and its cubic has separable reduction. If $v_q(x)<0$, the valuation of $x$ is even and gives the valuation in all components. If $x$ is integral, a reducing root $-D\alpha^{2i}\equiv x\bmod{\mathfrak q}$ can occur at at most one prime and that prime has residue degree one. Indeed $\alpha^{2i}$ generates the same étale algebra over $\mathbf F_q$ as $\alpha$, and the reduced cubic is separable. The square norm then gives even valuation at that one prime. This argument extends to local exceptional points by the locally constant Kummer map. At infinity norm positivity forces positivity at the only real embedding. By principality and division by a square, only a totally positive unit class remains. Since the unit rank is one and $-1$ is a negative unit, the totally positive units have two squareclasses. We now both identify and eliminate the possible nonidentity class, without any assumption on a fundamental unit.

Put $\varepsilon=\alpha-1$. It is positive and $N\varepsilon=1$. In the basis $1,\alpha,\alpha^2$, the complete set of triples for $\varepsilon w^2 \bmod4\mathbf Z[\alpha]$ is

$$
 (0,0,0),(0,2,2),(1,1,1),(1,3,1),
 (2,0,3),(2,2,1),(3,1,0),(3,3,0).                           \tag{3}

$$
For a reproducible finite verification, run $a,b,c=0,1,2,3$, write $w=a+b\alpha+c\alpha^2$, set $A=a^2+4bc,\ B=2ab+2c^2,\ C=b^2+2ac$, and reduce $(2C-A,A-B,B-C)$ modulo 4. The four triples with odd constant coordinate, hence the four unit triples, are exactly the last two triples having first coordinate 1 and the two having first coordinate 3 in (3). Every one has odd middle coordinate. In particular 1 is absent; if $\varepsilon$ were square in $F_2=\mathbf Q_2(\alpha)$, its unit inverse square root would contradict (3). Thus $\varepsilon$ represents the unique possible nonidentity global class.

We test this class locally. Each time the Kummer representative is divided by a square of $\alpha$ or of a rational power of 2, its class is unchanged. A unit representative of $\varepsilon w^2$ has $w$ integral, so (3) applies. Negative $v_2(x)$ is even in all cases; multiplying by $4^k$ to clear it gives $(u,0,0)\bmod4$ with $u$ odd, absent from (3). For the remaining integral $x$, use $v_F(\alpha)=1,\ v_F(2)=3$.

* For $i=1,\ D$ odd and $D\equiv1\bmod4$, an odd $x$ gives $(x,0,1)$, absent from (3). When $x$ is even, divide $x+D\alpha^2$ by $\alpha^2$; the resulting unit $D+(x/2)\alpha$ has triple $(1,x/2,0)$, also absent.
* For $i=1,\ D$ even, the valuation of $D\alpha^2$ is five. If $v_2(x)=1$ the valuation of $x+D\alpha^2$ is three, and if $v_2(x)\ge2$ (including $x=0$) it is five. Both are excluded by even norm valuation. For odd $x$ the unit triple is $(x,0,2)$, absent.
* For $i=2,\ D$ odd, the representative is $x+2D\alpha$. Odd $x$ gives $(x,2D,0)$, absent. If $v_2(x)=1$, its odd valuation three excludes it. For $v_2(x)\ge2$, division by $\alpha^4$ gives $D+(x/4)\alpha^2$. Its triple $(D,0,x/4)$ with odd first coordinate is absent from (3).

This eliminates $\varepsilon$ on precisely the displayed sufficient branches, for positive and negative $D$, including $D=1$. It proves (1) and (2). It does not require a root number, a parity conjecture or a calculation of a Tate–Shafarevich group. There are unbounded squareclasses satisfying the *arithmetic* support and congruence conditions: for instance any product of distinct primes $q\equiv1\bmod24$ at which 2 is not a cube is allowed in both rows. Such primes exist by Chebotarev: the splitting field $\mathbf Q(\alpha,\zeta_3)$ is $S_3$, its intersection with $\mathbf Q(\zeta_{24})$ is $\mathbf Q(\zeta_3)$, and a 3-cycle restricts trivially to that quadratic field. This statement concerns the set of eligible squareclasses. In applying (1) to a curve the squareclass is always the one in the table, with no freedom to substitute a different eligible product.

## All other attained exceptional layers on the same curve

Let $N$ contain $p$ and be the product of any selected attained prime powers $r^{a_r}$ with $r>37$ on the same original $E$. The original pole theorem separately gives $r^{a_r}\mid -v_q(J)$ at every pole, irrespective of the associated field $K_r$. Distinct prime powers are coprime, so $N\mid -v_q(J)$. Since the curve is nonintegral there is at least one such pole, and the assertion for the selected prime $p$ gives $q\ge2p-1$. Put $c_p=p(p+1)/(p-1)$. For $p>37$ one has $2p-1>c_p$. Consequently the proved rank-zero bound yields
$$
 N\log(2p-1)\le\log D_J\le\frac{p(p-1)}2\log c_p
 \quad\Longrightarrow\quad
 \frac{N}{p}<\frac{p-1}{2}.
$$
In part 1 every pole order is also divisible by six. As $(N,6)=1$, the same argument with $6N$ gives
$$
                         \frac{N}{p}<\frac{p-1}{12}.
$$
This includes the full product of attained layers, which is finite for each fixed non-CM curve. Alternatively all assertions already follow for arbitrary finite selections. If a different exceptional prime $r>37$ were at least $p$, taking a selection containing $pr$ would contradict even the weaker inequality. Thus $p$ is the unique largest exceptional prime above 37, and at most one exceptional prime on the curve can meet these criteria. There is no bound on that largest prime in this deduction. The common divisibility of poles has not been treated as an additional attained Galois layer.

## Boundaries of the deduction

[R19](R19-converse-fermat-fixed-cm.md) deals with three fixed Gaussian congruence families. The dyadic noncube obstruction for $p=1\bmod3$ does not apply in the congruence classes here. In the first part, for example, $v_2(J)=13$ is compatible with $[J]_3=[2]$ and with the necessary inert outcome in [R2102's dyadic table](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md). For that valuation $[J-1728]$ is the unramified nonsquare at 2, as required if $k_2=K$. For the mirror $\delta=-3$, $v_2(J)=4$ and $J/16\equiv5\bmod8$ give $J-1728=16(J/16-108)$ a square at 2, consistent with the same inert $K$. Both possibilities have the stated global cube class for suitable rational multiples of a cube. The sign requirement $J<1728$ when $d_2=d_K$, or $J>1728$ when $d_2=-3d_K$, remains part of the squareclass identity. At the coefficient prime, in the $d_2=d_K$ case, $v_p(J)>0$ gives $J-1728$ of class $-3$ locally, hence the required inert $K_p$ for $p=2\bmod3$. If $v_p(J)\not\equiv0\bmod3$, the earlier actual own-prime depth restriction also applies and can impose a larger required $v_p(J)$. None of these local consistency checks establishes an exceptional global curve. The result supplies an upper bound on the denominator and excludes a second attained layer on the indicated branches; integral invariants and the first layer with small denominator remain outside that exclusion.