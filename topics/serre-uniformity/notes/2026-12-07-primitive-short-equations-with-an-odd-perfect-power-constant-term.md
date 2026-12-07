# Surjectivity on primitive short equations with an odd perfect-power constant term

Let $A,B$ be relatively prime integers, $B$ odd, and let
$$
                         E_{A,B}: y^2=x^3+Ax+B
$$
be nonsingular and non-CM. For every prime $p>37$ for which $B$ is a signed $p$-th power in $\mathbf Z$, the mod-$p$ representation of $E_{A,B}$ is surjective. The same holds for every quadratic twist of these curves. In particular every non-CM member of $y^2=x^3+Ax+1$, $A\in\mathbf Z$, and every quadratic twist has full mod-$p$ image at **every** $p>37$. The value $-1$ in place of $1$ is included. There is no condition on the reduced numerator of $j$.

We first recall the geometric local reduction, which applies to every odd $B$ coprime to $A$, independently of whether $B$ is a perfect power. Assume for contradiction that $p>37$ is exceptional. By the established reduction to the nonsplit Cartan normalizer let $K$ be its actual imaginary quadratic Cartan quotient, unramified and inert at $p$. Write
$$
 \Delta=-16(4A^3+27B^2),\qquad
 J=\frac{6912A^3}{4A^3+27B^2}.
$$
At two, $v_2(\Delta)=4$ and $v_2(J)=8+3v_2(A)>0$. The given integral model is minimal there since $v_2(\Delta)<12$. Any field of good reduction of ramification degree $e$ must have $12\mid4e$. Thus the actual finite geometric inertia has order divisible by three, and its projective image also contains an element of order three. Indeed the only geometric automorphisms becoming scalar modulo $p>37$ are $\pm1$ (a scalar inertia matrix has determinant one and reduction on this finite automorphism group is faithful). The projective group embeds in $A_4$, the geometric automorphism group modulo $\{\pm1\}$ of a supersingular elliptic curve in residue characteristic two. It also embeds in the actual dihedral projective $p$-normalizer, whose cyclic rotations contain a unique subgroup of order three. Thus this subgroup is normal in projective inertia. Its normalizer in $A_4$ is itself. Consequently projective inertia is precisely this group of three rotations and $K$ is unramified at two.

At $q\ge5$ away from $p$, every bad prime divides $4A^3+27B^2$ and divides neither $A$ nor $B$ by primitivity. It is a pole of $J$, and its original Tate projective inertia is trivial. At good primes the quotient is unramified as well. Together with the original local theorem at $p$ this shows that $K$ must ramify at three only, whence $K=\mathbf Q(\sqrt{-3})$. In particular the possible $p$ has $p\equiv2\bmod3$. If $3\nmid A$ the original model is already good at three, which is impossible. Write $A=3u$; then $3\nmid B$.

Put $T=4u^3+B^2$. It is odd, coprime to both $u$ and $B$, and $J=6912u^3/T$. If $3\mid T$ then $3\nmid u$. The prime-to-six part of $|T|$ is exactly that part of the reduced denominator of $J$. Also $j=v_3(T)\le3$, since otherwise three itself would be a denominator prime, contrary to the Tate denominator law for $p>37$. Hence for a nonzero signed integer $Z$ prime to six
$$
                            T=3^j Z^p.
$$
The original model has $v_3(\Delta)=3+j$. Ramification of $K$ at three forces the sign character of the actual three roots of the two-division polynomial to ramify there, by the odd-prime ramification inclusion of R1318. This can also be seen directly. The curve is potentially good at three, and a geometric inertia element outside the Cartan has determinant one and square $-1$ on $E[p]$. The finite geometric inertia group acts faithfully on this prime-to-three Tate marking modulo $p$, so the same automorphism has square $[-1]$ on the full two-adic Tate module. An integral automorphism that reduced to the identity modulo two would have square equal to the identity modulo four. Therefore its image on $E[2]$ is a nontrivial involution, which gives a transposition of the three nonzero points. The squareclass of their polynomial discriminant is that of $\Delta$. At the odd prime three ramification of this quadratic character is equivalent to an odd valuation. It follows that $3+j$ is odd, or
$$
                                  j=0\ \text{or}\ 2.                    \tag{1}
$$

Now take $B=b^p$. The actual equation of integers is
$$
                     (-b^2)^p+3^j Z^p=2^2u^3 .                         \tag{2}
$$
The three variables $-b^2,Z,u$ are nonzero and pairwise coprime. The point with $u=0$ has $j$-invariant zero and was excluded at the outset. Theorem 1.5 of Bennett, Vatsal and Yazdani, *Ternary Diophantine equations of signature $(p,p,3)$*, Compositio Math. **140** (2004), 1399–1416, applies with right coefficient $C^\beta=2^2$ and left three-exponent (1). For $p>37$ its only possible exceptional coefficient pattern at $C=2$ has left three-exponent one, which (1) excludes. Thus (2) implies $|b^2 Z|=1$. Here $B=\pm1$, $Z=\pm1$. For $j=0$ the resulting equation $4u^3+1=\pm1$ has no nonzero integral solution. For $j=2$, $4u^3+1=\pm9$ also has none. This proves the theorem. Quadratic twisting preserves the projective representation; a surjective image on $\mathrm{GL}_2(\mathbf F_p)$ remains full after a quadratic twist, since the determinant is unchanged and the commutator $\mathrm{SL}_2(\mathbf F_p)$ is perfect for these $p$.

The dyadic rotation argument and the odd-prime ramification inclusion are existing local restrictions. The new exclusion combines the forced ramification of the same $K$ at three with (2), which removes the exceptional coefficient pattern of the published theorem. The [positive square-$c_4$ result](2026-12-07-the-positive-square-c4-locus-and-the-frey-curve-at-three.md) instead assumes a cube numerator and uses an original rational two-torsion point over $\mathbf Q_3$ in one of its cases. The [six Eisenstein divisors](2026-12-07-six-eisenstein-primitive-divisors-for-a-rational-cube-c6.md) treat the separate locus where $c_6$ is a rational cube, including constant term two.

[Bennett, Vatsal and Yazdani, published article](https://doi.org/10.1112/S0010437X04000983).
