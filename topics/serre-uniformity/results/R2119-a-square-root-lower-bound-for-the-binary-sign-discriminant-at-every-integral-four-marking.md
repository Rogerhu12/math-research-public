# A square-root lower bound for the binary sign discriminant at every integral four marking

Let $E/\mathbf Q$ be non-CM with integral invariant $J$ and projective image at four contained in the nonsplit normalizer. Write $D=\mathbf Q(\sqrt{J-1728})$ for the binary sign field. Let $p>37$ be an actual nonsplit-normalizer prime, with rotation field $K$ and $D_K=|\operatorname{disc}K|$.

**Theorem.** The field $D$ is imaginary. Write $D=\mathbf Q(\sqrt{-d})$ with $d>0$ squarefree. For every sufficiently large $p$,
$$
             d\gg
             \begin{cases}
             p^{1/2}/(\log p)^6 & p\equiv1\bmod4,\\
             p^{1/2}/(\log p)^5 & p\equiv3\bmod4 .
             \end{cases}                                            \tag{1}
$$
For $p\equiv3\bmod4$ and $d<p$ the ordinary regulator $R_d$ of $\mathbf Q(\sqrt d)$ satisfies
$$
                       R_d\sqrt d\gg\frac{\sqrt p}{(\log p)^4}.      \tag{2}
$$
In particular this improves the one-third exponent at $p\equiv3\bmod4$ in [the binary-square estimate](R2119-a-square-of-the-binary-unit-is-impossible-at-fixed-negative-binary-sign.md). We allow a rational parameter for the four marking before using the exceptional prime.

## 1. The parameter and its possible denominator

The four-cover calculation in [the aligned Pell result, §1](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md) gives $J=1728z^3(4-3z)$ for $z\in\mathbf Q$, with no need for a cube assumption in this part of that calculation. Put $a=3z-1$. Then
$$
       J=-64(a-3)(a+1)^3,\qquad
       J-1728=-64(a-2)^2((a+2)^2+2).                               \tag{3}
$$
In particular $D$ is imaginary since $J\ne1728$. If a prime $q$ occurs in the reduced denominator of $a$ to exponent $b>0$, then $v_qJ=v_q(64)-4b$. Integrality thus leaves only a single factor two in that denominator, which would give $v_2 J=2$.

Here is a direct exclusion of this dyadic valuation. Let $\mathcal I$ be the finite geometric inertia image at two, acting on the special fiber after good reduction. Its order is divisible by three. Indeed $v_2\Delta=3v_2 c_4-2$ is nonzero modulo three on a rational model, and over the good-reduction extension of the maximal unramified field the discriminants differ by a twelfth power, so $12\mid|\mathcal I|v_2\Delta$. The finite inertia action is faithful on $E[p]$ since the principal congruence kernel in the $p$-adic group is torsion free. An element of order three must be a Cartan element, of determinant one. If inertia also contained an element outside the Cartan, conjugation by it would invert this element of order three, and the commutator would have order three. This is impossible because the quotient of inertia by the wild two-group is cyclic. Thus the image is cyclic, inside the Cartan. Its order is three or six, since the eigenvalues of any geometric inertia element are roots of unity with product one and integral trace of absolute value at most two. These are the same finite-inertia arguments as in [the dyadic quaternion calculation](R2119-quaternion-inertia-and-the-only-remaining-gaussian-case-in-an-unmarked-moving-prime-class.md).

Over the maximal unramified base, if necessary take the quadratic twist corresponding to the quotient of this cyclic group of order six by the order-three subgroup. This kills its central involution and leaves inertia of order three, with invariant $J$ unchanged. The twisted curve therefore has a good integral equation over a field of value group $\frac13\mathbf Z$ in the normalization $v_2(2)=1$. Its unit discriminant requires $v_2 c_4=2/3$. The identities
$$
               c_4=b_2^2-24 b_4,\qquad b_2=a_1^2+4a_2
$$
then require $v_2 b_2=1/3$ and $v_2 a_1=1/6$, a contradiction. This proves $a\in\mathbf Z$.

The assertion at $p\equiv1\bmod4$ is now the corresponding line of the binary-square estimate. For the other assertion suppose $p\equiv3\bmod4$ and $d<p$, since $d\ge p$ already suffices for (1). We have $d=\operatorname{sf}((a+2)^2+2)>1$ by (3) and the difference of squares, with $\operatorname{sf}$ the positive squarefree kernel.

## 2. Complementary quadratic discriminants

Write $K=\mathbf Q(\sqrt{-b})$ with $b>0$ squarefree. Every odd prime ramifying in $K$ ramifies in $D$. Indeed such a prime is different from $p$, which is unramified in $K$. At an odd place of potential good reduction a geometric inertia element outside the Cartan has determinant one and trace zero, hence square $-I$ on $E[p]$. By faithfulness of finite inertia, its geometric square is $[-1]$. Its action on $E[2]$ cannot be trivial since a matrix $I+2M$ on $T_2E$ has square $I\bmod4$. Thus it acts as a transposition and ramifies $D$. This includes the place three, as in [the odd inertia calculation](R2119-the-original-1728-numerator-determines-every-rotation-field-without-restricted-quartic-inertia.md).

It follows that $b\mid 2d$. Put $c=\operatorname{sf}(db)$. Since $\gcd(d,b)\ge b/2$ and $D_K\le4b$, we have
$$
           D_K\le 8d,\qquad c=\frac{db}{\gcd(d,b)^2}\le\frac{16d}{D_K}.
                                                                    \tag{4}
$$
Moreover $p\nmid c$, since $p\nmid b$ and $d<p$. In particular $L=\mathbf Q(\sqrt{cp})$ is a real quadratic field.

## 3. The additional four-level weight

Put $H=\log|J|$. At level $4p$ use precisely the two norm weights at four and $p$ of [the simultaneous regulator tests, §§1–2](R2119-two-regulator-tests-and-uniqueness-at-large-pell-height-for-primes-one-modulo-four.md). For clarity, the part of that calculation before inserting the Pell rows only requires the two actual normalizer markings and integral $J$. The four-level norm character picks up the determinant character of $-4$ and the binary sign. The $p$-level norm character picks up the determinant character of $-p$ and the sign of $K$, since $p\equiv3\bmod4$. Their product gives exactly the character of $L$ in (4). The cyclic-subgroup product is therefore a unit of $L$. Its leading coefficient has absolute value one by $\Phi_{4p}(1)=1$, and its absolute $q$-order is $12(p^2-1)/(4p)$. Thus for $H\ge Cp\log p$ with a sufficiently large absolute $C$ there is a positive integer $m$ satisfying
$$
                  mR(L)=3(p-1/p)H+O(p^2 e^{-H/(4p)}).               \tag{5}
$$

On the other side, $x=|a+2|$ gives the norm-one unit $(x+\sqrt{x^2+2})^2/2$ in $\mathbf Q(\sqrt d)$. With logarithm $kR_d$ its formula and (3) give
$$
                 H=2kR_d+4\log2+O(e^{-H/4})
$$
as in §2 of the binary-square estimate. Substitution in (5) gives
$$
 0<\big|pmR(L)-6(p^2-1)kR_d-12(p^2-1)\log2\big|
                                  \ll p^3 e^{-H/(4p)} .
$$
A vanishing would express a nonzero power of two as a unit. The logarithm arguments lie in a field of degree at most four, with heights $R(L)/2,R_d/2,\log2$. The integer coefficients are $O(p^2(1+H))$ since both regulators are bounded away from zero. The [Baker–Wüstholz lower bound](https://doi.org/10.1515/crll.1993.442.19) now gives
$$
                        H\ll p R(L) R_d\log(p(2+H)).
$$
The same inequality absorbs $H<Cp\log p$.

By the real quadratic class number formula and (4),
$$
      R(L)\ll\sqrt{pd/D_K}\log p,\qquad R_d\ll\sqrt d\log p .
$$
Since $d<p$, substitution first gives $H\ll p^4$ and then
$$
                     H\ll p^{3/2}\sqrt{d/D_K}\,R_d(\log p)^2 .
$$
Now [R2065, (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) gives $1+H\gg p^2/(\sqrt{D_K}\log^2(2D_K))$ by integrality. Combining the estimates and using $D_K\le8p$ proves (2), and the upper bound for $R_d$ gives the second row of (1).
