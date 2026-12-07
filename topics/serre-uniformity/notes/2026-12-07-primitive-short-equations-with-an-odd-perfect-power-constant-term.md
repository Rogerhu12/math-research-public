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


## The Cartan field on all primitive integral short equations

The same ramification argument, together with the full [dyadic classification](2026-12-07-the-original-dyadic-field-from-the-valuation-and-a-fourth-power-bound-for-all-depths.md), determines the only possible field without assuming any power condition on either coefficient. Keep $\gcd(A,B)=1$. For even $B$ write $v=B/2$ and $T_2=A^3+27v^2$. The complete list of necessary alternatives is
$$
\begin{array}{c|c|c}
 \text{coefficient condition}&\text{additional necessary conditions}&K\\ \hline
 B\ \text{odd}&3\mid A,\quad v_3(4(A/3)^3+B^2)\in\{0,2\}&\mathbf Q(\sqrt{-3})\\
 2\parallel B& A\equiv1\bmod8 &\mathbf Q(\sqrt{-3})\\
 2\parallel B& A\equiv5\bmod8,\quad T_2\equiv24\bmod32 &\mathbf Q(i)\\
 4\parallel B&\text{no original exception}&\\
 8\mid B&&\mathbf Q(i).
\end{array}                                                               \tag{3}
$$
Consequently every original exception on a primitive short equation has $K=\mathbf Q(i)$ or $\mathbf Q(\sqrt{-3})$, with the particular field determined at two. Conditions in the table are necessary.

To verify this, at every $q\ge5$ the preceding good-or-pole argument applies also when $B$ is even. Thus the only possible imaginary fields are $\mathbf Q(\sqrt{-d})$, $d=1,2,3,6$. At two none splits, and only $d=3$ is unramified. For $2\mid B$, $A$ is odd, $J=1728A^3/T_2$, and when $T_2$ is odd we have $v_2(J)=6$. Write $s=\sqrt[3]{J}=4u$ in $\mathbf Q_2$. The unit cube map is the identity modulo eight, so $u\equiv27A^3/T_2\bmod8$. For $4\parallel B$ this is $7$, and for $8\mid B$ it is $3$. The necessary order-eight inertia row gives
$$
                 K_2=\mathbf Q_2(\sqrt{-3(u^2+3u+9)}).
$$
The radicand has squareclass $3$ in the first case and $7$ in the second. None of the four possible fields has dyadic squareclass $3$, and only $\mathbf Q(i)$ has squareclass $7$.

If $2\parallel B$, $T_2$ is even and $b_0=v_2(J)=6-v_2(T_2)\le5$. By the original denominator criterion $b_0\ge0$. The dyadic table allows only $0,3,4$ in this interval, and $0$ would force a split prime at two. If $b_0=4$, the same table gives inertness and thus $K=\mathbf Q(\sqrt{-3})$. The condition $4\parallel T_2$ is equivalent to $A\equiv1\bmod8$. For $b_0=3$ write $s=2u$. The order-eight formula now gives squareclass $-3(u^2+6u+36)$, equal to $7$ for $u\equiv1\bmod4$ and to $3$ for $u\equiv3\bmod4$. Only $7$ can occur. Here $A\equiv5\bmod8$ and $u\equiv27A^3/(T_2/8)\bmod4$, giving $T_2\equiv24\bmod32$ as asserted.

The row $4\parallel B$ also yields a complete exclusion with common factors. Let $A$ be odd, $v_2(B)=2$, and suppose every odd prime dividing both $A$ and $B$ is $1$ or $3$ modulo eight. At every prime $q\ge5$ outside this common support a bad prime is still a pole. The same dyadic calculation gives $K_2=\mathbf Q_2(\sqrt3)$. For $K=\mathbf Q(\sqrt{-d})$ with positive squarefree $d$ this requires $d$ odd and $d\equiv5\bmod8$. Its prime support is contained in three and the odd common primes, whose products can only be $1$ or $3$ modulo eight. This contradiction proves surjectivity for all $p>37$. It applies, for example, to every odd $A$ and $B=4$.

## An even constant with unrestricted powers of two and three

Suppose $(A,B)=1$, $4\mid B$, $3\nmid A$, and the prime-to-six part of $|B|$ is a $p$-th power. Then $E_{A,B}[p]$ likewise has full image for every $p>37$ satisfying this power condition. This includes coefficients divisible by arbitrarily high powers of two and three. In fact $T_2=A^3+27(B/2)^2$ is now odd, prime to three and coprime to $A$. Thus $|T_2|$ is exactly the original reduced denominator and $T_2=Z^p$ for a signed $Z$. Write
$$
      27(B/2)^2=C_0 Y^p,\qquad C_0=2^\ell3^h,\quad
         0\le\ell,h<p,\qquad Y>0 .
$$
There is a primitive solution
$$
                    Z^p+C_0(-Y)^p=A^3 .
$$
Here all products consisting of each variable and its corresponding coefficient are pairwise coprime, since $3\nmid A$, $B$ is even and $(A,B)=1$. At three the valuation of $C_0Y^p$ is $3+2v_3(B)\ge3$. In Bennett–Vatsal–Yazdani Corollary 3.3 the residual factor at three is one if $h=3$. Otherwise this valuation exceeds three and the factor is three. Only two may divide the remaining prime-to-three radical of the coefficients. Thus the residual level belongs to $\{1,2,3,6\}$ and Proposition 4.1 excludes $|ZY|>1$ at $p>37$.

For completeness even the integral alternative $|Z|=1$ is impossible here. It would give a rational point of nonzero ordinate on one of $y^2=x^3\pm27$: take $x=-3A$, $y=27B/2$ and use $A^3+27(B/2)^2=\pm1$. Both curves have rank zero. The usual rational $3$-isogeny $y^2=x^3+d\to y^2=x^3-27d$ reduces this to $d=\pm1$. After translating their rational two-torsion point the latter curves have equations $y^2=x^3\pm3x^2+3x$ with two-isogenous mates having coefficients $\mp6,-3$. In the elementary two-isogeny descent the first squareclass images are $\{1,3\}$ (the real $x$ coordinate is nonnegative, and the two-torsion point supplies $3$). On either mate the image contains $-3$ and is supported on $-1,3$. It cannot contain $-1$: the homogeneous equation would be $n^2=-u^4\mp6u^2v^2+3v^4$ with coprime $u,v$. Modulo three this forces $3\mid u$, leaving odd three-adic valuation one on the right. Thus both descent images have order two, giving rank zero. For $y^2=x^3\pm27$ the good reductions at five and eleven have orders six and twelve, since cubing is bijective there. Rational torsion consequently has order dividing six. The three-division polynomial $3x(x^3\pm108)$ has no rational abscissa other than zero, where the ordinate would square to $\pm27$. There is no rational three-torsion. The only rational affine points are therefore two-torsion with zero ordinate, as required.
