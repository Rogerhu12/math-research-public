# Rational index classes excluded by the multiplication fibres of the four original Mordell curves

Let $d=19,43,67,163$, $M:y^2=x^3+(3d)^3$, and let $G$ be the corresponding rational generator in [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md). Use an actual [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) prime-index instance at $p>37$: in particular $p$ is inert in $\mathbf Q(\sqrt{-d})$, and $r$ obeys the original signed denominator condition $D_r=1\bmod p$. Put $B_m^2=\mathrm{den}(x([m]G)),\ D_m=B_m(B_m/d)$ for signed nonzero indices prime to six, with $B_{-m}=B_m$. Let $j>1,\ v\ne0,\ (v,6)=1,\ (j,6dv)=1$. The following bound holds with an effective constant depending only on $d$:

$$
     \log p\ \le C_d\,j^2(j^2+v^2).                                           \tag{1}

$$
Its hypotheses at the coefficient prime are

$$
         [jr]\bar G=\pm[v]\bar G,\qquad  D_{jr}\equiv D_v\bmod p.              \tag{2}

$$
In particular (1) applies to the following complete progressions of prime indices, with no bound on $r/p$.

* At an ordinary or supersingular prime with $t=\operatorname{ord}(\bar G)\ge3$, it applies when $jr\equiv\pm v\bmod (p-1)\operatorname{lcm}(t,6)$.
* At $p\equiv5\bmod6$ it applies when $jr\equiv \pm e v\bmod p^2-1$, where $e=1+(p+1)u$ and $u$ is independently $0$ or $-1$ at every exact prime power dividing $p-1$. This includes all four choices $jr\equiv\pm v,\pm pv$.

The progression hypotheses give (2) by the [signed denominator period](R2119-complete-residue-classes-of-original-mordell-indices-without-a-ratio-bound.md) and [multiplier formulas](R2119-all-independent-reflections-of-the-original-mordell-index-at-the-coefficient-prime.md). Indeed $e\equiv1\bmod p+1,\ t\mid p+1$; the choice $u=-1$ gives $-p$. For fixed $j,v$, all possible coefficient primes divide an explicitly computable nonzero integer apart from the primes of $6djB_v$, which are themselves fixed. The cost in (1) is uniform even when the auxiliary numerator and denominator vary. It has no exception for an integral multiple $[v]G$. For example $j=5,v=1$ excludes actual $5r\equiv\pm1,\pm p\bmod p^2-1$ at all sufficiently large supersingular $p$. For $p\equiv\pm2\bmod5$ these are invertible index classes; $r$ itself can be arbitrarily far from the four classes belonging to a small fixed integral index. The statement concerns the actual reconstruction, not all primes in those progressions. An exact all-$p>37$ version for $d=19$ appears below.

## 1. Transitivity over the full torsion field

Write $H=\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q(M[j]))$. For every $\ell\mid j$, $M$ has good reduction at $\ell$, and the Galois module $M[\ell]$ over $\mathbf Q$ is irreducible. Moreover $\operatorname{Gal}(\mathbf Q(M[j])/\mathbf Q)$ contains an element acting by $-I$ on the full $\ell$-primary component and trivially on all other components. Here are the local details. The action at any place over $\ell$ of $K_0=\mathbf Q(\sqrt{-3})$ commutes with $\mathcal O_{K_0}$; the other primary components are unramified there by good reduction. If $\ell$ is inert, $M$ has good supersingular reduction over the unramified local field. All its nonzero $\ell$-torsion formal parameters have valuation $1/(\ell^2-1)$, in the normalization $v(\ell)=1$: in $[\ell](T)/T$ the constant term is $\ell$, all coefficients before degree $\ell^2-1$ are divisible by $\ell$, and that coefficient is a unit. Thus inertia acts transitively on the nonzero vectors. Its action over $K_0$ is contained in $(\mathcal O_{K_0}/\ell)^\times$, so its residual image is the entire nonsplit Cartan. Lift its $-I$; its square has $\ell$-power order on the full finite $\ell$-component, and raising to a sufficiently large odd $\ell$-power gives an involution. An involution reducing to $-I$ is exactly $-I$, since its difference from $I$ is invertible. If $\ell$ splits, the two idempotents split the Tate module. At one of the two places over $\ell$ one factor is étale unramified, and the formal rank-one factor carries the full cyclotomic character on inertia by the Weil pairing. The conjugate place interchanges the factors. Consequently these two inertia groups supply both diagonal unit factors independently on the full finite $\ell$-component. Their product contains the stated sign. No line is stable under both residual factors and complex conjugation. This proves the two assertions in both cases. Supersingularity at an inert prime and ordinarity at a split prime here also follow immediately from the complex multiplication criterion for this $j=0$ curve.

The sign is central in the full finite torsion image. Its action on $M[\ell]$ is scalar $-1$, so $H^1(\operatorname{Gal}(\mathbf Q(M[j])/\mathbf Q),M[\ell])=0$: for a cocycle $b$ and the central element $z$, comparing $b(zg)$ and $b(gz)$ makes $2b$ a coboundary. The rational Kummer class of $[v]G$ modulo $\ell$ is nonzero since $G$ generates the free rational quotient and $\ell\nmid v$. Inflation–restriction shows that this same class is nonzero on $H$. There its translation image is a nonzero Galois-stable subgroup of $M[\ell]$, hence the entire space.

Now fix a point $Q$ with $[j]Q=[v]G$. The image $A$ of $\sigma\mapsto\sigma Q-Q$ for $\sigma\in H$ is an additive subgroup of $M[j]$. Multiplication by $j/\ell$ gives precisely the preceding Kummer class on $H$, because $[j/\ell]Q$ is an $\ell$-division point of $[v]G$. Its image is all $M[\ell]$ for each $\ell\mid j$. Thus each primary projection of $A$ surjects modulo $\ell$ and is the entire primary component by iteration over its exponent. A subgroup with full projections onto components of coprime orders is the full product. All $j^2$ division points are therefore conjugate already over $\mathbf Q(M[j])$, and $[\mathbf Q(Q):\mathbf Q]=j^2$. This argument proves the required Kummer assertion over the full torsion field without assuming free-group saturation survives arbitrary base change.

## 2. A nonzero norm and its height

Set

$$
 C_m=(3d)^{(m^2-1)/2}2^{(m^2-1)/3}3^{(m^2-1)/4},\qquad
 f_j(P)=(-1)^{(j-1)/2}\psi_j^M(P)/C_j .

$$
The preceding signed calculation from the bad models in [R1553 §1](R1553-original-adjacent-denominator-ratio-and-two-CM-projective-Frobenius-readouts.md) gives $f_j(G)=D_j$. The division-polynomial composition formula, $C_{jm}=C_j C_m^{j^2}$ and the corresponding sign identity give the exact rational equality

$$
                         D_{jm}=f_j([m]G)\,D_m^{j^2}                           \tag{3}

$$
for every signed $m\ne0$ prime to six. The poles of $f_j$ consist only of the origin, with order $j^2-1$. In particular $f_j(Q)-D_v\ne0$. Otherwise the same equality would hold at all the $j^2$ conjugate division points of $[v]G$, which exceeds the degree of the nonconstant function $f_j$. Oddness of $j$ makes $f_j$ even as a function of the point.

If $p\mid j$ then (1) is immediate, and if $p\mid B_v$ then $\log p\le\log B_v\le v^2\widehat h(G)+O_d(1)$. Otherwise $[v]\bar G$ is finite and multiplication by $j$ is étale on the elliptic curve with good reduction at $p$. By (2), one of the $j$-division points specializes to $[r]\bar G$ or its negative at a place over $p$, by finite étale lifting of the rational target section. It is finite there; $p\nmid C_j$. Equations (2), (3) and $D_r=1\bmod p$ imply a positive valuation for $f_j(Q)-D_v$ at this place. Equivalently $p$ divides the norm of the numerator *ideal* of this nonzero algebraic number. This version allows other places over $p$ without using cancellation in a rational norm. In fact all division points have finite reduction here, so no denominator at $p$ is present.

For explicit uniformity, write $P_m=\psi_m$ for odd $m$ and $P_m=\psi_m/(2y)$ for even $m$, as integer polynomials in $x$ on $M$. The logarithm $b_m$ of the sum of the absolute values of their coefficients is $O_d(m^2)$. In the odd recursion it is bounded by a fixed constant plus the larger of $b_{n+2}+3b_n,\ b_{n-1}+3b_{n+1}$ when $m=2n+1$; replacing the even factors by $P$ costs at most the squared coefficient norm of $4(x^3+(3d)^3)$. In the even recursion it is at most a fixed constant plus $b_n+\max(b_{n+2}+2b_{n-1},\,b_{n-2}+2b_{n+1})$ for $m=2n$. Induct with $b_m\le K_d(m^2-3)$ for $m\ge2$, checking $m=2,\ldots,9$ first. For the odd recursion the raw square sum is $m^2+3$, and for the even one $m^2+6$; the four subtractions of $3$ absorb the fixed costs after increasing $K_d$.

The fixed-curve height comparison $|h(x(Q))-2\widehat h(Q)|\le C'_d$ and $\widehat h(Q)=v^2\widehat h(G)/j^2$ consequently yield

$$
 h(f_j(Q))\le (j^2-1)h(x(Q))/2+O_d(j^2)\le v^2\widehat h(G)+O_d(j^2).

$$
Also $h(D_v)=\log B_v\le v^2\widehat h(G)+O_d(1)$. A nonzero numerator ideal at $p$ contributes at least $\log p/[\mathbf Q(Q):\mathbf Q]$ to the absolute height of the reciprocal of $f_j(Q)-D_v$. Combining these estimates proves (1). All the constants are effective from the four fixed equations and their rational generators, and the finitely many initial division polynomials.

## 3. An exact certificate with denominator five and numerator one

For $j=5,v=1$, put $a=x(G)/(3d)$, respectively $8,80,440,53360$. Scale to $y^2=x^3+1$, write $w=x^3,\ H=w^2+20w-8,\ C=2^8 3^6$, and set

$$
 F(w)=5w^4+380w^3-240w^2-1600w-256-C,\qquad
 T(w)=C^2-24(w+4)(w+1)H(C-4H^2).

$$
The equality $f_5(Q)=1\bmod p$ gives $F(w)=0$. Indeed $\psi_5=32(w+1)^2H-27w(w+4)^3$. The numerator of $x([5]Q)$ is $x\psi_5^2-\psi_4\psi_6$. Here $\psi_4=4yH,\ \psi_6=6x(w+4)y(\psi_5-4H^2)$; thus the abscissa relation gives $xT(w)=a C^2$. In particular $p$ divides

$$
              \operatorname{Res}_w\big(F(w),\ wT(w)^3-a^3 C^6\big).

$$
These are structural calculations on fixed division fibres. Removing the common factor $2^{201}3^{151}5^{25}$, their absolute values are respectively

$$
\begin{array}{c|r}
  a & \text{remaining factor}\\ \hline
8&16873322244449302008629\\
80&17141924529051307782691023569141\\
440&78946077293651091138597323286384809141\\
53360&447918868694497632433451778821842499888457896919604049141 .
\end{array}

$$
For direct reproduction, the following exact integer operations use the polynomials just displayed.
~~~python
from sympy import symbols, resultant
w = symbols("w")
C = 2**8 * 3**6
H = w**2 + 20*w - 8
F = 5*w**4 + 380*w**3 - 240*w**2 - 1600*w - 256 - C
T = C**2 - 24*(w+4)*(w+1)*H*(C-4*H**2)
for a in (8, 80, 440, 53360):
    R = abs(resultant(F, w*T**3 - a**3 * C**6, w))
    factor = 2**201 * 3**151 * 5**25
    assert R % factor == 0
    print(R // factor)
~~~
For $d=19$ the remaining factor is $7\cdot229\cdot379849189\cdot27711234587$. These four numbers are prime (ordinary trial division through the integer square root suffices), and each is a quadratic residue modulo $19$. Reciprocity gives $(-19/p)=(p/19)$. This excludes all four factors from the actual inert coefficient prime, and $p>37$ excludes the discarded $2,3,5$. Consequently the specified denominator-five, numerator-one progression for $d=19$ is empty for **every** actual $p>37$, with its original signed condition. The argument addresses the full periodic classes and does not assert an exceptional curve exists in any comparison progression.

## Certificate verification

The four displayed resultants were independently recomputed with the integer Sylvester matrices of size 29 and fraction-free Bareiss elimination, checking each division for exactness. The four quotients agree with the table. For the $d=19$ factorization, their product was checked exactly, every factor was tested by division through its integer square root, and each ninth power modulo 19 equals 1. These fixed multiplication-fibre calculations do not enumerate the original coefficient primes or putative curves.
