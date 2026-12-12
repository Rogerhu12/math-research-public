# Three binary rotations and a marked Frobenius field criterion for infinite rank

**Theorem (proved).** Use the [remaining binary case](R2119-the-remaining-binary-orbits-and-the-unique-possible-cm-field.md) in which $B=\mathbf Q(E[2])$ has group $S_3$ and its quadratic field is the actual imaginary Cartan sign field $K$, of odd discriminant and unramified at $p$. On the binary-marked oriented curve $Z$ put
$$
       V=\{ f(P)/f(wP): f\in\mathbf Q(Z)^\times,\quad
               \operatorname{div}f\text{ supported on CM points and cusps}\}
              \subset K^\times .
$$
Omit a fixed finite set of primes, containing $2,3,p$, ramification of the fields in use, bad models and special or cuspidal reductions of $P$. Call a remaining prime $q$ admissible when:

1. $E_q$ is ordinary with Frobenius field $K$;
2. on the canonical lift of the marked reduction at a chosen place, at least one of the three binary identifications obtained by postcomposing the original identification with
$$
                           1,\quad \pi_q,\quad \pi_q^2
$$
on binary torsion gives a geometric point whose rational closed orbit differs from its reverse. Here $\pi_q$ is the arithmetic Frobenius endomorphism of $E_q$ and the operators are transported by specialization. The $p$-marking is unchanged.

Condition 1 implies splitting in $K$, since the Frobenius discriminant is a $q$-unit and its square class is that of $K$ with square nonzero reduction. The two choices of place exchange the two Cartan orientations and give the same test. The three choices need not be distinct.

Every nonzero valuation of $V$ outside the omitted set lies over an admissible prime. For **every finite subset** of admissible primes, the cokernel of the valuation map from $V$ to their integer coordinates (one place each) is a quotient of a subgroup of the single finitely generated group $\operatorname{Pic}(Z)$ over $\mathbf Q$. In particular $V$ has infinite rank if and only if there are infinitely many admissible primes. In that case $V$ contains a countably generated free summand detected by individual valuations, simultaneously modulo every power.

## 1. Ordinary discs at arbitrary conductor depth

A value in $V$ has norm one. Outside the omitted set any nonzero valuation must be at a split prime. The divisor of the ratio function $f/(w^*f)$ is supported exclusively on CM points of field $K$ by the linked theorem. Vertical terms cancel between $P$ and $wP$ on the good geometrically integral model. Thus a nonzero valuation requires a horizontal intersection at a marked reduction of $P$ with a non-reversal-stable closed orbit of this field. At a split $q$ such CM reduction is ordinary, since the supersingular endomorphism algebra at $q$ is division. Its endomorphism field has to be $K$.

Put $\mathcal O=\operatorname{End}(E_q)$, maximal at $q$. The Serre–Tate parameter $t$ of any CM lift in this disc is a root of unity of order $q^a$, $a\ge0$. Indeed some endomorphism has distinct components in $\mathcal O\otimes\mathbf Z_q=\mathbf Z_q^2$, and the lifting criterion for $(u,v)$ is $t^{u-v}=1$. It gives the exact lifted order $\mathbf Z+q^a\mathcal O$, including the prime-to-$q$ part. Conversely each such primitive parameter gives a CM lift, with both markings lifting uniquely. Inertia at $q$ acts transitively on the $\varphi(q^a)$ lifts for fixed $a$, by the cyclotomic action over the maximal unramified base. For $a>0$ the total intersection with $P$ is exactly one since each parameter has distance of valuation $1/\varphi(q^a)$ from the unramified section. These are the same deformation facts as in [the integral calculation](R2119-exact-quadratic-dichotomy-and-split-integral-evaluation-of-cm-divisors.md).

## 2. A marked ascent and its entire fibre

On CM curves of order $\mathbf Z+q^a\mathcal O$ there is a unique cyclic degree $q^a$ ascent to order $\mathcal O$ obtained by extending the lattice to its $\mathcal O$-span. Locally the smaller lattice up to scaling is
$$
         \{(x,y)\in\mathbf Z_q^2:x\equiv y\bmod q^a\},
$$
whose span is $\mathbf Z_q^2$ with index $q^a$. Any $\mathcal O$-stable superlattice of this index must be that span. Thus this map with both prime-to-$q$ markings transported by the isogeny is Galois equivariant and commutes with $w$.

On our lifts it is the quotient by the order $q^a$ connected subgroup of the ordinary $q$-divisible group over the valuation ring. Indeed pushing out the extension by the $q^a$-power map on the multiplicative part changes $t$ to $t^{q^a}=1$. Its special-fibre map is the iterated relative Frobenius, with target identified with $E_q$ over $\mathbf F_q$. This gives the canonical lift with the binary marking postcomposed by $\pi_q^a$. At $p$ the marking is unchanged because $\pi_q$ commutes with $T$ at a split prime of $K$. The canonical target has no extra automorphisms by our exclusions.

For clarity the **entire geometric fibre** over this marked target is accounted for by the preceding inertia orbit. Indeed by duality a possible source is determined by a cyclic subgroup of order $q^a$ on the target, with source markings uniquely recovered. In its split maximal lattice a primitive generator of that subgroup must have both coordinates units modulo $q$ to give a source of conductor depth exactly $a$. To see this, on the superlattice obtained by adjoining $(b,c)/q^a$ a diagonal pair $(u,v)$ preserves the lattice exactly when
$$
                        (u-v)bc=0\bmod q^a,
$$
by proportionality to the primitive vector modulo $q^a$; any preserving endomorphism is integral. Thus the number of possible subgroups for $a>0$ is at most $\varphi(q^a)$, by taking the ratio of the two unit coordinates. The lifts of §1 already give that many distinct sources over this very target. For $a=0$ the assertion is immediate.

It follows that a source orbit is reversal-stable if and only if its target orbit is. For the nontrivial implication take an element carrying the target to its reverse. The image of the source and its reverse are in the same fibre, which is transitive under the target stabilizer by the inertia calculation and commutation with $w$. Finally $\pi_q$ on $E_q[2]$ is even since $q$ splits in the binary sign field. Its order divides three. This proves the necessity of the three tests, and every successful test recurs at arbitrarily large positive depths.

## 3. The valuation image

For any finite list of admissible primes, process them successively. At each choose a successful positive depth and take the effective rational closed orbit of one lift at that depth. It meets $P$ with intersection one and misses $wP$ at its own prime by exhaustion of the disc at that depth. At a later prime one cannot assume arbitrarily chosen earlier divisors have zero intersection. Instead choose **each new depth** sufficiently large that the new orbit misses both sections at every earlier prime. This is possible: a CM lift at an earlier prime $r$ has order $\mathbf Z+r^b\operatorname{End}(E_r)$, so its conductor exponent at the new prime $q\ne r$ is fixed and cannot be arbitrarily large. Thus the resulting intersection matrix is integral triangular with diagonal one.

On the group freely generated by these orbits the map of intersection differences to the finite coordinate group is therefore an isomorphism. The kernel of the divisor-class map to $\operatorname{Pic}(Z)$ consists of rational principal divisors and contributes precisely its intersection differences by evaluation. The full valuation cokernel is consequently a quotient of the image of that divisor-class map. The Picard group here is finitely generated by degree and Mordell–Weil. If the admissible primes are infinite this already proves infinite rank. Also one can then select a subsequence of new primes avoiding all earlier supports. Express each sufficiently late divisor class by a fixed initial segment and eliminate the preceding coordinates as in [the single-sided argument](R2119-saturated-norm-one-values-on-the-original-pair-alone-in-every-allowed-quadratic-field.md), obtaining the identity matrix on infinitely many selected coordinates. If there are only finitely many admissible primes, the group is contained in a fixed group of $S$-units and has finite rank. This proves both directions without assuming any density conjecture.
