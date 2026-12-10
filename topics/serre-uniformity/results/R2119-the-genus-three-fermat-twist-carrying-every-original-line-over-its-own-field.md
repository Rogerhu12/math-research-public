# The genus-three Fermat twist carrying every original $p$-line over its own field

Let $E/\mathbf Q$ be non-CM with an actual exceptional $p>37$, $D=\mathbf Q(\mathbf P E[p])$, $K$ its rotation field, and $n=p+1$. The dihedral rotation subgroup $C=\operatorname{Gal}(D/K)$ acts regularly on the $p$-lines. Put $\epsilon=\pm1$ congruent to $p\bmod4$. Use the [rational Gaussian fourth root](R2119-a-gaussian-quartic-orbit-over-one-original-two-line-and-fixed-modular-elliptic-targets.md) on the correspondence of a source two-line and a $p$-line.

Write a rational model $y^2=f(x)$ with $f$ monic cubic of nonzero discriminant $\delta$. Let $T$ be the étale cubic algebra of the three nonidentity two-torsion points and use $e=x\bmod f\in T$. Set $d=\delta/f'(e)$. The following plane curve over $\mathbf Q$ is geometrically the smooth Fermat quartic:

$$
 \mathcal F_{E,\epsilon}\subset\mathbf P(T),\qquad
          \operatorname{Tr}_{T/\mathbf Q}(d^\epsilon z^4)=0.
 \tag{1}

$$
Every actual $p$-line $U$ gives a point $P_U$ on (1) defined over $\mathbf Q(U)$, with $gP_U=P_{gU}$. The geometric points $P_U$ are distinct. The cyclic span of their differences in $\operatorname{Jac}(\mathcal F_{E,\epsilon})(D)\otimes\mathbf Q$ contains the full primitive rational representation of order $p+1$, without the possible cubic loss of a chosen two-line. The rank over $D$ is at least $\varphi(p+1)$, and over the field of each real $p$-line it is at least $\varphi(p+1)/2$. No sign or condition on $j(E)$, number of poles, or two-division field is imposed. For $\epsilon=1$ the original source also gives the rational point $z=1$.

## Recovering the actual target from its quartic point

Order the roots of $f$ temporarily. Translating $e_i$ to zero gives coefficients $A_i=2e_i-e_j-e_k,\ B_i=(e_i-e_j)(e_i-e_k)$. Thus

$$
 d_i=B_i(A_i^2-4B_i)=\delta/f'(e_i).

$$
In particular $\sum_i d_i=0$ by the leading coefficient in partial fractions of $1/f(X)$, and $\prod_i d_i=-\delta^2$. Use a common invariant differential for all source translates and its normalized quotient for each $E_U$. Write $d_{i,U}$ for its three transported coefficients. The rational modular form $g_p$ of the Gaussian fourth-root theorem gives $a_{i,U}$ with $d_{i,U}=d_i^\epsilon a_{i,U}^4$, equivariantly in the pair $(i,U)$. This includes Galois elements permuting the source two-lines: the form is defined over $\mathbf Q$ on the whole modular correspondence. Consequently the triple $a_{i,U}$ is an element of $T\otimes_{\mathbf Q}\mathbf Q(U)$, and $P_U=[a_{i,U}]_i$ belongs to (1) by the same trace identity on the quotient. Each coordinate is nonzero.

There is a rational morphism $j_{\mathcal F}:\mathcal F_{E,\epsilon}\to\mathbf P^1$. Over the splitting field take $w_i=d_i^\epsilon z_i^4$. Their sum vanishes and

$$
 j_{\mathcal F}=\frac{256(-\sum_{i<j}w_iw_j)^3}{(w_1w_2w_3)^2}.
 \tag{2}

$$
The expression is symmetric and homogeneous and extends over the cusps by properness. The $d_i$ are a common oriented factor times $e_j-e_k$ in cyclic order. Hence (2) is the usual ordered-difference formula for $j$, and $j_{\mathcal F}(P_U)=j(E_U)$. Since $E$ is non-CM, two isogenous targets $E_U,E_{U'}$ can be isomorphic only if $U=U'$: the rank-one group of geometric homomorphisms to that target has at most the two signs of an isogeny of a given degree. In particular $\mathbf Q(P_U)=\mathbf Q(U)$. On the direct twist $\epsilon=1$ formula (2) sends $z=1$ to $j(E)$.

## The full primitive component

Choose a full eight-level source marking and transport it to every quotient, with the same pairing correction. Split $T$ and choose the three source fourth roots given by the full-level forms. Then the Gaussian theorem's connectedness argument gives, for each $i$, one fourth-root phase independent of $U$. After a common diagonal change of coordinates for all $U$, the triples become the three full-eight target sections $s_i$ with $s_i^4=d_{i,U}$, in the ordinary Fermat plane $\sum s_i^4=0$. This construction uses the same differential on each of the three translates and on its normalized quotient. On the common good supersingular target disk change the target differential to a good integral trivialization; the three weight-two sections are all multiplied by the same scalar. In that trivialization all are units and all transported marks reduce to the same point. Thus our $p+1$ projective points specialize to a single smooth point in this Fermat model.

The map

$$
             [s_i]\longmapsto [s_1^4:s_2^4:s_3^4]

$$
is étale above the nonzero-coordinate locus of the line $\sum w_i=0$ in characteristic $p>37$. That line with the three zero coordinates removed is precisely the ordered-two-torsion parameter: its ratios are ratios of differences of the three roots. A basis of the two-torsion kills every elliptic automorphism except the central sign, even at $j=0,1728$ in characteristic $p>3$. Consequently this coordinate gives the same smooth moduli disk as a full-eight target marking. The [faithful rotation theorem, §§1–3](R2119-a-faithful-rotation-character-at-the-coefficient-prime-of-every-original-curve.md) gives initial variation of valuation $1/n$ with leading residue a fixed nonzero scalar times $\bar\vartheta(c)$ when $U$ is replaced by $cU$; $\bar\vartheta$ is a faithful character of the actual $C$. This calculation holds on this target disk by its étale identification with the common full-level disk, as in the Gaussian theorem. In particular taking the three coordinates projectively has preserved the nonzero first variation.

For a generator $\sigma$ of $C$ put $A(X)=\prod_{\ell\mid n,\ \ell\ {\rm prime}}(1-X^{n/\ell})$. Take the degree-zero divisor $A(\sigma)[P_U]$ over $D$ and its class $Q$ in the rational Jacobian. The Abel–Jacobi map has injective differential at our Fermat point (the canonical linear system of a smooth plane quartic is cut out by lines and has no base point). In the common untwisted Fermat formal Jacobian the leading vector of $Q$ is therefore nonzero and has valuation $1/n$: the character multiplier is $A(\bar\vartheta(\sigma))\ne0$. The fixed unramified lift used as origin for the local Abel–Jacobi map disappears by augmentation zero.

To see that this excludes torsion on the threefold, let $s_1,s_2,s_3$ denote the three coordinate sign involutions modulo simultaneous sign on the ordinary Fermat quartic. They form the nonidentity elements of a four-group $V$. Each quotient map $q_i$ by $s_i$ has genus-one target, since $s_i$ fixes the four points where its coordinate is zero; the quotient by $V$ is the conic in the squared coordinates. On the Jacobian

$$
      \sum_i q_i^* q_{i,*}=3+\sum_i s_i
                  =2+\sum_{g\in V}g=[2],

$$
because the norm to the genus-zero quotient vanishes. These morphisms and the Jacobians of the quotient curves have good integral models at $p$: the Fermat model is smooth and the sign quotients are tame (locally the quotient of a disk by its sign stabilizer is smooth). All are over the unramified base of the standard Fermat curve. Thus some $q_{i,*}Q$ has a nonzero leading coefficient of valuation $1/n$. The formal $p^k$-torsion valuations on any such good elliptic Jacobian are $1/(p^{h(k-1)}(p^h-1))$, $h=1$ or 2, as proved in the Gaussian theorem. None equals $1/(p+1)$. Hence $Q$ has infinite order. The operator $A(\sigma)$ kills all nonprimitive rational characters, so its nonzero value forces the primitive rational representation $\mathbf Q(\zeta_n)$. For a real line $U$ the cyclic span of the differences $[cP_U]-[P_U]$ is stable under its fixing reflection; on its primitive component $\sigma-\sigma^{-1}$ is invertible and interchanges both reflection signs. The line stabilizer has order two, proving the stated field rank.

## Finitely many original invariants for the entire fixed quartic twist datum

For a fixed cubic étale algebra $T$ and a fixed class $[d]\in T^\times/(\mathbf Q^\times T^{\times4})$, there are only finitely many rational non-CM source invariants that realize those data, whether integral or not. In fact if $d_i'=b d_i t_i^4$ after an isomorphism of the cubic algebras, $b\in\mathbf Q^\times,\ t\in T^\times$, then $\operatorname{Tr}(d t^4)=0$ and (2) recovers the new original $j$ from the rational point $t$ of this same quartic, with $\epsilon=1$. Faltings's theorem applies to the smooth genus-three twist, and the open image theorem then gives a bound for all exceptional primes on this fixed datum. The assertion equally applies to a fixed reciprocal class since inversion is a bijection on the displayed group. Constants are not effective.

Changing the original elliptic curve can change the quartic twist. The full-order rank lower bound and the finite-twist-datum result do not bound exceptional primes uniformly across those changes.
