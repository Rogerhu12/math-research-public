# A Gaussian contact parity for every original Cartan field and a full-level divisor for translated squareclasses

Let $E/\mathbf Q$ be non-CM, let $J=m/n$ in lowest terms, $n>0$, and put
$$
 J_*=66^3=287496,\qquad c=J_*-1728=2\cdot378^2,\qquad Y=(J_*-J)/c .
$$
For each actual large-prime nonsplit-Cartan quotient field $K=\mathbf Q(\sqrt{-D})$, take $D>0$ squarefree. Let $P_K$ be the product of the actually attained prime powers $p^h$, $p>37$, for this same field, with one factor per prime. All assertions also apply at any lower attained depth. Define
$$
 {\cal C}_K=\{q\nmid42D:\ (D/q)=-1,\ v_q(J-J_*)>0\ \text{odd}\}.
$$
Here $(D/q)$ is the Legendre symbol. The positive contacts of $J$ with 1728 and the conductor of $K$ can have arbitrary size and support.

**The parity.** The denominator determines a sign $e_K=\pm1$ by $n\equiv e_K\bmod P_K$, and
$$
 (-1)^{|{\cal C}_K|}=(D,Y)_2(D,Y)_3(D,Y)_7\,(-1)^{(n-1)/2}e_K .       \tag{1}
$$
Here $(\, ,\,)_v$ is the quadratic Hilbert symbol. A negative right hand side forces an odd positive contact at the fixed Gaussian value $J_*$ for the indicated field. At every such contact $q\equiv1\bmod4$,
$$
       P_K\mid a_q(A_*)/2,\qquad a_q(A_*)\ne0,\qquad q\ge P_K^2,
       \qquad A_*:y^2=x^3-6x^2+x .                                  \tag{2}
$$
At $q\equiv3\bmod4$ there is a different principal-ideal constraint given below. The field-dependent sign in (1) is essential. In particular for $D=1$ both sides are $+1$.

**A family uniform in the ordinary contact support.** Take any positive squarefree $H$ supported on primes $\ell\equiv1\bmod4$ prime to 42, allowing $H=1$. For any rational $t$ which is a unit at $2,3,7$ and integral at all $\ell\mid H$, consider
$$
                              J=J_*+Ht^2 .                          \tag{3}
$$
For every non-CM elliptic curve with this invariant the product of **all** its actual large prime powers satisfies
$$
       \prod_KP_K\mid M_H,\qquad
       M_H=\mathop{\mathrm{lcm}}_{\ell\mid H}|a_\ell(A_*)/2|,
       \qquad M_1=1 .                                                \tag{4}
$$
Each actual field is inert at an odd number of the primes $\ell\mid H$, and (2) holds at each of those inert primes. This bound uses no factorization of $m-1728n$. For $H=5$ all representations at $p>37$ are surjective for every $t$ in (3). Further, every such $H$, with arbitrarily many and arbitrarily large prime factors, admits explicitly computable nonempty congruence classes for $t$ on which all these representations are surjective. The extra congruences used for this last assertion involve only prime divisors of $M_H$. Formula (4) already holds for every $t$ in (3).

## The conductor primes and the denominator sign

The original ramification support theorem gives that $p$ is unramified in its quotient field, and every odd ramified $q$ satisfies $v_q(J-1728)>0$ odd. See [Zywina, Lemma 2.3](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf#page=6). If $q\mid D,\ q\nmid42$, this gives
$$
                   Y=1-(J-1728)/c\in1+q\mathbf Z_q.
$$
Thus $Y$ is a square at every one of these primes, without any condition on which primes ramify or on their individual residue classes. Since $D>0$ the infinite symbol is also $+1$. At the other $q\nmid42D$, the symbol is $-1$ exactly when $(D/q)=-1$ and $v_q(Y)$ is odd. The positive valuations in this case give exactly $\mathcal C_K$. The negative valuations are precisely poles, with valuation $-v_q(n)$. Every genuine pole exceeds seven, is unramified in $K$, and satisfies at each attained $p^h$ with this field the original Tate criterion
$$
                           q\equiv\chi_K(q)\pmod{p^h}.
$$
Hence $n\equiv\chi_K(n)\bmod P_K$, and $n$ is odd. As $P_K>2$ this sign is unique. At every pole $(D/q)=\chi_K(q)(-1/q)$, so the combined pole sign is $\chi_K(n)(-1/n)$. Hilbert reciprocity proves (1) and accounts for every place.

## Trace and principal-ideal costs at genuine contacts

The curve $A_*$ has discriminant $512$ and invariant $J_*$. Its quotient by $(0,0)$ has equation $y^2=x^3+12x^2+32x$, isomorphic over $\mathbf Q$ to $y^2=x^3-x$ after translation and scaling. The latter has full rational two-torsion. Thus at odd $q$ the curve $A_*$ is ordinary for $q\equiv1\bmod4$ and supersingular for $q\equiv3\bmod4$. Its trace is $2\bmod4$ for $q\equiv1\bmod4$, since the isogenous curve has four rational two-torsion points in the good fibre.

If $q\in\mathcal C_K$ and $q\equiv1\bmod4$, then $\chi_K(q)=-1$. Here $J_*\bmod q$ is different from both $0$ and $1728$: the only other possible prime, $11$, belongs to the other congruence class. A quadratic twist of $E$ has good reduction at $q$ with trace $\pm a_q(A_*)$ and with unchanged quotient character. Moreover $q$ cannot be one of the own coefficient primes in $P_K$, since the original curve is potentially supersingular at every such prime whereas this invariant is ordinary. Every outer Cartan element has trace zero at the actual ring level. Thus each $p^h\mid P_K$ divides $a_q(A_*)$ and their odd product divides $a_q(A_*)/2$. The Hasse bound proves (2).

If $q\in\mathcal C_K$ and $q\equiv3\bmod4$, then $\chi_K(q)=+1$. No own prime equals $q$ since every own prime is inert in $K$. Fix a place $\mathfrak q\mid q$ of $K$, let $h_q$ be the order of its ordinary ideal class, and write $(\alpha)=\mathfrak q^{h_q}$. Then
$$
                  P_K\mid\alpha^{12}-\bar\alpha^{12}
                          \quad\hbox{in }\mathcal O_K .             \tag{5}
$$
The difference is nonzero because the two terms generate distinct ideals. To include $q=11$, where the invariant reduces to zero, take a totally ramified extension giving good reduction with residue field still $\mathbf F_q$. For example, scaling a minimal short equation by the appropriate power of $q^{1/12}$ works, since $q\ge5$ and $J$ is integral. The resulting fibre is geometrically isomorphic to the supersingular Gaussian fibre. Its trace is zero, as supersingularity forces the trace to be divisible by $q$, and $q>3$. An arithmetic Frobenius lift in this good extension is still a Frobenius lift at the split place $\mathfrak q$, so its two Cartan eigenvalues have ratio $-1$. At each actual $p^a$ the twelfth powers of both Cartan characters are unramified here. Apply the full-level principal-ideal identity (2) of [R2118](R2118-full-depth-inertia-and-principal-ideals.md) to $(\alpha)$ for the two coefficient embeddings, at this same Frobenius lift. This gives (5) at $p^a$, whence at the product. The stated identity concerns the actually attained level.

For each individual $p^a\mid P_K$ one also has
$$
                 p^a\le (2q^{h_q/2})^{[K(\mu_{12}):K]}.            \tag{6}
$$
All twelfth roots of unity lie in the unramified quadratic completion at $p>37$. Hensel's lemma applied to (5) gives a $\zeta\in\mu_{12}$ with $\alpha-\zeta\bar\alpha$ divisible locally by $p^a$. This algebraic integer is nonzero by the ideal argument. Its rational norm from $K(\mu_{12})$ is divisible by $p^{2a}$, since the chosen place has residue degree two. Each archimedean conjugate has absolute value at most $2q^{h_q/2}$. This proves (6). The class order varies with $K$.

## The simultaneous divisor and surjectivity tests

In (3) the reduced denominator is a square, including when $t$ has zeros at some $\ell\mid H$. Indeed if $t=u/v$ in lowest terms then $(H,v)=1$ and $(J_*v^2+Hu^2,v)=1$. Both denominator signs in (1) are therefore $+1$. Further, $J$ is a unit at $2$ and $3$. The original small-unit tests give splitting in every $K$ at these places. At $7$ the invariant is integral and different from $1728\bmod7$. The original quadratic character is unramified at seven. Take a totally ramified good extension with unchanged residue field as in the preceding section. For $j\ne1728$ in characteristic seven the fibre is ordinary: the coefficient of $x^6$ in $(x^3+A x+B)^3$ is $3B$, and $B\ne0$. Its Frobenius trace is nonzero of absolute value at most $2\sqrt7<p$, so seven splits in $K$. This handles $j=0\bmod7$ with a possibly nonquadratic good extension. For the original small-unit tests see [R20, §§5–6](R20-exact-quotient-field-and-small-unit-tests.md).

The squareclasses of $D$ at $2,3,7$ are consequently those of $-1$. The rational squareclass of $Y$ is $-2H$. The symbols $(-1,-2H)_3$ and $(-1,-2H)_7$ are $+1$, and $(-1,-2H)_2=-1$ because the odd unit $-H$ is $3\bmod4$. Thus (1) is odd for every $K$. The only positive odd contacts with $J_*$ are exactly the $\ell\mid H$, all $1\bmod4$. None divides $D$, as $J-1728=c+Ht^2$ is a unit at each such prime. Hence an odd number of these primes are inert in $K$ and (2) applies to each. Distinct actual quotient fields account for disjoint rational coefficient primes. Taking the least common multiple gives (4). At $\ell=5$, Hasse and $a_5(A_*)\equiv2\bmod4$ give $|a_5(A_*)|=2$, proving the unconditional case $H=5$.

For completeness let $H$ vary over all the integers specified above and factor the computable integer $M_H$. At a prime $p>37$ dividing both $H$ and $M_H$, $J\bmod p=J_*\bmod p$ is ordinary since $p\equiv1\bmod4$. At each remaining $p>37\mid M_H$, we shall require that $t$ be integral at $p$. Varying $t\bmod p$ gives at least $(p-1)/2$ distinct possible values of $J_*+Ht^2$ even with $t$ nonzero. They cannot all be supersingular. Indeed the Hasse polynomial of the Legendre family is the coefficient of $x^{p-1}$ in $(x(x-1)(x-\lambda))^{(p-1)/2}$, a polynomial in $\lambda$ of degree $(p-1)/2$ with nonzero constant term. Every geometric invariant away from $0,1728$ has six distinct Legendre parameters. Only two exceptional invariants can have smaller fibres. Thus the number of supersingular invariants is at most $(p-1)/12+2$, strictly less than $(p-1)/2$ for $p>37$. Choose any $t_p$ giving ordinary reduction. CRT supplies nonempty congruence classes for $t$ satisfying all these conditions and the original unit and integrality assumptions. For these $t$ own-prime supersingularity excludes every prime $p>37$ dividing $M_H$, and (4) excludes all other large primes. Infinitely many distinct genuinely nonintegral $J$ occur in the stipulated classes by varying the denominator of $t$ away from their modulus. These invariants are non-CM because rational CM invariants are algebraic integers.

For a comparison with earlier results, set $H=5$ and require $t\equiv19\bmod169$ in $\mathbf Z_{13}$, compatible with all conditions on $t$ above. Then
$$
          285768+5\cdot19^2=13\cdot22121,\qquad 13\nmid22121.
$$
In particular $v_{13}(J-1728)=1$. Since $(13/7)=-1$, the hypothesis of the earlier [seven-place norm test](../notes/2026-12-07-the-negative-seven-norm-in-the-original-contact-numerator.md) fails for every member of this subfamily. Also $13\equiv1\bmod4$, whereas the original full-surjectivity family of [R2051 §1](R2051-the-original-gaussian-coordinate-and-a-family-surjective-at-every-prime-above-thirty-seven.md) has the odd squarefree part of $J-1728$ supported entirely on primes $3\bmod4$. Thus the new all-prime exclusion is not a specialization of either family, even with genuinely varying denominators. The quadratic-field ramification and good-trace principles are existing inputs. The new assertions use the cancellation of every conductor prime for the displayed ratio, the exact pole sign, and the simultaneous full-level divisor for translated squareclasses. In (1) for general rational $J$ either sign and unbounded contact support remain possible; no absolute bound for every original $J$ follows here.
