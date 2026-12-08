# Three small Frobenius traces at arbitrary Eisenstein cubic support

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and set
$$
 V=\prod_{q\ge5,\ v_q(J-1728)>0,\ v_q(J-1728)\ {\rm odd}}q.
$$
The denominator and the positive cubic-contact support of $J$ are arbitrary. For $M=\mathbf Q(\sqrt{-3})$ let $P_M$ be the product of the entire actual nonsplit Cartan-normalizer depths at all primes $p>37$ whose quotient field is $M$, with empty product $1$. The Jacobi symbol below is taken at $1729=7\cdot13\cdot19$.

1. If $V=1$ and $P_M>1$, the common quartic obstruction $\theta$ is trivial at all these depths. At each depth $m=p^h$ the original $E[m]$ is the module of a rational sextic twist of the fixed $B_*:y^2+y=x^3$. The cubic parts of these twists may depend on the coefficient. If the known angular criterion selects a common cubic part, there is one rational sextic twist at the entire product $P_M$. Every other exceptional prime on $E$ is $3\bmod4$. In this sentence “other” excludes the primes with field $M$.
2. If $(V/1729)=-1$, then
$$
                         P_M\in\{1,47,59,71\}.
$$
For any nonempty product in this list there is just one coefficient, at depth one. Each possibility gives an actual ordinary residue of $E$ after at most a quadratic twist, with $J$ different from $0,1728$ in that residue field. For $47$ this occurs at $q=13$ and the absolute trace is $1$. For $59,71$ it occurs at $q=19$ and the absolute trace is respectively $4,2$. In the corresponding row every genuine quadratic Cartan quotient of the same $E$ splits at that $q$, including those with arbitrary other coefficients and depths. Every actual exceptional prime $s>37$ in these three rows is $11\bmod12$.
3. In particular, if $(V/1729)=-1$ and at each of $13,19$ the reduction of $J$ belongs to $\{0,1728\}$, then $P_M=1$. More generally a positive $13$-adic contact with either elliptic invariant excludes the row $47$, and a positive $19$-adic contact with either excludes both rows $59,71$. When the row $47$ holds the two-division field is unramified at $13$ and its Frobenius is a three-cycle on the three nonzero points. In the row $71$ it is unramified at $19$ and its Frobenius is a transposition.

These statements use particular prime divisors of nonzero integer trace differences. No range of original exceptional primes is used in producing the list.

## The common sign, including arbitrary cubic ramification

Use [the full Eisenstein angular comparison, §§1–4](R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md). For every actual $m=p^h$ with field $M$, orient the original Cartan character $\lambda_m$ with the fixed CM character $\psi_m$ of $B_*$. Their quotient $\nu_m$ on $G_M$ is anticyclotomic and has order dividing twelve at full depth. Its fourth power $\beta_m$ takes values in the actual cube roots of unity, and $\theta=\nu_m^6$ is quadratic or trivial and independent of $m$. These statements include the own-coefficient inertia correction. At every $q\ge5$ the character $\theta$ is ramified precisely at the factors of $V$; Tate signs make no fourth-order contribution. The comparison detects actual geometric order four away from its coefficient and uses the finite correction to good Lubin–Tate at its coefficient. These assertions are exactly the hypotheses and the inertia calculation of that result, without the one-cubic-character hypothesis employed in its special cases.

If $\theta$ is nontrivial its extension assigning $+1$ to complex conjugation cuts out a nontrivial real quadratic field $\mathbf Q(\sqrt{eV})$, with $e\in\{1,2,3,6\}$. Indeed the rational character is ramified at precisely the primes in $V$ away from two and three, since $M$ is unramified there; the real quadratic character has a positive squarefree representative. In particular, if $V>1$ then $\theta$ is nontrivial whenever $P_M>1$.

Let $q$ be any of $7,13,19$ with $q\nmid V$ and $(eV/q)=-1$. All three split in $M$. They are smaller than every selected coefficient and cannot be true poles by the actual Tate congruence $q\equiv\pm1\bmod p$. Thus $E$ is potentially good at $q$. A single arithmetic Frobenius $g$ over one place of $M$ can be chosen to yield an integer trace $a$ with $a^2\le4q$ for the true good fibre over $\mathbf F_q$. To see the degree-one assertion, take a finite Galois good-reduction extension, lift arithmetic Frobenius in the quotient by the kernel of finite geometric inertia and take the closed procyclic section over $\widehat{\mathbf Z}$. The inverse image gives a finite totally ramified extension with trivial inertia action on a prime-to-$q$ Tate module. Néron–Ogg–Shafarevich gives good reduction there. Use its Frobenius for every $m$. In particular even if $q$ is a prime of positive cubic contact we use a single $a$ in the comparison; omitting $q$ from the test because it might divide the cubic conductor would lose the assertion.

Write $\pi$ for the degree-one CM Frobenius of $B_*$, of norm $q$. For $\omega=\beta_m(g)$ put $y=(\omega\pi-\overline{\omega\pi})/\sqrt{-3}$ and $t=\omega\pi+\overline{\omega\pi}$. They are integers and $t^2+3y^2=4q$; $y$ is nonzero as a rational integer cannot have prime norm. On this lift $\nu_m(g)^{-3}$ squares to $-1$ and $\nu_m(g)=\omega\,\nu_m(g)^{-3}$. Formula (6) in the angular comparison gives
$$
                      m\mid a^2-3y^2\ne0.
$$
It is essential to let $y$ depend on the angular value at each $m$, while retaining a single ordinary integer $a$. This expression does not depend on a choice of square root of minus one after squaring.

## The three integer calculations

Here are all possible $(|t|,|y|)$ and all pairs $(|a|,p)$ for which the nonzero difference has a prime divisor greater than $37$.
 
| $q$ | $(|t|,|y|)$ | $(|a|,p)$ |
|---|---|---|
| $7$ | $(1,3),(4,2),(5,1)$ | none |
| $13$ | $(2,4),(5,3),(7,1)$ | $(1,47)$ |
| $19$ | $(1,5),(7,3),(8,2)$ | $(2,71),(4,59)$ |

One way to check the last column is to subtract $3y^2$ from each square $0,1,\ldots,\lfloor\sqrt{4q}\rfloor^2$ (using only squares). The three larger absolute differences are precisely $48-1=47$, $75-4=71$, and $75-16=59$ among those possessing a prime divisor $>37$. Their first powers are exact. In particular a negative sign at $13$ requires the single full product $47$. A negative sign at $19$ requires either $59$ or $71$ as a single full product; even these two cannot coexist since the common absolute trace would have to be both $4$ and $2$. A negative sign at $7$ is impossible.

At the three probes, the sign vectors of $2$ and $3$ are $(+,-,-)$ and $(-,+,-)$, respectively; the product of coordinates of either is $+$. For $V=1$, $e$ cannot contain $3$ by the first row; $e=2$ would give conflicting products at $13$ and $19$. The nontrivial character is impossible. For $(V/1729)=-1$ the product of the three coordinates of $eV$ is negative for every possible $e$. The two surviving sign vectors with nonempty $P_M$ are therefore $(+,-,+)$ and $(+,+,-)$, giving exactly the stated alternatives. Here $V>1$ and its ramification forces $\theta\ne1$; the proof has not lost a trivial-sign branch.

When $\theta=1$, $\nu_m$ takes values in the fixed sixth roots on $G_M$, using their CM identifications at that coefficient. It gives a rational sextic twist character. Explicitly $G_{\mathbf Q}=G_M\rtimes\langle c\rangle$, with $c$ complex conjugation. The two facts $\nu_m(cgc^{-1})=\nu_m(g)^{-1}$ and $c(\zeta)=\zeta^{-1}$ for $\zeta\in\mu_6$ extend $\nu_m$ to a $\mu_6$-valued 1-cocycle by giving $c$ value $1$. Kummer theory identifies it with a rational sixth class. Choosing the corresponding twist convention, its two characters over $G_M$ agree with those of the original. The induced modules over $\mathbf Q$ agree: if complex conjugation acts as $b\,\mathrm{Fr}$ in the unramified coefficient ring, its square gives norm $b=1$, and an inner Cartan change of basis kills $b$ by Hilbert 90 for the unramified quadratic algebra, also at full $p^h$. For example the map $u\mapsto u/\bar u$ on its units has kernel $(\mathbf Z/p^h)^\times$ and its image is all norm-one units by surjectivity of the norm. This proves the stated individual twists. The cited §2 of the angular comparison supplies the common quadratic correction when the cubic parts are all the same.

## Consequences for the original fibre and other coefficients

At $13,19$ the preceding table for the norm form is also the complete list of *possible absolute traces* when the degree-one good fibre has invariant zero: over these split primes an ordinary $j=0$ elliptic curve has Eisenstein-integer Frobenius of norm $q$. At $13$ the traces with invariant $1728$ have absolute value $4$ or $6$, by $13=2^2+3^2$ and Gaussian CM. At $19$ a $1728$ fibre is supersingular and its trace is zero. None agrees with the surviving row's trace. The nonzero traces in the rows imply ordinarity. The reduction of $J$ in each surviving field thus avoids both exceptional invariants. Finite inertia then has order at most two, being contained in the automorphisms of the good geometric fibre, and a local quadratic twist gives good reduction. One can take a local integral good model with the same nonexceptional $J$, using $y^2+xy=x^3-36x/(J-1728)-1/(J-1728)$; its discriminant $J^2/(J-1728)^3$ is a unit. Thus the absolute trace does not depend on which degree-one good lift was used. At $13$ the good group orders for $a=\pm1$ are $13,15$, both odd. At $19$ and $a=\pm2$ they are $18,22$, each twice an odd integer. Frobenius on the three nonzero two-torsion points acts as indicated, and any local quadratic twist keeps the two-division field unchanged.

Let $s>37$ be any other exceptional coefficient. In a surviving row its field $K_s$ is unramified at the indicated $q$, since the finite inertia is scalar. If $q$ were inert in $K_s$, every Frobenius lift would be exterior to the nonsplit Cartan and would have trace zero modulo $s$. This contradicts $0<|a|\le4<s$. Thus all $K_s$ split there. The same angular theorem §4 shows that for $s\equiv1\bmod4$ and $K_s\ne M$, $\chi_{K_s}|_{G_M}=\theta$. At the indicated split-$M$ probe the right side is negative and the left side has just been shown positive; this rules out $s$. Also any coefficient with field $M$ in the three rows is $3\bmod4$ by its explicit value. In the $V=1$ case the same identity with $\theta=1$ excludes every $s\equiv1\bmod4$ having $K_s\ne M$, since its restriction to $G_M$ is nontrivial. Finally [the compulsory Eisenstein inertia result](R2119-a-compulsory-cubic-inertia-value-for-the-actual-eisenstein-cartan-field.md) excludes every actual $s\equiv1\bmod3$ on a curve with an actual $M$ coefficient. This proves the $11\bmod12$ assertion in the three nontrivial rows.

The three witnesses do not bound $P_M$ when $V=1$ and the remaining same-CM congruence with individual sextic twists persists. Four fixed non-Eisenstein CM comparisons on the rational-cube branch also remain outside this argument.

## Exact arithmetic check and review

The complete 11005-character source (Git blob 63def8475620dbcad2458212aff7f696a1f0ea38) was read in full by root, global and the Kummer worker. Root also checked the cited angular comparison through its arbitrary-cubic-support argument and the compulsory cubic-inertia theorem. The independent integer enumeration below covers every Hasse-allowed integer trace and every indicated CM norm value at the three fixed auxiliary primes. It is a factorization certificate for the displayed differences, not a scan of original exceptional coefficients.

```python
from math import isqrt

for q in (7, 13, 19):
    pairs = [(t, y)
             for t in range(isqrt(4*q) + 1)
             for y in range(1, isqrt((4*q)//3) + 1)
             if t*t + 3*y*y == 4*q]
    hits = []
    for t, y in pairs:
        for a in range(isqrt(4*q) + 1):
            delta = a*a - 3*y*y
            assert delta != 0
            n, r = abs(delta), 2
            while r*r <= n:
                exponent = 0
                while n % r == 0:
                    n //= r
                    exponent += 1
                if r > 37 and exponent:
                    hits.append((a, y, r, exponent, delta))
                r += 1
            if n > 37:
                hits.append((a, y, n, 1, delta))
    print(q, pairs, hits)
```

The output has no hit for 7, the single tuple `(1,4,47,1,-47)` for 13, and the two tuples `(2,5,71,1,-71)` and `(4,5,59,1,-59)` for 19. Root independently obtained these same integers in JavaScript; the proof also lists them explicitly. The result leaves unrestricted the remaining quartic support and the individual rational sextic CM comparisons.
