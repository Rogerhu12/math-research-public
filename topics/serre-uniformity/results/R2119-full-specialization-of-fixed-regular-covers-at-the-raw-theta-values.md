# Full specialization of fixed regular covers on the raw theta values

Use the unmodified good profiles, $L=K\mathbf Q(E[2],\mu_3)$, and either
$$
        t=R_i/R_j=X_{ij}^{16}\quad(i\ne j),\qquad
        \text{or}\qquad t=z_i=(X_{ij}X_{ik})^{16}\quad(\{i,j,k\}=\{1,2,3\}).
$$
Write $x$ for the displayed sixteenth root in each case. Fix a number field $M$ containing $\mu_3$.

**Theorem (proved).** Let $\mathcal C\to\mathbf P^1_t$ be a fixed geometrically connected Galois cover over $M$ with group $G$, unramified over $0,\infty$. For all sufficiently large exceptional primes $p$, the specializations at **every** $t$ above are unramified and have full group $G$ over $M(x)$. Over $LM$ the specialization group has index at most two. In particular it is still full if $G$ has no quotient of order two. One may impose any fixed finite list of such tests, including a joint test by a geometrically connected Galois compositum.

Equivalently, for any fixed geometrically integral nontrivial finite cover unramified at both ends there can be no $M(x)$-rational lift of these values once $p$ is sufficiently large. This last assertion follows by taking the geometric Galois closure after a fixed extension of constants. It concerns a single $t$ at a time. We do not assume independence of different profiles.

## 1. Field and degree

By [the pair theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md), [the shift argument, §2](R2119-independent-odd-power-classes-for-every-fixed-list-of-shifts-of-a-raw-pair.md) and [the other triple, §1](R2119-independent-cubic-radicals-of-one-raw-profile-over-all-abelian-fields.md), in both cases
$$
       h(x)\gg H/\sqrt p\longrightarrow\infty,\qquad
                [M(x):M]\le6,\qquad [LM:M(x)]\le2 .
$$
The last bound uses the full oriented value, as opposed to its sum with its reciprocal. The height estimate excludes every fixed finite collection of branch values. The specialization group is the subgroup acting on a chosen geometric fibre of the unramified $G$-torsor, defined up to conjugacy.

## 2. Pullback and primitive quotients

Over an algebraic closure pull back the cover by $t=x^{16}$. Its geometric group stays $G$. Indeed the common subextension of the two Galois function field extensions is unramified at $0,\infty$ by the first and at every other point by the second. There is no nontrivial everywhere unramified cover of the projective line by Riemann–Hurwitz. Thus the pullback is a geometrically connected $G$-cover over $M$.

For any maximal proper subgroup $J<G$ let $n=[G:J]$ and let $g_0$ be the genus of the original smooth quotient by $J$. The smooth quotient after pullback has a degree-$n$ map to the $x$-line, primitive even geometrically, since intermediate fields correspond to subgroups between $J$ and $G$. Its total ramification over that line is sixteen times the original $2g_0+2n-2$: every branch point has sixteen distinct inverse images and no new ramification over $0,\infty$ is introduced. Its genus is therefore
$$
                        g=16g_0+15(n-1)>11(n-1).
$$

## 3. Low-degree points and specialization

The [low-degree lemma, §1](R2119-independent-odd-power-classes-for-every-fixed-list-of-shifts-of-a-raw-pair.md) works without any change for a geometrically primitive map of degree $n$ in place of a prime degree. To recall the argument, an independent second pencil of degree at most twelve would give a birational image in the product of lines of arithmetic genus at most $11(n-1)$, since primitivity forces generation of the full function field. Thus every such pencil factors through the $x$-line. For an unramified closed point of degree $e\le6$ with distinct conjugate images, the double of the divisor of its conjugates contains no whole fibre. Its linear system cannot move. Faltings on $W_e$ then gives only finitely many such points, by adding divisors representing opposite translates of the given class, as in the cited lemma.

If the specialization over $M(x)$ had proper image, the image would lie in a maximal $J$, after possibly changing the chosen identification of the fibre. The quotient would have an $M(x)$-point over $x$. Its field is exactly $M(x)$ since the base coordinate generates this field. Thus its conjugate images are distinct and the preceding finiteness contradicts height growth. There are only finitely many $J$. This proves the assertion over $M(x)$, and the degree bound proves the assertion over $LM$.

A cover allowed to ramify at the two ends can behave differently: $t=x^{16}$ itself has rational lifts over $M(x)$ for every one of our values. Thus a claim with no restriction at the ends would be false.
