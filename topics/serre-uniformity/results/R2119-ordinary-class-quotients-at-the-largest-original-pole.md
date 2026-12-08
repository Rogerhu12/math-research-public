
# R2119 — Ordinary class quotients from the original discriminant point and its largest pole

Let $E/\mathbf Q$ be non-CM with invariants $c_4,c_6,\Delta$ and nonintegral $J=c_4^3/\Delta$. Put $M=\mathbf Q(\zeta_3)$, $B_a:y^2=x^3+a$. The point in [R2119](../results/R2119-the-original-discriminant-curve-in-a-prime-determined-cubic-field.md) uses $c_4^3-c_6^2=1728\Delta$. The estimates below concern its ordinary unramified class quotients, with no root-number restriction, no lower bound on the archimedean height and arbitrary original Cartan quadratic field.

## 1. An unramified quotient at each actual denominator prime

Retain $R=(c_4,c_6)$ on $C=B_{-1728\Delta}$, and let $m$ be its positive content in $C(\mathbf Q)/C(\mathbf Q)_{\rm tors}$ (the index in its saturated rank-one subgroup). For an original exceptional $p>37$ let $q$ be any prime with $d=-v_q(J)>0$. Original Tate inertia and the nonsplit Cartan comparison give $p\mid d$ and $q\equiv\pm1\bmod p$. In particular $q\ge 2p-1$. There is no denominator-size threshold. For
$$
 n=\left\lfloor{d-1\over 6}\right\rfloor,\qquad
 k=v_q(m),\qquad e=\max(n-k,0),\qquad L_j=M(C[q^j])\quad (j\ge1)
$$
the ordinary ideal class group has the following two quotients:
$$
 \begin{array}{ll}
 \mathrm {Cl}(L_n)\twoheadrightarrow(\mathbf Z/q^e)^2
      &\text{with all primes above $q$ split in the class extension},\\
 \mathrm {Cl}(L_j)\twoheadrightarrow C[q^j]\simeq(\mathbf Z/q^j)^2
      &\text{for every }1\le j\le e.
 \end{array}                                                            \tag{2}
$$
The degree of the division level in the second assertion is governed by its own index $j$. It can be $1$ even when $n$ is arbitrarily large. As Galois modules the quotients carry the usual action on the indicated torsion. The two assertions have different local splitting conditions.

**The marked local division.** Put $u=-1728\Delta$ and $K_0=\mathbf Q_q(\zeta_6,\sqrt[6]u)$. Its degree divides $12$, and its ramification index divides $6$. On the good curve $B_1$ the scaled point has $x'=c_4/u^{1/3}$, so $(x')^3=-J/1728$. Its formal parameter $z=-x'/y'$ has $v_q(z)=d/6$. For $v_q(z)>1/(q-1)$ the formal logarithm and exponential identify the elliptic formal group and the additive ball, preserving valuations. This follows, for a smooth one-dimensional integral formal group, by integrating its invariant differential with unit constant coefficient and inverting on that ball. Since $d/6-n\ge1/6>1/(q-1)$, division of $\log R$ by $q^n$ yields a point whose $q^n$-multiple is $R$ over $K_0$. Taking its trace to $\mathbf Q_q$ and using that $[K_0:\mathbf Q_q]$ is prime to $q$ gives
$$
 R\in q^n C(\mathbf Q_q).                                               \tag{3}
$$
The nonzero formal logarithm also proves $R$ is nontorsion.

**The residual representation and inflation.** All CM endomorphisms of $C$ are defined over $M$. Thus $\mathrm {Gal}(L_j/M)$ embeds in $(\mathcal O_M/q^j)^\times$ and is abelian. Its action on $C[q]$ contains an element $s$ with $s-1$ invertible; the action of $\mathrm {Gal}(L_j/\mathbf Q)$ is irreducible over $\mathbf F_q$. Here are details that allow $q$ to divide $u$. For $B_1$ and an inert $q$, the good supersingular formal group with $\mathcal O_{M_q}$ multiplication is a height-one formal $\mathcal O_{M_q}$-module. The mod-$q$ inertia on its $q$-division points is $\mathbf F_{q^2}^\times$ (Lubin–Tate, or the level-two fundamental characters for good supersingular reduction over the unramified quadratic field). Restriction to $M_q(\sqrt[6]u)$ has index at most six; there $C$ and $B_1$ are isomorphic. The surviving subgroup has order at least $(q^2-1)/6>q-1$, and contains a nonscalar, irreducible over $\mathbf F_q$, with no eigenvalue $1$. For split $q$ the good ordinary CM decomposition of $B_1$ has one cyclotomic inertial line and one unramified line; the roles switch at the conjugate prime. After the degree-at-most-six twist extension of each completion, $\mathrm {Gal}(L_j/M)$ therefore still contains, modulo $q$, elements $(a,1)$ and $(1,b)$ with $a,b\ne1$. Take their product for $s$. The two eigenspaces are exchanged by complex conjugation and there is no proper nonzero $\mathbf F_q$-invariant subspace under the full rational Galois group. This proves both claims without an assumption about good reduction of $C$ over $\mathbf Q_q$.

For the module $C[q^j]$, the central element $s$ kills first cohomology by the operator $s-1$ (Sah's lemma; the cocycle identity on $sg=gs$ gives the corresponding coboundary). The operator is invertible, whence inflation-restriction injects
$$
 H^1(M,C[q^j])\hookrightarrow
           \operatorname{Hom}(G_{L_j},C[q^j]).
$$
The Kummer class of $R$ at $j=n$ has order $q^e$ already over $\mathbf Q$, hence also over $M$ by restriction/corestriction and $[M:\mathbf Q]=2$. Rational torsion contributes no $q$-part by Mazur's theorem. Its restriction over $L_n$ is therefore a homomorphism of exponent exactly $q^e$. The image is stable under the full rational Galois group since $R$ is rational. It is contained in $C[q^e]$, and if $e>0$ its reduction modulo $qC[q^e]$ is nonzero by the exponent. Residual irreducibility and Nakayama give equality with $C[q^e]$.

Outside $q$, $C$ is potentially good everywhere. Over $L_n$ the finite inertia on its $q$-adic Tate module is trivial: it acts trivially modulo $q$, and the kernel of reduction in $\mathrm{GL}_2(\mathbf Z_q)$ is torsion-free. Néron–Ogg–Shafarevich gives good reduction. The inverse image of a section under $[q^n]$ is finite étale over the local ring at every such place, proving unramifiedness. At $q$, (3) gives an actual local inverse and all of its translates are $L_n$-rational locally. The abelian unramified class extension $L_n(q^{-n}R)/L_n$ proves the first assertion of (2).

For the second, choose $S\in C(\mathbf Q)$ with $[q^k]S=R$ and $S$ primitive at $q$ modulo torsion, absorbing the torsion since $q$ is prime to its order. For each $j\le n-k$, write over $\mathbf Q_q$
$$
 S=[q^{n-k}]V+T,\qquad T\in C(\mathbf Q_q)[q^k],
$$
using (3). We claim $T$ has $q^j$-division over the maximal unramified extension of $K_0$. In the good $B_1$ coordinates the formal group over $K_0$ is torsion-free because its entire maximal ideal has depth at least $1/6>1/(q-1)$. If $q$ is inert, over the algebraic residue field a supersingular fiber has no nonzero geometric $q$-power torsion, forcing $T=0$. For split $q$ the two CM idempotents in $\mathcal O_M\otimes\mathbf Z_q$ extend integrally to the good $q$-divisible group, decomposing it into its connected and étale height-one factors. Its connected component has no $K_0$-rational torsion by the formal logarithm. The étale component is divisible over the strict henselization since the groups in the étale tower become constant there. This proves the claim. Over a completion of $L_j$ all $q^j$-torsion is rational and the local Kummer homomorphism has $q$-group image. It is unramified after composition with $K_0$, by the claim; the remaining inertia index divides $[K_0:\mathbf Q_q]$, prime to $q$, so it was unramified already. The argument away from $q$ is unchanged. Applied to the $q$-primitive $S$ at level $j$, the preceding cohomology argument now gives the full quotient $C[q^j]$ on the ordinary class group of $L_j$. This establishes (2).

## 2. An absolute index bound at the largest original pole

Let $Z_0$ be an absolute upper bound for the cardinality of the Zsigmondy set of the denominator elliptic divisibility sequence of a nontorsion rational point on a rational elliptic curve of integral $j$-invariant, in a global minimal equation. Such a constant exists unconditionally by Ingram–Silverman, *Uniform estimates for primitive divisors in elliptic divisibility sequences*, in *Number Theory, Analysis and Geometry*, Springer, pp. 243–271, in particular the unconditional integral-$j$ statement on p. 243. The exact unconditional parameter dependence is also printed in the first author's [*A quantitative primitive divisor result for points on elliptic curves*, J. Théor. Nombres Bordeaux **21** (2009), Theorem 3 on p. 610 and §2 on p. 612](https://www.numdam.org/item/JTNB_2009__21_3_609_0.pdf). For a number field $F$, $\nu$ the number of split multiplicative primes, and $\sigma$ the Szpiro ratio, it gives $\#Z(S,C)\le\min(M_1(F,\nu),M_2(F,\sigma))$ for every nontorsion $S\in C(F)$. Here $F=\mathbf Q$ and $\nu=0$ since $j(C)=0$, so take $Z_0=\lceil M_1(\mathbf Q,0)\rceil$. The set $Z$ is the ordinary primitive-divisor exception set for minimal coordinate denominators, with all good and bad primes eligible. No conjectural lower bound on the canonical height, split-reduction bound on the *original* curve, or upper bound for its Szpiro ratio enters. Only cardinality is used; the individual exceptional indices can depend on both the point and the curve. [Published source](https://doi.org/10.1007/978-1-4614-1260-1_12)

Write $Q$ for the largest prime divisor of $\operatorname{den}J$. Then for every pole $q$ in §1,
$$
 v_q(m)\ \le\ Z_0+
  \left\lfloor{\log(4(Q+1+2\sqrt Q))\over\log q}\right\rfloor .
                                                                            \tag{4}
$$
In particular $v_Q(m)\le Z_0+1$. For the largest pole, (2) gives
$$
 \mathrm{Cl}\big(M(C[Q^j])\big)\twoheadrightarrow
     (\mathbf Z/Q^j)^2
 \quad\left(1\le j\le
   \left\lfloor{-v_Q(J)-1\over6}\right\rfloor-Z_0-1\right).                \tag{5}
$$
For every original $p\ge6Z_0+13$ this includes $j=1$, with no sign or support assumptions: $-v_Q(J)\ge p$ makes $\lfloor(-v_Q(J)-1)/6\rfloor\ge Z_0+2$. More generally the depth in (5) grows linearly in the actual pole order. No numerical value of $Z_0$ is asserted here.

To prove (4), rescale $C$ over $\mathbf Q$ to $B_D$ with a sixth-power-free nonzero integer coefficient $D$. If $X$ is the resulting abscissa of $R$, then $J=-1728 X^3/D$. Choose a global minimal Weierstrass equation of this same rational elliptic curve, and write $D_a(S)$ for the positive denominator square root of the abscissa of $[a]S$ there, for the actual $S$ used in §1. At a rational prime $r$, the condition $r\mid D_a(S)$ is intrinsically $[a]S\in C_1(\mathbf Q_r)$, the formal kernel in the Néron filtration. This applies also at bad primes. At $r\ge5$, $B_D$ itself is minimal since $0\le v_r D<6$ implies $v_r(\Delta(B_D))<12$. Consequently $r\mid D_{q^k}(S)$ with $r\ge5$ gives $v_r(X)<0$ and then $v_r(J)<0$. For $r=2,3$ the minimal equation is used throughout and no implication about $J$ is needed, since both primes already satisfy $r<Q$.

If $1\le i\le k$ and $r$ is primitive in $D_{q^i}(S)$, its exact order of apparition is $q^i$. This is the exact order of the image of $S$ in $C(\mathbf Q_r)/C_1(\mathbf Q_r)$. In particular $r\mid D_{q^k}(S)$ and $r\le Q$. All reductions of $C$ are potentially good. At good primes the quotient has order at most $r+1+2\sqrt r$. At bad primes the geometric component group for any potentially good Kodaira type has order at most four, including wild additive reduction at $2,3$; the nonsingular identity component has at most $r+1+2\sqrt r$ rational points. The Néron filtration gives
$$
 q^i\le 4(r+1+2\sqrt r)\le4(Q+1+2\sqrt Q).
$$
Every larger $q^i$ for $1\le i\le k$ is therefore an exceptional index in the *one sequence* of the fixed pair $(C,S)$. Its curve has $j(C)=0$. The uniform cardinality bound gives (4). At $q=Q\ge2p-1>73$, the quantity $4(Q+1+2\sqrt Q)$ lies strictly between $Q$ and $Q^2$; this proves (5). The proof never combines exceptional sets from different points to infer a bound on one index.

## 3. A simultaneous bound retaining the original height

Write $D_J=\operatorname{den}J>1$ and $h$ for absolute logarithmic height. The content also satisfies $m^2\ll1+h(J)$ with an absolute effective implied constant. Indeed every rational sextic twist maps over a field of degree at most six to the fixed curve $B_1$. There is a positive effective uniform lower bound for the canonical height of its nontorsion points of degree at most six. To see effectivity, take an explicit fixed constant for the difference between the canonical height and one half the logarithmic abscissa height on $B_1$, obtained from the duplication map via the resultant height inequality. Below any fixed canonical height this bounds the heights of the degree-at-most-six abscissas and therefore the coefficients of their minimal polynomials. This yields a finite effectively enumerable set of points (allowing the two possible ordinates). Torsion can be distinguished by enumerating multiples in the fixed bounded-height range, or by the uniform torsion bound for fixed degree. For each nontorsion point in the finite set the telescoping duplication estimate eventually confirms a strictly positive lower bound. Taking the minimum, also with the fixed height cutoff, proves the assertion. On $R$ the same comparison and $(x')^3=-J/1728$ give $\widehat h(R)=h(J)/6+O(1)$. A primitive generator of the rational saturated line maps to $B_1$ over the same degree-at-most-six field and has canonical height $\widehat h(R)/m^2$. This proves the content estimate.

For every $q\mid D_J$ set $e_q=\max(0,\lfloor(d_q-1)/6\rfloor-v_q(m))$, where $d_q=-v_q J$. Each $q^{2e_q}$ in the following formula is the order of a class quotient in (2), for the division field specified there:
$$
 \prod_{q\mid D_J} q^{2e_q}
   \ \ge\ {D_J^{1/3}\over \operatorname{rad}(D_J)^2 m^2}
   \ \gg\ {D_J^{\,1/3-2/p}\over 1+h(J)} .                                \tag{6}
$$
Indeed $\lfloor(d_q-1)/6\rfloor\ge d_q/6-1$, and $p\mid d_q$ gives the last exponent. An original rational invariant can have an arbitrarily large positive archimedean height compared with its denominator; (4)–(5) remove that loss specifically at the largest pole. Formula (6) keeps the actual single rational content for the simultaneous statement. These class-group necessities give exclusions whenever the stated quotients fail. A uniform upper bound on the specified class groups of the varying division fields would be an additional input.


## 4. Scope of the class-group consequence and verification

The general passage from everywhere unramified rational division points to the torsion component of a division-field class group is established in the literature. See N. Dainobu, [*Ideal class groups of division fields of elliptic curves and everywhere unramified rational points*](https://arxiv.org/pdf/2304.05035), Theorem A/4.1 and the definitions preceding it. The proof here supplies the local division for this specified point, the full CM residual action, the correction needed to descend to each smaller level, and the absolute bound at the largest actual pole. It does not regard the general Kummer mechanism as a new theorem.

The proof also explains a limitation of a possible class-group upper-bound input. Choose any prime $q\ge79$ and any integer $a\ge6(Z_0+2)+1$, and set $J=t/q^a$ with $(t,q)=1$. There is a rational elliptic curve with this invariant; for example put $w=J/(J-1728)$ in $y^2=x^3-3wx-2w$. This nonintegral rational invariant is not CM. In the preceding local and maximal-pole arguments, the exceptional prime was used only to supply a large pole, exclude small denominator primes and ensure a multiple of its exponent. For this one-pole family those inputs are already satisfied by $q,a$. Therefore its actual discriminant curve has
\[
 \mathrm{Cl}\big(M(B_{-1728\Delta}[q])\big)\twoheadrightarrow
 B_{-1728\Delta}[q].
\]
No exceptional Galois image is asserted for this family. It shows why a vanishing assertion uniform over all these varying sextic twists cannot be supplied solely from the discriminant identity and denominator depth. A remaining consumer must use additional information from the original exceptional representation, or prove a more restrictive upper bound with that information included.

The complete source [note](../notes/2026-12-08-unramified-division-of-the-original-discriminant-point-at-its-largest-pole.md) was read at commit `f2e0a15b0e37d32bd2f46672588870c8ece8820a`, blob `80a93eaa70d3c9171f046a52e752ac39c8e8e140` (14020 characters). The root independently verified the formal depth $d/6$, the trace-and-Bézout descent, both CM inertia cases, the exact order of the Kummer class, the full module image, unramifiedness at all places, and the connected/étale torsion correction at $q$. It also checked the minimal-model denominator argument at bad primes, including $2,3$, and the use of the exceptional-set bound for one fixed point and curve.

The primary-source audit included Ingram's published Theorem 3 on p. 610 and denominator definitions on p. 612, and the joint authors' Springer publication metadata and unconditional integral-$j$ statement. This uses a bound on the **number** of exceptional indices, not a bound on their largest value. The height calculation is made on the fixed curve $B_1$ over extensions of degree at most six, and keeps the actual single Mordell–Weil content $m$.

The fields in (2), (5), and (6) vary with the original curve and its actual pole primes. No upper bound for these class groups, and no absolute Serre-uniformity bound, follows from the displayed lower quotients alone.
