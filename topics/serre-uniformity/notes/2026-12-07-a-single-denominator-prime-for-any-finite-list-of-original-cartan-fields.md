# A single denominator prime for any finite list of original Cartan fields

Let $\mathcal K$ be any finite nonempty list of imaginary quadratic fields. There is an effectively testable set $\mathcal Q(\mathcal K)$ of rational primes with positive natural density such that the following assertion holds. If an elliptic curve $E/\mathbf Q$ is non-CM and $j(E)$ has a pole at a single $q\in\mathcal Q(\mathcal K)$, then no prime $p>37$ can be exceptional for $E$ with Cartan field in $\mathcal K$. Both the curve and its other denominator primes can vary. The pole exponent is arbitrary. For a specified field the calculation below works in **every ordinary ideal class**, with an exact convergent density and with no restriction on the class number. The ordinary principal class alone gives a relative density greater than $.94$ uniformly in the field.

In particular, fix any finite set $S$ of odd primes and allow all non-CM $E/\mathbf Q$ whose two-division sign field has odd ramification only in $S$ (this includes a trivial sign). There is one positive-density set of primes $q$, depending only on $S$, such that **every** such $E$ having $q$ in its $j$-denominator is surjective modulo **every** $p>37$. One can equally prescribe just the odd primes at which the original Cartan fields are allowed to ramify. This is a sufficient one-pole obstruction; it does not treat curves with no such pole.

## An algebraic test independent of the curve

Fix $K$ with discriminant $\Delta_K<0$. For $q$ split in $K$, take a prime $\mathfrak q\mid q$, its ideal class $C$, its order $h$, and any generator $\alpha$ of $\mathfrak q^h$. Call $q$ good for $K$ when, for **all** $p>37$ inert in $K$ and dividing $q-1$,
$$
                             \alpha^{12}\not\equiv1\pmod {p\mathcal O_K}.             \tag{1}
$$
Conjugating the whole construction or changing the generator has no effect: all global units have order dividing twelve. The class group, the generator and the divisors of $q-1$ can all be computed. The simultaneous set $\mathcal Q(\mathcal K)$ consists of the primes split and good in every field in $\mathcal K$, omitting the finitely many primes $\le3$.

For a genuine exceptional $p$ with this Cartan field, $p$ is inert in $K$. The $p$-local potential supersingularity rules out $q=p$ at a pole. The original Tate representation at $q$ has two diagonal characters with Frobenius values $s,sq$, $s=\pm1$, after its quadratic splitting twist; this assertion about a chosen Frobenius lift still holds if that twist is ramified. Its image is in a nonsplit Cartan at $q$ split in $K$. Since its Frobenius has an $\mathbf F_p$-rational eigenline, it is scalar, whence $q\equiv1\bmod p$. At a Tate prime the inertia is scalar of order at most two. Thus the twelfth power of the chosen Cartan character $\lambda$ has value one on $\mathfrak q$.

For a principal ideal $(a)$ prime to $p$, global reciprocity gives $\lambda^{12}((a))=a^{12}$ or $\bar a^{12}$ modulo $p$, up to changing both Frobenius conventions to their inverses. Indeed R21, Theorem A gives that the character is unramified off $p$ and that on $p$-inertia its exponent relative to the level-two fundamental character is $12$ or $12p$. Under local Artin reciprocity a $p$-adic unit acts in that fundamental character by its residue, up to inverse and the two residue field embeddings. Apply the principal idèle relation; the complex infinite place makes no contribution. This argument uses no global CM elliptic curve with CM by $K$. Taking $a=\alpha$ and using $(\alpha)=\mathfrak q^h$ gives $\alpha^{12}\equiv1\bmod p$. Thus a good pole rules out the original $p$. The reference with the exact local signature is [R21, Theorem A and §§4–5](../results/R21-twelfth-power-signature-and-cm-twists.md).

Finally, every odd prime which ramifies in an original $K$ ramifies in the two-division sign field by [R1318, AS.1 and its ramification argument](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). This uses inertia, including at three; it does not assert equality of the two fields. There are finitely many imaginary quadratic fields with odd ramification in $S$, since the $2$-part of a fundamental discriminant divides eight. Applying the simultaneous assertion to this list proves the stated consequence.

## Density in each ideal class

Write $w=|\mathcal O_K^\times|$. Fix $C$ of order $h$. For any one inert $p$, choose an integral ideal $\mathfrak d$ in $C^{-1}$ coprime to $p$, set $D=N\mathfrak d$, and write $\mathfrak d^h=(b)$. In $H_p=(\mathcal O_K/p)^\times$ put
$$
 m_{p,C}=\#\{x\in H_p:\ N_{\mathbf F_{p^2}/\mathbf F_p}x=D,\quad
                                      x^{12h}=b^{12}\},\qquad
 d_{p,C}=\frac{m_{p,C}}{p^2-1}.                                                     \tag{2}
$$
Here and below norms or coefficients appearing in a residue field are reduced modulo $p$. In this formula $\mathfrak d$ can be replaced independently for each $p$; $d_{p,C}$ is independent of that choice.

Indeed, for $\mathfrak q$ in $C$ put $(\pi)=\mathfrak d\mathfrak q$, so that $N\pi=Dq$ and $\alpha$ may be taken as $\pi^h/b$. The Artin symbols of prime ideals in $C$ in the ray class field $K(p)$ fill a fibre of size $(p^2-1)/w$ over the ordinary class field $H_K$. Multiplication by $\mathfrak d$ identifies that fibre with $H_p/\mathcal O_K^\times$. The event $q\equiv1\bmod p,\ \alpha^{12}\equiv1\bmod p$ is exactly the subset in (2) divided by the free action of those $w$ roots of unity. This proves the claimed fraction and invariance. Its numerator is either zero or $\gcd(12h,p+1)$, since the solutions to the norm equation form a torsor for the cyclic norm-one group. In particular
$$
               0\le d_{p,C}\le \min\{1/(p-1),12h/(p^2-1)\}<1.                      \tag{3}
$$
The fields $K(p)$ are abelian over $K$, contain $H_K$, and ramify only at their own modulus. For any finite collection, the intersection of one $K(p)$ with the composite of the others is $H_K$: it contains $H_K$ and is everywhere unramified and abelian over $K$. Hence all residue choices are independent conditional on the same ideal class $C$. Chebotarev gives the finite avoidance products. Conjugation identifies the counts for $C$ and $C^{-1}$. Higher residue degrees are negligible among the prime ideals of $K$. Therefore the rational primes split with class pair $\{C,C^{-1}\}$ have the same relative good density as the degree-one prime ideals in $C$, namely
$$
                             \prod_{\substack{p>37\\p\ {\rm inert\ in}\ K}}
                                                (1-d_{p,C}) .                       \tag{4}
$$
The removal of the infinite tail is proved below.

The lower bound in (4) is $\gg1/\log(2h)$ with an absolute implied constant. For $p\le12h$ use the first bound in (3) and Mertens's product theorem for the rational primes: the ratio $(1-1/(p-1))/(1-1/p)=1-1/(p-1)^2$ has a uniformly positive product for $p>37$. For the tail use $\log(1-d)\ge-2d$ and the second bound in (3), whose sum even over all integers above $\max(37,12h)$ is absolutely bounded. In particular any fixed $K$ has a positive, explicit relative density in every one of its classes, even if its class group has arbitrarily many generators.

For $C=1$ take $\mathfrak d=(1)$, so $m_{p,1}=\gcd(12,p+1)$. The factors have the values $2,6,4,12$ in the rational classes $1,5,7,11\bmod12$. Ignoring inertness only decreases the lower bound in (4). By integral comparison the sum of all the removed fractions is bounded by
$$
 \sum_{(a,g)=(49,2),(41,6),(43,4),(47,12)}
     g\left((a-1)^{-2}+\frac1{12(a-1)}\right)<.059.
$$
Here the first candidate in the class $1\bmod12$ is taken as $49$ even though it is composite. This proves the uniform principal-class assertion.

## A tail estimate without choosing a root of unity in $K$

For fixed $K,C$ and $q\le X$ let $\mathfrak d$ now be chosen once and for all. Discard the finite $p$ dividing $D$ in the tail. For $Y<p\le X^{1/4}$ there are at most $12h/w$ relevant ray classes. The upper bound of Hinz–Lodemann, Theorem 4, for modulus $p\mathcal O_K$ of norm $p^2$, bounds their contribution for each $p$ by $O_{K,h}(X/(p^2\log X))$. Here the ray class number is $h_K(p^2-1)/w$ and $\log(X/p^2)\ge\frac12\log X$. This is the general number-field ray inequality, prior to any class-number-one specialization in the quoted paper. [Hinz–Lodemann, Theorem 4](https://doi.org/10.1007/BF01301691) · [Wong, published inequality on p. 769](https://www-math.nsysu.edu.tw/~pjwong/stuff/CyclicityAP.pdf#page=13)

For $p>X^{1/4}$ use the same $\pi$ as in (2) and write $s=\operatorname{Tr}\pi$. In $\mathcal O_K$ the integer $t$ with $\pi-\bar\pi=t\sqrt{\Delta_K}$ satisfies
$$
                   |s|,\ |t|\ll_{K,\mathfrak d}\sqrt X,\qquad
                   s^2-\Delta_Kt^2=4Dq.                                           \tag{5}
$$
The following fixed nonzero polynomial in $\mathbf Z[S]$ eliminates the changing twelfth roots even when none lifts to a root of unity of $K$:
$$
 P(S)=N_{K/\mathbf Q}\!\left(\operatorname{Res}_T(T^{12h}-b^{12},\,T^2-ST+D)\right).
$$
The norm here means the product of the polynomial and its coefficient conjugate. For each root $r$ of the first polynomial the other factor is linear in $S$ with nonzero leading coefficient $-r$, so $P$ is nonzero. For a bad pair $(q,p)$, $T=\pi\bmod p$ is a common root at $S=s$, since $q\equiv1\bmod p$, hence $p\mid P(s)$. If $P(s)\ne0$, its size is $O_{K,\mathfrak d}(X^{\deg(P)/2}+1)$, so only $O_{K,\mathfrak d}(1)$ primes $p>X^{1/4}$ occur for that $s$. For each of them (5) has at most two residue classes for $t$ modulo $p$, as $p$ is inert, $p\nmid\Delta_K$, and $q\equiv1\bmod p$. This gives $O_{K,\mathfrak d}(1+\sqrt X/p)$ possible $t$. If $P(s)=0$, there are only finitely many such integral $s$, giving $O_{K,\mathfrak d}(\sqrt X)$ possible pairs $(s,t)$, and only the count of $q$ is needed. Overall, the large-$p$ tail contributes $O_{K,C}(X^{3/4})$ possible $q$. Thus the upper density of the whole tail is $O_{K,C}(1/Y)$. This proves (4). The argument allows $p$ above $\sqrt X$ and avoids estimating $N(\alpha-\zeta)$ for roots outside the field.

## Simultaneous exclusion and its arithmetic range

For each finite prime cutoff, all splitting and ray conditions for the finitely many fields and their finitely many ideal classes are Chebotarev conditions on a finite normal extension. The tail bound summed over this fixed list shows that the infinite intersection has a natural density. For positivity no independence between different quadratic fields is required.

Put $D_*=\operatorname{lcm}_{K\in\mathcal K}|\Delta_K|$. Choose a reduced square class $a$ modulo $D_*$ with $a\ne1\bmod p$ for each $p>37$ dividing $D_*$. Such a class can be built by the Chinese remainder theorem prime by prime; in each odd residue field at issue there are more than two units. Primes $q\equiv a\bmod D_*$ split in all $K$. Impose in addition $q\ne1\bmod p$ for every $37<p\le Y$ not dividing $D_*$. By the prime number theorem in fixed arithmetic progressions, the absolute density of this finite sieve is
$$
               \frac1{\varphi(D_*)}
                 \prod_{\substack{37<p\le Y\\p\nmid D_*}}(1-1/(p-1))
                        \gg_{\mathcal K}\frac1{\log(2Y)} .
$$
It passes all the tests through $Y$ already by the Tate residue condition. All failures above $Y$ have absolute upper density $O_{\mathcal K}(1/Y)$ as just proved. Taking a sufficiently large fixed $Y$ gives strict positivity. This argument uses no uniformity in a growing Dirichlet modulus: first take the limit in $X$ for a fixed $Y$, then choose $Y$.

For instance fix any signed nonsquare squarefree $d$ and take
$$
                          J=1728+d(a/b)^2,\qquad (a,b)=1,\quad b>0 .
$$
Its two-division sign field is $\mathbf Q(\sqrt d)$. One obtains a positive-density sieve of $q$ depending only on the odd support of $d$; for every such $q\nmid 6d$ and every $q\mid b$, all original curves with this $J$ are surjective modulo every $p>37$. The valuation of $b$ at $q$ can be prescribed arbitrarily and the other denominator primes and the numerator $a$ vary freely subject to coprimality. A rational $J$ with a pole is automatically non-CM. In the separate case of primitive short integral equations there is a sharper two-field obstruction using real CM units and an exact simultaneous product in any specified progression, proved in [the single-pole calculation](2026-12-07-a-single-pole-excluding-all-exceptional-primes-of-a-primitive-short-equation.md).

## Prescribed Frobenius and a preassigned Tate-compatible prime

The existence of good poles can be decided inside **any fixed finite Galois Frobenius condition**. Let $L/\mathbf Q$ be finite Galois with an allowed union of conjugacy classes. Adjoin the listed quadratic fields and require splitting there, keeping the allowed Frobenius restriction to the original $L$. Write $L$ for this enlarged field and let $T$ be the rational primes dividing its discriminant. Form $L_0$ by adjoining to $L$ each $K(p)$ for $p\in T$, $p>37$, inert in a listed $K$. Ray fields for rational moduli of imaginary quadratic fields and their Hilbert subfields are normal over $\mathbf Q$. In $\operatorname{Gal}(L_0/\mathbf Q)$ check the following finite condition: there is an allowed Frobenius element, split in all listed fields, which passes the ray tests for these finitely many $p\in T$. The condition on an element in the ray group is exactly the ideal-class fibre subset in (2), with $q\bmod p$ recovered by the residue norm, and hence is invariant under conjugation. Apart from ramified primes this condition is necessary and sufficient for the requested set of good poles to have positive natural density.

For sufficiency fix one passing conjugacy class. The field $L_0$ is unramified away from $T$. For any finite list of primes outside $T$, its intersection with the corresponding squarefree cyclotomic field is trivial since it is unramified at every finite prime of $\mathbf Q$. Thus in that class one may impose $q\not\equiv1\bmod p$ for all remaining $37<p\le Y$, with retained density $\gg_{L_0}1/\log(2Y)$. The upper density of all failures above $Y$ is still $O_{\mathcal K}(1/Y)$. Necessity follows by restricting a passing prime to $L_0$. Existence of the full natural density follows from the same finite Chebotarev limits as in (4).

As a concrete unconditional case, let $P_0$ be a prime with
$$
       P_0>37,\qquad P_0\nmid D_*,\qquad
       P_0+1>12\sum_{K\in\mathcal K}\exp\mathrm{Cl}(K).
$$
For **every** $a\ge1$ there are good poles of positive density satisfying $q\equiv1\bmod P_0^a$, simultaneously for the whole list $\mathcal K$. Take the square progression modulo $D_*$ in the preceding section, together with this new condition. Its primes pass the tests at the primes dividing $D_*$, by the choice of the square progression. Only the single additional test prime $P_0$ needs to pass finite compatibility. Fields where it is not inert impose no test. For each other $K$, condition further on any ordinary ideal class compatible with the progression. The unramified-at-$P_0$ part, including $H_K$ and $\mathbf Q(\zeta_{D_*})$, leaves the full ray kernel $(\mathcal O_K/P_0)^\times/\mathcal O_K^\times$ available: its inertia at $P_0$ already gives this full kernel. The cyclotomic congruence fixes the common tame norm to one and the high cyclotomic part only fixes a wild $P_0$-group. More explicitly, local units at the unique prime of $K$ above $P_0$ act trivially on the unramified part. Their Teichmüller factors realize every residue in the norm-one subgroup of $\mathbf F_{P_0^2}^\times$ without changing the action on $\zeta_{P_0^a}$, because their full $P_0$-adic norms are one. This makes the compatible fibre uniform on a coset of that subgroup modulo the $w$ global units. Formula (2) bounds its failure fraction by $12\exp\mathrm{Cl}(K)/(P_0+1)$. The sum over the list is less than one, so a passing conjugacy class exists. This verifies finite compatibility and proves the positive-density assertion. For a single principal ideal class one has the sharper numerator $\gcd(12,P_0+1)$ in place of $12\exp\mathrm{Cl}(K)$, even for the smaller test primes.

For $J=1728+d(a/b)^2$ above one can now prescribe $v_q(b)$ to be a multiple of $P_0^a$. These families pass the original Tate congruence and pole-exponent tests at the preassigned prime through the indicated depth, while (1) at the same $q$ excludes all exceptional primes in the entire list. The exponents and coprime numerator $a$ in the parametrization are independent of the choice of the certifying ray test.