# Three-Selmer ranks of the two rational Mordell targets in the cube family

**Status.** The two rational targets attached to the four fixed CM comparisons have $3^\infty$-Selmer corank exactly one for every prime under consideration. Above the actual denominator threshold both have Mordell–Weil rank one and trivial $3$-primary Tate–Shafarevich group. The same conclusion holds for a varying Cartan field with the class number and ramification hypotheses below. The argument uses the unconditional Selmer parity theorem over $\mathbf Q$. Positive Mordell–Weil rank comes from the modular point when its height meets the specified condition.

Section 5 also gives a zero-rank test with arbitrary two-division sign field and a varying global cubic class. Cancellation at the actual coefficient prime and splitting conditions on the cube-free representative of $p^jJ$ remove the last split valuation in the two $3$-isogeny descents.

## 1. Parameters and statement

Let $D<0$ be an odd fundamental discriminant, $(D,6p)=1$, $K=\mathbf Q(\sqrt D)$, and let $p>37$ be inert in $K$. Put $r=\dim_{\mathbf F_3}\operatorname{Cl}(K)[3]$ and $M=\mathbf Q(\sqrt{-3})$. The arithmetic calculation below requires no elliptic curve giving the prime $p$.

In the application $p$ is an attained exceptional prime of an original non-CM curve over $\mathbf Q$, $J$ is its nonzero rational cube $j$-invariant, and its two-division sign field is its original Cartan field $K$. For $A_s:y^2=x^3+s^2$, the curves $B_s$ in the [two rational Mordell twists theorem](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md) then become $A_s^{(\delta)}:y^2=x^3+\delta^3s^2$, since the power of $J$ disappears modulo rational cubes. Here are the two actual pairs $(s,\delta)$ in each residue class. Their order only distinguishes the two entries.

| $p\bmod9$ | First pair | Second pair |
|---|---|---|
| $1$ | $(p,D)$ | $(p^2,D)$ |
| $2$ | $(4p,D)$ | $(2p^2,1)$ |
| $4$ | $(4p^2,1)$ | $(2p,D)$ |
| $5$ | $(4p^2,D)$ | $(2p,1)$ |
| $7$ | $(4p,1)$ | $(2p^2,D)$ |
| $8$ | $(p,1)$ | $(p^2,1)$ |

Write $s_3(B)=\operatorname{corank}_{\mathbf Z_3}\operatorname{Sel}_{3^\infty}(B/\mathbf Q)$, $t_3(B)=\dim_{\mathbf F_3}B(\mathbf Q)[3]$, and $d_3(B)=\dim_{\mathbf F_3}\operatorname{Sel}_3(B/\mathbf Q)$. For every entry the root number is $-1$. For the untwisted entries

$$
 t_3=1,\qquad s_3=1,\qquad d_3=2.                         \tag{1}

$$
For the entries twisted by $D$,

$$
 t_3=0,\qquad 1\le s_3\le d_3\le 2r+1,\qquad
 s_3\equiv d_3\equiv1\pmod2.                               \tag{2}

$$
Consequently $3\nmid h_K$ gives $d_3=1+t_3$ and $s_3=1$ for **both** entries. All four fixed discriminants $-19,-43,-67,-163$ satisfy the hypotheses with $r=0$.

For a nonintegral original $J$ put $D_J=\operatorname{den}(J)>0$. When $r=0$ and

$$
 \log D_J>\tfrac12\mathcal L(p),\qquad
 \mathcal L(p)=\frac{p(p-1)}2
                 \log\frac{p(p+1)}{p-1},                    \tag{3}

$$
both targets have rational rank one and $\Sha(B_s/\mathbf Q)[3^\infty]=0$. This includes a pole at any attained level divisible by $p^2$. At an arbitrary height the rank of each of these two targets is at most one, and the finite quotient of its $3$-primary Tate–Shafarevich group by its maximal divisible subgroup is zero. In particular a rank-zero argument using vanishing of the $3$-Selmer corank cannot eliminate the four comparisons. The possible rank-zero, corank-one case at small height is distinguished throughout.

## 2. Signs and the two isogenies

Write $w=3$ if $v_2(s)=2$ and $w=6$ otherwise. Then $s\equiv\pm1\bmod9$, and $\delta=D^{[w=6]+[p\equiv2(3)]}$ as a squareclass. The quotient of $A_s$ by $(0,s)$ has equation $y^2=x^3-27s^2$, and is isomorphic to the usual curve for $X^3+Y^3=2s$ by scaling $x,y$ by $4,8$. The positive cube-free representative $m$ of $2s$ is $2s$ or $2s/8$; thus $m\equiv\pm2\bmod9$, with prime divisors $p$ and additionally $2$ exactly when $w=6$. The Birch–Stephens root number formula gives

$$
 W(A_s)=-(-1)^{[w=6]+[p\equiv2(3)]},\qquad N(A_s)=(wp)^2.

$$
Indeed in the formula including the minus sign at infinity the local factor at 3 is $+1$ on these residues, and every prime different from 3 dividing $m$ contributes its quadratic character modulo 3. Twisting a trivial-nebentypus newform by a fundamental quadratic character $\chi_D$ prime to its conductor multiplies its root number by $\chi_D(-N)$. Here this multiplier is $-1$ since $D<0$ and $N$ is a coprime square. This gives $W(B_s)=-1$ for every entry. See [Watkins, §1.1, the sign and conductor formulas](https://magma.maths.usyd.edu.au/~watkins/papers/zk.pdf) and the conductor calculation of the original two-target theorem.

For $B:y^2=x^3+a$, $a=\delta^3s^2$, let $\phi:B\to B':y^2=x^3-27a$ be the isogeny with kernel at abscissa zero. Its dual is denoted by $\hat\phi$. The sequence of Galois modules

$$
 0\longrightarrow B[\phi]\longrightarrow B[3]\longrightarrow
 B'[\hat\phi]\longrightarrow0

$$
with the local Kummer conditions gives

$$
 d_3(B)\le \dim\operatorname{Sel}_{\phi}(B/\mathbf Q)
             +\dim\operatorname{Sel}_{\hat\phi}(B'/\mathbf Q). \tag{4}

$$
For clarity, the image of a $3$-Selmer class in the last cohomology group is locally in the $\hat\phi$-Kummer image, by factoring $[3]$. In its kernel a lift into $H^1(\mathbf Q,B[\phi])$ satisfies the $\phi$ condition at every place: a local $3$-Kummer element mapping to zero is represented by a point of the form $\hat\phi Q_v$, and the ambiguity of lifts comes from $B'[\hat\phi](\mathbf Q_v)$, itself in the $\phi$-Kummer source. This proves (4) even with rational $3$-torsion.

The $\hat\phi$ descent on $B$ uses $L=\mathbf Q(\sqrt a)$, and the $\phi$ descent on $B'$ uses $L'=\mathbf Q(\sqrt{-27a})$. Over these fields the corresponding dual point is rational, hence Weil pairing identifies the indicated kernel with $\mu_3$; restriction is injective since the field degree divides two. For a quadratic field the nontrivial automorphism changes the sign of the chosen dual point, so the cohomology classes are represented by elements of $L^\times/L^{\times3}$ of cube norm. For a rational dual point use $\mathbf Q^\times/\mathbf Q^{\times3}$ without a norm constraint. Locally the representing function on $y^2=x^3+c$ is $y-\sqrt c$, with divisor $3(0,\sqrt c)-3(O)$; at the exceptional point use the inverse class of $2\sqrt c$, since the two conjugate factors multiply to $x^3$. At $O$ the class is trivial. These descriptions apply to classes **locally** in the Kummer image even if they have no representing global point. See [Cohen–Pazuki, §§1.1–2 and Definition 1.3](https://arxiv.org/pdf/0903.4963).

## 3. Valuations and ideal classes

At a split rational prime $v$ with $2\sqrt c$ a unit in the local field, either $x,y$ are integral and at least one of $y-\sqrt c,y+\sqrt c$ is a unit, or $v(x)<0$, in which case $2v(y)=3v(x)$. In both cases the valuation of $y-\sqrt c$ is divisible by three, with the specified exceptional values giving the same result. This also applies when $L=\mathbf Q$ and $\sqrt c\in\mathbf Q$. At an inert or ramified prime of a quadratic $L$, the cube norm alone forces the valuation to be divisible by three: the unique prime above it has residue degree one or two, prime to three. At a split prime cube norm allows at most one independent valuation coordinate, as the two exponents sum to zero modulo three.

At a good prime above $2$, both isogenies extend on good abelian schemes and are finite étale. A local point extends to the valuation ring by properness, and its isogeny preimage is an étale torsor there. When the local descent field is split and the relevant kernel is identified with $\mu_3$, an unramified Kummer class has valuation multiple of three. The point and the chosen dual point are both sections on the good models, and the Weil-pairing identification remains étale on this unramified base. When $w=3$, $s=4u$ with $u$ odd; the substitution $x=4X,\ y=8Y+s$ gives $Y^2+uY=X^3$ of odd discriminant. Its dual and an odd-discriminant quadratic twist have good reduction at 2 as well (the latter twist is unramified there). This accounts for the dyadic valuation even when the displayed short equation is nonminimal.

If $L$ is quadratic, the kernel of finite valuations modulo three maps to $\operatorname{Cl}(L)[3]$ by $(\alpha)=\mathfrak a^3\mapsto[\mathfrak a]$. Its kernel consists of unit classes. Consequently the dimension of a descent space is at most the number of permitted split valuation coordinates plus

$$
 \dim\operatorname{Cl}(L)[3]+
 \dim\left(\mathcal O_L^\times/\mathcal O_L^{\times3}\right).
                                                               \tag{5}

$$
Taking the norm-cube subspace cannot increase this bound. The dimension of rational unit classes modulo cubes is zero.

**Twisted rows.** Here $L=K$ and $L'=K'=\mathbf Q(\sqrt{-3D})$. Their ordinary fundamental discriminants are $D$ and $-3D$: $D$ is odd, squarefree and $1\bmod4$, and $3\nmid D$. The unit bounds in (5) are zero and one respectively. The classes at primes dividing $D$ have zero valuation modulo three in both fields because they ramify. At $3$, the second field ramifies; in the first, even if 3 splits, $2\sqrt a$ is a unit, so the preceding local calculation applies. For all other primes outside $2pD$ use the same valuation calculation or the norm.

Only **one** split valuation coordinate remains between the two fields. For $p\equiv1\bmod3$ the twisted entry has $w=6$. The prime $p$ is inert in $K$; since $\chi_{-3}(p)=1$, it is also inert in $K'$. The odd discriminants $D,-3D$ differ by the factor $-3\equiv5\bmod8$; exactly one field splits at 2. For $p\equiv2\bmod3$, the twisted entry has $w=3$, so good reduction removes the dyadic contribution in both fields. Now $p$ splits only in $K'$. This covers every twisted entry in the table, including both $w=6$ entries in the first row. Writing $r'=\dim\operatorname{Cl}(K')[3]$ gives the estimate $d_3(B)\le r+r'+2$. The Scholz reflection inequality for a positive real quadratic radicand $m$ is $r_3(\mathbf Q(\sqrt m))\le r_3(\mathbf Q(\sqrt{-3m}))\le r_3(\mathbf Q(\sqrt m))+1$. Taking $m=-3D$ gives $r'\le r$, since $-3m=9D$. See [Scholz, Crelle 166 (1932), 201–203](https://doi.org/10.1515/crll.1932.166.201).

For the four fixed fields one can also identify the entire half of (4) coming from $K$: $2$ and $p$ are inert there, $3$ is inert, and $d=|D|$ ramifies. Thus all finite valuations of that half are zero modulo three. The class number is one and its units are $\{\pm1\}$, so $\operatorname{Sel}_{\hat\phi}(B'/\mathbf Q)=0$ for every twisted entry of these four comparisons. In particular every rational point of $B$ already comes from $\hat\phi B'(\mathbf Q)$.

**Untwisted rows.** Here the two fields are $\mathbf Q$ and $M$. The first permits only primes dividing $2s$: at 3, also, $2s$ is a unit and the elementary local calculation applies. The second has class number one and a single unit coordinate from $\mu_3$; $2$ is inert, $3$ ramifies, and only a split $p$ can supply an additional coordinate. For $p\equiv2\bmod3$ (rows $2,5,8$) the rational-coordinate dimension is at most two from $2,p$, while the dimension on $M$ is at most one. This includes **both** untwisted targets $p,p^2$ when $p\equiv8\bmod9$. For $p\equiv1\bmod3$ (rows $4,7$) all untwisted targets have $w=3$. Good reduction removes the rational dyadic coordinate, leaving at most one dimension from $p$, and the dual side has at most two from units and its two places over $p$. The row $1\bmod9$ has no untwisted entry. Thus $d_3(B)\le3$ throughout the untwisted rows.

## 4. Parity and the actual rational points

In the untwisted case $(0,s)$ has order three and there cannot be full rational $3$-torsion by the Weil pairing. In the twisted case $x=0$ gives no rational point since $a<0$. The remaining roots of the $3$-division polynomial satisfy $x^3=-4a$, impossible because $v_p(4a)=2v_p(s)\in\{2,4\}$. Hence $t_3=[\delta=1]$ as claimed.

For an elliptic curve over $\mathbf Q$, let $F$ be the finite quotient of $\Sha[3^\infty]$ by its divisible subgroup. The Cassels–Tate pairing on $F$ is nondegenerate and alternating. Hence $\dim F[3]$ is even. The $3$-Selmer Kummer exact sequence and the cofinite structure of the $3^\infty$-Selmer group give

$$
 d_3=t_3+s_3+\dim F[3].

$$
In detail, the rational point contribution modulo three has dimension $\operatorname{rank}B(\mathbf Q)+t_3$; the torsion group $\Sha[3^\infty]$ is the sum of its divisible part and a finite group, and its divisible corank adds to the Mordell–Weil rank to give $s_3$. The unconditional $3$-parity theorem over $\mathbf Q$ gives $(-1)^{s_3}=W(B_s)=-1$. Together with (4)–(5), this proves (1) and (2). If $r=0$, these identities force $F[3]=0$, so $F=0$. The [parity theorem is Dokchitser–Dokchitser, Ann. Math. 172 (2010), Theorem 1.4](https://annals.math.princeton.edu/2010/172-1/p11).

Under (3), the [squared-divisibility refinement](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md) supplies positive rational rank separately on each of the two specified curves by contraposition of its rank-zero bound. Their rank is bounded by $s_3=1$, so it equals one; the divisible part of their $3$-primary Tate–Shafarevich groups now vanishes as well. For a pole at depth two or higher, the valuation is a positive multiple of $p^2$ and the pole prime is at least $2p-1$, giving (3). In the absence of a point-producing input, the same Selmer corank allows rank zero with a divisible $3$-primary Tate–Shafarevich group of corank one. No global converse at a ramified CM coefficient prime is invoked. The four fixed-CM prime-index perfect-power problem remains open. The improved threshold (3) uses the same specified target and the common trace norm; no sign hypothesis is added.

## 5. A zero-rank test with a varying cubic class and a varying original Cartan field

Here we drop **both** the rational-cube condition on $J$ and the condition on its two-division sign field. Let $p>37$ be an actual exceptional prime, $p\equiv2,5\bmod9$, with original Cartan field $K$ as above. Put $j=1$ for $p\equiv2\bmod9$, and $j=2$ for $p\equiv5\bmod9$. Let $m$ be the unique positive cube-free integer representing $p^jJ$ in $\mathbf Q^\times/\mathbf Q^{\times3}$; the sign can be absorbed in the rational cube. Assume $3\nmid h_K$ and that **each prime $q\mid m$** satisfies

$$
     q\nmid6pD,\qquad q\equiv1\bmod3,\qquad
     \left(\frac{D}{q}\right)=-1.                           \tag{6}

$$
The choice $m=1$ is allowed. The primes dividing $D$ and the size and number of prime factors of $m$ have no fixed bound in these hypotheses. In the original two-target theorem the width-three entry has $s=4p^j,\ e=1,\ \delta=D$, independently of the original two-division field. Its actual curve is $\mathbf Q$-isomorphic to

$$
                         B=A_{4m}^{(D)} .

$$
In particular (6) requires cancellation of the original coefficient-prime contribution modulo rational cubes: $v_pJ\equiv-j\bmod3$.

The following congruences force the vanishing of its **full** finite $3$-Selmer group:

$$
 \begin{array}{c|c}
 m\bmod9 & \hbox{additional condition}\\\hline
 \pm2 & \hbox{none}\\
 \pm1 & (D/3)=-1\\
 \pm4 & (D/3)=+1 .
 \end{array}                                                  \tag{7}

$$
Indeed every prime of $m$ remains prime in both $K$ and $K'$, since $(-3/q)=1$. Neither descent acquires a split valuation at any such prime; even the actual prime $p$ is absent from the coefficients. Both curves have good reduction at 2, including after twisting by $D$. The earlier argument at 3 still applies to $a=D^3(4m)^2$: the untwisted factor is a 3-unit, and $K'$ ramifies. The ramified primes of $D$ supply no valuation. Consequently (4) and (5) now give

$$
             \dim\operatorname{Sel}_3(B/\mathbf Q)
                 \le r+r'+1=1 .                              \tag{8}

$$
The same proof before imposing $r=0$ gives the bound $r+r'+1$.

The cube-sum integer for $A_{4m}$ is $m$, because the unscaled one is $8m$. All its prime divisors are $1\bmod3$, so the sign of $A_{4m}$ is $+1$ for $m\equiv\pm1\bmod9$ and $-1$ otherwise. Its conductor is $3^c\prod_{q\mid m}q^2$, with $c=2$ for $m\equiv\pm2\bmod9$ and $c=3$ otherwise; this includes $m=1$, when the curve is isogenous to $X_0(27)$. These are the same sign and conductor formulas as in §2. The twist multiplier is $-\chi_D(3)^c$, giving $W(B)=+1$ in exactly the cases (7). There is no rational 3-torsion since the $3$-isogeny kernel character is $\chi_D$ and its quotient character is $\chi_{-3D}$, both nontrivial. Thus $d_3$ is even by §4, and (8) gives $d_3=0$. The rank is zero. For the complementary sign the same bound gives $d_3=s_3=1$.

The [squared-divisibility refinement](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md) therefore gives $\log D_J\le\mathcal L(p)/2$ in the nonintegral case (7). It excludes every nonintegral attained $p^h$ with $h\ge2$. If $N$ is the product of all attained maximal prime powers on the same curve, each pole valuation is divisible by $N$: away from the coefficient prime the unipotent action in the Tate uniformization must vanish through the attained Cartan level; the coefficient prime itself has potentially good reduction. All actual pole primes $q$ satisfy $q\ge2p-1$. A single pole gives $N\log(2p-1)\le\mathcal L(p)/2$, hence $N/p<(p-1)/4$.

One can bound the **actual noncube part $m$**, even when the original numerator and $D$ both vary. Every $q\mid m$ has $v_qJ\not\equiv0\bmod3$. It must be a pole. Otherwise $v_qJ>0$; writing $J=c_4^3/\Delta$ gives $3\nmid v_q\Delta$. At $q\ge5$ the curve has potentially good reduction with tame inertia containing an element of order three (a good-reduction extension must make the discriminant valuation divisible by $12$; at residue characteristic $q\ge5$ the automorphism group of a smooth elliptic special fibre has order dividing six or four). This order-three subgroup injects into the residual $p$-torsion since $p>37$, and belongs to the nonsplit Cartan with determinant one. Frobenius at $q$ lies in its exterior coset because $q$ is inert in $K$. Its conjugation inverts the group of order three, while tame conjugation raises it to $q\equiv1\bmod3$. This contradiction proves the pole assertion. Now write $-v_qJ=p t_q$, $t_q>0$. As $p\equiv-1\bmod3$, $t_q\equiv v_qm\bmod3$; the representative $v_qm$ is 1 or 2, so $t_q\ge v_qm$. Thus $m^p\mid D_J$, and in (7)

$$
                   m\le
       \left(\frac{p(p+1)}{p-1}\right)^{(p-1)/4}.            \tag{9}

$$
For $m>1$ the pole assertion supplies nonintegrality itself. This excludes inputs with larger cube-free part, independently of the number of primes in (6) or of $|D|$. A smaller cube-free part at the first layer and unbounded $p$ remain possible under this test.


## Scope relative to the earlier two-descent consumer

The earlier [two-descent on actual neighbors](R2119-two-descent-on-actual-neighbors-in-the-original-cubic-resolvent.md) applied its cube-sum class-group theorem when the auxiliary quadratic parameter was $1$ or $-3$, with original cubic class a power of one prime congruent to $1\bmod9$. Section 5 instead uses the actual width-three target with quadratic twist $D_K$, the two quadratic descent fields $K$ and $K'$, and $v_pJ\equiv-j\not\equiv0\pmod3$. It imposes no original two-division sign and no condition on the 2-class group of the original cubic resolvent. Its varying cubic class and potentially many inert prime factors are new hypotheses on the same original point. The special case $m=1$ overlaps some previously proved fixed $A_4^{(D)}$ zero-rank tests, and is not counted again as a separate result.

## 6. Which original local images can meet the zero-rank rows?

In §5 every prime dividing $m$ is $1\bmod3$, hence $m\bmod9$ belongs to $\{1,4,7\}$. The three positive-sign rows become

$$
 (1,\chi_D(3)=-1),\qquad (4,\chi_D(3)=1),\qquad(7,\chi_D(3)=\pm1).

$$
The following statements concern the **source** curve. Write $[u]$ at three for its class in $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$, with $[2]$ generating the unit quotient. The unit cubes are precisely the units congruent to $\pm1\bmod9$. In both rows of allowed $p$, $[p^j]=[2]$. Thus $3\mid v_3J$, and the three respective classes of $J$ are $[4],[2],[1]$. The true pole bound gives $v_3J\ge0$.

* At $m=1\bmod9$ the original curve at 3 must have tame geometric inertia of order four, $p=3\bmod4$, and $v_3J\ge6$.
* At $m=4\bmod9$ the source has an ordinary good quadratic twist at 3, $v_3J=0$. If $J\bmod3=1$ one must have $(-11/p)=-1$; for $J\bmod3=2$ one must have $(-8/p)=-1$.
* At $m=7\bmod9$ the necessary original local constraints permit either quotient sign, already with a good source at 3.

For the first two rows, suppose initially that geometric wild three-inertia is nontrivial. Its subgroup of order three then acts by three-cycles on $E[2]$: the kernel of reduction from the 2-adic general linear group is pro-two. The same subgroup acts faithfully on the original $E[p]$, inside the nonsplit rotation Cartan, whose outer action is inversion on order three because $p=-1\bmod3$. Thus the two local characters
$\chi_K$ and $\operatorname{sign}(E[2])=[J-1728]$ agree on the full three-adic decomposition group. If $v_3J=0$, the potentially ordinary special fiber has automorphism group of order two, excluding wild three. If $v_3J\ge6$, then $[J-1728]$ as a squareclass is $[-3]$, ramified, whereas $K$ is unramified. If $v_3J=3$, write $J=27u$. For $[J]=[4]$ the two possibilities $u=4,5\bmod9$ give respectively split and ramified sign fields: subtract 64 from $u$ and multiply by 27. Neither is unramified inert. For $[J]=[2]$ the possibilities $u=2,7\bmod9$ give ramified and unramified inert respectively. Neither splits. This rules out wild three in these rows.

With wild three trivial, tame inertia is cyclic. Its only possible orders are $1,2,4$, by the special-fiber automorphism group in residue characteristic three. In the first two cases a quadratic twist achieves good reduction: a decomposition Frobenius section extends the sign on inertia. A good ordinary curve over $\mathbf F_3$ has trace $\pm1$ at $j=1$ and $\pm2$ at $j=2$. Indeed after completing the square, an ordinary model is $y^2=x^3+a x^2+c$, $a,c\in\mathbf F_3^\times$, after translating $x$ to eliminate its linear term. Counting the three abscissas gives these two possibilities. Frobenius has nonzero trace and must be inner. Its respective nonzero discriminants $-11,-8$ must be nonsquares modulo $p$. A good supersingular curve over $\mathbf Q_3$ admits an integral model $y^2=x^3+3b x^2+c x+d$ with $3\nmid c$. Here $c_4=48(3b^2-c)$, $\Delta\equiv-64c^3\bmod9$, and $J/27\equiv1\bmod9$ since $c_4^3/27\equiv-16^3 c^3\bmod9$. Hence $[J]=1$. The remaining inertia order four is inverted by residue Frobenius, so the local group cannot lie wholly in a Cartan. In the inert quotient case the inertia generator lies in the Cartan; its eigenvalues are primitive fourth roots since it has determinant one. This forces $p=3\bmod4$. These calculations prove the ordinary claim and the tame-four claim.

For the latter valuation assertion let $i$ generate tame geometric inertia. Its reduction on $E[2]$ is a transposition: $i\equiv1\bmod2$ on the integral Tate module contradicts $(i-1)^2=-2i$. The unique inertia-fixed nonzero 2-point is preserved by the decomposition group. Moving it to zero, take $y^2=x^3+A x^2+B x$. All three differences of the roots have the same valuation $t$, since after good reduction the integral roots of the cubic are distinct modulo three and differences on the two Weierstrass models scale by a common factor. Now $2t=v_3 B$ is integral and $t$ is not integral: otherwise twisting by a power of 3 normalizes all differences to units and gives good reduction, contrary to the actual order four. Twist so $t=1/2$. Then $A=3a$, $B=3b$ with $b$ a unit. One has

$$
 [\Delta]=[1-3a^2/(4b)],\qquad
 c_4=144(a^2-b),\qquad v_3\Delta=3 .

$$
For $[J]=[4]$ the first expression has class $[2]$. Its residue is $1\bmod3$, hence is 7 modulo nine. Consequently $a$ is a unit and $b=1\bmod3$. This proves $v_3J\ge6$.

Here are source models realizing the local alternatives. For $m=1\bmod9$ use $y^2=x^3+3x^2+12x$. On adjoining $\pi$ with $\pi^4=3$ it becomes $Y^2=X^3+\pi^2 X^2+4X$, with good reduction and inertia of exact order four. The preceding formula gives $[\Delta]=[1-3/16]=[2]$. For $p=3\bmod4$, the centralizer of $i$ is a nonsplit Cartan and Frobenius inverts $i$, giving exactly the inert quotient. For $m=4$ or $7\bmod9$ and split quotient take ordinary $J=2$ or $-1$, respectively, and $(-8/p)=-1$; the standard model $y^2+xy=x^3-36x/(J-1728)-1/(J-1728)$ is good. For $m=7\bmod9$ with inert quotient take the good $y^2=x^3+x+9$. Its special trace is zero, and its unit $J/27$ is a cube. Its Frobenius can be written in a suitable $\mathbf F_p$-basis as $t\,\operatorname{Fr}_p$ on $\mathbf F_{p^2}$, with $\operatorname{Nm}(t)=-3$: the two matrices have identical separable polynomial $X^2+3$. This is an outer element of a nonsplit normalizer.

The local checks can even be imposed on one rational invariant, with a proposed quotient field $K$, at the places $2,3,p$, those dividing $D$, and all primes dividing $m$. The assertion here concerns those completions only. Take $D=-7$ for a negative three-symbol and $-47$ for a positive one. Their class numbers are 1 and 5 (reduced forms of discriminant $-47$ are $(1,1,12),(2,\pm1,6),(3,\pm1,4)$); both fields split at 2. By Dirichlet's theorem choose arbitrarily large $p=2$ or $5\bmod9$, with $p=7\bmod8$ and negative symbols at $-7$ and $D$; these are compatible conditions on the separate odd primes. This ensures the needed ordinary discriminant test and the inertness of $p$ in $K$. Put $d=|D|$. Choose $m=q$ prime of the required class $1,4,7\bmod9$, with $q=-1\bmod p$, $(D/q)=-1$, and $q/p^j$ a cube unit at $d$. At $d=47$ every unit is a cube. At $d=7$ quadratic and cubic residue labels can be prescribed independently in $\mathbf F_7^\times$. Quadratic reciprocity gives $(D/q)=(q/d)$. Thus this second choice follows from the same theorem.

At 2 take any ordinary good odd-unit $J$, which has the required cubeclass since every dyadic unit is a cube. The trace is $\pm1$, and $(-7/p)=-1$ gives the required inner Frobenius, in accord with R2102. At $p$ deform the local curve $y^2=x^3+p^b$, $b=1$ or 2 and $2b=j\bmod3$, to $y^2=x^3+A x+p^b$ with $A\ne0$ sufficiently small. Finite étaleness of the generic $p$-division and Krasner's lemma preserve the mod-$p$ representation under sufficiently small deformations. The initial CM curve has torus over the unramified quadratic extension $\mathbf Q_p(\zeta_3)$ and semilinear Frobenius. Its geometric good-reduction inertia contains the cubic part, retained by the same potentially good tame type for the deforming curves. The new $v_pJ=3v_p(A)-2b$ has the required nonzero class modulo three, and every unit is a $p$-adic cube. At $d$ use $y^2=x^3+d x+d^2$. It has good reduction after a tame quartic change, with inertia $i$ of order four, $j\equiv1728\bmod d$, and hence the prescribed local cubeclass. Frobenius $F$ inverts $i$; $F^2=(iF)^2=-d$ in the mod-$p$ representation, since $F$ has trace zero and determinant $d$. The nonsplit centralizers of $F$ and $iF$ give two quotient characters, both nontrivial on $i$ and differing on $F$, so one is precisely $\chi_D$. At $q$ take split Tate reduction with $v_qJ\equiv1\bmod3$ negative and divisible by $p$, choosing the Tate unit to give the prescribed local cubeclass. Since $(p,q-1)=1$, the Tate parameter is a local $p$-th power; the residual Frobenius has eigenvalues $1,-1$ and can be taken outside a nonsplit Cartan exactly as required.

All local $J$'s lie in $(m/p^j)\mathbf Q_v^{\times3}$. Small neighborhoods preserve the indicated finite representations, using a Weierstrass family and, if necessary, fixed local quadratic twists. Weak approximation on the cube root and on the separate quadratic twist parameter now supplies non-CM rational curves with $J=(m/p^j)u^3$ satisfying the specified checks at this finite set of places. This verifies compatibility of the three root-number rows with these original local tests. It does not assert a global exceptional representation, or impose the proposed quotient character at every other place.
