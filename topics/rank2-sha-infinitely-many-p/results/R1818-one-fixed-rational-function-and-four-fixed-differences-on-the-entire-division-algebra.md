# R1818 — One fixed rational function and four fixed differences on the entire division algebra

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md)。以下保留全部证明正文。

# One fixed rational function and four fixed differences on the entire division algebra

Let $K=\mathbf Q(\omega)$, $E:y^2=x^3+225$, $f=90$, and use $dz=dx/(2y)$ and the period lattice $\Omega\mathcal O_K$. Write $\psi((a))=\epsilon(a)a$, $U=(\mathcal O_K/f)^\times$, $t(b)=\bar\epsilon(b)$ and $T_b=b\Omega/f$. On the rotation quotient with coordinate $w=1/x^3$ use the single rational function
$$
      B(w(Z))=\frac1f\sum_{b\in U}t(b) E_1^*(T_b+Z).
                                                               \tag{1}
$$
Write $L_a$ for the map induced by the CM endomorphism $[a]$ in this coordinate. Use the four $a_i$ of [the bounded generator construction](../notes/2026-12-11-four-small-cm-multipliers-and-one-bounded-generator-with-all-study-factors-admissible.md).

For $\lambda$ of split prime norm $q$ away from the fixed data define
$$
   m=(q-1)/6,\qquad
   D_\lambda(w)=\prod_{P\in(E[\lambda]-0)/\mu_6}(w-w(P)),\qquad
   A_\lambda=\mathcal O_K[S^{-1}][w]/D_\lambda .
$$
Here $S$ is a fixed finite set of rational primes chosen below. At all conductors of the cited construction of sufficiently large norm, the following test uses the same four rational maps of degrees $3,4,7,7$ and the same function of degree $648$.

Put $\Delta_a H=H\circ L_a-H$ in $A_\lambda$. Consider the equation
$$
                    B=\sum_{i=1}^4\Delta_{a_i}^{\,4}H_i,
                          \qquad H_i\in A_\lambda .                    \tag{2}
$$
The order of $B$ modulo this sum of images divides $m$. At each $p^j\parallel m$ its $p$-part is exactly
$$
 p^{\,j-\min(j,v(V_2),v(V_3))},                                    \tag{3}
$$
where $V_2,V_3$ are the two [original moments](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md) and $v$ denotes the minimum over places above $p$, with $v(p)=1$. In particular a prime in the denominator of (2), meaning a prime dividing the order in this quotient, gives finiteness of the **entire usual** $\Sha(E/\mathbf Q)[p^\infty]$. This statement is insensitive to square factors of $m$ whenever the four generators and the simultaneous admissibility hypotheses hold and no prime of $S$ divides $m$.

In the sifted family $m$ is squarefree and all its factors grow with $q$. If (2) has no solution for arbitrarily large members, the original infinitude follows. At each member (2) is also equivalent to
$$
                       B=\Delta_a^{\,4}H,\qquad H\in A_\lambda        \tag{4}
$$
for any one of the bounded generators of that orbit. The equations involve neither a discrete logarithm nor a trace to a chosen prime-order extension.

## The fixed old marking

The sum of the $t(b)$ is zero and the central value on the coefficient-$225$ curve is zero. The completed zeta addition formula thus gives the rational presentation
$$
       B(w(Z))=\frac1f\sum_{b\in U} t(b)
                            \frac{y(T_b)-y(Z)}{x(T_b)-x(Z)}.
$$
Indeed the term independent of $b$ cancels and the old constant is the normalized central value times a fixed factor. The weight on a rotation $v$ is $t(v)=v$, cancelling the factor $v^{-1}$ on zeta. The Galois action on the old points over $K$ multiplies the index by $\psi(\mathfrak a)$ at good ideals, with $\epsilon(\psi(\mathfrak a))=1$. This proves descent to $K(w)$, since $K(E)^{\mu_6}=K(w)$. The poles upstairs are precisely $-T_b$ with simple residues $t(b)/f$ in $z$. These are free rotation orbits. Thus the degree downstairs is $|U|/6=3\cdot54\cdot24/6=648$, and $B(0)=0$.

For a physical index $g\in G_\lambda$ use the point $P_g=(f^{-1}g\bmod\lambda)\Omega/\lambda$ modulo rotations. The Chinese remainder theorem applied to the actual Eisenstein–Kronecker marking with modulus $f\lambda$ gives
$$
                     d_{C,g}=\frac{t(\lambda)}{\lambda} B(w(P_g)).
                                                                    \tag{5}
$$
Indeed at the old modulus write the residue as $\lambda b$ and at the new modulus use $g$. The six associates give equal contributions after reindexing the old sum. This is the orbit with just the ramified Euler at $\lambda$ omitted. Omitting the opposite Euler also multiplies the orbit by a group-ring element of unit augmentation at every $p\mid m$ in the construction. On the augmentation quotient through degree three that element is invertible by the finite geometric series. No unit assertion on arbitrary other tame components is needed. In particular the sum of the values in (5) is zero in characteristic zero.

## The ring and the four images

Enlarge $S$ to contain the fixed exclusions of the original comparison, $2,3,5,7$, primes of bad models of the fixed rational functions and all primes below denominators of their coefficients. The roots of $D_\lambda$ are integral outside $S$. A pole of $w$ would require a nonzero point of order three on reduction, impossible on the $\lambda$-kernel. At primes above $q$ a point may specialize to the origin, where $w=0$. At every prime outside $S$ the reductions of the kernel avoid the old poles, and all fixed $L_{a_i}$ take finite values on these reductions. This follows from good reduction and the same coprime-order argument applied to $[a_i]P$. Thus $D_\lambda$ is monic over the stated ring by Galois stability, and the relevant rational denominators are units in $A_\lambda$ by the resultant criterion. Each composition defines an endomorphism by testing the defining relation on the characteristic-zero roots. These maps are automorphisms, since they permute the roots and a power is the identity. The same holds for a member of the bounded list by composition.

Write $\sigma$ for the substitution corresponding to a generator of $G_\lambda$, constructed by compositions of the four maps. Put $z=\sigma-1$. For every $d\ge1$,
$$
                   \sum_i\Delta_{a_i}^{\,d} A_\lambda
                                       =z^d A_\lambda .             \tag{6}
$$
Indeed write the actions as $\sigma^{b_i}$ with $0<b_i<m$, omitting any identity actions. Adjoin the exponent $m$, which acts trivially. In $\mathbf Z[X]$ the polynomials $R_i=(X^{b_i}-1)/(X-1)$ generate the unit ideal. To see this, the Euclidean subtraction of exponents gives the ideal generated by $(X^{\gcd(b_i)}-1)/(X-1)$. Joint generation means $\gcd(b_1,\ldots,b_4,m)=1$. The same unit ideal is generated by the $d$th powers, since any maximal ideal containing all powers contains all the generators. Multiplying this identity by $(X-1)^d$ proves (6) integrally. In this argument the unit ideal statement is for the enlarged list including $m$.

## All local denominators, including the conductor primes

Away from the prime divisors of $m$, the total trace of $B$ under the action is the zero element by (5). The group-ring operator
$$
       m^{-1}\sum_{j=0}^{m-1} j\,\sigma^j
$$
inverts $z$ on this trace kernel, since multiplication by $z$ gives $1-m^{-1}\sum_j\sigma^j$. Its fourth power solves (4) locally, even at the connected prime over $q$ where the algebra need not be étale. The obstruction is therefore torsion supported on $m$.

At $p^j\parallel m$ outside $S$ the ring is étale. Distinct rotation orbits remain distinct on reduction, because the full $q$-torsion is étale and the quotient by the six units separates its geometric orbits. After a finite unramified extension of the local coefficients it is the product of $m$ copies of a discrete valuation ring $O$, permuted regularly by $\sigma$. Membership and order of torsion classes can be checked after this faithfully flat extension. In the resulting regular representation, reduction modulo $z^4$ is exactly passage to
$$
            O[z]/(z^4,(1+z)^m-1)
                  =O[z]/(z^4,mz,mz^2,mz^3).
$$
In fact $((1+z)^m-1)/z$ is $m$ times a polynomial with unit constant coefficient through degree two, since $2,3$ are units. The augmentation is the sum of the tuple, here zero. The three remaining coefficients are the binomial moments, up to reversal of orientation or translation of the indexing. Either change is invertible and triangular on these degrees. The original first moment is zero modulo $p^j$ by the rank-two comparison. The factor in (5) is a unit here. Multiplication by the opposite Euler, with unit constant term, preserves the joint ideal of the other two moments modulo $p^j$. Hence the exponent of the order of the class is precisely (3), upon taking all places over $p$. Localization of the finitely generated quotient now proves the assertions.

The distinction between exact trace and a vanishing augmentation only modulo $m$ is necessary at the nonétale conductor primes. The four differences avoid this issue by using the exact untwisted central zero in (5). The remaining question is integral solvability on an unbounded set of these genuine division algebras.
