# R2118 — A fixed rank-one curve for all Eisenstein eighth-order comparisons

Let $A_c:y^2=x^3+c$ with $c\in\mathbf Q^\times$. The parameter is free, in particular its support can be arbitrarily large. For a non-CM rational elliptic curve $E$ suppose $E[8]\simeq A_c[8]$ as actual Galois modules. The power of the Weil pairing of an isomorphism takes values $1,3,5,7$ modulo eight. No isomorphism can have power $5$ or $7$. After possibly replacing $A_c$ by its rationally three-isogenous curve $A_{-27c}$, a marking can be taken with power $1$. Every resulting non-CM $j(E)$ is the value of a single fixed, explicit rational function on
$$
                           B: V^2=U^3-36U.
$$
This curve has rational Mordell–Weil rank exactly one. It does not depend on the cubic two-division field or the positive contact support. Conversely the formulas below recover a rational sextic-twist class modulo quadratic twists and the elliptic family with the indicated marking on a nonempty open subset of $B$. No rank-zero assertion or finiteness of its $j$-values is needed.

For the original Eisenstein Cartan problem, let $P_A$ be the whole product of true full exceptional powers having the same comparison to $A_c$. When $E$ admits this actual eighth-order comparison, every prime $q\ge5$ of the original reduced denominator is a prime divisor of a single integer
$$
                          m^2-3n^2
$$
with $(m,n)=1$, and its exact pole order is $8v_q(m^2-3n^2)$. Thus $m^2-3n^2=\pm2^i3^j z^{P_A}$ with $i,j\in\{0,1\}$. The ratio $m/n$ here is a fixed rational function on the same rank-one curve, not a free rational variable.

## 1. All four Weil-pairing powers

Use the notation of Zexiang Chen, [Families of elliptic curves with the same mod 8 representations](https://arxiv.org/pdf/1405.6385), Theorems 1.1 and 1.2, §3, Corollary 3.4 and the Appendix. On $X_{A_c}(4)$ the parameter $t=\infty$ gives $j(A_c)=0$, so every non-CM original curve lies in the affine chart $t\in\mathbf Q$. Noncuspidal points on these fine twists correspond to the elliptic curve with its actual congruence of the specified pairing power. Power $3$ interchanges the cases $1,3$ and $5,7$: the quotient by the rational order-three subgroup scheme with nonidentity points $(0,\pm\sqrt c)$ is $A_{-27c}$, as follows either from Vélu's formulas or the usual rational three-isogeny on a Mordell curve. Its degree is $3$, prime to $8$ and to all the original representation primes $p>37$, and it multiplies the Weil pairing by $3$. On $8$-torsion the inverse isomorphism has the same multiplier $3$ modulo eight. Thus it suffices to analyze powers $1,5$ but this reduction keeps the other two components and their original prime-power comparisons.

Write $a_0,a_1,a_2$ for Chen's affine coordinates. At power $5$ the specialization $a=0,D=-27c^2$ of Theorem 1.2 gives
$$
 2a_0a_2+a_1^2-6c^2=0,\quad
 -ca_2^2+2a_0a_1-18c^2t=0,\quad
 -2ca_1a_2+a_0^2+27c^2t^2=0.
$$
Here $a_0=0$ would imply $a_1^2=6c^2$, impossible over $\mathbf Q$. Put $x=a_1/c$ and $y=ct/a_0$. Isolating $a_0a_2=c^2(6-x^2)/2$ and substituting the middle equation in the last gives
$$
            (162-27x^2)y^2+72xy+6-9x^2=0 .
$$
Taking the discriminant in $y$ shows that $-3(x^4-12x^2+4)$ must be a rational square. Indeed if $A y^2+D y+C=0$ then $(Ay+D/2)^2=(D/2)^2-AC$, here $-243(x^4-12x^2+4)$. For $x=m/n$ in lowest terms, the numerator in the bracket becomes $m^4-12m^2n^2+4n^4$, which is nonzero modulo three, since $m^4+n^4=1$ or $2\bmod3$. Multiplication by $-3$ has odd three-adic valuation. The corresponding smooth quartic has no point at infinity over $\mathbf Q_3$ either, since the leading coefficient is $-3$. This excludes power $5$ and hence $7$.

At power $1$, Theorem 1.1 gives
$$
 2a_0a_2+a_1^2+2/9=0,\quad -ca_2^2+2a_0a_1+2t/3=0,\quad
                -2ca_1a_2+a_0^2-t^2=0.
$$
Again $a_0\ne0$, now since $a_1^2=-2/9$ is impossible. Put $X=3a_1$, $y=t/a_0$. Substitution gives
$$
 (X^2+2)y^2-8Xy-(9X^2+2)=0,\qquad W=(X^2+2)y-4X,
 \qquad W^2=9X^4+36X^2+4.                                       \tag{1}
$$
In this calculation $a_2=-(X^2+2)/(18a_0)$, and the middle equation reads
$$
                 c=216 a_0^3\,\frac{X+y}{(X^2+2)^2}.              \tag{2}
$$
Thus $X+y\ne0$ on the affine locus of a genuine nonsingular reference. Conversely one can set $a_0=1$ in the formulas (varying $a_0$ applies a common quadratic twist), and recover $c,a_2,a_1,t$ from (1) and (2). Except at singular or cuspidal specializations this gives a point of the appropriate fine modular twist. In particular the reduction used the whole varying family and did not require all its members to have the two-torsion of $A_1$.

The fixed quartic (1) is birational over $\mathbf Q$ to $B$ by
$$
 U=(W+2)/X^2+3,\qquad V=XU(U-6)/2,\qquad
 X=2V/[U(U-6)],\quad W=(U-3)X^2-2 .
$$
Indeed putting $u=(W+2)/X^2$ yields $(u^2-9)X^2=4(u+9)$ and hence $V^2=(u-3)(u+3)(u+9)=U(U-6)(U+6)$. The smooth projective curves are isomorphic, so the rational points removed only by the birational coordinate denominators are included by extension. Here is a short rational rank certificate. In the standard two-isogeny descent with kernel $(0,0)$, the map on $B$ sends a nonzero $x$-coordinate to its class modulo squares, and sends $(0,0)$ to $-36$. Its image is supported on $-1,2,3$ by the integral Weierstrass equation. It contains the classes of $-1,6,3$ from $(0,0),(6,0),(12,36)$, which generate that eight-element group. The target of the isogeny is $B':y^2=x^3+144x$. Its image under the analogous descent is positive, supported on $2,3$, and the class of $(0,0)$ is trivial. Each of the other three possible classes $d=2,3,6$ would furnish coprime integers $u,v$ with $N^2=d u^4+(144/d)v^4$. For $d=2$ the valuation at two of $2(u^4+36v^4)$ is one when $u$ is odd and three when $u$ is even, since then $v$ is odd. For $d=3$ the valuation at three of $3(u^4+16v^4)$ is one since $u^4+v^4$ is nonzero modulo three; for $d=6$ the same argument applies to $6(u^4+4v^4)$. Thus the second image is trivial. The elementary isogeny-descent rank formula gives $2^{\mathrm{rank}}=8\cdot1/4=2$. The example $(X,W)=(1,7)$ gives $(12,36)$, whose double has nonintegral $x$-coordinate $25/4$, hence is nontorsion by Nagell–Lutz.

## 2. The actual modular function and pole orders

For $H=-c/54$ and $R=t^3/H$, Chen's Appendix, with $c_4=0,c_6=H$, gives
$$
 a_E(t)^3/H^{10}=512R(R^2+14R-32)^3,\qquad
 b_E(t)/H^5=R^4+176R^3+5632R-1024 .
$$
Direct expansion yields $a_E^3-b_E^2=-H^{10}(R^2-40R-32)^4$. Consequently
$$
 J=-884736\,\frac{R(R^2+14R-32)^3}{(R^2-40R-32)^4},
 \qquad R=-\frac{y^3(X^2+2)^2}{4(X+y)},\qquad
 y=\frac{4X+W}{X^2+2}.                                          \tag{3}
$$
These are the promised rational functions. At any finite rational $R=a/b$ in lowest terms and $q\ge5$, put $F=a^2-40ab-32b^2$. If $q\mid F$ then $q\nmid ab$; the difference from $a^2+14ab-32b^2$ is $54ab$, which is a unit at $q$. The converse absence of poles off $F$ follows by homogenizing (3), whose numerator is a nonzero constant times $ab(a^2+14ab-32b^2)^3$. Thus the pole order is exactly $4v_q(F)$ at each such prime; similarly the positive contact $U$ of the original problem consists of the primes at least five where $3\nmid v_qR$. This last description uses only the direct level-four model and does not yet require its eighth-order marking.

To use the eighth-order marking, let $\theta_i$ be the three roots of $x^3+c$ and $w_i=a_0+a_1\theta_i+a_2\theta_i^2$ in the pure cubic étale algebra. Compute the coefficients of $1,\theta_i,\theta_i^2$ directly in Chen's Theorem 1.1 as specialized in §1. They are respectively $a_0^2-2ca_1a_2=t^2$, $2a_0a_1-ca_2^2=-2t/3$, and $2a_0a_2+a_1^2=-2/9$. Thus
$$
        w_i^2=t^2-\frac23\theta_i t-\frac29\theta_i^2.
$$
Multiplying gives
$$
          \left(\prod_i w_i\right)^2
        = t^6-40H t^3-32H^2=H^2(R^2-40R-32).
$$
Indeed in a cubic algebra with $\theta^3=d$ the norm of $A+B\theta+C\theta^2$ is $A^3+B^3d+C^3d^2-3ABCd$. Here $d=-c=54H$, so the sign of the linear coefficient gives the displayed minus forty.

There is also a coordinate-independent check that the Appendix $j$-function in (3) is the one on this Theorem 1.1 parameter. For fixed $c\ne0$ the above three quadratic radicands have six simple, distinct roots. They give precisely the branch locus of Chen's degree-eight forgetful cover (infinity is unramified), hence the six geometric cusps of the underlying level-four line. Their product is the very sextic whose roots are the six poles of the Appendix $j$-function. Any coordinate change between the two level-four lines thus stabilizes this same six-point set. Its geometric stabilizer in $\mathrm{PGL}_2(\mathbf C)$ is the modular deck group $\mathrm{PSL}_2(\mathbf Z/4)\cong S_4$: it is finite by faithful permutation of the six points and contains the deck group. The finite-subgroup classification of $\mathrm{PGL}_2(\mathbf C)$ leaves no strict finite overgroup of $S_4$ (it does not embed in a cyclic or dihedral group and $24$ does not divide $60$). Thus the possible coordinate change fixes $j$ itself, as required. This check uses the literal quadratic equations rather than the sign convention in the cusp-pair sums of Lemma 3.2. The product on the left is rational before squaring: it is the norm of $a_0+a_1\theta+a_2\theta^2$. Consequently $C=(\prod_i w_i)/H$ is a rational function on the family, unchanged under the common scaling in (2), satisfying $C^2=R^2-40R-32$. Neither $C$ nor $s=(R-20+C)/12$ vanishes at a rational point of this conic. The converse formulas are
$$
                     R=20+6(s+3/s),\qquad C=6(s-3/s).
$$
If $s=m/n$ is in lowest terms and $q\ge5$ divides $m^2-3n^2$, then both $m,n$ are $q$-units, $R$ is integral at $q$ and $v_q(C)=v_q(m^2-3n^2)$. At such $q$, $R$ cannot vanish and $R^2+14R-32=54R$ modulo $q$ is nonzero. Thus (3) gives $-v_q(J)=8v_q(m^2-3n^2)$. If $q\mid mn$, then $v_q(R)<0$ and (3) has positive valuation, not a pole. These observations prove the exact pole statement for $q\ge5$. For primitive $m,n$, the two-adic valuation of $m^2-3n^2$ is one if $m,n$ are both odd and zero otherwise; its three-adic valuation is one if $3\mid m$ and zero otherwise. Since $p>37$ divides no fixed factor $8$, the genuine original full product $P_A$ divides every exponent $v_q(m^2-3n^2)$ outside six, giving the stated real quadratic norm power condition. The original theorem has no poles at $2,3$.

For comparison, with only the direct level-four marking and its original $P_A$-level isomorphism, the same argument using (3) yields
$$
                    F=a^2-40ab-32b^2=\pm2^i3^j z^{P_A},
          \quad i\in\{0,2,4,5\},\quad j\in\{0,2,3\}.              \tag{4}
$$
At $3$ use $(a-20b)^2-432b^2$ and coprimality: the two candidate valuations $2v_3(a-20b)$ and $3$ are unequal when $3\nmid b$. At $2$, first take $a$ odd, then $a=2a'$ with $a'$ odd, $a=4a'$ with $a'$ odd, and finally $8\mid a$, giving exactly the listed potential valuations. Outside $6$ the two conjugate factors $a-20b\pm12b\sqrt3$ have coprime ideals, so (4) also yields a descent of the actual factor in the class-number-one real quadratic field, up to finitely many $2,3$-prime factors and a power of its fundamental unit $2+\sqrt3$. The binary norm equation alone need not have bounded exponent.

## 3. Reading the scalar first-difference square class without undetermined local factors

Suppose now the genuine original common marking is at level four and the shallow dyadic depth is two. Normalize its Weil-pairing power to one using the above rational degree-three isogeny when necessary. Over that point of $X_{A_c}(4)$ the eight symplectic lifts to level eight form the fiber of Chen's cover. Its translation group is
$$
 \ker(\mathrm{PSL}_2(\mathbf Z/8)\longrightarrow\mathrm{PSL}_2(\mathbf Z/4))
                   \simeq\mathfrak{sl}_2(\mathbf F_2).
$$
Representatives reducing to the identity modulo four identify this kernel with $1+4Z$ modulo eight, with trace-zero $Z$ modulo two. The lift torsor is the torsor of the actual first-difference cocycle in the common frame: choose one symplectic lift of the original marking on geometric two-power torsion, and compare it with its Galois translate. This is the cocycle $\rho(g)\tau(g)^{-1}=1+4z(g)$ up to the choice of lift and the corresponding residual adjoint action. The invariant linear functional summing the three nilpotent-line coordinates therefore cuts out the true scalar quadratic character used by the next-bit trace test.

In Chen's radical description the same translation group acts by independent sign changes of the three $w_i$. Galois permutes their labels by the actual two-division action on the three $\theta_i$. In the original exceptional case that residual action is the full $S_3$. There is only one nonzero invariant linear functional on the three-point permutation module over $\mathbf F_2$, the sum of its coordinates. Thus the product of the three signs is exactly that scalar functional. The product of the radicals cuts out the square root of $H^2(R^2-40R-32)$, and hence the scalar quadratic character of this marked fiber is precisely the rational square class $F$. If a lift of pairing power five is used instead, each squared radical is multiplied by $D=-27c^2$ and the product changes by the sign field $k$; at every split test prime the conclusion is identical.

Here is a self-contained trace justification for that use of the character. All actual primes $p\mid P_A$ are inert in $M$. Indeed, if such a $p>37$ split in $M$, then after an extension of degree at most six giving good CM reduction, ordinary inertia on $A_c[p]$ would contain an element with eigenvalues $(a,1)$, where $a$ has order greater than two: its image in $\mathbf F_p^\times$ has index at most six. No such split semisimple element belongs to a nonsplit Cartan normalizer. This contradicts the actual comparison with the original exceptional representation. Consequently a split prime $r$ never divides $P_A$.

Work in a common frame for $E[4]\simeq A_c[4]$, chosen symplectic, and write the full two-adic representations as $\rho,\tau$. Thus $\rho(g)\tau(g)^{-1}=I+4Z(g)$ with integral $Z$ and $\operatorname{tr}Z=-4\det Z$. Modulo two let $z=Z\bmod2$ and use the invariant functional $\lambda(z)=a+b+c$ for $z=\left(\begin{smallmatrix}a&b\\c&a\end{smallmatrix}\right)$; its sign character is the square class $F$ just identified.

For split $r\equiv3\pmod4$, $E$ cannot have potentially multiplicative reduction. Such a local module has a primitive invariant line modulo four. Restrict first to a totally ramified extension giving good reduction to $A_c$, and choose a lift of residue Frobenius there; its determinant is still $r$. For the CM module, if its Frobenius modulo two is a nontrivial element of $\mathbf F_4^\times$, it has no such line already modulo two. Otherwise write $\tau(\sigma)=I+2A$. Its determinant $r\equiv3\pmod4$ implies $\operatorname{Tr}_{\mathbf F_4/\mathbf F_2}(\bar A)=1$, so $\bar A$ is not scalar and again there is no primitive invariant line modulo four.

At this $r$ both curves are therefore potentially good. Finite inertia injects into the mod-four representation, because $1+4M_2(\mathbf Z_2)$ is torsion-free. The common mod-four marking identifies their inertia kernels and their tame cyclic inertia groups, whose orders divide six as for $A_c$. A common totally ramified good-reduction extension exists and has residue field $\mathbf F_r$. The character $\lambda$ is unramified: its restriction to odd cubic inertia is zero, and the possible order-two inertia is the same scalar $-I$ on both modules. Choose a lift $\sigma$ of the arithmetic Frobenius in that common extension. The actual $P_A$-level comparisons give congruent good-reduction traces modulo $P_A$. Hasse's bound makes them equal if $4\sqrt r<P_A$.

If $\tau(\sigma)\bmod2$ is a nontrivial cube root of unity, direct multiplication in $M_2(\mathbf F_2)$ gives
$\operatorname{tr}(\rho(\sigma)-\tau(\sigma))/4\equiv\lambda(z(\sigma))\pmod2$.
If it is the identity, the preceding $A$ satisfies trace one in $\mathbf F_4$ and
\[
 \frac{\operatorname{tr}(\rho(\sigma)-\tau(\sigma))}{8}
 =-2\det Z(\sigma)+\operatorname{tr}(Z(\sigma)A)
 \equiv\lambda(z(\sigma))\pmod2.
\]
Both equal traces force $\lambda(z(\sigma))=0$. This argument uses the common good lift also at a positive contact prime in $U$; it does not discard those primes from the test.

At each split $r=3\bmod4$ of $M$, $r\ge5$, with $4\sqrt r<P_A$, the scalar character is therefore one. Equivalently $(F/r)=1$ there. In particular a prime $q=7\bmod24$ dividing the numerator $a$ of the actual reduced $R$ has $F=-32b^2\bmod q$, giving $(F/q)=(-2/q)=-1$. Such a prime must have $q\ge P_A^2/16$. This applies without an upper bound on $U$ or on other primes in $a,b$.

The surviving rank-one parameter and its norm condition allow unbounded support. No absolute bound for the unrestricted original exceptional primes follows from the rank computation.


## Independent audit and the coordinate correction

The root read the complete source at `b3e891855f71f9de1cb1f69033e701d4e1047d9d` and detected the sign of its displayed linear radical term. The corrected note was read at `2147869d320fa2865e777f680b6a5f22085b7312`, blob `eb64f8d053deded15ea0549cbcd0f75e90af0549` (14145 characters). The correction is the minus sign in $-2\theta_i t/3$, computed directly from Theorem 1.1, with the cusp-set check included above. The theorem here uses this corrected expression.

The primary audit read Chen's Theorems 1.1–1.2, the level-four normalization and Corollary 3.4, the full cusp/radical description used here, and the Appendix coefficients in arXiv:1405.6385v3. The rank-one descent, all missing affine and infinite cases of the pairing powers, the exact pole valuations, and the scalar first-difference calculation were checked independently. The root also executed exact integer polynomial arithmetic verifying
\[
512R(R^2+14R-32)^3-(R^4+176R^3+5632R-1024)^2
=-(R^2-40R-32)^4.
\]
The lower-level parameter formula is used as an input computation; it is not counted again as a new genus-zero parametrization. The fixed rank-one curve, its true eighth-order fiber and its exact original pole norm are the additional restrictions. Their unbounded rational-point parameter and support remain to be controlled.
