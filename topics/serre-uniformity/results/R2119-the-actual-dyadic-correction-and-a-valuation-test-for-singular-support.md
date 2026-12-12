# The actual dyadic correction and a valuation test for singular support

**Theorem (proved).** Let $K=\mathbf Q(\sqrt{-3})$ be the actual Cartan field at a sufficiently large exceptional $p$ of a non-CM curve over $\mathbf Q$. Put
$$
                 J=j(E),\quad b=v_2(J),\quad w=v_3(J),\quad z=3^{-w}J.
$$
On dyadic inertia over $K$ the quadratic part of the binary sign $\delta$ times a faithful rotation $\psi$ is exactly the restriction of $\chi_{-4}$ if $b=4,6$, and is trivial otherwise.

Suppose all poles have even depth. Any **one** of the following conditions suffices for the conclusion below:

* $3\nmid b$ and $b\ne4$;
* $3\mid w$ and $z\equiv\pm1\bmod9$;
* $w=4$ and $z\equiv-1\bmod3$;
* $3\mid w$, $w\ge6$ and $z\equiv\pm7\bmod9$.

For every fixed $0<\varepsilon<1/4$ the set
$$
                        \{q\nmid6p:3\nmid v_q(J)\}
$$
contains a prime in the exceptional set of [the distinct prime theorem](R2119-a-nearly-linear-number-of-distinct-singular-primes-or-one-exponential-tail-prime.md) of relative density $\le\exp(-p^\varepsilon)$ under arbitrary solvable conditioning, or contains at least $p^{1-2\varepsilon}$ different singular primes of its irreducible test. In the first row only **positive** valuations need be counted. For integral $J$ all rows concern just the noncube part of the numerator away from $6p$.

## 1. The original dyadic character

Since two is inert, [R2102](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) leaves the following possibilities. Projective inertia is cubic for $b=4,8$ or $b\ge13$ not divisible by three, quadratic for $b=6$ with $J=(4u)^3$, $u\equiv5\bmod8$, and trivial for $3\mid b$, $b\ge15$. For $b\ge8$ the unit $(J-1728)/64$ is one modulo four. Thus $\delta$ is unramified there and the rotation has no quadratic inertia.

For $b=4$ the projective order-three inertia on $E[3]$ has a unique fixed line, stable under the decomposition group by normality. Here and below the equality of the projective inertia kernels at three-torsion and $p$-torsion follows from the common good-fibre automorphisms as in R2102. Twist locally so a generator of the fixed line is rational. Put its flex at the origin with tangent $y=0$. The equation becomes $y^2+a_1xy+a_3y=x^3$, whence
$$
              J=(s+27)(s+3)^3/s,\qquad s=a_1^3/a_3-27 .
$$
A positive valuation forces $s$ a unit, and valuation four forces $s+3=2u'$ with $u'$ odd since $s+27$ is also even. Then
$$
                J/16=(u'+12)(u')^3/(2u'-3)\equiv-1\bmod4 .
$$
Hence $(J-1728)/16\equiv-1\bmod4$, which gives $\chi_{-4}$ on inertia. The rotation is purely cubic there.

For $b=6$ put $F=\mathbf Q_2(\zeta_3)$. Write square classes in $F$ in brackets. Since $u^2+3u+9\equiv1\bmod8$ and $(u-3)/2\equiv1\bmod4$,
$$
                         [J-1728]=[2]
$$
as every rational unit one modulo four is a square in $F$. Use the three resolvent values of [R1940 §3](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md). For a short model with discriminant $\Delta$ let $c=c_4/(4u)$, $c^3=\Delta$. The squared sums of pairs of roots of the projective division quartic are
$$
                    y_\zeta=c(u-3\zeta)/9,\qquad \zeta^3=1 .
$$
They have square classes $1,-2,-2$ in $F$. Indeed $[c]=[\Delta]=[2]$ and for a primitive $\zeta$,
$$
                -\zeta(u-3\zeta)=-3-(u+3)\zeta\equiv5\bmod8,
$$
a square since five is a square in $F$ and $1+8\mathcal O_F$ consists of squares. The pair sums generate the splitting field over $F$: the quartic is depressed, so a choice of the three sums through one root recovers that root by halving their sum and then recovers the other roots. Thus the projective three-division field there is $F(\sqrt{-2})$. Its inertia character is the nontrivial quadratic projective rotation on inertia at $p$ by the common geometric action. Multiplication by the binary sign gives the class $[2][-2]=[-1]$, as required.

## 2. Choosing the marking

In the first row the dyadic product is nontrivial cubic with no quadratic part. Use $\delta\psi$ with no partition marking by the first assertion of [the opposite contact theorem](R2119-the-two-opposite-ternary-contact-supports-under-the-actual-binary-sign.md). This uses only positive nontriple contacts.

In the other three rows let $\eta$ denote either ternary direction. In the second row $\eta$ is unramified at three by the Kummer class of $J$, so use $\theta=\delta\psi^3\eta$. The rotation order is $(p+1)/3$. In the last two rows [the rank table at three](R2119-the-actual-three-adic-rank-of-the-rotation-and-partition-inertias.md) gives a choice of $a=\pm1$ making $\theta=\delta\psi\eta^a$ unramified at three. At all $q\nmid6p$ the odd power of the faithful rotation cancels the binary quadratic inertia at potentially good places, and the poles have even depth. The proof of the opposite contact theorem shows that all remaining local factors are cubic and supported in the displayed set. For the power three the rotation kills all cubic inertia, which makes the same support inclusion immediate.

At $b=4,6$ apply [the ring exponent two theorem](R2119-the-binary-sign-at-ring-exponent-two-with-the-ternary-division-marking.md); a cubic residue factor at two is allowed. At $3\mid b$, $b\ge15$, both the partition and rotation are unramified at two, so apply [the unramified split sign theorem](R2119-the-split-binary-sign-in-the-norm-seven-pairing-and-an-all-level-dichotomy.md). All other $b$ already satisfy the first row. These results use a common exceptional set of primes from the five-family count and prove the assertion.
