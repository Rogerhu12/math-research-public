# R2119 — Smooth cube differences excluded by the actual three-line character

Use the actual five-field comparison, its normalized noncube parameter $B$, $W=\mathbf Q(t)$ with $t^3=B$ real, the block character $\chi/W$, and the largest common torsion level $N=\gcd_{q\text{ true pole}}(-v_q(j(E)))$, as in [the complete quadratic character calculation](./R2119-the-ramified-character-of-the-actual-three-lines-in-the-five-fields.md). Its source blob is e5bcf2edd92c26629012a513dd44f0a25c2a0511. In particular both genuine curves are good outside $d$ and the true poles, both are good at $2,3$ and the assigned primes, $A$ is good at every true pole, and the source $E$ is multiplicative at each pole. We give parameter exclusions that use a specified original prime, even if it is the only one and has depth one. The least possible prime $>37$ is $41$.


## Full-level trace input

The [exact CM comparison theorem](./R2119-the-exact-largest-simultaneous-cm-level-in-the-five-fields.md) gives $E[N]\simeq A[N]$ and says that every prime factor of $N$ is inert in $k$. Also $N\ge P\ge41$, where $P$ is any nonempty assigned odd prime-power product from the original hypothesis. At a prime $q\ne3,d$ good for both curves, the condition $16q<N^2$ forces $a_q(E)=a_q(A)$. If $q\nmid N$, their integer trace difference is divisible by $N$ and has absolute value at most $4\sqrt q<N$. If $q\ge5$ divides $N$, the CM curve has good supersingular reduction, and its irreducible niveau-two inertia on $A[q]$ forces the same good supersingular reduction on $E$ through their actual $q$-torsion isomorphism; both integer traces are zero. At $q=2$ use any original comparison prime $p>37$ and the inequality $4\sqrt2<p$. No mod-$3$ Frobenius is used at the prime $3$. This pays the full-$N$ input in every size test below, without changing the normalized parameter $B$ or replacing its defining assigned exponent by $N$.

## A signed smooth difference when $d=11$

For any integer $n$ put $c=B-n^3$ and suppose $11\nmid c$. Let $r=B^7\bmod11$, the unique cube root of $B\bmod11$. If
$$
             \left(\frac{r^2+rn+n^2}{11}\right)=-1,               \tag{1}
$$
there exists a rational prime $q\mid |c|$ satisfying at least one of
$$
           16q\ge N^2,\qquad
           q\equiv1\bmod3\ \text{ and }\ (-11/q)=-1.              \tag{2}
$$
The prime in (2) is different from $3,11$; the quadratic symbol in the second alternative is at an odd unramified prime. In particular a signed smooth $B-n^3$ supported solely on $3$ and on primes $16q<N^2$ with $q=2\bmod3$ or with $q$ split in $k=\mathbf Q(\sqrt{-11})$ is excluded by (1). This includes arbitrary powers of $2,3,5$, of either overall sign for the difference. For $c=\pm1$ the assertion means that (1) is impossible. No sign is assigned to a ray conductor prime: $11\nmid c$ makes $t-n$ a unit at *both* primes above $11$.

Indeed $u=t-n$ is integral with signed global norm $c$. At the unique ramified prime of $\chi$, of residue degree two over $11$, its residual norm to $\mathbf F_{11}$ is
$$
        (r\zeta-n)(r\zeta^{-1}-n)
              =r^2+rn+n^2
              =(B-n^3)/(r-n)\pmod{11}.
$$
Here $\zeta$ is a primitive cube root in $\mathbf F_{121}$. Squareness in $\mathbf F_{121}$ is squareness of the finite-field norm in $\mathbf F_{11}$. Global reciprocity and triviality of the real character therefore give
$$
                         \chi((u))=
                  \left(\frac{r^2+rn+n^2}{11}\right).
$$
A negative integral ideal has a negative prime ideal factor $\mathfrak q$ above a divisor of $|c|$. At three the local group stabilizes the ordinary three-line, and at a true pole it stabilizes the Tate line. Any power of a local element fixing a line still fixes a line. Thus no element of those decomposition groups that stabilizes the selected partition can exchange its two blocks. These primes cannot yield $\mathfrak q$. No prime above $11$ divides $(u)$.

It remains to check every possible rational prime with $16q<N^2$. Both curves are good at the remaining $q$. The full-level trace lemma below gives equality of the rational integer traces $a_q(E)=a_q(A)$, including $q\mid N$. Thus reducing the trace equality modulo three uses only the actual good Frobenius at $q\ne3$, even if $q$ is one of the odd comparison primes. The equality of traces implies equality of traces modulo three at **every power** of this Frobenius because the determinants are both $q$.

If $q$ splits in $k$, every such power for $A$ has eigenlines over $\mathbf F_3$: $3$ splits in the CM order and the image of $G_k$ is in the split Cartan. A negative prime above $q$ has $g^f$ on the $E$-lines exchanging the blocks, hence no eigenline, for $f=f(\mathfrak q/q)$ and a compatible Frobenius $g$. Its characteristic polynomial cannot be the same. If $q=2\bmod3$, the determinant says that $g$ itself is an odd permutation. It can only be a transposition or four-cycle. A transposition, or any power, fixes at least one line. A four-cycle acting on the four $\mathbf F_3$-lines has no eigenline; with determinant $-1$ its trace modulo three is nonzero, since trace zero would give the split polynomial $X^2-1$. On the reference, the split Cartan normalizer in $\operatorname{PGL}_2(\mathbf F_3)$ is the group preserving an unordered pair of lines. It has order four and every nonidentity element is an involution; an odd element is a transposition and its trace with determinant $-1$ is zero. This contradicts the trace equality. This argument includes the good dyadic prime $q=2$. The remaining small possibility is exactly the second condition in (2). No assertion about a prime with $16q=N^2$ was used.

## Excluded sums and differences of cubes for $d=19,43,67,163$

For each of the four fields take
$$
             \ell=(d+1)/4=5,11,17,41
$$
in the respective order. If $n$ is a positive multiple of $6d$ with $\ell\nmid n$, the five-field comparison is impossible for
$$
                       B=n^3+\ell^3\quad\text{or}\quad
                       B=n^3-\ell^3>0                              \tag{3}
$$
whenever $B$ is a noncube. The same exclusion is a test on the pure cubic field: the actual normalized radicand can differ from a displayed radicand by a rational cube, or be the square of one times a rational cube, provided the genuine $\ell$ is a good prime of $E$. This final proviso is automatic for the exact integers (3), since $\ell\nmid B$; in the more general field-only use it can instead be checked on the original $J$.

To prove the assertion for the exact parameter, $\ell$ is prime, is $2\bmod3$, and splits in $k$ since $-d=1\bmod\ell$. It is different from $3,d$ and from every assigned exceptional prime, the latter being inert in $k$. Also $16\ell<41^2\le N^2$. Both curves are good at $\ell$, and Hasse plus the common congruences give $a_\ell(E)=a_\ell(A)$. As $3$ is inert in these four CM fields, a Frobenius at this split $\ell$ for $A$ acts in $\mathbf F_9^\times$ with nonsquare determinant modulo three, i.e. determinant $-1$. A generator of the cyclic group of order eight has norm $-1$, as do precisely its odd powers. The projective image of any of these has order four; its characteristic polynomial is irreducible and its trace modulo three is nonzero. Therefore the rational Frobenius of $E$ has the same nonsplit characteristic polynomial of determinant $-1$ and is a four-cycle on the four actual lines. For the real cubic $W$ the cycle type at $\ell$ is $(1,2)$. At its linear prime the four-cycle exchanges the blocks of the fixed matching. At its quadratic prime the square of the four-cycle exchanges the blocks of either of the two moved matchings, because its central double transposition labels the fixed matching. Both prime ideals of $W$ above $\ell$ are consequently negative for $\chi$.

For $u=t-n$ we have $Nu=\pm\ell^3$, of the sign in (3). It is a unit at $3,d$. The factorization of $T^3-B$ at $\ell$ is separable with the unique linear root $n\bmod\ell$, since the cube map on $\mathbf F_\ell^\times$ is bijective and $\ell\nmid n$. Only this linear prime can divide $u$, and the norm gives exponent three. Thus $\chi((u))=-1$.

On the other hand at the three linear $d$-primes the residues of $u$ are the three cube roots of $\pm\ell^3$ because $d\mid n$. They differ from each other by cube roots of unity; every cube root of unity in a finite field is a square. All three residue signs are the same. The product of the two belonging to the ramified primes of $\chi$ is $+1$, regardless of which of the three is the unramified prime. At the two places over $3$ the nonzero residue of $t-n$ is identical in $\mathbf F_3$; both local tame characters on units are the quadratic residue, and their product is $+1$. All remaining finite places are unramified, and the real place has trivial sign. Global reciprocity now gives $\chi((u))=+1$, the required contradiction. For the field-only variant use the same element $u$ built from the generator whose cube is (3); the two-block character and its ramified places are properties of the true projective extension over that same field.

More generally fix the same $d$ and let $B=n^3\pm s^3>0$ be a noncube with $6d\mid n$, $(n,s)=1$, $s>0$ and every prime $q\mid s$ congruent to $2\bmod3$. All such $q$ are odd and prime to $3d$, as follows from $(n,s)=1$. If all satisfy $16q<N^2$, then the quadratic symbol satisfies
$
                         \left(\frac{3d}{s}\right)=+1.              \tag{4}
$
Indeed $q\nmid B$ so both curves are good there. For $q$ split in $k$ the same argument as at $\ell$ makes the linear $q$-prime negative. For $q$ inert in $k$, the CM trace is zero. Equality of traces follows from the full-level trace lemma, including every $q\mid N$. The original odd permutation is then a transposition, so the linear $q$-prime is positive. These two signs give $-\chi_k(q)=\chi_{3d}(q)$ since $\chi_{-3}(q)=-1$. Only the unique linear prime at each $q\mid s$ divides $u=t-n$, with valuation $3v_qs$. The exact same calculation at the conductor primes $3,d$ gives $\chi((u))=+1$, and multiplication yields (4). Thus a negative symbol in (4) requires $16q\ge N^2$ for some $q\mid s$. The special choices in (3) make the contradiction uniform already at depth one.

For any real $Y>0$ there are infinitely many $n$ obeying the hypotheses and making every prime factor of each integer in (3) exceed $Y$. Impose $n=1\bmod\ell$ and divisibility of $n$ by $6d$ and every prime $s\le Y$ different from $\ell$. Then $n^3\pm\ell^3=\pm\ell^3\bmod s$ for all such $s$, and is nonzero modulo $\ell$. For sufficiently large such $n$, $n^3+\ell^3$ lies strictly between $n^3$ and $(n+1)^3$, and $n^3-\ell^3$ strictly between $(n-1)^3$ and $n^3$. Both are noncubes and satisfy the apparent local cube condition at three and cubic residue condition at $d$. They are excluded parameters, without any premise that all their prime factors meet the other restrictions on individual true poles. Together with the $d=11$ residue calculation at $B=n^3+1$, this gives exclusions at arbitrary roughness for each of the five fields.

## A norm-one unit in a prime-radicand example

The unit test itself, even without a Frobenius-size test, is nonvacuous for a supersingular field. Take $d=163$ and the parameter $B=199$. Write
$$
                         u=(119+38t-10t^2)/3,\qquad t^3=199 .
$$
The polynomial identity $N(a+bt+ct^2)=a^3+199b^3+199^2c^3-3\cdot199abc$ gives numerator norm $27$. Integrality away from three is immediate. If $s^3=199$ in $\mathbf Q_3$, then $s=4\bmod9$: the cube map on $3$-adic units has image the units $\pm1\bmod9$, and cubing the nine residues modulo $9$ separates the six unit classes modulo $27$. On the rational component, $(119+38s-10s^2)/3$ is integral with residue $37=1\bmod3$, by substitution of $4\bmod9$. On the other component take $t=s\zeta$, giving
$$
          u=\{(119+10s^2)+(38s+10s^2)\zeta\}/3 .
$$
Both displayed coefficients are divisible by three. Reducing after division, with $\zeta=1$ in the residue field, gives $197=-1\bmod3$. Hence $u$ is an algebraic integer of norm one, with a nonsquare residue at the ramified three-adic place. Modulo $163$ the three roots are $84,97,145$, and the corresponding reductions of $u$ are $132,60,90$. They are $28^2,68^2,47^2\bmod163$, respectively. There is no choice of the unramified $d$-prime making equation (1) of the cited unit theorem hold. This certifies failure on the indicated parameter; it makes no use of a scan of original exceptional primes or of an elliptic curve with that parameter.


## Only odd valuations in the smooth difference and the ordinary cubic class group

In the $d=11$ test (1), the prime $q$ in (2) can always be required to satisfy $v_q(|B-n^3|)$ **odd**. In an integral ideal of negative quadratic character, at least one negative prime-ideal exponent is odd. Such a prime over $q$ cannot lie over $3,11$ or a true pole, as proved in the first section, so $q\nmid3B$. The order $\mathbf Z[t]$ is maximal at $q$ by the unit discriminant of $T^3-B$. The condition $t=n$ in a residue field then gives the *unique* prime over $q$ dividing $t-n$, corresponding to the simple linear factor $T-n$. Its residue degree is one and its exponent in $(t-n)$ is $v_q(|B-n^3|)$ by the integral norm. Thus only the squarefree kernel of $|B-n^3|$ needs the size or splitting test. In particular $B=n^3\pm s^2>0$ with $11\nmid s$ and negative symbol (1) is impossible without any restriction on the support or magnitude of $s$.

For completeness, the following ordinary ideal class condition is the one already proved in [the actual three-line theorem](./R2119-the-ramified-character-of-the-actual-three-lines-in-the-five-fields.md); it is not counted again here. There is a necessary ordinary ideal class condition on $W$ itself for each of the five fields. Write its class group additively modulo $2\operatorname{Cl}(W)$. For $d=11$ one must have $[\mathfrak d_1]=[\mathfrak d_2]=0$. For $d=19,43,67,163$ one must have $[\mathfrak d_0]=[\mathfrak t_2]$. The unramified $d$-prime $\mathfrak d_0$ in this relation must be the very same one that works in the simultaneous tests on all units. This condition uses the actual quadratic radical, not the existence of a square root chosen separately at each completion.

Indeed put the original curve in the rational short model $y^2=x^3+ax+b$ and use its invariants $c_4=-48a$ and $\Delta=-16(4a^3+27b^2)$. The four three-line abscissas sum to zero. Their sums on the two blocks of the real partition are thus opposite, and the action on their signs is precisely its block character. If $Y$ is the square of one such sum, the resolvent identity in the main note gives $36Y=c_4-12\sqrt[3]{\Delta}=z\in W$. This is nonzero since $j\ne1728$. The extension $W(\sqrt z)=X$ is the *specified* quadratic extension. A change of rational short scaling multiplies $z$ by a fourth power, harmless here. At every odd place the valuation of $z$ is odd exactly at the tame quadratic ramification places. At every place above two its valuation is even: the extension is unramified there, and an odd valuation would double the value group upon adjoining its square root. Therefore the vector modulo two of the valuations of the principal fractional ideal $(z)$ is exactly the conductor support of the main note, with no infinite ideal or dyadic contribution.

A principal ideal with this valuation parity makes the product of those primes a square ideal class. For $d=11$ this gives $[\mathfrak d_2]=0$, and $(11)=\mathfrak d_1\mathfrak d_2$ gives the other equality. For the four other $d$, use $(d)=\prod_{\mathfrak d\mid d}\mathfrak d$ and $(3)=\mathfrak t_1\mathfrak t_2^2$. The latter gives $[\mathfrak t_1]=0$; the product of the two ramified $d$-primes has the same class modulo two as $\mathfrak d_0$. Parity of $(z)$ gives the asserted $[\mathfrak d_0]+[\mathfrak t_2]=0$.
