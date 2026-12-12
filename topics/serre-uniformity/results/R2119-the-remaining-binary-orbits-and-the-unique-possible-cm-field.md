# The remaining binary orbits and the unique possible CM field

**Theorem (proved).** Keep the binary-marked oriented curve $Z$, the orientation-reversing involution $w$ and the prime $p>37$ of [the integral binary construction](R2119-when-binary-markings-split-the-actual-cartan-field-integrally.md). Suppose $B=\mathbf Q(E[2])$ has group $S_3$ with quadratic field $k$, unramified at $p$. Here and below unramified at $p$ is required of $k$ only. Then:

* If $k$ is real of even discriminant, **every** rational closed CM orbit is fixed by $w$.
* If $k$ is imaginary of odd discriminant, the same holds outside the single CM field $k$. In that field there is an integer $m$, depending only on $B$, such that for every order of conductor divisible by $m$ and every $p$-marking $T$ having $\operatorname{tr}(TU)\ne0$ for a traceless generator $U$ of the CM algebra modulo $p$, exactly two of the six binary identifications at the principal lattice have $w$-stable rational orbits. The other four give orbits different from their reverses.
* In both cases all rational closed cusp orbits are fixed by $w$.

In particular in the real even case any rational function over $\mathbf Q$ supported on CM points and cusps has $f(P)/f(wP)=\pm1$. In the imaginary odd case only the CM field $k$ can contribute to the divisor of $f/(w^*f)$.

## 1. Outside the single field

Let the CM field be $M\ne k$ and move to the principal lattice of its order $\mathcal O$. At this lattice complex conjugation acts by bar. Choose a local CM unit at $p$ making bar reverse $T$, as in [the integral local conjugator calculation](R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits.md). Its norm has no effect on the character of $k$. At two we will adjust the action so that the sign on the CM binary torsion agrees with that on $E[2]$. Use unit reciprocity as in the linked proof, with all other finite components trivial.

For odd order discriminant, $\mathcal O/2$ is split or a field, bar is a transposition and all units give even permutations. For even discriminant, $\mathcal O/2$ is the dual numbers, bar is the identity and the nonidentity unit is a transposition. In the first situation the local norm on units at two surjects onto $\mathbf Z_2^\times$ by split or unramified norm surjectivity.

When $k$ is imaginary odd the actual sign of conjugation times the chosen units is $-1$. Use the identity at two for odd order discriminant, and a lift of the nonidentity unit for even order discriminant. When $k$ is real even and the order discriminant is even, take the identity at two, giving both signs positive. When $k$ is real even and the order discriminant odd, choose the norm at two to have negative value under the nontrivial local quadratic factor of $k$. This gives both signs negative.

To pass from signs to the whole binary identification, take a finite abelian extension $C/M$ containing the CM marked data, including the action on binary torsion up to simultaneous elliptic automorphisms. This is the marked CM reciprocity assertion, applied to a full level $2p$ basis up to automorphisms. The image of $G_C$ on $E[2]$ contains $A_3$: $\operatorname{Gal}(BM/M)=S_3$ since $M\ne k$, and the quotient supplied by intersection with $C$ is abelian. Thus after composing the chosen element with an element fixing all the CM data one can adjust the even difference between the two binary actions arbitrarily. This proves that the reversal belongs to the rational orbit for every identification. Using a representative up to a common CM automorphism causes no problem since it is the very same representative that acts on both markings and matches the reversal.

## 2. The exceptional field

Now $M=k$ is imaginary odd. The extension $B/M$ is cyclic cubic, and let $\theta$ be its reciprocity action on $E[2]$. At the principal lattice all elements fixing its $j$ and acting trivially on $M$ are represented on the CM markings by order units $u\in\widehat{\mathcal O}^{\,\times}$, and on $E[2]$ by $\theta(u)$. To see the simultaneous assertion, the stabilizer of the principal lattice in finite ideles is $M^\times\widehat{\mathcal O}^{\,\times}$; the principal factor contributes trivially to the Artin map. Use the reciprocity convention in which units act by multiplication, inverting the reciprocity convention in $\theta$ as necessary. All common CM automorphisms are already allowed by multiplying $u$ by a global unit of the order. The conjugate-linear coset is obtained by composing on the right with complex conjugation.

This also gives an exact finite test for **any** order. With $J$ the bar matrix and $\iota$ the binary identification, use $\nu=0,1$ and check whether some such $u$ satisfies
$$
       (u_pJ^\nu) T (u_pJ^\nu)^{-1}=-T,\qquad
     u_2J^\nu\bmod2=\iota\,\theta(u)\rho_{E,2}(c)^\nu\,\iota^{-1}.
$$
These conditions are necessary and sufficient by reciprocity, and factor through a finite quotient by continuity and the conductor of $\theta$.

Take $m$ even and sufficiently divisible by the conductor of this cubic character so that $\theta$ is trivial on the order units for every conductor divisible by $m$. Indeed at primes of ramification these units are arbitrarily close to rational local units for sufficiently divisible conductor. Rational local units have trivial $\theta$ since conjugation fixes them while it acts by inversion on the cubic group. At unramified primes all maximal order units already act trivially. We can require $m>2$, excluding extra elliptic automorphisms.

For a traceless generator $U$ of the order algebra modulo $p$, a linear action keeps $\operatorname{tr}(TU)$ unchanged. Under the stated nonvanishing condition only conjugate-linear actions can reverse $T$. Such a reversal at $p$ always exists by the local calculation. The condition is automatic if $p$ divides the order discriminant: the generator is then a nonzero nilpotent, and $T$ preserves no line.

At two the order is now even-discriminant, so the possible CM binary actions are the identity and a single fixed transposition. Both are available independently of the reversing component at $p$. On $E[2]$ the action is the fixed transposition $\rho_{E,2}(c)$ because $\theta$ is trivial on the order units. Exactly two identifications match the two transpositions, proving the count. Taking conductors divisible also by $p$ proves the existence of infinitely many distinct exceptional orbits.

## 3. Cusps

The geometric cusp labels factor as the nonzero binary vectors and the Cartan norm labels at $p$, by the Chinese remainder theorem on primitive vectors and determinant components (the sign quotient at two is trivial). The binary part is acted on through $E[2]$, and $w$ negates the Cartan label alone. Since $B\cap\mathbf Q(\zeta_p)=\mathbf Q$ by the unramifiedness of $k$ and the abelianization of $S_3$, one can realize cyclotomic inversion at $p$ while fixing the binary part. This proves the cusp assertion. Finally equality of the divisors of $f$ and $w^*f$ makes their ratio a constant whose square is one.
