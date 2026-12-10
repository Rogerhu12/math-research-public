# Square numerators between zero and 1728 and the coefficient-prime rotation quotient

Status: **Proved**.

For a non-CM elliptic curve over $\mathbf Q$ write $J=A/D$ in lowest terms with $D>0$. If $0<J<1728$, $A$ is an integer square and $6\mid A$, then every mod-$p$ representation with $p>37,\ p=1\bmod12$ is surjective. The remaining square numerators in this interval admit only the seven fixed supersingular reductions of §3 at these coefficient primes. Section 4 gives a rational ordinary-endpoint criterion and four further explicit branches. These are necessary conditions on the original curve, without a bound on its denominator. The proof uses the norm-one mark in the actual rotation field.

For the general reciprocity input of §1 fix any attained $p>37$ and put $n=p+1,\ g=\gcd(6,n),\ N=n/g>2$. Sections 5–7 give an explicit polynomial construction of forbidden imaginary quadratic fields for such $p$, and an ordinary ray-class relation carrying all the true poles for each odd quotient. The unrestricted assertion that every $p$ admits infinitely many forbidden fields already follows by choosing ramification primes violating R119. The explicit quadratic family below and its support condition do not claim that all its members pass the older local tests.

## 1. The unavoidable quotient and the original coefficient prime

Suppose $E/\mathbf Q$ is an actual counterexample at the prescribed $p$, with rotation field $K$. By [R1](R1-exact-remaining-image.md) the projective image is dihedral with rotation group $C_n$, and by R5 $p$ is inert in $K$. Let $H/K$ be the **actual** cyclic order-$N$ quotient of the projective rotation; $H/\mathbf Q$ is dihedral. It has the following properties.

* It is unramified at all finite places of $K$ outside $p$, with every place above a true pole of $J$ split completely.
* At the unique prime over $p$ it is tamely totally ramified of degree $N$.

At a potentially multiplicative $q\ne p$, on $G_K$ the Tate action is simultaneously upper triangular up to a scalar twist and belongs to the nonsplit Cartan. Hence its full projective action on the local $G_K$ is trivial. At a potentially good $q\ne p$ the finite geometric inertia on restriction to $G_K$ is cyclic, since its action on $E[p]$ is faithful and is in the Cartan. The order of its projective image divides six. Indeed in characteristics at least five the possible cyclic automorphism groups modulo the signs have orders $1,2,3$. In characteristic two the largest projective automorphism group is $A_4$, with cyclic subgroup orders $1,2,3$; in characteristic three the largest is $S_3$ with the same cyclic orders. The action normally factors through the relevant subgroup when the special invariant is nonexceptional. Alternatively the linear cyclic geometry has exponent dividing twelve as in R21, and scalar squares at the even orders $4,6$ are handled by the geometric central sign. The cyclic inertia order therefore divides $\gcd(6,n)$ and is killed by $C_n\to C_N$. This statement concerns inertia after restriction to $K$; inertia in the dihedral extension over $\mathbf Q$ can contain reflections.

At $p$, [R294, (294.4)–(294.7)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) gives full linear Cartan inertia or its index-three subgroup. The latter requires $p=2,5\bmod9$, hence $3\parallel p+1$ and $3\nmid N$. Therefore the actual inertia surjects onto $C_N$ in all cases. The residue characteristic $p$ does not divide $N$.

The same quotient is already encoded by the [twelfth-power principal-ideal identity R63, (63.8)](R63-all-prime-classes-and-quotient-discriminant-growth.md), also in the [full-depth ideal theorem](R2118-full-depth-inertia-and-principal-ideals.md). In fact $N\mid(p^2-1)/12$: the remaining quotient is $(p-1)/6$ when $p=1\bmod3$, and $(p-1)/2$ when $p=2\bmod3$. Taking the order-$N$ quotient of the cyclic group of twelfth powers of the full linear Cartan thus gives the same marked cyclic quotient. The local facts above explain the modulus in the explicit construction and keep the action at every true pole. We use the prior reciprocity law as an input, without claiming a new local inertia formula.

## 2. A complete original branch from the reduced square numerator

Let $E/\mathbf Q$ be non-CM and write $J=j(E)=A/D$ in lowest terms with $D>0$. If $0<J<1728$, $A$ is a square in $\mathbf Z$, and $6\mid A$, then for every $p>37$ with $p\equiv1\bmod12$ the original representation on $E[p]$ is surjective. The denominator is arbitrary, and the quadratic field below may vary with the point.

Suppose otherwise. By [R1927, (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md), which assumes only an original $p>37$ with $p=1\bmod4$, one has $D=B^p$ and $|A-1728D|=d s^2$ for $K=\mathbf Q(\sqrt{-d})$ and an integer $s>0$. Since $A<1728D$, the squareclass of $K$ is that of $A-1728D$. On the other hand

$$
 [J(J-1728)]_2=[A(A-1728D)]_2=[A-1728D]_2 .

$$
Thus the actual Cartan field is precisely $\mathbf Q(\sqrt{J(J-1728)})=\mathbf Q(\sqrt{c_4})$, the last identity following from $J(J-1728)=c_4^3c_6^2/\Delta^2$. This coincidence is obtained from the reduced numerator on the original curve.

Neither 2 nor 3 is a true pole. The positive even integer $v_2J$ cannot be two by the [complete dyadic table](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md), and hence is at least four. At three the curve is potentially good. The finite geometric inertia is faithfully detected on $E[p]$, since the automorphism group of the good special fiber has order dividing 24 and $p>37$. Its determinant is one on inertia, so its order $e$ divides $2(p+1)$. As $3\nmid2(p+1)$, $3\nmid e$. Over the maximal unramified extension the field killing that finite inertia gives good reduction with ramification index $e$; the change of discriminant gives $12\mid e\,v_3(\Delta_{\min})$. Therefore $3\mid v_3(\Delta_{\min})$ and $3\mid v_3J=3v_3(c_4)-v_3(\Delta_{\min})$. Since $3\mid A$, $v_3J\ge3$.

Take either [canonical pole mark](R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md)

$$
                     w+w^{-1}=2-J/432 .

$$
Its quadratic discriminant is $J(J-1728)/432^2$, hence $w\in K^\times$ with norm one. At every place outside the true denominator, its trace is integral: at 2 and 3 this uses exactly the preceding valuation bounds. Both roots of the monic quadratic with constant term one are therefore units there. The principal ideal $(w)$ is supported entirely above genuine poles, and $w$ is a $p$-unit.

Here $g=2$, $N=(p+1)/2$ is odd and $(N,p-1)=1$. The actual $C_N$ character, unramified away from $p$ and fully split at every pole, gives $w\bmod p\in(\mathbf F_{p^2}^\times)^N$ by the principal idèle relation of §1. Because the reduction also has norm one, it has order dividing two: in a generator $c$ of $\mathbf F_{p^2}^\times$ write $w=c^{(p-1)i}$, so $N\mid i$. Equivalently [R63, (63.8)](R63-all-prime-classes-and-quotient-discriminant-growth.md) gives $w^{12}=1\bmod p$ since the twelfth-power character is trivial on all true pole ideals (the Tate representation over the Cartan field is scalar of sign type); $(12,p+1)=2$. The equation of the mark now gives $J=0$ or $1728\bmod p$. Both invariants are ordinary in characteristic $p=1\bmod12$: their Hasse coefficients in $(x^3+1)^{(p-1)/2}$ and $(x^3+x)^{(p-1)/2}$, respectively, are nonzero binomial coefficients. This contradicts potential supersingular reduction at the original coefficient prime. The old positive-rational-square $c_4$ exclusions require a different squareclass; here $J(J-1728)<0$ and its quadratic field equals the moving imaginary $K$.

## 3. The remaining square numerators give seven fixed supersingular reductions

Retain $0<J=A/D<1728$, the square numerator $A$, and the proposed actual $p>37,\ p=1\bmod12$, and allow all values of $(A,6)$. The field equality $K=\mathbf Q(\sqrt{c_4})$ still holds. Every genuine pole $q$ splits in that field by the two distinct integral Newton slopes of the pole mark. The original Tate criterion then gives $q=1\bmod p$. Consequently $D=1\bmod p$ and $J\bmod p$ is a nonzero square: it is a square since $A$ is, and zero would be an ordinary reduction.

The complete necessary table, in $\mathbf F_p$, is as follows. The entry denotes the value of the **same original** $J\bmod p$, which must be supersingular. The two roots in a quadratic entry may be exchanged.

| Reduced data | Possible $J\bmod p$ |
|---|---|
| $2\mid A,\ 3\mid A$ | None |
| $2\nmid A,\ 3\mid A$ | $27$ |
| $2\mid A,\ 3\nmid A,\ J=1\bmod3$ | $1024$ |
| $2\mid A,\ 3\nmid A,\ J=2\bmod3$ | $1600$, necessarily $(p/5)=1$ |
| $2\nmid A,\ 3\nmid A,\ J=1\bmod3$ | $(4\pm3\sqrt{77})^2$ |
| $2\nmid A,\ 3\nmid A,\ J=2\bmod3$ | $(5\pm3\sqrt{14})^2$ |

Use the same normalized root $w$ of $w+w^{-1}=2-J/432$. Away from the true poles its only nonunit places are the two primes over $\ell=2$ if $2\nmid A$, with opposite valuations $\pm4$, and those over $\ell=3$ if $3\nmid A$, with opposite valuations $\pm3$. This follows from the argument of §2 for positive valuations and the two opposite Newton slopes for negative trace valuation. Each indicated $\ell$ splits in $K$. At $v_\ell J=0$, [R20 §§5–6](R20-exact-quotient-field-and-small-unit-tests.md) gives the same-$J$ good twist with respective integral traces $a_2=-1,\ a_3=1$ for $J=1\bmod3$, $a_3=-2$ for $J=2\bmod3$. The discriminants $-7,-11,-8$, respectively, are nonsquares modulo $p$. Let $r_\ell$ denote the ratio of the two roots of $X^2-a_\ell X+\ell$, and fix any reductions in $\mathbf F_{p^2}^\times$. They have norm one and changing the ordering inverts the ratio.

The twelfth-power ideal value of $\bar{\mathfrak l}/\mathfrak l$ is $r_\ell^{\pm12}$: the two places of $K$ give the conjugate eigenvalues of this original split Frobenius, and the good quadratic twist does not alter twelfth powers. The pole factors of $(w)$ have trivial ideal-character values. Thus R63 (63.8), with a common choice of coefficient-place embedding, gives

$$
                w=\pm\prod_{\ell}r_\ell^{\pm e_\ell}\pmod p,
                 \qquad e_2=4,\ e_3=3 ,

$$
where only the indicated nonunit primes are included. Indeed the quotient of the two sides before the outer sign has twelfth power one and norm one, hence order at most two. The independent signs enlarge the list harmlessly; the original curve is not assigned independently chosen local representations.

For $s=r_\ell^{e_\ell}$ the pairs $(s+s^{-1},s-s^{-1})$ are

$$
 (-31/16,\ \pm3\sqrt{-7}/16),\quad
 (10/27,\ \pm16\sqrt{-11}/27),\quad
 (46/27,\ \pm20\sqrt{-2}/27)

$$
in the order of the three trace rows. They follow from $r_\ell+r_\ell^{-1}=a_\ell^2/\ell-2$. In the one-prime cases $J=432(2-w-w^{-1})$ gives the pairs $27,1701$, $704,1024$, $128,1600$, respectively. The nonsquare member of each pair is excluded by R20 and $p=1\bmod12$: $1701=3^5\cdot7,\ 704=8^2\cdot11,\ 128=2^7$. Here $(3/p)=1$ and $(-1/p)=1$.

With both primes present use $s t+(s t)^{-1}=((s+s^{-1})(t+t^{-1})+(s-s^{-1})(t-t^{-1}))/2$. The $a_3=1$ entries before the square test are $709\pm24\sqrt{77}$, $1019\pm24\sqrt{77}$; the latter are $11(1\pm12\sqrt{77}/11)^2$. The first pair is $(4\pm3\sqrt{77})^2$. For $a_3=-2$ the entries before the square test are $151\pm30\sqrt{14}$, $1577\pm30\sqrt{14}$; the latter are $2(1\pm15\sqrt{14}/2)^2$. The first pair is $(5\pm3\sqrt{14})^2$. If an expression in a discarded row reduces to zero it is excluded by ordinary reduction at zero. R20 makes $7,11$ nonsquares in the first case and $7,2$ in the second, so the indicated square roots of $77,14$ exist in $\mathbf F_p$. This proves the full table.

For the extra test at $1600$, take $C:y^2=x^3+150x+200$, whose $j=1728\cdot25/27=1600$ and discriminant is $-2^9 3^6 5^4$. Its rational cyclic five-isogeny is explicit. At either distinct root $x$ of $x^2-20x+10=0$ one has $x^3+150x+200=540x\ne0$. The tangent formula gives $x(2P)=(3x^2+150)^2/(4\cdot540x)-2x=20-x$. Applying this twice gives $4P=\pm P$; $3P=0$ would instead give $x(2P)=x(P)$. Thus the four points above the two roots together with the origin form a Galois-stable cyclic group of order five. At $p>37$ the curve is good. If its reduction is supersingular then its trace is zero and $X^2+p$ has a root on the stable line modulo five, requiring $(p/5)=1$.

All seven entries are fixed non-CM algebraic numbers. Both real conjugates in each quadratic pair lie strictly between 0 and 1728, as do the rational entries. A CM invariant is conjugate to the invariant of the principal ideal class of the same order. For discriminant $\Delta_{\mathrm{CM}}\ne-3,-4$, the principal period has $\operatorname{Im}\tau=\sqrt{|\Delta_{\mathrm{CM}}|}/2\ge\sqrt7/2$, so $r=|\exp(2\pi i\tau)|<1/4000$. Write $q=\exp(2\pi i\tau)$ and $A_q=\prod_{n\ge1}(1-q^n)^{-24}$. The usual product and series for $j=q^{-1} E_4^3 A_q$ give $|E_4-1|\le241r$ and $|A_q-1|\le25r$. Indeed $\sigma_3(n)\le n^4$ and $\sum_{n\ge1}n^4r^n=r(1+11r+11r^2+r^3)/(1-r)^5$; the product estimate follows from $|\log A_q|\le24r/(1-r)^2$. Thus

$$
 |j-q^{-1}|\le\big((1+241r)^3(1+25r)-1\big)/r<798.

$$
The principal conjugate then has absolute value greater than $3200$. The two exceptional order discriminants give $0,1728$. This proves the assertion for all seven entries.

In particular the **union over all rational non-CM original curves with $0<J<1728$ and square reduced numerator** of the exceptional $p=1\bmod12$ has natural density zero among rational primes, also relative density zero within that congruence class. Choose fixed elliptic models for the three rational values over $\mathbf Q$, and one value of each conjugate pair over $\mathbf Q(\sqrt{77})$ and $\mathbf Q(\sqrt{14})$, respectively. Remove their finitely many bad rational primes. In a quadratic row the proposed $p$ splits in its stated field, and at least one degree-one place has precisely the selected supersingular reduction. In a rational row use its rational place. At every such place the Frobenius trace is zero by $p>3$. For each of these five fixed non-CM models the open image theorem over number fields gives full $\mathrm{GL}_2(\mathbf F_\ell)$ image for every sufficiently large auxiliary prime $\ell$. For odd $\ell$ this group has $\ell^2(\ell-1)$ trace-zero matrices, a fraction $\ell/(\ell^2-1)$: among the $\ell^3$ traceless matrices, precisely $\ell^2$ are singular. Chebotarev and the prime ideal theorem bound the upper density of the projected rational primes by the same fraction, since each counted rational prime supplies at least one prime ideal of norm $p$. Taking the finite union and then $\ell\to\infty$ proves the density assertion. It leaves possible isolated arbitrarily large coefficient primes.

## 4. Rational shifts that are ordinary at the coefficient prime

The same argument applies to further original branches on both sides of $1728$. Fix $a=r/s\ne1728$ with $r,s\in\mathbf Z,\ s>0,\ (r,s)=1$. Let $p>37,\ p=1\bmod12,\ p\nmid s$. Suppose $J=A/D$ is strictly between $a$ and $1728$ and

$$
     s|sA-rD|\text{ is a square in }\mathbf Z,\qquad
        4(sA-rD)/((1728s-r)D)\text{ is integral outside the true poles of }J .

$$
A sufficient simple integer condition for the second requirement is $1728s-r\mid4(sA-rD)$. Then any original exceptional $p$ would require $J\equiv a$ or $J\equiv1728\bmod p$. In particular it is excluded if $a\bmod p$ is ordinary.

Indeed $[K]=[-|A-1728D|]_2$ by R1927. The two signs of $sA-rD$ and $A-1728D$ are opposite, and

$$
 [(J-a)(J-1728)]_2=[s(sA-rD)(A-1728D)]_2=[-|A-1728D|]_2 .

$$
The root of $w+w^{-1}=2-4(J-a)/(1728-a)$ belongs to precisely this $K$, because the polynomial discriminant is $16(J-a)(J-1728)/(1728-a)^2$. It has norm one and its principal ideal is supported only above true poles. The preceding reciprocity argument gives $w=\pm1\bmod p$. Evaluate
$J=a+(1728-a)(2-w-w^{-1})/4$ in $\mathbf Z_p$. This also works when $a=1728\bmod p$. Both possible endpoints must be ordinary to conclude the contradiction.

For infinitely many choices of rational endpoint the ordinary input is automatic: take $a$ to be the invariant of a rational elliptic curve with a rational cyclic 3-isogeny. Its reduction at $p$ is ordinary whenever $p=1\bmod12$ and $a$ is $p$-integral. If the reduction is $0$ or $1728$ this was checked above. Otherwise there is a good model over $\mathbf Q_p$ of the same invariant (for example the model in R20 §6), which is a quadratic twist of the given curve and still has a stable 3-line. On its mod-three representation Frobenius has determinant $p=1\bmod3$; its two diagonal characters are the same sign, giving nonzero trace modulo three. It cannot be supersingular, since the supersingular rational-prime trace is zero for $p>3$.

For explicit rational curves put $a_1=t,\ a_3=t^2$ in $y^2+a_1xy+a_3y=x^3$, with $t\ne0,27$. The tangent $y=0$ at $(0,0)$ has intersection multiplicity three, giving rational 3-torsion. The invariants give $j=t(t-24)^3/(t-27)$. Thus $z=t-27$ gives $a=(z+27)(z+3)^3/z$. Here are applications independent of the choice of $p=1\bmod12$. The square in each row is positive.

| Endpoint | Interval for $J$ | Sufficient condition on the reduced data |
|---:|---|---|
| $432$ ($z=-9$) | $432<J<1728$ | $A-432D$ is a square divisible by 6 |
| $2160$ ($z=3$) | $1728<J<2160$ | $2160D-A$ is a square divisible by 6 |
| $1792$ ($z=1$) | $1728<J<1792$ | $1792D-A$ is an even square |
| $-208$ ($z=-1$) | $-208<J<1728$ | $A+208D=(22v)^2$ for an integer $v$ |

In the first row $|1728-a|/4=324=2^2 3^4$; in the second it is $108=2^2 3^3$. The shifted square has positive even valuations at 2 and 3, and these primes do not divide $D$ under the proposed exception. Its ternary valuation cannot be two: $v_3a=3$ in both rows would then give $v_3J=2$, contrary to $3\mid v_3J$ proved above. The third row needs $16$ to divide the square; dyadic valuation two would instead give $v_2J=2$ since $v_2(1792)=8$, contrary to R2102. The final row needs $484=22^2$, which is exactly the stated divisibility. Each row therefore has the required integral trace. The parameter $a$ is an ordinary comparison value at the coefficient prime, not the invariant of a second exceptional curve.

## 5. A residue test and the explicit quadratic family

Choose a generator $b$ of the norm-one subgroup of $\mathbf F_{p^2}^\times$, and an odd positive integer $u$ with $u\equiv b+b^{-1}\bmod p$. For every positive integer $a$ satisfying

$$
          a\equiv1\bmod p,\qquad (a,u)=1,\qquad 4a^N>u^2

$$
put

$$
                   K_a=\mathbf Q\!\left(\sqrt{u^2-4a^N}\right).

$$
Then $p$ is unramified inert in $K_a$, and **no non-CM elliptic curve over $\mathbf Q$ at this exceptional prime can have actual rotation field $K_a$**. This assertion allows every rational invariant and every denominator. For the given $p,u$ these are infinitely many distinct imaginary quadratic fields. Their ramification can additionally avoid any fixed finite set of rational primes, apart from any explicitly prescribed ramification witness. No assumption about simultaneous satisfaction of every other earlier necessary condition is made.

Let $\beta\in K^\times$ be a unit at $p$, with principal ideal an $N$-th power. At every other place the original cyclic character of §1 is unramified, and the valuation contributes an $N$-multiple. There is no real-place contribution. The principal idèle law shows that the local unit $\beta$ is killed by the **same** order-$N$ rotation character at $p$. This remains true if $(\beta)$ is an $N$-th power only after allowing arbitrary integer exponents at the actual poles, since those places split completely. Tame total ramification makes the character on $\mathbf F_{p^2}^\times$ surjective. A surjective character of a cyclic group onto $C_N$ has exactly its $N$-th powers as kernel. Hence

$$
                          \beta\bmod p\in(\mathbf F_{p^2}^\times)^N.       \tag{1}

$$
When $(\beta)=\mathfrak a^N$, R63 also gives this directly: $\beta^{12}\bmod p$ is the $N$-th power of the actual value of the twelfth-power ideal character at $\mathfrak a$, and that value itself is a twelfth power in $\mathbf F_{p^2}^\times$. The preceding divisibility $N\mid(p^2-1)/12$ gives (1) by cyclicity, including the even and composite $N$.

In $K_a$, let $\beta$ be a root of $X^2-uX+a^N$. The quadratic discriminant is negative, and modulo $p$ the two roots are $b,b^{-1}$, distinct and outside $\mathbf F_p$. Thus the polynomial discriminant is a nonsquare unit modulo $p$, so $p$ is unramified inert in $K_a$, and $\beta$ is a $p$-unit. Each $q\mid a$ splits in $K_a$: the roots $0,u$ modulo $q$ are distinct since $q\nmid u$, so Hensel lifts them, also at two. At exactly one prime over $q$ the element $\beta$ has positive valuation; there its valuation is $Nv_q(a)$, by its rational norm $a^N$. There are no other prime divisors of its integral principal ideal. Thus $(\beta)$ is an ordinary $N$-th power ideal.

For a generator $c$ of $\mathbf F_{p^2}^\times$, one can write $b=c^{(p-1)j}$ with $\gcd(j,p+1)=1$. Now $N\mid p+1$, $N>2$, and $\gcd(p-1,p+1)=2$. Therefore $N\nmid(p-1)j$; neither $b$ nor its inverse is an $N$-th power in the full residue group. This violates (1), proving the exclusion.

## 6. Distinct fields and finite local avoidance

Write $D(X)=4X^N-u^2$. Infinitely many rational primes divide values of this polynomial. For an elementary proof, if all such primes belonged to a finite list, take $X$ a multiple of $u^2$ times the product of the list. Then $D(X)/(-u^2)$ is an integer congruent to one at each listed prime and of absolute value bigger than one for $X$ large. Choose a new prime $r\nmid 2Nup$ dividing a value. Its root modulo $r$ is nonzero and simple, since $D'(X)=4N X^{N-1}$. Choose a lift modulo $r^2$ giving valuation exactly one. The Chinese remainder theorem simultaneously imposes $a=1\bmod p$, $a=1\bmod q$ for $q\mid u$, and this chosen lift modulo $r^2$. Large positive $a$ then satisfy the construction and the new prime $r$ ramifies in $K_a$. Taking $r$ outside the previous discriminants gives infinitely many distinct fields.

If a prescribed finite set $\mathcal T$ should be unramified in every constructed $K_a$, choose $r\notin\mathcal T$. For each odd $q\in\mathcal T$ not dividing $pu$, impose $a=0\bmod q$ and obtain $u^2-4a^N\not\equiv0\bmod q$. Odd primes dividing $u$ already have $a=1\bmod q$ and the polynomial discriminant is $-4\bmod q$ there. The coefficient prime is a nonsquare unit as before. At two the discriminant is odd and $1\bmod4$ since $u$ is odd, so two is unramified. These conditions are compatible. They do not assert the other earlier local tests all pass.

## 7. The marked prime orbit in real fields for the odd quotients

This part applies to any odd $h>1$ dividing $N$, with $H_h/K$ the cyclic order-$h$ subquotient of §1. Let $V=K(\mu_h)$, let $A=V^+$ be its maximal totally real subfield and let $\mathcal G=\operatorname{Gal}(A/\mathbf Q)$. The action

$$
             \omega=\chi_{\mathrm{cyc},h}\chi_K:
                        \mathcal G\longrightarrow(\mathbf Z/h)^\times

$$
is well-defined because both factors before descent send complex conjugation to $-1$. It is harmless if $K$ is already the quadratic subfield of the cyclotomic field. The original $p$ splits completely in $A$: in $V$ it has the same two restriction values as complex conjugation since $p=-1\bmod h$ and $p$ is inert in $K$. Fix any prime $\mathfrak p$ of $A$ above $p$, and let $f$ be the squarefree product of the original denominator primes, or one. In the ordinary ray class group modulo $f\mathcal O_A$,

$$
   \boxed{\displaystyle
       \sum_{\sigma\in\mathcal G}\omega(\sigma)^{-1}
                   [\sigma\mathfrak p]=0
          \qquad\text{in }\operatorname{Cl}_{f\mathcal O_A}(A)/h .}       \tag{2}

$$
Weights are residues modulo $h$ and can be lifted arbitrarily to integers. In this ray group rational generators are not removed unless congruent to one.

Indeed $H_h\cap V=K$, as $V/\mathbf Q$ is abelian and the odd dihedral group has abelianization $C_2$. Its Kummer radical in $V^\times/V^{\times h}$ is cyclic of order $h$, with action $\omega$ by the pairing of its cyclic Galois group with $\mu_h$. A generator class fixed by complex conjugation descends to $A$ by norm and inversion of 2 modulo $h$; restriction is injective by the same prime-to-$h$ degree. Choose a representative $\alpha\in A^\times$. At $p$ its valuation is a unit modulo $h$. Over the unramified local cyclotomic base this is the standard tame Kummer computation: if the valuation is $e$, a uniformizer decomposition separates the unramified unit radical, and the tame inertia on $\sqrt[h]\alpha$ has order $h/\gcd(e,h)$. The order is $h$ from §1. Scale the generator by a unit exponent so $v_{\mathfrak p}\alpha=1\bmod h$. The Kummer action then gives $v_{\sigma\mathfrak p}\alpha=\omega(\sigma)^{-1}\bmod h$.

Every valuation away from $p$ is zero modulo $h$, even in residue characteristics dividing $h$: the unramified relative extension remains unramified after base change and its value group does not enlarge, while $V/A$ has degree two. At all poles $\alpha$ is locally an $h$-th power: the rotation field splits over $K$ there, and degree-two restriction descends the class to $A$. By weak approximation divide $\alpha$ by one global $h$-th power so it is a unit congruent to one at all primes of $A$ dividing $f$. The resulting principal ray ideal gives (2).

For example $9\mid p+1$ permits $h=3$ for every original $J$. If $K\ne M$ this gives $A=\mathbf Q(\sqrt{3d})$, $K=\mathbf Q(\sqrt{-d})$. Relation (2) says $[\mathfrak p]-[\bar{\mathfrak p}]=0\bmod3$ in the above ray group. In $\operatorname{Pic}(\mathbf Z+f\mathcal O_A)/3$ rational scalars are trivial, so either prime over $p$ is itself a cube class in this real quadratic order. This requires no prescribed cubic class of $J$. The class in (2) need not be nonzero on arbitrary proposed fields; it is a necessary orbit relation for the original prime and all original poles. The explicit all-$p$ exclusions of §§5–6 do not rely on one of these odd quotients being available. They do not prove an absolute exceptional-prime bound.

