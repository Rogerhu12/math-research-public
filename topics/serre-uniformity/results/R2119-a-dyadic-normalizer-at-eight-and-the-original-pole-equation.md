# A dyadic normalizer at eight and the original pole equation

**Theorem (proved).** Assume a non-CM original curve with a sufficiently large nonsurjective prime, and suppose its representation on $E[8]$ is in the nonsplit normalizer. Let $P$ be the product of the large attained prime powers of [the exact index theorem](R2119-the-exact-adelic-index-up-to-a-finite-list-of-small-factors.md). Write $J=j(E)$. There are coprime integers $a,b$ with $ab\ne0$ and
$$
 D=a^2+2ab-b^2,\qquad F=D^2-8a^3 b,\qquad
 w=-8+64a^3b/D^2,\qquad
 J=-4w^3(w+8)=2^{17}a^3 b F^3/D^8 .\tag{1}
$$
Here $D$ has 2-adic valuation $e=1$ if $a,b$ are both odd, $e=0$ otherwise. We have $D=2^e z^P$ for a nonzero odd integer $z$ with sign allowed. The reduced denominator of $J$ is $z^{8P}$. Every prime of $z$ is $\pm1\bmod8$. The binary sign $\delta$ is imaginary, has odd conductor, and has local squareclass $-3$ at two. Every odd prime ramified in $\delta$ is $1,3\bmod8$. Every large original Cartan field $K_s$ is unramified and inert at two, and has fundamental discriminant $5\bmod8$. For $s\equiv1\bmod4$ it is exactly the binary sign field.

## 1. Coordinates from the existing level-eight map

Use [the two Pell sequences, §1 (3)](R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight.md). Its derivation of the modular map precedes the integrality assumption on its values. In its notation, with a subscript to distinguish the level-four variable,
$$
          a_4=3+32(t-1)/(t^2-2)^2,\qquad
                  J=-64(a_4-3)(a_4+1)^3 .
$$
Take $t=(a-b)/a$ with $(a,b)=1$ and put $w=-2(a_4+1)$. Substitution gives (1) and $J-1728=-4(w+6)^2((w-2)^2+8)$. Both $a=0$ and $b=0$ would give $J=0$. We retain the full denominator of this parameter instead of specializing to the integral Pell sequences.

## 2. The original support

One has $(D,ab)=1$ and $(D,F)$ is a power of two. Thus exactly the odd primes of $D$ occur in the denominator, to order $8v_q(D)$. Their splitting in $\mathbf Q(\sqrt2)$ follows from $D=(a+b)^2-2b^2$. Each attained large odd power $s^{h_s}$ divides the pole order. Indeed a nontrivial translation cannot occur in that normalizer, by reduction and the last nonzero nilpotent direction (a quadratic twist is scalar). At the pole prime itself the image is full. This proves the assertions on $D,z$ and the denominator once the integrality at two is checked.

When $a,b$ are odd, $D\equiv2\bmod4$ and $v_2(w+8)=4$. Otherwise $D$ is odd and $v_2(w+8)=6+3v_2(a)+v_2(b)$. In all cases $v_2(w)=3$, so
$$ v_2(J)=\begin{cases}15,& 2\nmid ab,\\ 17+3v_2(a)+v_2(b),&2\mid ab.\end{cases} $$
Since $\delta=[-((w-2)^2+8)]$, this sign is imaginary, with squareclass $-3$ at two. At any odd prime of odd valuation of the defining squareclass, $w$ cannot have a pole and $-2$ must be a square. These primes are $1,3\bmod8$.

At two let $u$ be the unique fixed point of $u\mapsto J(u-27)/(u-24)^3$ on $2^6\mathbf Z_2$. Indeed its image lies in that ball, and the valuation of the difference of two outputs is at least the valuation of the input difference plus three, by subtracting the two fractions and using $v_2(J)\ge15$. Then $v_2(u)=v_2(J)-9$ and
$$ y^2+u^{1/3}xy+y=x^3 $$
has invariant $J$ and unit discriminant $u-27$. The field of $u^{1/3}$ has degree one or is totally ramified of degree three, since all units of $\mathbf Q_2$ are cubes. Over that field the original curve differs by a quadratic twist from this good curve. Thus the inertia group in every large nonsplit projective image has order dividing three, and all large Cartan signs are unramified at two.

By [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) every odd ramified prime of any $K_s$ lies in the preceding $1,3\bmod8$ list. Since its field is imaginary of odd fundamental discriminant, the positive absolute discriminant is $3\bmod4$, hence $3\bmod8$, proving inertness at two. When $s\equiv1\bmod4$, conversely any odd prime of binary ramification has actual order-four inertia in the sense that there is an inertia element of order four on the potentially good fibre. Indeed it cannot be a true pole since those orders are even. An inertia element acting by a transposition on $E[2]$ at a potentially good odd place has order four, since the only involution of the geometric automorphism group is $[-1]$ and the possible orders are $1,2,3,4,6$, also in characteristic three. At $s$ itself this is impossible since the potential reduction would be ordinary of invariant 1728. Everywhere else its action modulo $s$ has characteristic polynomial $X^2+1$ with two distinct rational roots, forcing it outside the nonsplit Cartan. Thus the ramification sets agree and the imaginary odd discriminants coincide.

## 3. The exponent-six equations

If at least one large exceptional $s$ is $1\bmod3$, the original numerator is a cube up to sign by [R15 (1.2)](R15-ramification-splitting-and-cube-numerator.md). In particular every valuation of $b$ at an odd prime is a multiple of three, by (1) and $(D,b)=1$. If $b$ is odd then $a$ is odd by the valuation at two, and if $b$ is even then $v_2(b)\equiv1\bmod3$. Consequently either
$$ b=y^3,\qquad 2((a+b)/2)^2-y^6=z^P, $$
or
$$ b=2y^3,\qquad (a+b)^2-8y^6=z^P .$$
The three variables in each equation are pairwise coprime by $(a,b)=1$ and the oddness of $z$. By [the integral index theorem](R2119-the-integral-adelic-index-and-the-forced-ternary-row.md), in the integral case the joint level $N(8),N(3)$ has genus one and Siegel excludes it for a sufficiently large exceptional prime. In the nonintegral case $|z|>1$, and every prime of $z$ is a true pole of the original invariant. No assertion on all primitive solutions of the two equations is needed.
