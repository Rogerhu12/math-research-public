# A class number test for every detectable rotation order

**Theorem (proved).** At an actual non-CM nonsplit normalizer pair fix the original Cartan field $K$, its absolute discriminant $D$, class number $h_K$ and a projective rotation $\psi$ of order $d\mid p+1$ (a character on the rotations). Require
$$
              2\frac{p+1}{d}2^{\omega(p-1)+\omega(d)}<p.             \tag{1}
$$
Use any of the following products $\theta$.

* In the binary sign construction take $\theta=\delta|_{G_K}\psi$, where $\delta$ is the binary sign. At two require either $K$ inert and $\theta$ nontrivial tame cubic on units, or $K$ ramified and $\theta$ unramified.
* In the binary line construction take $\theta=\beta\psi$ where $K$ is the quadratic subfield of the binary $S_3$ field and $\beta$ either cubic orientation over $K$. At two require $K$ inert and $\theta$ unramified.

Write $c$ for the prime-to-$2p$ part of the primitive ring conductor of $\theta$, $h_c=\#\operatorname{Pic}(\mathcal O_c)$, and set
$$
       \Lambda=\max\{1,h_K^2(\log p)/\sqrt D\},\qquad
       Y_*=\min\big\{\sqrt{d/h_c},p/(c\sqrt D)\big\}.
$$
There is an absolute constant $C_0$ such that $Y_*\ge C_0$ forces
$$
                     J\in\mathbf Z,\qquad
                   1+h(J)\ll p^2(\log p)/Y_* .                       \tag{2}
$$
Without a size restriction one has
$$
                 Y_*\ll\Lambda,\qquad
                 h_c\Lambda^2\gg d\quad\text{or}\quad
                                c\sqrt D\,\Lambda\gg p .             \tag{3}
$$
All constants are absolute. In particular (1) holds for all sufficiently large $p$ if $d\ge p^\varepsilon$ for any fixed $\varepsilon>0$. The result charges the true base class number even when the original discriminant, the base conductor and the rotation order all vary.

## 1. One orbit of principal series

We may assume $Y_*$ larger than a sufficiently large absolute constant. This takes $p,d$ large and gives $D\le p^2$. By the transfer and local calculations in [the dyadic comparison](R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field.md) and [the relative cubic theorem](R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md), these products are ring characters with inertia order at $p$ at least $d/9$. Indeed passage to the original local image loses at most three and multiplication by a character of order at most three loses at most three. Hence the local angular index is at most $9(p+1)/d$, the $p$-exponent is one, and all character values have order prime to $p$.

In the sign case the shift varies $\psi$ over the primitive powers while fixing the sign. These products are conjugate: a unit exponent modulo $d$ always lifts to an odd exponent prime to $2d$. In the line case vary by unit exponents modulo $\operatorname{lcm}(3,d)$ on the product, as in the relative cubic theorem. All products used have identical $c$ and identical local orders.

Keep just the $\alpha$ of order $p-1$. With $A=1$ and $B\le9(p+1)/d$ in [the ordered pole theorem](R2119-independent-ordered-poles-after-reducing-the-marked-angular-vectors-at-p.md), both cutoffs are at least a fixed positive multiple of $Y_*$. Thus at every required joint embedding the number $t$ of good systems is $\gg Y_*$, absorbing the floors by the choice of $C_0$. Here goodness follows from the [joint Selmer comparison](R2119-the-dihedral-selmer-comparison-for-each-coupled-binary-sign-system.md) for the sign, and its Steinberg variant in §1 of the relative cubic theorem for the lines. Their local order tests hold since $d/9$ tends beyond any required fixed threshold with $C_0$.

Apply [the cyclic operator argument](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md) or the single label of §2 of the relative cubic theorem. In both cases the simultaneous norm bound uses $p/t$ and does not lose the number of angles. The support of a nonzero short operator covers every pair of primitive type and primitive rotation by the cyclotomic disjointness for $d\mid p+1$, regardless of the lift of a binary orientation. The binary factors for these lifts are units at true poles and bounded away from zero at infinity. By (1) and [simultaneous primitive detection](R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction.md) a surviving pair has nonzero first coefficient at each finite pole. At infinity the exact-order mean gives some sum of magnitude at least $\sqrt{p-E_0}\ge1$ since (1) is a strict integer inequality. The same logarithm and tail comparison therefore proves (2).

## 2. Keeping both obstructions

For $Y_*\ge C_0$ compare (2) with the precise class-number form $1+h(J)\gg p^2\sqrt D/h_K^2$ of [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md), applicable by integrality and $D\le p^2$. This proves (3) in that range. Otherwise (3) follows from $\Lambda\ge1$. This argument does not require a lower bound for $h_K$.

In particular in every row of [the large-rotation barriers](R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts.md), or for any admissible relative cubic orientation with $d\ge(p+1)/6$ and $c\mid9C$, put $M_0=DC^2$. Then
$$
           M_0D^2\log^8(2D)\log^2(2M_0)
                              \gg p^2/\log^4 p.                       \tag{4}
$$
Indeed $h_c\ll\sqrt{M_0}\log(2M_0)$ and $\Lambda\ll\sqrt D\log^2(2D)\log p$. Substitution in either alternative of (3) gives (4), enlarging constants for bounded primes. The same bounds on $h_c,c$ in (2) show that $M_0\le c_0p^2/\log^2p$ forces integrality, with a sufficiently small absolute $c_0$. For fixed $K$, using the order class number formula
$$
          h_c\le c h_K\prod_{q\mid c}(1+1/q)
                       \ll_K c\log\log(9c)
$$
by Mertens' product estimate (split the primes at $\log(9c)$ and bound the larger factors by the number of prime divisors), (3) gives
$$
                     C\gg_K p/(\log^2p\,\log\log(9p)).
$$
Here one can assume $C\le p$ since otherwise the bound is immediate. The alternative $c\sqrt D\,\Lambda\gg p$ is stronger at fixed $K$.
