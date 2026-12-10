# The real two-division sign at 7 and 19 and a necessary external prime on every integral Eisenstein branch without fourth-order contact

**Proved.** Let $E/\mathbf Q$ be non-CM, $p>37$ an actual nonsplit-normalizer prime with rotation field $M=\mathbf Q(\sqrt{-3})$. Write $J=j(E)$. Assume
$$
               v_q(J-1728)>0,\ q\ge5\quad\Longrightarrow\quad
               2\mid v_q(J-1728).                                           \tag{1}
$$
This holds automatically at $p\equiv5\bmod12$. Use the oriented cubic companion $A_b:y^2=x^3+b^2$ as in [the three-Frobenius theorem](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md), with $E'[p]\simeq A_b[p]$ after rational quadratic normalization. Set
$$
 x=[Jb]\in\mathbf Q^\times/\mathbf Q^{\times3},\qquad
 R=\prod_{\substack{q\ge5,\ q\ne p\\3\nmid v_q(Jb)}}q,\qquad
 k_2=\mathbf Q(\sqrt{J-1728}).
$$
The following assertions use the actual companion at this prime.

1. If all poles have even order, $k_2$ equals $M$ or $\mathbf Q(\sqrt3)$, according as $J<1728$ or $J>1728$. For $k_2=\mathbf Q(\sqrt3)$ one necessarily has
$$
 J\equiv54000,\qquad [b]_q=[1]_q,\qquad [x]_q=[2]_q
                  \qquad(q=7,19),                                         \tag{2}
$$
where the first equality is modulo $q$ and the brackets are local cube classes. In fact the reduction of the normalized curve has endomorphism ring of discriminant $-12$ at both places.

2. With all pole orders even, if $R=1$ then for sufficiently large $p$ every pole order is divisible by $6p$ and
$$
 x\in\{[4],[12]\}\quad (J<1728),\qquad x=[2]\quad (J>1728).
$$
All three classes satisfy, for every $\epsilon>0$,
$$
 \log\operatorname{den}J\gg_\epsilon p^{1/16-\epsilon}
                      (1+\log^+|J|_\infty).                                 \tag{3}
$$
Thus at any integral invariant satisfying (1) one has $R>1$ for all sufficiently large $p$, **without assuming the two-division sign field**.

3. At such integral points every $q\mid R$ is a positive nontriple contact with $J=0$. Each one split in $M$ satisfies $4q\ge p^2$. In particular if all $q\mid R$ split in $M$, an external prime of size at least $p^2/4$ is necessary. For $J>1728$ every $q\mid R$ also satisfies $q\equiv1\bmod4$, so $R<p^2/4$ implies the existence of a prime $q\equiv5\bmod12$ of that support.

## 1. The squareclass with even poles

At $p\equiv5\bmod12$, a positive odd contact with 1728 at $q\ge5$ different from $p$ would give a tame inertia element of order four on $E[p]$. Indeed $v_q\Delta$ is then odd and divisible by three. The quotient field is unramified there, so this element belongs to the norm-one Cartan of order $p+1$, impossible. At $p$ itself potential supersingularity rules out reduction to the ordinary invariant $1728$ in this residue class. This proves the automatic assertion.

For all primes satisfying (1), work with the simultaneous normalization $E'[p]\simeq A_b[p]$. The local analysis of [the single-factor theorem](R2119-a-single-factor-at-every-cubic-conductor-prime-from-the-original-three-division-module.md) gives finite inertia of order one or three at every potentially good prime outside $3,p$, including at two. At the own prime [R24, Lemma 24.1](R24-quartic-parameter-and-discriminant-rigidity.md) gives the same minimal discriminant valuation as on $A_b$, namely $0,4$ or $8$. At all poles $E'$ is multiplicative. There is no pole at $2,3,p$.

In particular the valuation of the minimal discriminant away from three is even when the pole orders are even. At two this follows by passing to good reduction with ramification dividing three over the maximal unramified base and using divisibility of the pulled-back discriminant valuation by twelve. It does not assume that inertia on the two-division module is trivial there.

At three the two curves have isomorphic finite geometric inertia images by the linear comparison at $p$. The two-division sign of $A_b$ is $-3$ and ramifies at three. Hence on $T_2 A_b$ some inertia element maps to a transposition mod two. This finite group has an element of order four: the transposition lift has even order, and if its order were twice an odd number, an odd power would be an involution still giving the transposition. In determinant one the only nonidentity involution is $-1$, impossible. Transfer the order-four element to $T_2 E'$. Its square is $-1$, so it cannot be the identity mod two, since $(1+2B)^2\equiv1\bmod4$. Thus the quadratic sign ramifies at three. It is the squareclass of the elliptic discriminant, unchanged by twisting, and hence is $-3$ or $3$ as claimed.

## 2. The real sign fixes two ordinary fibers

Let $k_2=\mathbf Q(\sqrt3)$ and $q=7$ or 19. Both split in $M$, have $(3/q)=-1$, and cannot be poles by the Tate congruence. Nor can $J$ reduce to zero, since $J-1728$ would then have square residue $-1728$ while its local squareclass is 3. Thus $E'$ is good: outside $3,p$ the possible minimal discriminant valuations at potentially good primes $q\ge5$ are $0,4,8$, and $v_qJ=0$ leaves only zero. The companion is good as well. Since $4\sqrt q<p$, comparison gives equality of good traces as integers.

The Frobenius on $E'[2]$ is a transposition, so $E'(\mathbf F_q)$ has even order and only one nonidentity point killed by two. The companion hence has even order. Its two-division cubic $X^3+b^2$ has a root after good scaling. Since $\mu_3\subset\mathbf F_q$, it splits completely, and $b$ is a local cube. Therefore the common Frobenius polynomial is ordinary with roots in $O_M$ and the companion has full rational two-torsion.

The order generated by Frobenius has index exactly two in $O_M$. Indeed for $q=7,19$ the norm-$q$ generators up to units and conjugation are $2+\sqrt{-3}$ and $4+\sqrt{-3}$ respectively. Both have even trace, and multiplication by any unit other than $\pm1$ gives odd trace. Thus the common even trace gives the order $\mathbf Z[\sqrt{-3}]$. The endomorphism ring of the ordinary reduction of $E'$ contains this order. If it were maximal, Frobenius would be $1$ modulo $2O_M$ and all two-points would be rational on $E'$ as well. Hence this ring has discriminant $-12$.

Here is a direct computation of the invariant. On $L=T_2E'_{\mathbf F_q}$ let $D=\pi-1$ with $\pi$ Frobenius. Then $D$ has rank one mod two and $4\mid\det D$ by the order of the companion. Moreover $2\mid\operatorname{tr}D$. Thus
$$
              L'=L+(D/2)L
$$
has index two over $L$ and is stable under $D/2$ by Cayley–Hamilton. This is the lattice of the quotient by the corresponding subgroup of order two (use $E'[2^\infty]=L[1/2]/L$ over the algebraic closure). On this quotient $Z$, $\pi_Z-1$ kills $Z[2]$ and factors through $[2]$. So the endomorphism ring contains $(\pi_Z-1)/2$, which generates $O_M$. Its order-three unit gives $j(Z)=0$. Over the algebraic closure all three order-two subgroups of $Z$ are conjugate under automorphisms. The dual quotient is therefore the quotient of $Y^2=X^3+1$ by $(-1,0)$. Translating the root to zero gives coefficients $a=-3,c=3$ in $Y^2=X^3+aX^2+cX$. The quotient has $a'=-2a=6,c'=a^2-4c=-3$, e.g. via $(X,Y)\mapsto(X+a+c/X,Y(1-c/X^2))$. Its invariant
$$
        \frac{256(a'^2-3c')^3}{c'^2(a'^2-4c')}=54000
$$
is 2 modulo both primes. This proves (2).

## 3. A support-free comparison

At the own prime, $v_pJ\equiv-4v_pb\bmod3$ by §1, so $3\mid v_p x$. A pole is outside $6p$ with companion good there, and has width divisible by $p$ by the Tate congruence. Thus when $R=1$ the even widths are divisible by $6p$, and $x=[2^i3^j]$. For $J<1728$ the [common-contact theorem, final two sections](R2119-a-common-opposite-contact-and-the-binary-class-group-of-the-original-eisenstein-cubic-target.md) gives the two classes and (3). For the real sign, at 7 one has $3=-2^2$ and at 19 one has $3^6=2^6=7$. At each prime 2 is a noncube. Hence (2) gives $i+2j=i+j=1\bmod3$, as required.

For the real sign put $X=\log^+|J|_\infty,\ H=h(J)$. The [level 108 trace theorem](R2119-a-fricke-trace-at-108-for-both-signs-of-the-original-prime-discriminant.md) now gives
$$
              X\ll_\eta p^{15/8+\eta}\log(2p(1+H)).
$$
Also $p\sqrt{1+X}\ll1+H+\log p$ by [R2065 (1)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md). Thus $1+H\gg p$ and the extra $\log p$ can be absorbed. For $0<\epsilon<1/16$, if $1+H\le p^{1/16-\epsilon}(1+X)$, the upper estimate with $\eta=\epsilon/2$ first gives a polynomial bound for $1+X$ by absorbing the logarithm and then $1+X\ll_\epsilon p^{15/8+\epsilon}$. The lower estimate gives $1+X\gg p^{15/8+2\epsilon}$. This proves (3) upon using $H=X+\log\operatorname{den}J$. In particular integral points require $R>1$.

## 4. Split contacts

Suppose $J$ integral and $q\mid R$. The calculation of §1 shows $E'$ has good reduction exactly when $3\mid v_qJ$, and the companion is then good too. Thus $q$ is a positive nontriple contact. Write a minimal short model with constant coefficient $B$. The discriminant valuation is $2v_q B$ since $J$ vanishes modulo $q$ and hence $J-1728$ is a unit. Thus $v_qJ\equiv-2v_qB\bmod3$.

If $q$ splits in $M$, choose a sixth root of $q$, and the same primitive sixth root of unity in the unramified base for both curves. Scale the coordinates by second and third powers of $(q^{1/6})^n$ with $n=v_qB$ for the first curve and $n=2v_qb$ for the second. In both cases good reduction has the form $Y^2=X^3+c$ with unit $c$, since the scaled linear term vanishes on the first curve. A Frobenius lift fixing $q^{1/6}$ acts through ordinary finite-field Frobenius. A tame generator acts through the sixth-root automorphism to power $n$, with the same convention on both curves. This follows by applying the generator to the scaling. The identifications over the algebraic closure with $Y^2=X^3+1$ commute with these automorphisms, and the two finite-field Frobenii differ from its Frobenius by sixth-root units.

Consequently at both the lift and its product with a tame generator the two traces are traces from $M$ of units times the **same** norm-$q$ element $\pi\in O_M$, the units changing by $\zeta_6^{v_q B}$ and $\zeta_6^{2v_q b}$ respectively (or the two inverses). The common choice of $\pi$ follows also by conjugating finite-field Frobenius by a sixth-root scaling, which introduces only that unit. The traces agree modulo $p$ and the norms agree. Thus in the field $O_M/p$ the two entries agree or are conjugate. The conjugate alternative would give divisibility by $p$ of a nonzero element $u\pi-v\bar\pi$ of norm at most $4q$, since the two prime ideals over $q$ are distinct. If $4q<p^2$, only direct agreement is possible in both comparisons. Dividing gives $v_qB\equiv2v_q b\bmod6$, forcing $v_qJ+v_q b\equiv0\bmod3$, a contradiction.

For $J>1728$, $J-1728$ has squareclass 3. At every contact in $R$ this forces $-1728/3=-24^2$ to be square modulo $q$. Hence $q\equiv1\bmod4$, proving the last assertion. No bound on the total size of the surviving support is assumed.
