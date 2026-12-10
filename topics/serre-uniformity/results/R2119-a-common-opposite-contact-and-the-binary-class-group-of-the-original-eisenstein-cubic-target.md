# A common prime of the three original Eisenstein supports and two local exclusions with arbitrary poles

**Proved.** Let the actual rotation field of a non-CM $E/\mathbf Q$ at $p>37$ and its binary sign field both be $M=\mathbf Q(\sqrt{-3})$. Use the [oriented class](R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md) $b$, with $\psi_{A_b}=\psi_{A_1}\kappa_b^{-1}$, $A_b:Y^2=X^3+b^2$. Write $J=j(E)=1728(1-y^2)=27UV$, $U=8(1+y), V=8(1-y)$, $J=1728-3(m/N)^2$, $N>0,(m,N)=1$. Set
$$
 x=[Jb],\qquad R_t=\prod_{q\ge5,\ q\ne p,\ 3\nmid v_q t}q,\qquad R=R_x.
$$
Cube fields and radicals use the positive cube-free integral representative of a rational cube class.

1. For **every** original $p>37$, with **arbitrary** denominator, neither local cubic class
$$
                       [x]_{19}=[2]_{19},\qquad [x]_{43}=[9]_{43}             \tag{1}
$$
can occur. Equality here is in the full local cube quotient, including valuations divisible by three. The second excluded class also equals $[18]_{43}$. If $3\mid v_{13}x$, the denominator $N$ is a nonsquare modulo 13 for the local class of 2, and a square for either other local unit cube class.
2. There is an absolute $B$ such that at an **integral** invariant with $p>B$,
$$
                        \gcd(R_{Ub},R_{Vb})=R_{Jb}>1.                        \tag{2}
$$
One and the same genuine positive cubic contact occurs in all three products, irrespective of the direct contact support. On the ordering of the [unmarked Cardano theorem](R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md), every such $q$ has $(q/p)=1$ at $p=11\bmod12$. At $p=5\bmod12$ it has $(q/p)=(-1/q)$ on $U$ and $1$ on $V$. If it splits in $M$ it has $4q\ge p^2$. The older theorem established these restrictions on an opposite contact; (2) requires such a prime even when its near-linear sign test fails.
3. There are absolute $c,\delta>0$ such that, at an integral $J$ with $p>B$ and $R<c p^\delta$, $F=\mathbf Q(\sqrt[3]{x})$ is cubic. Write $S=\operatorname{Sel}_2(A_x/\mathbf Q)$, $s_2=\dim_{\mathbf F_2}S$, $a=\dim_{\mathbf F_2}\operatorname{loc}_p S\in\{0,1\}$, $u=\dim_{\mathbf F_2}\operatorname{Cl}(F)[2]$. Then
$$
                   2+2a\ \le s_2\le 1+u,\qquad s_2\text{ even}.             \tag{3}
$$
Either the common-prime product grows polynomially in $p$ or the *ordinary* cubic class number is even. If $u\le2$, then $s_2=2,\ a=0$. If $u=1$, every positive even-valuation virtual unit, including a positive fundamental unit, is a square at both primes of $F$ over $p$. The unique degree-one prime over $p$ represents a square in $\operatorname{Cl}(F)$.
4. For arbitrary $J$, the gcd identity in (2) still holds. Every true pole of width prime to three occurs in all three products and is at least $2p-1$. If $R=1$ at sufficiently large $p$, every true width is divisible by $6p$ and
$$
  [Jb]\in\{[4],[12]\},\qquad (N/13)=1,\qquad
 J\bmod13=\begin{cases}0&[Jb]=[4],\\3&[Jb]=[12].\end{cases}               \tag{4}
$$
For every $\epsilon>0$ these residual nonintegral points satisfy
$$
       \log\operatorname{den}J\gg_\epsilon
                   p^{1/16-\epsilon}(1+\log^+|J|_\infty).                  \tag{5}
$$

## Normalization at the given point

The sign condition makes the odd positive shifted-contact product $V$ of [the exact Eisenstein comparison, assertion 1](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md) equal to one. That comparison, including arbitrary denominators, gives the original $p$-module of a rational sextic twist of a $j=0$ curve. A simultaneous rational quadratic twist by its coefficient makes $E[p]\simeq A_b[p]$: the quotient on $G_M$ for $A_b$ is precisely $\kappa_b^{-1}$ in the specified CM orientation. Write $\Delta_E=-3s_E^2$, $y=c_6/(72s_E)$. In a short equation $Y^2=X^3+AX+B_0$ one has
$$
           B_0=-s_Ey/12,\qquad [s_E]=[3J]\quad\bmod\mathbf Q^{\times3}.
$$
The latter follows from $J=-c_4^3/(3s_E^2)$. At a positive contact $q\ge5$, $y\equiv\pm1\bmod q$ is a local cube and $[B_0]_q=[J/4]_q$. After scaling by $B_0^{1/6}$, $E$ and $Y^2=X^3+B_0$ have identical good special fibers and descent: the linear term vanishes since $3v_qA>2v_qB_0$. Prime-to-$q$ modules and pairings agree, as in [the oriented comparison, Appendix A.2](R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md).

At $q\ne p$ the cubic parts of the two genuine tame inertia eigenvalues now give $v_qb=\pm v_qJ\bmod3$ at every positive contact. Where $v_qJ=0$ the identity $v_q\Delta_E=3v_qc_4$ excludes projective cubic inertia by the short-model good-reduction scaling. At a pole projective inertia is trivial mod $p$, so $3\mid v_qb$. At $p$ the minimal discriminant valuations of both potentially good curves agree by [R24, Lemma 24.1](R24-quartic-parameter-and-discriminant-rigidity.md). Hence $v_pJ=-4v_pb\bmod3$, and $3\mid v_p x$. In particular the own prime never adds a hidden factor to the fixed classes when $R=1$.

At a positive genuine contact one of $U,V$ has valuation $v_qJ$ and the other is a unit. If $v_q b=v_qJ\bmod3$, all three products $Jb,Ub,Vb$ have nonzero valuation modulo three. If $v_q b=-v_qJ\bmod3$, only the product involving the other side does. At a pole $v_qU=v_qV=v_qJ/2$; since $3\mid v_qb$, all three contain it or none does. This proves the gcd identity. The actual Tate criterion gives $q=\chi_M(q)\bmod p$, $p\mid-v_qJ$ at every pole, and $2,3,p$ are never poles; at $p$ use its true potentially supersingular type. Thus $(6p,N)=1$, $\operatorname{den}J=N^2$, and $q\ge2p-1$ by oddness. [Full-depth pole criterion](R2118-full-depth-inertia-and-principal-ideals.md).

We also need square signs. At potentially good primes other than $3,p$, $A_b$ is good over the strict unramified base after ramification dividing three (also at two, by comparison with $A_4$). The same holds for $E$, since its finite inertia embeds on reduction mod $p$. Good scaling gives $4\mid v_q\Delta_E$; the own prime has the same divisibility by R24. At poles the normalized $A_b$ is good since $3\mid v_qb$. An additive potentially multiplicative twist at the original $q$ would have nontrivial scalar minus sign on inertia, hence $E$ is multiplicative. Its discriminant valuation is then the width modulo twelve. Thus off three $v_qs_E=v_qN\bmod2$. Choose the sign of $s_E$ to have rational squareclass $N$ or $-3N$, according as $v_3 s_E$ is even or odd. At a split $q\nmid 6N$, the unramified quadratic sign of $s_E$, after removing its even valuation, is consequently $(N/q)$. For $N=1$ this is exactly the ordering in the cited unmarked Cardano theorem.

## Computing three split fibers, with the elliptic residues included

All of $13,19,43$ split in $M$. None equals the inert $p$ or can be a pole since no $p>37$ divides $12,18,42$. Let $\xi\in\mathbf F_q^\times/\mathbf F_q^{\times3}$ represent the local unit class of $x$. There are three cases.

* At $J=1728\bmod q$ both normalized curves have good reduction: the companion is good since $b$ is a unit up to cubes, and $E$ is potentially good with the same residual inertia. The $j=0$ target is ordinary. A $j=1728$ fiber at $q=3\bmod4$ is supersingular; at $q=1\bmod4$ its ordinary Frobenius quadratic field is $\mathbf Q(i)$ in place of $M$. Both exclude equal traces. The traces would be equal as integers, since $4\sqrt{43}<37$.
* At $J=0\bmod q$ compare the two local sextic parameters $B_0,b^2$. Their valuations agree modulo three because $v_qx=0\bmod3$, and both are even by the normalized discriminant parity above and $2v_qB_0=v_q\Delta_E$. Thus their tame inertia characters agree. For a Frobenius lift the CM eigenvalues are $\pi$ times the respective sixth-root twisting phases and their conjugates, where $\pi$ generates one of the split primes over $q$. A conjugate equality mod $p$ would force $\pi=v\bar\pi\bmod p$ with $v\in\mu_6$. The nonzero difference (the two principal ideals are distinct) has norm at most $4q<p^2$, impossible. Thus the direct Frobenius phases agree; sixth roots of unity inject modulo $p$. Together with inertia this forces $B_0/b^2$ to be a local sixth power, also when $3\mid v_qJ$. Its cubic part is $[x/4]_q$, and its quadratic sign is $(N/q)(y/q)$, since $(-3/q)=1$. Only $\xi=[4]$, $y=\pm1\bmod q$ with that square sign positive, can contribute.
* Otherwise $y\ne0,\pm1\bmod q$, $j=1728(1-y^2)$, $k=j/(j-1728)$. Use $E_*:Y^2=X^3-3kX-2k$. The normalized $E$ is its local quadratic twist by $t$ and is good. From $c_6=1728t^3 k$ one has $(t/q)=(N/q)(24k/y\,/q)$. Equality of the true traces gives the necessary integer identity
$$
             (N/q)(24k/y\,/q) a_q(E_*)=a_q(A_{\xi/j}).                     \tag{6}
$$
This holds with any representative of $\xi$; it does not permit an independent quadratic twist of the target.

The [public trace source](https://github.com/Rogerhu12/math-research-public/blob/23dd823fdbb82b53c33b40ffbc0d793d438ee639/topics/serre-uniformity/scripts/eisenstein_three_fixed_cubic_fibers.cpp) uses the finite sum $a_q=-\sum_t(\frac{t^3+at+b}{q})$ for each good fiber and the preceding elliptic disks. The [Actions run 48612518825](https://github.com/Rogerhu12/math-research-public/actions/runs/48612518825) tested $2,9,18$ at split primes through 3000; only the six displayed counts are used in the proof. Its output SHA-256 is 259fcd61702c567a6dcb8c005bbc35c11e2084cc5ef13415f6f435abff0fd0b7.

| $q$ | $\xi$ | permitted $y$ count, $(N/q)=1$ | count, $(N/q)=-1$ |
|---|---|---:|---:|
|13|2|0|2|
|13|9|2|0|
|13|18|2|0|
|19|2|0|0|
|43|9|0|0|
|43|18|0|0|

At 13 the classes are distinct, and $4/9,12/18$ are cubes. The two allowed $y$'s in the square column are $\pm1$ at $\xi=9$ and $\pm2$ at $\xi=18$, by the first recorded witnesses 1,2, the counts and $(-1/13)=1$. This gives $j=0,3$ respectively. At 43, $2^7=-1\bmod43$ gives $[9]=[18]$. This proves (1) and the test at 13.


## Compulsory common contact and pure cubic two-class obstruction

When $R=1$, the own-prime cancellation leaves exactly the candidate global classes $x=2^i3^j,\ 0\le i,j\le2$. Formula (1) removes $2,9,18$ even with arbitrary poles. For $3,6,36$ the $k=3,z=J$ row of the [two-parity theorem](R2119-both-parity-orbits-and-all-three-cubic-targets-at-every-original-eisenstein-prime.md) has $W_2(A_x)W_3(A_x)=+1$; for $1$ the triadic conductor exponent is even. Indeed [Várilly-Alvarado, Lemma 4.1](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11) applied to the coefficient $x^2$ gives two minus signs at $3,6$ and two plus signs at $36$. The dyadic factor $4^k$ is a cube. Thus the two-parity theorem with $R=1$ bounds $p$ absolutely in each of these classes, for every rational $J$. The only remaining possibilities are 4 and 12, and the test at 13 proves (4). For each of these the [fixed fifth-target theorem, §§2–4](R2119-fixed-heegner-curves-and-two-fixed-selmer-structures-for-every-original-eisenstein-cube-class.md) gives analytic rank one for the actual $A_x^{(p^*)}$, $p^*=(-1)^{(p-1)/2}p$, and excludes integral $J$ at all sufficiently large $p$. This proves (2). Its Legendre conditions and bound at a split common prime follow from the cited true Cardano comparison on the identified opposite support.

For arbitrary $R$ at integral $J$, start from [the true fourth-level theorem (1), $k=6$](R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target.md). If any of its alternatives holds then $p\ll(1+R)^2$, taking $\eta=1$. Otherwise $v_2x=2\bmod3$, $e_3=v_3N(A_x)$ is odd, and $W_3(A_x)(-3/R)=-1$. Indeed $A_x$ then has good supersingular dyadic reduction, of local sign $+1$. The tame local signs at $q\mid R$ are $(-3/q)$, $p$ is good and infinity has sign $-1$, giving $W(A_x)=+1$. Its binary torsion is zero because $3\nmid v_2x$. Thus its finite binary Selmer dimension is even by binary parity over $\mathbf Q$ and the alternating Cassels pairing on the finite quotient of the primary Tate–Shafarevich group.

The binary descent algebra is $F=\mathbf Q(\sqrt[3]{x})$, since a root of $X^3=-x^2$ is $-(\sqrt[3]{x})^2$. It is cubic, with a unique totally ramified prime at 2 and at each $q\mid R$ by the valuation of $x$. At three, $x$ cannot be a local cube since $A_1$ has conductor exponent two there. Its pure cubic is locally irreducible and totally ramified; an unramified cubic is Galois, whereas this irreducible pure cubic has nonsquare discriminant class $-3$ over $\mathbf Q_3$. At all these unique degree-one primes a square rational norm forces even valuation. At the other (good, odd) primes the unramified binary local condition gives even valuations as well. Consequently
$$
 S\subset V^+(F)=\{w\in F^\times/F^{\times2}:w>0
  \text{ at its real place and every finite ideal valuation is even}\}.
$$
This group has dimension $1+u$: send the principal even-valuation ideal to the class of its ideal square root. The kernel is the one-dimensional positive unit group modulo squares, and the square of every representative of a binary ideal class has a positive principal generator. For this signature its norm is then a positive square. This gives the upper bound in (3).

Since $A_x(\mathbf Q_3)[2]=0$, its local binary Kummer group and that of its unramified quadratic twist are both zero at this odd residue characteristic. Thus the two fixed Selmer structures in [the fixed fifth-target theorem, §2](R2119-fixed-heegner-curves-and-two-fixed-selmer-structures-for-every-original-eisenstein-cube-class.md) coincide with $S$. That theorem's one moving local line gives the exact identity
$$
            \dim\operatorname{Sel}_2(A_x^{(p^*)}/\mathbf Q)=s_2+1-2a ,
$$
valid individually for every input (its cube-free representative has $p\nmid6x$). The true fifth target has a nontorsion rational point. If the odd dimension on the right is one, its analytic rank is one by the supersingular binary converse at the good place 2 as in the fixed theorem. The [polynomial lower bound for the varying fifth target](R2119-a-polynomial-lower-bound-for-the-varying-cubic-support-at-a-rank-one-fifth-eisenstein-target.md) gives $R\gg p^{\delta_0}$ for some absolute $\delta_0>0$, since the radical of $6x$ is $6R$. Choose $c,\delta$ to cover this and the earlier near-linear case. Otherwise that dimension is at least three, proving the lower bound in (3).

When $u\le2$, parity gives $s_2=2,\ a=0$. For $u=1$ equality in the virtual-unit bound gives $S=V^+(F)$, so all these classes are local squares over $p$. Its two primes have degrees one and two since $p=2\bmod3$ and $p\nmid6x$. In particular the degree-one prime splits in the unique unramified quadratic subextension of the ordinary Hilbert class field of $F$: this subextension is generated by the square root of a positive even-valuation class by unramifiedness and splitting at the real place. Artin reciprocity gives its ideal class in $2\operatorname{Cl}(F)$.

## Size of every residual denominator with no common prime

At $x=4,12$ write $X=\log^+|J|_\infty,\ H=h(J)$. The fixed fifth-target theorem gives $X\ll_\eta p^{15/8+\eta}\log(2p(1+H))$ for either class with any $J$, using the actual analytic rank one above. At our fixed rotation field, [R2065 (1)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) gives $p\sqrt{1+X}\ll 1+H+\log p$. In particular $1+H\gg p$, so the right side is $\ll1+H$ for large $p$. Fix $0<\epsilon<1/16$. If $1+H\le p^{1/16-\epsilon}(1+X)$, the first bound with $\eta=\epsilon/2$, after absorbing the logarithm, gives $1+X\ll_\epsilon p^{15/8+\epsilon}$. The second instead gives $1+X\gg p^{15/8+2\epsilon}$. Thus $1+H>p^{1/16-\epsilon}(1+X)$ for large $p$. As $H=X+\log\operatorname{den}J$, this proves (5); larger $\epsilon$ follow from a smaller positive choice. The two denominator-dominated fixed classes and the possible class groups in (3) remain open.
