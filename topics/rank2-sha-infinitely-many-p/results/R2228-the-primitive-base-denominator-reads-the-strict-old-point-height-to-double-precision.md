# R2228 — The primitive base denominator reads the strict old-point height to double precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-primitive-base-denominator-reads-the-strict-old-point-height-to-double-precision.md)。以下保留全部证明正文。

# The primitive base denominator reads the strict old-point height to double precision

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p>37$ be split. Fix the prime $\pi$ of $K$ at which the chosen CM line $T$ is connected, the character $\psi:G_K\to\mathbf Z_p^\times$ on $T$, and compatible generators $Q_m$ of $T_m=T/p^mT$, with $[p]Q_{m+1}=Q_m$. Denote the opposite line by $T'$ and complex conjugation by $c$. Write $L=p^m$, let $S$ contain the places over $2,3,5,p,\infty$, and use arithmetic Frobenius. For an ideal $\mathfrak a$ prime to $S$, define $\psi(\mathfrak a)$ multiplicatively by $\psi(\mathfrak l)=\psi(\operatorname{Fr}_{\mathfrak l})$. This is a value of the fixed CM character. The choice of a generator for an ideal in the PID $\mathcal O_K$ does not enter this definition.

For a rational nontorsion point $W$ form the base-field denominator ideal $\mathfrak B_S(V)$, whose exponent at $\mathfrak l\notin S$ is $\max\{0,-v_{\mathfrak l}(x(V))/2\}$. Put
$$
         \mathfrak d_m(W)=
          \mathfrak B_S([\pi^m]W)/\mathfrak B_S([\pi^{m-1}]W).
                                                        \tag{1}
$$
A generator for the CM endomorphism ideal is fixed throughout. Replacing it by a CM unit preserves these local denominator lengths. At good places away from $p$, the derivative of $[\pi]$ at the origin is a unit. Thus the two exponents in (1) agree at every prime where $[\pi^{m-1}]W$ reduces to the identity. The remaining positive exponents $b_{\mathfrak l}$ occur precisely at the primes where the annihilator of the reduction of $W$ over $\mathcal O_K$ is $(\pi^m)$. In particular (1) is an integral ideal. Use
$$
                 \Theta_m(W)=\psi(\mathfrak d_m(W)).
$$
The input is a ratio of two denominator ideals over the quadratic base, with $S$ removed. The conclusions concern the ordinary class group of the division field.

## A finite-level identity

Write $F_m=K(E[\pi^m])$, let $A_m$ be the tame $\omega$-part of the ordinary $p$-class group of $F_m$, and write $B_m=A_m/ZA_m$, where $Z=\gamma-(1+p)$ in the notation of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). For each $\mathfrak l$ in (1) there is exactly one prime $\mathfrak L$ of $F_m$ above $\mathfrak l$ at which $W$ reduces to $Q_m$. Indeed the prime splits completely, since its Frobenius fixes a generator of $T_m$, and $\operatorname{Gal}(F_m/K)$ acts simply transitively on these generators. Put $z_m(W)=e_\omega[\prod\mathfrak L^{b_{\mathfrak l}}]_p$ as in [R2155](../notes/2026-12-11-primitive-denominator-ideals-of-two-fixed-points-in-the-entire-division-tower.md). Denote the first and second projections of the Kummer class of $W$ by $y_m(W)$ and $x_m(W)$ respectively. Call $W$ strict at level $m$ when $y_m(W)$ restricts to zero at every member of $S$. Then it defines $Y_m(W)\in\operatorname{Hom}(B_m,\mathbf Z/L)$ by restriction to $F_m$ and division by $Q_m$. We evaluate this character on $A_m$ by the quotient map. For every such $W$,
$$
 \boxed{\qquad
 \Theta_m(W)\in1+L\mathbf Z_p,\qquad
 \frac{\Theta_m(W)-1}{L}
        \equiv Y_m(W)(z_m(W))\pmod L .
 \qquad}                                                        \tag{2}
$$
The first inclusion holds for all $W$. The equality in (2) uses the positive marked divisor for $z_m(W)$ and the arithmetic Artin normalization for $Y_m(W)$.

To see the value at a factor, reduce at its marked $\mathfrak L$. The full reduction of $W$ is $Q_m$, including its prime-to-$p$ component, which is zero. In the geometric residue group choose $Q_{2m}$ as an $L$-division of this value. Reduction of $[L]$ is étale. The finite local Kummer cocycle on Frobenius is the difference of the Frobenius translate of this division point and the division point, in the identified special-fiber $L$-torsion. Changing the division point adds a coboundary, zero on the first line because Frobenius there is the identity modulo $L$. As $\mathfrak L$ has relative residue degree one, its arithmetic Frobenius on the higher first line is $\psi(\mathfrak l)$. Consequently
$$
            Y_m(W)(\operatorname{Fr}_{\mathfrak L})
                  =(\psi(\mathfrak l)-1)/L\pmod L.                 \tag{3}
$$
Restriction is unramified and the equivariant character has tame type $\omega$. Hence passing to the $p$-part and applying $e_\omega$ leave its evaluation unchanged. Add (3) with weights $b_{\mathfrak l}$. The map $a\mapsto(a-1)/L\bmod L$ is a homomorphism from $1+L\mathbf Z_p$ to the additive group. This proves (2).

R2155 identifies $z_m(W)$ with the image of $x_m(W)$ under the opposite Kummer-to-ideal map $\kappa_m$, with a common sign $\varepsilon$ coming from the Weil and ideal conventions. Both $z_m(W)$ and $Y_m(W)$ are thus additive in their respective Kummer inputs. Given two nontorsion rational points $W,W'$ with $W$ strict and $W'\equiv u W\bmod L(E(\mathbf Q)\otimes\mathbf Z_p)$, $W'$ is strict and
$$
       \Theta_m(W')\equiv\Theta_m(W)^{\,u^2}\pmod {p^{2m}}.       \tag{4}
$$
Here $u$ is any integer, also when $p\mid u$. An integral lift of a scalar modulo $L$ gives the same right hand side modulo $L^2$. In particular a point in $L(E(\mathbf Q)\otimes\mathbf Z_p)$ has $\Theta_m\equiv1\bmod L^2$. Congruence (4) compares primitive divisors of points which may be independent over $\mathbf Z$.

## The integral strict Mordell–Weil line

Let $M=E(\mathbf Q)\otimes\mathbf Z_p$, of rank two for this curve. The local first-slot Kummer map on $M$ at $\pi$ has rank one. Indeed $K_\pi=\mathbf Q_p$, the good ordinary group has prime-to-$p$ reduction order for these split primes, and its pro-$p$ completion is the torsion-free rank-one formal group on the connected line. For the assertion about the order, Hasse's bound leaves $a_p=1$ as the only possibility if $p$ divides the order; it would give order $p$, whereas rational three-torsion survives reduction. A nontorsion rational point has nonzero image under the formal logarithm, since its prime-to-$p$ multiple in this formal group is nontorsion. At $\bar\pi$ the completed point group lies in the opposite line. At each old finite member of $S$, the absence of local $p$-torsion and the residue characteristic different from $p$ give zero $p$-completed point group, as in R2152. The infinite local term vanishes. Divide the first local functional by its common $p$-power content and choose a basis for its image, giving a surjection $\ell:M\to\mathbf Z_p$. Choose a primitive generator $R$ of $\ker\ell$. Its integral Kummer image $y=y(R)$ on $T$ is globally strict, and $x(R)=cy$ on $T'$. In this notation $R$ is an element of the completed point lattice and is not required to be a rational point.

There is one integral scalar $H_p$ for this choice of $R$ such that for every rational $W$ and every integer $u$ with $W\equiv uR\bmod p^m M$ one has
$$
              \Theta_m(W)\equiv 1+p^m u^2 H_p\pmod {p^{2m}}.     \tag{5}
$$
As usual this formula is used for nontorsion $W$. More explicitly, with the trace, orientation and $L_\psi=\log_p\langle\psi\rangle/p$ of R2152,
$$
           H_p=\varepsilon(p-1)
                    \operatorname{tr}_{K,c}(y_c\cup L_\psi\cup cy)
                    \in\mathbf Z_p.                              \tag{6}
$$
Here $y_c$ is the compactly supported lift of $y$. In fact (2) gives the reduction modulo $p^m$ of the evaluation of $u y$ on the marked opposite Kummer class of $uR$. The coefficient-lifting Bockstein on the opposite class is zero because $x(R)$ is integral. The projected Artin formula (2) of R2152 gives (5) and (6) with the single sign just described. Equivalently, define $H_p$ by the compatible positive marked evaluations and use (6) for its identification with the triple cup. Changing $R$ by a unit scales $H_p$ by its square. By the transpose identity in R2152 the diagonal value in (6) is also one half the sum of the two logarithmic directions. In particular it reads the cyclotomic variation on this one strict old line.

Let $h=v_p(H_p)<\infty$. At every $m>h$ and for **every** such $W$ with $p\nmid u$,
$$
                     v_p(\Theta_m(W)-1)=m+h.                     \tag{7}
$$
There is an actual prime in $\mathfrak d_m(W)$ satisfying
$$
        v_p(b_{\mathfrak l})+
        v_p(\psi(\mathfrak l)-1)-m\le h.
                                                                    \tag{8}
$$
Otherwise all the summands of (3) with multiplicities would be divisible by $p^{h+1}$. In particular the depth of splitting of this primitive prime in the first division slot is between $m$ and $m+h$. Its marked class in $B_m$ has order at least $p^{m-h}$ by (3). If $H_p=0$ then (5) gives the doubled congruence $\Theta_m(W)\equiv1\bmod p^{2m}$ at every level for every lift of this line. Conversely, for any sequence of levels tending to infinity, even one such doubled congruence per level on a unit representative forces $H_p=0$. Thus bounded excess splitting, if obtained by this test, uses prime factors of actual point denominators. No nonvanishing of (6) is assumed in (2), (4) or (5).

## Independent short rational representatives

Take an integral basis $P_1,P_2$ of the free part of $E(\mathbf Q)$ and use the Euclidean norm in these two coordinates. Constants in the height bounds below depend only on this basis and $E$. For every sufficiently large split $p$ at $m=1$, and at every fixed split $p>37$ for an unbounded sequence of levels $m$, one can choose independent $W,W'$ such that their coordinate vectors have determinant $\pm p^m$, both reduce to unit multiples of $R$ modulo $p^m$, and
$$
       \hat h(W)\ll_E p^m,\qquad
       \hat h(W)\hat h(W')\ll_E p^{2m}.                            \tag{9}
$$
The same base denominators consequently satisfy (4) with an explicitly specified unit $u\bmod p^m$: it is the ratio of their two coordinates on the cyclic line generated by $R\bmod p^m$. At every level one can also choose an individual unit representative of height $O_E(p^{2m})$ by lifting the two coefficients of $R\bmod p^m$ to ordinary integers.

For (9) consider the lattices
$$
 \Lambda_k=\{(a,b)\in\mathbf Z^2:
               \ell(aP_1+bP_2)\equiv0\bmod p^k\}.
$$
They have index $p^k$. Among the integer lattice points in a square of side $\lfloor\sqrt{p^k}\rfloor+1$, with coordinates starting at zero, two have the same image modulo $\Lambda_k$. Their difference $v$ is nonzero with $\|v\|\ll p^{k/2}$. Divide it by the common $p$-power $p^t$ in its coordinates and put $m=k-t$. Then $t\le k/2+O(1)$ and $m$ is unbounded as $k$ varies. The new vector belongs to $\Lambda_m$, is nonzero modulo $p$, and has norm $\ll p^{m/2}$. Dividing its coordinates by their remaining gcd preserves membership in $\Lambda_m$, since that gcd is a unit modulo $p^m$. We thus obtain a primitive integral vector $v_0$ of this size. For $k=1$ and $p$ sufficiently large each difference coordinate is smaller than $p$, so $t=0$.

The primitive vector $v_0$ extends to a basis of $\Lambda_m$, because it is already primitive in $\mathbf Z^2$. For a complementary vector $v_1$ the absolute determinant is $p^m$. Subtract a multiple of $v_0$ to get parallel projection of length at most $\|v_0\|/2$. The perpendicular projection has length $p^m/\|v_0\|$. If $v_1$ is zero modulo $p$, add $v_0$, so both vectors are nonzero modulo $p$. All these adjustments give
$$
      \|v_0\|\|v_1\|\ll p^m+\|v_0\|^2\ll p^m .
$$
Modulo $p^m$ the kernel of the surjective functional is free of rank one, generated by $R$. Both vectors are units on it. The height is the fixed positive definite quadratic form on the coordinate lattice, proving (9). At $m=1$ the short representative has coefficients $O_E(\sqrt p)$ for each sufficiently large split $p$. Equations (2) and (5) thus test a $p$-dependent strict $p$-adic height on genuine points of height $O_E(p)$.

The strict Mordell–Weil line provides only one character in $B_m^\vee$. Even when (7) detects large order on this character, determining how the same prime factors project onto the other strict characters requires another argument. The coverage upper bound of [R2225](../notes/2026-12-12-a-height-bound-for-ordinary-artin-coverage-and-a-linear-multiplier-criterion.md) involves these other characters as well.
