# A two-point obstruction with every rotation field accounted for

Let $A:y^2=x^3-30x+56$, so that $j(A)=8000$ and $A$ has CM by $\mathcal O_K$ for $K=\mathbf Q(\sqrt{-2})$. There exists a positive-density set of primes $p\equiv23\bmod24$ with the following property. Fix such a $p$, omitting a fixed finite set, and **then** prescribe an arbitrary finite set $S$ of finite places and arbitrary finite accuracies. There exist infinitely many distinct nonintegral, non-CM rational $J$ for which:

* $J$ approximates 8000 to the prescribed accuracies at $S\cup\{p\}$. One may take a rational model of invariant $J$ with good supersingular reduction at $p$, and with $p\nmid J(J-1728)$.
* There are distinct odd primes $q,r,\ell$ outside $S\cup\{p\}$. The complete positive denominator is $q^{2p}r^p\ell^{2p}$. The true local Tate periods at all three places are $p$-th powers. The full local projective mod-$p$ representations there and at $S\cup\{p\}$ are conjugate to those of the **same** $A$. At the approximation places a comparison at any prescribed finite torsion level is also possible.
* The original rational curve of invariant $J$ admits no nonsplit-normalizer containment at **any** prime $>37$, and therefore has full $\mathrm{GL}_2(\mathbf F_{p'})$ image at every $p'>37$ by the established nonsurjective-image classification (Zywina, Proposition 2.1, whose exceptional listed primes are at most 37). At $p$, the ramification and pole congruences reduce the possibilities for its rotation field to $K$. Two rational points on quadratic twists of this very curve have a single nonzero local Tate pairing under the required self-twist for $K$.

The odd prime $r$ can exceed any prescribed bound, even after $q,p,S$ have been chosen. It occurs in the quadratic sign field of the original two-torsion. Its incorporation as an actual negative pole, rather than as a positive contact with 1728, is essential. The constructed curves give an exclusion family, not a general solution of uniformity or a family of exceptional representations. Finite tests refer to the sets stated here. By making the final choice outside a finite set one can also avoid every rational prime-degree isogeny (§6).

## 1. A rational identity and two actual points

For $x\in\mathbf Q^\times$ put

$$
 h=(x^2-2)/(2x),\quad k=(x^2+2)/(2x),\quad
 H=-2h^2-3,\quad F(H)=(2H-3)^2(H+3),\quad U=H^3/F(H).

$$
Thus $k^2=h^2+2$. Put

$$
 T=\frac{108k}{h(4h^2+9)}
 =\frac{108x^2(x^2+2)}{(x^2-2)(x^2+1)(x^2+4)}.

$$
Exclude the finitely many degenerate parameters in rational functions below. For $Z\ne0,-1$ set

$$
 J=1728\frac{U(1+Z)^2-\tfrac14(1-Z)^2}{Z}
   =1728+T^2\frac{(1+Z)^2}{Z}.                                      \tag{1}

$$
Indeed $4H^3-F(H)=27(H-1)$ and $(H-1)/(H+3)=k^2/h^2$. In this construction

$$
 Z=-(Cr)^p q^{2p-2}\ell^{2p},\qquad C=2^3\cdot(\text{odd square}).
                                                                    \tag{2}

$$
In particular $[J-1728]_2=[-2r]_2$ globally.

Write $b=(6912/J-4)/27,\ f(u)=u^3+bu+b^2,\ g=b^3/2$. On $E:g y^2=f(u)$ and $B:-2g y^2=f(u)$ respectively one has

$$
 R=(-bH,\ h(4h^2+9)(1-Z)/(1+Z)),\qquad Q=(-b,1).                   \tag{3}

$$
For the second identity $f(-b)=-b^3$; the first follows on writing $(1-H)/b=H^3-F(H)(1-Z)^2/(4(1+Z)^2)$ from (1). Both curves have projective representation that of $E_0:y^2=f(u)$, of invariant $J$.

## 2. The order of the local choices

For real $x>\sqrt2$, $T(x)$ takes every positive value, since it tends to infinity as $x\downarrow\sqrt2$ and to zero as $x\to+\infty$. Its logarithmic derivative is strictly negative there: writing $h>0$ gives $k/h=\sqrt{1+2/h^2}$ decreasing and $4h^2+9$ increasing, with $h$ increasing in $x$. Choose the positive real root $x_*$ of

$$
             T(x_*)^2(1+72)^2/72=6272=8000-1728.

$$
It is simple and algebraic. For $p$ take the Frobenius conjugacy class of complex conjugation in the normal closure of $\mathbf Q(x_*,\mu_{24})$. Chebotarev gives positive density. At a place with this precise Frobenius, the real $x_*$ lies in $\mathbf Q_p$, since the local extension is unramified and Frobenius fixes it. Omit primes at which the equation is not simple and finite at the chosen root, and $p\le 37$. Then $p\equiv-1\bmod24$. Hensel's lemma permits any $Z\equiv72\bmod p$ in place of 72, with a nearby $x_p$ giving $J=8000$ over $\mathbf Q_p$.

Let $S_1=(S\cup\{2,3,7\})\setminus\{p\}$. Start $C_0=8\prod_{v\in S_1,\ v\text{ odd}}v^{2e_v}$, with $e_3=e_7=1$ and $e_v=2$ otherwise. Adjoin one new odd prime $v_*\notin S_1\cup\{p\}$ and use $C=C_0v_*^4\equiv72\bmod p$. Indeed $C_0/72$ is a rational square, and for $p\equiv7\bmod8$ the squares and fourth powers in $\mathbf F_p^\times$ agree. A nonzero progression for $v_*$ suffices by Dirichlet. Include $v_*$ in $S_1$ with $e_{v_*}=2$.

Choose $q\notin S_1\cup\{p\}$ arbitrarily large with $q\equiv5\bmod8,\ q\equiv-1\bmod p^j$, $j$ as large as needed. We impose one further Frobenius condition. For

$$
     w=\frac{2\sqrt2-3}{2\sqrt2+3}=-(1+\sqrt2)^{-4}

$$
require its reduction in $\mathbf F_{q^2}^\times$ to be a non-$p$-th power. The unit $1+\sqrt2$ is fundamental in $\mathbf Q(\sqrt2)$ (or bound both coefficients of a positive unit between 1 and $1+\sqrt2$ using its other embedding). Thus $w$ is not a $p$-th power there or after adjoining $\mu_p$, by the norm in the prime-to-$p$ extension. In the normal closure, already obtained by adjoining $w^{1/p}$ to $\mathbf Q(\sqrt2,\mu_p)$, the translation group has order $p$ and conjugation character $\omega_p\chi_2$. This character is nontrivial on the full group, so that its commutators generate all translations and the maximal abelian subfield is precisely $\mathbf Q(\sqrt2,\mu_p)$. The chosen congruences restrict to an involution acting trivially on translations. Its lifts give all squares in the translation group, since two lifts differing by $t$ have squares differing by $2t$. Chebotarev after imposing the congruences therefore gives $q$ with nontrivial Frobenius square. This proves the claim about $w$.

We next choose local open conditions for $x$ before sieving. At $p$ use the simple solution with $Z=C^p q^{2p-2}$, which reduces to 72, and prescribe $x$ near it. Subsequently $r$ will be near $-1$ and $\ell$ near 1 at $p$.

At odd $v\in S_1$ take

$$
                 v(x)=\big(p e_v+v(56)-v(27)\big)/2.

$$
This is a positive integer, including $v=3,7$. Since $T(x)/(-27x^2)\to1$ as $x\to0$, and in fact this quotient is $1\bmod v$ for all these positive valuations, $v(T)=v(27)+2v(x)$. Put $Z_v/(1+Z_v)^2=T^2/6272$, using the small root. The map on the left is a local parameter with integral inverse series at zero, valid also at 2. Here $v(Z_v)=2pe_v=pv(C)$. We need

$$
                        D_v=\frac{Z_v}{-C^p q^{2p-2}}

$$
to be a $p$-th power in the local unit group; then $\ell$ can later be chosen close to 1. The residue of $D_v$ is a fixed nonzero constant times the **fourth power** of the leading unit of $x$: reduction of $Z_v/(T^2/6272)$ is 1. On the quotient of residue units by $p$-th powers, fourth powering is an automorphism. Choose the leading unit accordingly. Principal units are $p$-divisible at $v\ne p$. This argument includes arbitrarily large test primes $v\equiv1\bmod p$; the order of the quantifiers has not been reversed.

At 2 take $v_2(x)=(3p+7)/4$. Then $v_2(h)=-v_2(x)$, $k/h$ is a unit, and $v_2(4h^2+9)=2-2v_2(x)$. In particular $v_2(T)=2v_2(x)$. The same small root has $v_2(Z_2)=4v_2(x)-7=3p$. Its squareclass is that of 6272, namely 2. Thus $D_2$ is a unit of squareclass $-1$, using $[C]_2=2$ in $\mathbf Q^\times/\mathbf Q^{\times2}$. Odd powering is bijective on the dyadic units, so the unique $p$-th root of $D_2$ is $7\bmod8$. All tests for $x$ above are open, and for the eventual $x$ within them these $Z_v$ and roots of $D_v$ can be taken anew. We use their neighborhoods only after $x$ has been fixed.

At $q$ require $v_q(x^2+1)=1$; this is possible since $q\equiv5\bmod8$, with $x,x^2-2,x^2+2,x^2+4$ units. Then $h,k$ are units, $v_q(4h^2+9)=1$ and $v_q(T)=-1$.

## 3. Sieving all the other potential denominator primes

Write $x=a/b_1$ in lowest terms, and define the fixed binary form

$$
  P(X,Y)=(X^2-2Y^2)(X^2+Y^2)(X^2+4Y^2).

$$
The formula for $T$ has homogeneous numerator $108a^2(a^2+2b_1^2)b_1^2$ and denominator $P(a,b_1)$. Its three factors are distinct irreducible quadratics. We use [A. Shute, *Polynomials represented by norm forms via the beta sieve*, J. Inst. Math. Jussieu, Theorem 2.1 and (2.4)–(2.8)](https://doi.org/10.1017/S1474748025000076). That theorem supplies an integer pair in a dilate of a fixed real region in prescribed congruence classes at a finite set of primes containing a set depending only on $P$, avoiding all prime divisors of $P(a,b_1)$ in a disjoint sieving set of density $\alpha$ and mean projective-root count $\theta$, provided $\alpha\theta\le0.39$ and the prime counts for the three factors have the errors in (2.4),(2.5).

Enlarge the congruence set to include $S_1,p,q$ and Shute's fixed set. At each of its remaining primes $v$ impose $(a,b_1)\equiv(1,0)\bmod v$, so that $P$ is a unit. At the previously specified places use sufficiently small neighborhoods of the chosen $x_v$, in coordinates with $b_1$ a unit (the chosen $x_p$ is integral after excluding a fixed finite set of coefficient primes). Include the $q^2$ condition. At $p$ we can avoid the vanishing of the numerator or denominator of $T$ modulo $p$. Now sieve by the primes $v\equiv1\bmod p$ outside this finite set. For fixed $p$ the density is $1/(p-1)$; each factor has mean root count 1 in this progression since its quadratic splitting field $\mathbf Q(\sqrt2)$ or $\mathbf Q(i)$ is disjoint from $\mathbf Q(\mu_p)$. For example the prime number theorem in the finitely many reduced residue classes modulo $8p$ gives exactly the relative errors $O_{A,p}((\log X)^{-A})$ for every $A$. Thus $\alpha\theta=3/(p-1)<0.39$. No primality assertion about a quartic value is involved. Choose a pair from the theorem, taking an ordinary open real box with $a/b_1>\sqrt2$ and finite, away from the finitely many degeneracies. Removing any common factor preserves $x$, creates no denominator support, and the congruence primes have unit gcd. From now on $T,h,k,H$ are fixed. Every prime $v\notin S_1\cup\{p,q\}$ in the denominator of $T$ has $v\not\equiv1\bmod p$.

Choose $r$ by Dirichlet: at $S_1$ approximate one $p$-th root of $D_v$ for the actual $x$, and at $p$ approximate $-1$ to the required precision. At other denominator primes of $T$ prescribe $r$ sufficiently close to $C^{-1}$; omit the finite supports of $h,k,T,4h^2+9$, including their numerators, and $p,q,S_1$. These are consistent unit progressions; notably $r\equiv7\bmod8$. No upper bound on $r$ is imposed.

Finally choose $\ell$ close to 1 at $S_1\cup\{p\}$ and outside all of the preceding exceptional finite supports. At every denominator prime $v$ of $T$ outside $S_1,p,q$ arrange $Z$ arbitrarily close to $-1$. In detail, since $v\ne2,p$ and $p\nmid v-1$, powering by $p$ is bijective on the units. For the square condition needed to solve $(Cr)^p q^{2p-2}\ell^{2p}=1$ locally, the preceding choice made $Cr$ a local square at every such $v$. This is allowed because $v\nmid C$. Then a unit progression for $\ell$ supplies the cancellation to arbitrary depth. Equivalently these two successive congruences just make $T^2(1+Z)^2/Z$ integral. The freely chosen prime $\ell$ must also split completely in

$$
  \mathbf Q(A[p])\,\mathbf Q\big(\mu_p,(qT)^{1/p}\big).                 \tag{2a}

$$
This is compatible with all of its progressions. Here are the intersection details. For $p\equiv7\bmod8$, the good supersingular inertia of $A$ contains the full nonsplit Cartan: the two tame characters are the fundamental characters of level two, and wild inertia fixes this irreducible representation trivially. CM contains the global image in its normalizer, and complex conjugation adds a reflection. Thus the image is the full normalizer with commutator the norm-one group; its maximal abelian subfield is $K\mathbf Q(\mu_p)$, as is also seen from the independent determinant and quadratic characters and the abelianization of order $2(p-1)$. The second extension in (2a) over $\mathbf Q(\mu_p)$ has degree 1 or $p$, whereas the first has prime-to-$p$ degree. Their intersection is $\mathbf Q(\mu_p)$. The compositum has the same maximal abelian subfield as the first: in the nontrivial case conjugation by an automorphism with nontrivial cyclotomic character generates the entire translation kernel by commutators. Thus the progression automorphism on its cyclotomic modulus agrees with the identity on the intersection: $\ell\equiv1\bmod p$ and $\ell\equiv1\bmod8$. Chebotarev gives infinitely many choices, with any prescribed extra finite exclusions. This argument also works when the progression modulus is divisible by a high power of $p$.

## 4. Exact local comparisons and all denominator places

At every place of $S_1\cup\{p\}$, the open conditions give $J$ arbitrarily close to 8000. For clarity, near this invariant the rational model $E_0:y^2=u^3+bu+b^2$ is a smooth family in characteristic zero. For any fixed torsion level its finite étale torsion schemes have locally constant Galois action in the given local topology, also at the coefficient prime (Hensel/Krasner on the finite étale generic fibre). At the central invariant this model is a quadratic twist of $A$, since $8000\ne0,1728$. Thus the projective actions agree. A single rational twist with the requisite local squareclass at $p$ has good supersingular reduction there, by closeness of integral equations to a good model of $A$. In particular the constructed invariant is an own-prime unit away from 1728. This reasoning does not use an unproved assertion about all lifts in a supersingular residue disk.

At $q$ the valuation of $J-1728$ is $-2-(2p-2)=-2p$. At $r,\ell$ the constant $T$ is a unit, giving valuations $-p,-2p$. All three are negative for $J$ too. Every other place outside $S_1\cup\{p\}$ has $Z$ a unit; the only possible denominator primes of $T$ there have been canceled to sufficient precision. At the comparison places $J$ is integral. This proves the exact denominator assertion, including 2 and 3; different positive and negative contacts in the two-division discriminant have not been interchanged.

At a pole $v$, the rational Tate period is $J^{-1}+O(J^{-2})$ via the inverse integral $j$-expansion, independently of the quadratic twist used for multiplicative reduction. Both $q,r\equiv-1\bmod p$, so all units are $p$-divisible and the period is indeed a local $p$-th power. At $\ell$ the class of the unit in $J^{-1}/\ell^{2p}$ modulo $p$-th powers is that of $-(qT)^{-2}$, since $Cr$ is raised to the $p$-th power and $q^{2p-2}\equiv q^{-2}$ in this quotient. It vanishes by (2a) and Hensel. The corresponding projective representations are unramified, with projective Frobenius a split involution at $q,r$, and the identity at $\ell$. These are the same projective local representations as for $A$: both $q,r$ are inert in $K$, with CM trace zero and determinant $-1\bmod p$, and $\ell$ splits in $\mathbf Q(A[p])$. Nonintegrality of $J$ excludes CM.

## 5. Ruling out the remaining global representation

Suppose that the representation is contained in a nonsplit Cartan normalizer at some $p'>37$. At a negative pole the inertia of a Tate curve, up to quadratic twisting, would contain a nontrivial unipotent unless $p'$ divides its depth. The pole $r$ of depth $p$ forces $p'=p$. Use [D. Zywina, *On the surjectivity of mod $\ell$ representations associated to elliptic curves*, §1.1 and Lemmas 2.2, 2.3(i)](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf). The rotation character is unramified at $p$, and may ramify at an odd prime only when its valuation of $J-1728$ is **positive and odd**. At 2 the possible valuations of $J$ permitting ramification are $3,6,9$. Here the only odd prime with odd valuation of $J-1728$ is $r$, and that valuation is $-p$. Thus the imaginary rotation field has no odd ramification, leaving $\mathbf Q(i)$ and $K$. It is imaginary since complex conjugation is a nonscalar split involution. At $q\equiv-1\bmod p$, the Tate Frobenius has two distinct rational eigenvalues and hence has negative rotation sign. Since $q\equiv5\bmod8$ splits in $\mathbf Q(i)$, only $K$ remains. At 2 our positive contact has $v_2(J)=6$, compatible with this ramification.

We apply the [rational-point component criterion](R2119-a-rational-point-on-the-companion-and-the-component-group-at-a-selected-inert-pole.md) for the actual $-2$ self-twist. Here is the local computation in the chosen coordinates. Write $X=-u/b$; the two equations become

$$
       B:\ y^2=X^3+(X-1)/b,\qquad E:\ y^2=-2(X^3+(X-1)/b).

$$
At all three poles $b\equiv-4/27$, and the reduced cubic on $B$ is $(X-3/2)^2(X+3)$. At $q$ the slopes on $B$ require $\sqrt2$, while those on $E$ are $\pm3\sqrt{-1}$. Hence $B$ is nonsplit multiplicative and $E$ split multiplicative. The point $Q=(1,1)$ is smooth and its identity-torus coordinate, up to inversion, is $w$ in §2, by taking the ratio of $y\pm(3/\sqrt2)(X-3/2)$. It is not a $p$-th power even over $\mathbf F_{q^2}$. Its local Kummer class is therefore nonzero and unramified (the nonsplit component group has order at most 2).

At $R$, $v_q(X-3/2)=1$. To see the component without a possible cancellation at the node, lift the double critical point to the root $\rho$ of $3\rho^2+1/b=0$ near $3/2$; $v_q(\rho-3/2)\ge2p$. For $f_0(X)=X^3+(X-1)/b$ the two branch parameters are $y\pm(X-\rho)\sqrt{-2(3\rho+X-\rho)}$, whose square root is a unit since $-9$ is a square modulo $q$. Their difference has valuation 1, both are in the maximal ideal and their product is $-2f_0(\rho)$ of valuation $2p$: equivalently the discriminant of $f_0$ has valuation $2p$ and its other critical value is a unit. The split multiplicative node $uv=\text{unit}\cdot q^{2p}$ therefore gives component index $1$ or $2p-1$. At both $r,\ell$, $H$ is finite and differs from $3/2$ modulo the prime by the finite exclusions, so both $R$ and $Q$ are smooth. Their Kummer classes are unramified there.

Indeed if the self-twist exists, it identifies $E[p]$ with $B[p]$. Transport $\kappa_B(Q)$ by its inverse. At the inert true pole $q$, it generates the unramified line of the split Tate module $\mu_p\oplus\mathbf Z/p$, while $\kappa_E(R)$ has a uniformizer coordinate of index $\pm1$. Their local Tate pairing is nonzero. At $r,\ell$ two unramified classes pair to zero. At all nonpoles, including $p$, the full-level original self-twist comparison identifies the local finite Kummer conditions; they are isotropic. These are exactly the local hypotheses of the component criterion, which requires actual points and the original rotation field and does not assume any rank. Reciprocity contradicts the single nonzero local invariant.

The construction consequently gives all-field exclusion without asserting that a finite list of good comparative Frobenius elements determines an unknown quadratic character. The possible ramification is first exhausted using (1),(2) and the *sign* of the valuation at $r$. Fixed two-division-sign integrality statements such as R1923/R1947 do not give this denominator obstruction uniformly by inserting a fixed discriminant: the two sign characters here have conductors growing with $r$, which can be arbitrarily large compared with $p$. Here $K\not\subset\mathbf Q(\sqrt{-2r},i)$, so R2090's eligible-field estimate must indeed be imposed; its right-hand side also grows with $r$. No particular curve is claimed to pass every necessary test ever stated outside the prescribed places.

## 6. Avoiding the rational prime-isogeny locus

For fixed $p,S,x,q,r$, (1) is a degree-two map of the $Z$-line, branched at $1728$ and $1728+4T^2$. The latter is finite and different from $0,1728$. Pull this double cover back to $X_0(s)$, $s$ any rational prime, and normalize. All $s+1$ points above the second branch value are simple branch points as $X_0(s)\to X(1)$ is unramified there. This proves geometric connectedness and gives genus at least one: for $s=2$ the total even number of branch points is at least four, and for every $s\ge3$ there are already at least four. Above a width-one cusp, $Z$ has a simple zero at one of the two lifts since the double cover is split geometrically and unramified above infinity there. Adjoining the parameter $\ell$ with $\ell^{2p}=Z/[-(Cr)^p q^{2p-2}]$ is consequently a geometrically connected cover, and it ramifies at this zero. Riemann–Hurwitz gives genus at least two. Faltings' theorem now leaves only finitely many rational $\ell$ giving a rational $s$-isogeny. Only finitely many $s$ occur by Mazur's prime-isogeny theorem. Removing this finite set leaves infinitely many of the Chebotarev primes above and infinitely many distinct $J$, since (1) is nonconstant in $\ell$.
