# The actual coefficient prime in the ordinary class group of the mirror field

**Status.** Proved as a necessary ordinary-class condition on the original input. No absolute exceptional-prime bound is claimed.

Let $p>37$ be an attained exceptional prime of an original non-CM elliptic curve over $\mathbf Q$, with $p\equiv5\bmod12$ and $p\equiv2,5\bmod9$. Let $J$ be its rational invariant in the specified nontrivial cube class
$$
             [J]_3=[a]_3,\qquad a=2p^j,\qquad
             j=2\ (p\equiv2\bmod9),\quad j=1\ (p\equiv5\bmod9).
$$
At $2$ and $p$ the original curve has potentially good reduction. Thus $v_pJ>0$ and $v_2J>0$ by the cube class, and the original dyadic table gives $v_2J=4$ or $v_2J\ge13$. The result treats integral and nonintegral $J$.

Put $d=(1728-J)/27$, $F=\mathbf Q(\sqrt d)=\mathbf Q(\sqrt{-3(J-1728)})$. Assume $d$ is not a rational square so that $F$ is a quadratic field. Fix one square root, and write
$$
                  \alpha=8+\sqrt d,\qquad
          \alpha+\bar\alpha=16,\qquad N\alpha=J/27 .
$$
All ideal classes below are ordinary. The prime $p$ splits in $F$: $d\equiv64\bmod p$ is a nonzero square. Let $\mathfrak p$ be the unique prime above $p$ where $\alpha$ reduces to zero. Reversing the square root conjugates all selected ideals together.

* If $2$ is inert or ramified in $F$, or $v_2J=4$, then $[\mathfrak p]\in3\operatorname{Cl}(F)$. Equivalently $p$ splits completely in the elementary exponent-three subextension of the Hilbert class field of $F$.
* If $2$ splits and $v_2J\ge13$, let $\mathfrak l$ be the dyadic prime with $v_{\mathfrak l}\alpha=4$. In $\operatorname{Cl}(F)/3$ one has the **specified** relation $j[\mathfrak p]+[\mathfrak l]=0$.

In particular a nonzero Artin image in the first case, or unequal required Artin images in the second case, rules out the original input already at the first $p$ layer. If the ordinary class group has trivial quotient modulo three the test is automatic.

## The actual principal ideal

Since $J/27=a z^3$ with $z\in\mathbf Q^\times$, only $2,p$ have norm valuations nonzero modulo three. At an odd split $r\ne p$, if one of $\alpha,\bar\alpha$ has negative valuation at a chosen place then both do, with equal valuation because their sum is $16$. This common valuation is a multiple of three, since their summed valuation is. Otherwise at most one has positive valuation and that valuation is a multiple of three. Inert and ramified odd primes away from $p$ have a single prime above them, whose valuation times its residue degree one or two is the norm valuation; the valuation is again a multiple of three. This handles $3$ and every true denominator, including those with odd pole order.

At $p$, the two components of $\alpha$ have residues zero and $16$, so only the chosen prime occurs, to exponent $v_pJ\equiv j\bmod3$. If $2$ is inert its unique ideal is principal. If $2$ ramifies the unique ideal has order at most two in the ordinary class group, hence is a cube there. When $2$ splits let $b,c$ be the two dyadic valuations, so $b+c=v_2J$ and the sum of the two elements has valuation four. For $v_2J=4$ one must have $b=c=2$: unequal valuations would have smaller one four. The dyadic factor is then $(2)^2$. For $v_2J\ge13$ the valuations are unequal (equal valuations can only be less than four), so they are $4,v_2J-4$ and the latter is a multiple of three. These are precisely the asserted classes after taking the class of the principal fractional ideal $(\alpha)$. The Hilbert class field statement uses the Artin isomorphism for ordinary ideal classes and the fact that $p$ already splits in $F$.

## An unbounded original rotation-field range

Suppose $J>1728$ is integral and the actual rotation field is $K=\mathbf Q(\sqrt{-3D_0})$, with $D_0>1$ squarefree and all its prime factors $5\bmod12$. The original dyadic inertia gives $D_0\equiv1\bmod8$. The denominator-squareclass theorem [R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md), (1), gives $[J-1728]_2=[3D_0]_2$. Thus $F=\mathbf Q(\sqrt{-D_0})$, of discriminant $-4D_0$, and $2$ ramifies. The first conclusion applies at every such input with no upper bound on $D_0$. The condition depends only on $(p,D_0)$, even before specifying an integer $J$.

There is also an order restriction. If $t$ is the order of $[\mathfrak p]$, a generator of $\mathfrak p^t$ is not rational because its conjugate ideal is distinct. It is $x+y\sqrt{-D_0}$ with $y\ne0$, so $p^t=x^2+D_0y^2\ge D_0$. Each $r\mid D_0$ is an actual $1\bmod4$ ramified prime of $K$ and satisfies the previously proved $r\ge4p^2+1$ by R1927, (7). Consequently $t>2\omega(D_0)$. The specified class must have both this order and be a cube in the class group. The discriminant estimate alone leaves unbounded $D_0$ possible.

The [three-isogeny Selmer bounds](R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets.md), §§2–5, bound dimensions for different marked modular outputs, allowing a possible split valuation in the mirror field. Here the actual invariant gives its selected ideal and the exact Artin relation, without any assumption on the rank, a Selmer corank, or the class number. The [invariant-point division theorem](R2119-the-original-invariant-point-its-division-index-and-ordinary-class-groups-at-both-contacts.md) instead uses the $p$-primary part over division fields. The present test permits isolated unbounded $p$ when the displayed Artin images obey the necessary relation.