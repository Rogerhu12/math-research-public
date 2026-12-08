# R2112 supplement: a classical real rank-one bound for the actual CM target

**Status: proved.** This page supplies a real size bound from published Heegner-point and Kolyvagin-index theorems. It does not use the rank-one full-BSD preprint withdrawn in the [original size page](R2112-the-size-and-two-three-descent-of-the-actual-CM-target.md).

Let $b\ne0$ be cube-free, put
$$
 A=A_b:y^2=x^3+b^2,\qquad
 R=\prod_{\substack{q\ge5\\q\mid b}}q,\qquad
 R_1=\prod_{\substack{q\ge5,\ v_qb=1\\q\equiv1\ (3)}}q .
$$
Assume $\operatorname{ord}_{s=1}L(A,s)=1$. For every $\epsilon>0$,
$$
 \#\Sha(A/\mathbf Q)^{(6)}\,\operatorname{Reg}(A/\mathbf Q)
 \ll_\epsilon R_1^2 |b|^{2/3}(2R)^{7/3+\epsilon}
 \ll_\epsilon (2R)^{5+\epsilon}.                              \tag{T}
$$
Here $\Sha^{(6)}$ denotes the subgroup of order prime to $6$. In particular (T) bounds the actual $p$-primary subgroup for every original inert exceptional $p>37$, including $p\mid b$. When $R_1=1$ the final exponent is $11/3+\epsilon$. If, in addition,
$$
 \dim_{\mathbf F_2}\operatorname{Sel}_2(A/\mathbf Q)=1,\qquad
 \dim_{\mathbf F_3}\operatorname{Sel}_3(A/\mathbf Q)=2,
$$
then $\Sha(A/\mathbf Q)[2^\infty]=\Sha(A/\mathbf Q)[3^\infty]=0$, so (T) bounds the entire Sha group times the regulator.

All constants are independent of $b$, its number of prime factors, the original prime and the original pole count. The proof keeps a single actual Heegner trace and its single integral index; it never multiplies separate real bounds over different primes. The fixed-angular-character Weyl estimate is the fully proved estimate in the original size page. Convexity alone gives the weaker exponent $17/3+\epsilon$ in (T).

Parts I and II below give the complete geometric, local, level and height arguments. Their equation numbers are local to the part. Part III explains the simultaneous prime-to-six assertion and the precise original-point consumer.

## Part I. A coarse discriminant and the actual integral Heegner index

Let $A=A_b:y^2=x^3+b^2$ with $b$ a nonzero cube-free integer, $M=\mathbf Q(\sqrt{-3})$, and $R=\prod_{q\ge5,\,q\mid b}q$. The finitely many factors at 2 and 3 are absorbed in absolute constants. Suppose $L(A,s)$ has a simple zero at 1. For every prime $p>37$ inert in $M$, including $p\mid b$, one has
$$
 \#\Sha(A/\mathbf Q)[p^\infty]\operatorname{Reg}(A/\mathbf Q)
 \ll_\epsilon (2R)^{31/3+\epsilon}.                                      \tag{1}
$$
The Weyl estimate proved for the fixed Eisenstein angular character in the CM size page improves $31/3$ to $9$. The same proof keeps the smaller actual conductor and period. The group in (1) is finite by Gross–Zagier–Kolyvagin. No rank-one BSD formula enters the argument. Kobayashi's published CM theorem also identifies the $p$-adic valuation of the BSD quotient when $p\nmid b$. That valuation alone gives no real upper bound without control of its prime-to-$p$ denominators.

### A small discriminant satisfying the whole Heegner hypothesis

Write $N=N(A)$ and $f$ for its normalized newform. The following selection works at every positive level, with arbitrary powers at 2 and 3. Analytic rank one means that $f$ is invariant under the overall Fricke involution. Gross–Kohnen–Zagier, *Heegner points and derivatives of $L$-series II*, pp. 498, 500 and Theorem C on p. 503, identify the $f$-components of the Heegner divisors for negative discriminants prime to $2N$ with the coefficients of one scalar-valued Jacobi cusp eigenform $\phi_f$ of weight 2 and index $N$, times a single nonzero vector. These components span a line, so there is a nonzero coefficient $c(n,r)$ with $(r,2N)=1$, since $D=r^2-4Nn$ is prime to $2N$. This uses the plus space of the overall Fricke involution; no signs are imposed separately at the exact prime-power divisors of $N$.

Keep this $r\bmod 2N$. Its theta component is the nonzero function
$$
 h_r(\tau)=\sum_{\substack{d>0\\-d\equiv r^2\ (4N)}}c((r^2+d)/(4N),r)
                \exp(2\pi i d\tau/(4N)).
$$
The theta decomposition of a holomorphic Jacobi cusp form gives a holomorphic weight-$3/2$ vector form for the dual unary Weil representation. Its restriction to $\Gamma(4N)$ acts by scalars of finite order. One can see the scalar assertion without any bound on that order: the diagonal phases and cyclic shifts of $\mathbf C[\mathbf Z/2N]$ give the irreducible finite Heisenberg representation, and the theta matrices of $S,T$ act on these translations and phases by the corresponding linear substitutions. Matrices congruent to $1\bmod 4N$ preserve each translation and phase, including the quadratic central factors. Schur's lemma makes the action scalar. The two generating theta matrices have root-of-unity determinants (finite Fourier transform and diagonal roots of unity), so these scalars have finite order. Raising to a common multiple of that order and 4 reduces to the ordinary integral-weight valence formula. Holomorphy at all cusps follows from the full vector transformation law. The width at infinity is $4N$. The first nonzero exponent $d$ in the displayed series is measured in its uniformizer, so
$$
 d\le \tfrac{3/2}{12}\,[\mathrm{SL}_2(\mathbf Z):\Gamma(4N)]
 \ \le\ (4N)^3 .
$$
Using the full index, including a possible factor 2, gives a valid upper bound.

Write $-d=D_0 m^2$, with $D_0<0$ fundamental. Since $(d,2N)=1$, $m$ is invertible modulo $4N$. The Hecke recursion for the Jacobi eigenform at primes dividing $m$ implies that the fundamental coefficient for $D_0$, with root $r m^{-1}\bmod 2N$, is nonzero. Explicitly the action of $T_\ell$, $\ell\nmid 2N$, expresses the coefficient of discriminant $D\ell^2$ in terms of coefficients of discriminants $D$ and $D/\ell^2$ with the associated shifted root. Vanishing of the fundamental term would propagate through every prime power in $m$. This is exactly the last induction on p. 558 of Gross–Kohnen–Zagier. Their Corollary 1 on p. 527 or the Gross–Zagier formula for the same projected Heegner divisor now gives
$$
 |D_0|\le (4N)^3,\qquad (D_0,2N)=1,\qquad
 \chi_{D_0}(\ell)=1\ \ (\ell\mid N),\qquad L(A^{D_0},1)\ne0.              \tag{2}
$$
For $2\mid N$, $D_0$ is an odd square modulo 8. Also $3\mid N$, since a CM elliptic curve over $\mathbf Q$ with CM field $M$ has nontrivial action on its endomorphisms at 3. Good reduction at 3 would make this action unramified by the good-reduction criterion at any different auxiliary prime. Thus $D_0\ne-3,-4$. The construction has used no a priori bound for a discriminant in a qualitative nonvanishing theorem.

### The actual modular parametrization

Let $A_*$ be the optimal curve attached to $f$. For its parametrization, the positive Manin integer satisfies
$$
 c_*\ll 2R.                                                               \tag{3}
$$
At all primes of semistable reduction it is a unit by the Manin–Stevens theorem in the semistable case. At an additive prime $\ell>7$ Edixhoven's *On the Manin constants of modular elliptic curves*, Proposition 9 and Theorem 3, give $v_\ell(c_*)\le1$ in the potentially good case. Proposition 9 treats the non-$I_0^*$ case; the $I_0^*$ case is among the cases of Theorem 3 with valuation zero. All reductions here are potentially good, since $A_*$ is isogenous to $A$. Such large additive primes divide $R$.

For clarity, a uniform treatment of the remaining primes uses the proof of Pastén's *Shimura curves and the abc conjecture*, §10, rather than the constant for an unspecified fixed set of bad primes in its Corollary 10.2. Fix $l=2,3,5,7$ in turn and put $n=v_l(N)\le8$. Only $n\ge2$ requires consideration. Choose the auxiliary prime $\ell=5$ if $l\ne5$, and $\ell=11$ if $l=5$. In the case $\ell\mid N/l^n$ Pastén's §10.5 bounds $v_l(c_*)$ independently of the other primes of $N$ by (20) and the bound following (25). In the other case the good-level auxiliary prime is inert in $M$, so $a_\ell=0$. The sole dependence on the other bad primes in the argument of §10.6 is in the exponent $u$ of the old isogeny kernel in Lemma 10.5. In its proof the kernel of the forgetful map costs at most $v_l(\deg\sigma)=O_\ell(1)$. An element of order $l^e$ of the remaining kernel gives
$$
 a_s(A_*)\equiv s+1\pmod {l^e}\qquad\hbox{for every prime }s\nmid Nl\ell .
$$
At every good prime $s\equiv2\bmod3$ the left side is zero. For $l=2$ take $s\equiv5\bmod12$; for $l=3$ take $s\equiv2\bmod9$; for $l=5,7$ impose $s\equiv1\bmod l$ in addition to $s\equiv2\bmod3$. Dirichlet's theorem allows $s$ outside the finite set. This gives $e\le1$ for $l=2,3$ and $e=0$ for $l=5,7$. Consequently the $u$ in that lemma is bounded absolutely. Equation (20) of Pastén's proof bounds the cotangent comparison cokernel in terms of $l,n,\ell$ alone. Equations (29)–(34) then bound $v_l(c_*)$ in terms of these three fixed parameters and $u$, independently of $b$. This proves (3).

Compose with a rational cyclic isogeny $A_*\to A$ of degree at most 163. Such a map exists since a rational isogeny of least degree has cyclic kernel (otherwise one removes a multiplication map), and the rational cyclic isogeny degrees are bounded by the Mazur–Kenku classification. The two differential multipliers of an isogeny and its dual on minimal differentials are integers with product its degree. Thus the Manin multiplier $c_\phi$ for the actual target still satisfies (3).

### The real bound at the original prime

Let $L=\mathbf Q(\sqrt{D_0})$ and $y_L\in A(L)$ be the Hilbert-class-field Heegner trace through this parametrization. By (2) and the Gross–Zagier formula it is nontorsion. Matar–Nekovář, *Kolyvagin’s result on the vanishing of $\Sha(E/K)[p^\infty]$*, Theorem 0.3, gives
$$
 \#\Sha(A/L)[p^\infty]\ \le\ [A(L)/A(L)_{\rm tors}:\mathbf Z\bar y_L]^2.  \tag{4}
$$
Here are the Galois hypotheses even if $p\mid bD_0$. Over $M_p$ the curve $A$ is a cubic twist of $A_1$; good supersingular $A_1$ has full fundamental-character inertia on its CM eigenline. Hence the mod-$p$ inertia image of $A$ contains the cube subgroup of $\mathbf F_{p^2}^{\times}$ (take third powers in the common character comparison). This subgroup is not contained in $\mathbf F_p^\times$, so $A[p]$ is irreducible. Passing to $LM$ costs at most two in this inertia group. Since $24\mid p^2-1$, the image still contains $-1$. It also contains the exact scalar $-1$ at each level $p^j$: the CM image is a subgroup of the commutative $(\mathcal O_M/p^j)^\times$, its kernel of reduction mod $p$ is a $p$-group, and raising a lift of $-1$ to a suitable odd $p$-power kills its principal-unit part. This central scalar kills all the finite-image $H^1$ groups of Theorem 0.3 by Sah's lemma, and $A(L)[p]=0$. No unramified-at-$p$ assumption on $L$ or good-at-$p$ assumption on $A$ has been made. Restriction injects $\Sha(A/\mathbf Q)[p^\infty]$ into the left side of (4), by corestriction and oddness of $p$.

By analytic rank one over $L$ and Kolyvagin, the free groups over $\mathbf Q$ and $L$ both have rank one. Their index is at most two: complex conjugation acts trivially on the free group, so the norm of any point is a rational point representing twice its free class. Absolute canonical heights therefore give from (4)
$$
 \#\Sha(A/\mathbf Q)[p^\infty]\operatorname{Reg}(A/\mathbf Q)
 \ \le\ 4\widehat h(y_L).
$$
The Gross–Zagier formula (Gross–Zagier I, §6, (6.3)–(6.5), and §7), with this *actual* parametrization, then yields
$$
 \#\Sha(A/\mathbf Q)[p^\infty]\operatorname{Reg}(A/\mathbf Q)
 \ll c_\phi^2\,|D_0|^{1/2}\,
 \frac{|L'(A,1)L(A^{D_0},1)|}{\|\omega_A\|^2}.                           \tag{5}
$$
Here $\|\omega_A\|^2$ is the complex covolume of a minimal differential, up to an absolute factor. Indeed the projection of the Jacobian to $A$ multiplies the canonical projected height by its modular degree, and $\deg(\phi)\|\omega_A\|^2=c_\phi^2\|\omega_f\|^2$ by change of variables. The bounded unit factor of the imaginary field and the fixed absolute/relative height convention are absorbed in (5).

The given integral model gives $\|\omega_A\|^{-2}\ll |b|^{2/3}\ll(2R)^{4/3}$, by the complex isomorphism to $A_1$; passing to a minimal differential can only increase its covolume. The conductor satisfies $N\ll(2R)^2$ by the tame additive conductor and bounded exponents at 2,3. The twist in (2) has conductor $N|D_0|^2$. Weight-two convexity and Cauchy's formula for the derivative yield $|L'(A,1)L(A^{D_0},1)|\ll_\epsilon N^{1/2+\epsilon}|D_0|^{1/2+\epsilon}$. Inserting (2)–(3) in (5) proves (1). For the stated Weyl refinement the Hecke characters over $M$ of $A$ and its twist have the same infinite angular type and conductor squarefree at primes of $M$ above $q\ge5$. The Dirichlet twist contributes conductor at the primes dividing $D_0$, disjoint from $2N$. At 2 and 3 their conductor exponents are bounded. The fixed-angle argument in the R2112 CM-size page therefore bounds the two factors by $(2R)^{1/3+\epsilon}$ and $(2R|D_0|)^{1/3+\epsilon}$, respectively. Equation (5) gives exponent $2+4/3+2/3+6(1/2+1/3)=9$.

For the paired original Selmer classes of R2112, its rank-one lower bounds now give
$$
 \frac{p^h\log(2R)}{(1+t)^2}\ll_\epsilon (2R)^{9+\epsilon},\qquad
 p^2\log(2R)\ll_\epsilon(2R)^{9+\epsilon}
       \quad\hbox{if }1+t<c_1p^{h/2}.                                    \tag{6}
$$
In particular $R\le p^{2/9-\epsilon}$ and the displayed small-$t$ condition exclude the negative-sign original branch whenever the established descent gives analytic rank one. These estimates do not supply the stronger $R\le p^{2-\epsilon}$ conclusion that would follow from an additional real BSD-size input. They apply to each actual rank-one twist and allow the pole count, conductor, and twist to vary.

Primary sources: [Gross–Kohnen–Zagier](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01458081/fulltext.pdf), [Gross–Zagier](https://wstein.org/papers/bib/Gross-Zagier_Heegner_points_and_derivatives_of_Lseries.pdf), [Matar–Nekovář](https://webusers.imj-prg.fr/~jan.nekovar/pu/anticycl_v2.pdf), [Edixhoven's published text, PostScript](https://pub.math.leidenuniv.nl/~edixhovensj/public_html_rennes/publications/texel.ps.gz), [Pastén, §10](https://lemkeoliver.github.io/papers/20-TwistedZeros.pdf), [Kobayashi](https://doi.org/10.1007/s00222-012-0400-9).


## Part II. Linear level and the shared period–Manin cost

Let $b$ be a nonzero cube-free integer, $A=A_b:y^2=x^3+b^2$, $N=\operatorname{cond}(A)$, and $R=\prod_{q\ge5,\ q\mid b}q$. At analytic rank one, the newform $f$ of this very curve admits a negative fundamental discriminant $D$ with
$$
 (D,2N)=1,\quad (D/q)=1\ (q\mid N),\quad L(A^D,1)\ne0,\quad
 |D|\ll N\prod_{q\mid N}(1+q^{-1}) .                         \tag{1}
$$
The implied constant is absolute for the whole family. The sign at 2 in (1) means that 2 splits if $2\mid N$. The proof below in fact treats $2$ as split whenever $2\mid N$. No bound for a first nonzero fundamental Fourier coefficient for a general half-integral-weight form is required.

**Selecting a component for the original $f$.** Use the weight-two, index-$N$ Jacobi cusp eigenform of Gross–Kohnen–Zagier (GKZ), Theorem C. Their plus space on the elliptic side is the Fricke $W_N=+1$ subspace; the sign of the functional equation of our rank-one $f$ gives exactly this eigenvalue. No squarefreeness assumption on $N$ occurs. Their theorem on p. 503 and its proof on pp. 557–558 give at least one negative discriminant $D_*$ coprime to $2N$ and one $r_*$, $D_*\equiv r_*^2\bmod4N$, with nonzero coefficient $c(D_*,r_*)$ for this eigenform. This step permits $D_*$ of arbitrary size. We use their theta decomposition with coefficient vector
$$
 h_r(z)=\sum_{d>0,\ -d\equiv r^2\ (4N)}c(-d,r)e^{2\pi i d z/(4N)}
                     \qquad(r\in\mathbb Z/(2N)).
$$
The coefficients use discriminant notation. This is a vector-valued cusp form of weight $3/2$, for the dual Weil representation of $(\mathbb Z/(2N),Q(r)=r^2/(4N))$. Its two basic matrices are a quadratic phase for the upper unipotent and a discrete Fourier transform for $S$; taking the dual only conjugates their phases.

Put $L=4N$. At every $q\ge5$ dividing $N$ we have $v_q N=2$: these are precisely $q\mid b$, the discriminant valuation is 4 or 8, and the tame potentially good, additive representation has conductor two. The powers of 2 and 3 in $L$ are absolutely bounded. Put $L_s=2^{v_2 L}3^{v_3 L}$ and
$$
  M=2^{v_2(2N)}3^{v_3(2N)}\prod_{q\ge5,\ q\mid N}q.
$$
For a multiplicative character $\xi$ modulo $M$, extended by zero on nonunits, consider
$$
      H_\xi(z)=\sum_{r\bmod2N}\xi(r)\,h_r(Lz).                \tag{2}
$$
For fixed $D_*$, a root $r$ of $r^2\equiv D_*\bmod4N$ with $r\equiv r_*\bmod M$ satisfies $r\equiv r_*\bmod2N$. At a large $q$ this follows because $q\mid r-r_*$ and $q\nmid r+r_*$, so $q^2\mid r-r_*$. At 2 and 3 the entire modulus of the index has already been imposed. Writing the indicator of the single unit residue $r_*\bmod M$ as a sum of characters shows that some $H_\xi$ has a nonzero coefficient at $|D_*|$. Fix this $\xi$. Every coefficient of (2) is a sum over primitive indices only. A nonzero coefficient at $d$ therefore ensures that $(-d,2N)=1$ and that $-d$ is an actual square modulo $4N$.

**The level of (2).** The line of the coefficient vector $v=(\xi(r))_r$ is stable, up to a root of unity, under the action relevant to $\Gamma_0(L L_s)$ in (2). Here are the matrices, including at the high powers in the level. For $\gamma=\bigl(\begin{smallmatrix}a&b'\\c&d'\end{smallmatrix}\bigr)$ in this subgroup, passing from $z$ to $Lz$ replaces the matrix by
$$
       \gamma'=\begin{pmatrix}a&Lb'\\ c/L&d'\end{pmatrix}\in{\rm SL}_2(\mathbb Z).
$$
Modulo $L$ its top right entry vanishes and $a,d'$ are units. Write its reduction as the product of the lower unipotent with parameter $u=(c/L)a^{-1}\bmod L$ and $\operatorname{diag}(a,a^{-1})$. Since $c/L$ is zero mod $L_s$, so is $u$. Strömberg's Lemma 5.12 gives scalar action on the principal congruence subgroup and permutation of indices times one finite-order scalar for a lift of this diagonal, including in odd signature. Multiplication by a unit acts on the line of $v$ by the character $\xi$ or its inverse. It remains to check the lower unipotent, which is $S T^{-u}S^{-1}$. The finite Fourier transform of $v$ at a $q^2$ factor is supported on $q\mathbb Z/q^2$, because $v$ is invariant under every translation by $q$ in this local index. CRT gives the same support assertion for the full transform at every $q\ge5\mid N$. For such a Fourier index $x$ the $q$-primary part of $Q(x)$ is zero in $\mathbb Q/\mathbb Z$. At 2 and 3 the factor $u$ kills the entire remaining level. Consequently $e(uQ(x))=1$ on the Fourier support, proving the assertion for the lower unipotent. This calculation works on the coefficient covector as well, by unitarity and complex conjugation. The half-integral multiplier and the lift of $\gamma'$ introduce only finite-order scalars.

All $h_r$ are cusp forms, and dilation by $L$ transports rational cusps to rational cusps. Thus (2) is holomorphic at every cusp of $\Gamma_0(L L_s)$. It has integral Fourier exponents and width one at infinity. If desired, take a single power clearing the metaplectic multiplier and the finite character of the fixed line, apply the ordinary valence formula, and divide by the same power; its order plays no role. The first nonzero exponent $d$ satisfies
$$
 d\le \frac{3/2}{12}\,[{\rm SL}_2(\mathbb Z):\Gamma_0(L L_s)]
        \ll N\prod_{q\mid N}(1+q^{-1}).
$$
For some primitive $r$ we have $c(-d,r)\ne0$. Write $-d=D m^2$, with $D$ fundamental. Then $(Dm,2N)=1$ and $r_0=r/m\bmod2N$ gives $D\equiv r_0^2\bmod4N$. The Jacobi Hecke recursion at primes dividing $m$ relates $c(Dm^2,mr_0)$ to $c(D,r_0)$ with no other primitive seed: the coefficient of the largest conductor in $T_m$ is one, and the lower terms have the same seed with proper-divisor conductor. This is the recursion on p. 558 of GKZ, following (2). Thus $c(D,r_0)\ne0$. For this fundamental $D$ the height identity on pp. 557–558, or (8) on p. 502, yields $L(A^D,1)\ne0$. This proves (1), including the local splitting and the bound for the original weight-two form.

**The simultaneous period and Manin estimates.** Let $c_\phi$ be the differential coefficient of the optimal map followed by a minimal-degree isogeny to $A$, and let $\|\omega_A\|^2$ be the complex covolume of a minimal differential as in the preceding small-discriminant note. Write $R_1=\prod_{q\ge5,\ v_qb=1,\ q\equiv1\bmod3}q$ and $B_0=|b|$. Then
$$
        c_\phi\ll R_1,\qquad
        c_\phi^2\|\omega_A\|^{-2}\ll R_1^2 B_0^{2/3}
                             \ll (2R)^{8/3}.                    \tag{3}
$$
To see the support restriction, for $q>163$ the optimal curve and $A$ are related by a rational isogeny of degree prime to $q$. On their Néron models its pullback of minimal differentials is a unit, since the isogeny and its dual compose to multiplication by a unit. The same is true after a common finite extension over which both curves have good reduction. Comparing the two changes of differential, or the two valuations of their minimal discriminants by the formula for a change of variables, gives the same minimal discriminant valuation over $\mathbb Q_q$. The model of $A_b$ is minimal at $q$ and has type IV at $v_qb=1$ and IV* at $v_qb=2$. It has potentially ordinary reduction precisely when $q\equiv1\bmod3$. Edixhoven, Theorem 3, allows a large prime divisor of the optimal Manin constant only in potentially ordinary types II, III, IV, and Proposition 9 bounds its valuation by one. The finitely many primes $11\le q\le163$ have uniformly bounded valuations by the same results; the bounds at $2,3,5,7$ for this varying CM family are proved from Pastén §10 in the preceding note. The final isogeny has bounded degree. The integral Mordell model gives $\|\omega_A\|^{-2}\ll B_0^{2/3}$ and $v_2b,v_3b\le2$. Each prime entering $R_1$ contributes at most $q^{2+2/3}$ to (3); a prime with $v_qb=2$ contributes only $q^{4/3}$.

For every original inert exceptional prime $p>37$ the Heegner-index bound of the preceding note, with precisely its actual $A_b$ and $p$-primary group, now gives
$$
 \#\Sha(A/\mathbb Q)[p^\infty]\operatorname{Reg}(A/\mathbb Q)
 \ll_\epsilon R_1^2 B_0^{2/3}(2R)^{7/3+\epsilon}
 \ll_\epsilon (2R)^{5+\epsilon}.                               \tag{4}
$$
Indeed its equation (5) retains $|D|^{1/2}|L'(A,1)L(A^D,1)|$, and the fixed-angle Weyl bounds give $(2R)^{2/3+\epsilon}|D|^{5/6+\epsilon}$ for this product with the initial $|D|^{1/2}$ included. Apply (1) and $N\ll(2R)^2$. With convexity alone the resulting exponent on $2R$ in (4) is $17/3+\epsilon$. Thus for the paired original Selmer classes, in the negative-sign cases where the descent in R2112 proves analytic rank one, $1+t<c_1p^{h/2}$ and $R\le p^{2/5-\epsilon}$ exclude the original point for sufficiently large $p$. If $R_1=1$ the last exponent in (4) is $11/3+\epsilon$, and $R\le p^{6/11-\epsilon}$ suffices. Square order for the nontrivial $p$-primary Sha subgroup and the independent regulator lower bound are the same as in R2112. The auxiliary character and Heegner field in (1) are used only to bound the same specified Mordell group.

Primary references: Gross–Kohnen–Zagier, *Heegner points and derivatives of L-series II*, Math. Ann. 278 (1987), Theorem C, pp. 502–503 and 557–558; [published paper](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01458081/fulltext.pdf). The exact projective action for diagonal and congruence matrices is Strömberg, *Weil representations associated to finite quadratic modules*, Math. Z. 275 (2013), Lemmas 5.12–5.13 in the [author's version](https://arxiv.org/pdf/1108.0202). For (3) use Edixhoven's [published text](https://pub.math.leidenuniv.nl/~edixhovensj/public_html_rennes/publications/texel.ps.gz), Theorem 3 and Proposition 9, and Pastén, [Section 10](https://www.mat.uc.cl/~hector.pasten/preprints/ShABC.pdf).


### Further details on the integral and local hypotheses

In Part I, the image assertion at an inert $p$ is used on the actual CM character, rather than on an arbitrarily chosen local twist. If $H$ is its tame inertia image in $\mathbf F_{p^2}^{\times}$, the cubic twisting identity says that $H^3$ is the cube subgroup of the full fundamental-character image. Thus $H$ contains that subgroup. Restricting to the quadratic Heegner field loses at most an index two, so the sixth-power subgroup remains. Its order is $(p^2-1)/6>p-1$ and it contains $-1$, because $24\mid p^2-1$ for $p>3$. This proves both the required nontrivial action and the scalar assertion used in the cohomology argument, even when $p$ ramifies in the Heegner field. A lift of the scalar $-1$ at level $p^j$ belongs to the commutative CM unit group; raising it to a sufficiently large odd $p$-power kills its principal-unit factor without changing its residue. The resulting exact scalar is central in the entire finite image, including elements outside the CM subgroup. Sah's lemma applies to every $H^1$ occurring in Theorem 0.3, not merely to $H^1$ at the first layer.

For the fixed small Manin primes in Part I the auxiliary primes $5$ and $11$ are inert in $\mathbf Q(\sqrt{-3})$. In the good auxiliary case the two degeneracy-map pairing matrix has diagonal entries $\ell+1$ and off-diagonal Hecke entry $a_\ell=0$. Thus its elementary divisors, and their $l$-parts, are bounded in terms of the fixed $l,\ell$ alone. The Eisenstein congruences in the displayed argument bound the remaining kernel exponent. The conductor exponent $v_lN\le8$ is uniform for elliptic curves over $\mathbf Q_l$. These are the parameters of Pastén's equations (20) and (29)–(34); no dependence on a varying set of other bad primes is absorbed into an alleged absolute constant.

In Part II the equality of the two minimal discriminant valuations is asserted only for the potentially good curves in this family. Over a common good-reduction extension, a prime-to-$q$ isogeny and its dual have unit differential multipliers. They also have unit multipliers on the original Néron models. Comparing these two equalities shows that the valuations of the scaling factors from the original minimal differentials to the good differentials agree. The change-of-variables formula for the discriminant then gives the claimed equality. At $q>163$ the isogeny degree is prime to $q$, so this proves the type IV versus IV* support restriction used in (3). The finitely many smaller primes contribute an absolute constant, with $2,3,5,7$ handled by the preceding paragraph.

The corrected Matar–Nekovář author version dated 31 January 2021 is the version of Theorem 0.3 and paragraph 0.11 used here. The original article is in *Journal de Théorie des Nombres de Bordeaux* 31 (2019), 455–501; its corrigendum is in volume 33 (2021), 627–628. We use only its published Kolyvagin-index conclusion with its stated irreducibility hypothesis. No good-reduction condition at the prime in the index bound is added or silently omitted.

## Part III. One index bounds all primes away from six

Fix once the fundamental discriminant $D$ from Part II and the actual Heegner trace $y_D$. Write
$$
 I_D=[A(\mathbf Q(\sqrt D))/A(\mathbf Q(\sqrt D))_{\rm tors}:
                         \mathbf Z\overline y_D].
$$
This is a positive integer.

We first check that $A[\ell]$ is irreducible over $\mathbf Q$ for every prime $\ell\ge5$, so that Matar–Nekovář 0.3 with the corrected 0.11 applies to each of them. At an inert $\ell$, the cubic-twist comparison with $A_1$ shows that inertia contains the cube subgroup of $\mathbf F_{\ell^2}^{\times}$. Its order $(\ell^2-1)/3$ is greater than $\ell-1$, including when $\ell=5$, and hence it cannot preserve an $\mathbf F_\ell$-line.

At a split $\ell\ge7$, restriction to $G_M$ is the sum of the two CM characters. Over $M_\ell=\mathbf Q_\ell$ the untwisted good ordinary CM characters have inertia characters equal to the cyclotomic character and the unramified character. Cubic twisting changes their ratio by a character of order dividing three. The cube of the actual ratio is therefore the cube of the cyclotomic character, which is nontrivial since $\ell-1>3$. Thus the two CM characters are distinct; the only $G_M$-stable lines are the two CM axes. Complex conjugation exchanges those axes. Neither is a $G_{\mathbf Q}$-stable line. This covers split primes dividing $b$ as well, because taking cubes removed the cubic ramification of the twist.

For every $\ell\ge5$, restriction on Sha from $\mathbf Q$ to the quadratic field is injective on the $\ell$-primary part. The stated Kolyvagin theorem gives
$$
 v_\ell\bigl(\#\Sha(A/\mathbf Q)[\ell^\infty]\bigr)
       \le 2v_\ell(I_D).
$$
All these inequalities use the same $I_D$. Since Sha is finite at analytic rank one,
$$
              \#\Sha(A/\mathbf Q)^{(6)}\mid I_D^2.                \tag{8}
$$
Let $s$ be the index of the rational free group in the free group over $\mathbf Q(\sqrt D)$. Both ranks equal one, and the norm argument in Part I gives $s\le2$. If $Q_D$ generates the latter free group, then
$$
 \operatorname{Reg}(A/\mathbf Q)=s^2\widehat h(Q_D),\qquad
 \widehat h(y_D)=I_D^2\widehat h(Q_D).
$$
Equations (8) and these identities yield
$$
 \#\Sha(A/\mathbf Q)^{(6)}\operatorname{Reg}(A/\mathbf Q)
       \le4\widehat h(y_D).
$$
The same Gross–Zagier estimate and Part II therefore prove (T) for the whole prime-to-six part, with precisely the same real constant as for one original $p$.

For the final entire-Sha assertion, the Kummer exact sequences give
$$
 \dim\operatorname{Sel}_\ell(A/\mathbf Q)
 =1+\dim A(\mathbf Q)[\ell]+\dim\Sha(A/\mathbf Q)[\ell]
                         \quad(\ell=2,3).
$$
The rank is one. The assumed dimension one at $2$ forces both the rational two-torsion and $\Sha[2]$ to be zero. The point $(0,b)$ has exact order three; the Weil pairing precludes two independent rational three-torsion points, so $\dim A(\mathbf Q)[3]=1$. The dimension two assumption at $3$ forces $\Sha[3]=0$. A finite nonzero $\ell$-primary group has nonzero $\ell$-torsion. Thus the entire two- and three-primary parts vanish, as claimed.

### Exact consumer for the original rank-one branch

Keep the original negative-square parameter and its actual $P=p^h$, actual split-pole count $t$, and actual cubic CM target. In each branch where the already proved two/three-descent argument establishes analytic rank one, the original index lower bound and the regulator lower bound give
$$
 \frac{P\log(2R)}{(1+t)^2}
      \ll_\epsilon R_1^2|b|^{2/3}(2R)^{7/3+\epsilon}
      \ll_\epsilon (2R)^{5+\epsilon}.                            \tag{9}
$$
The numerator here is $P$, not $P^2$: this is the rank-one lower bound. If $1+t<c_1\sqrt P$ for the fixed small constant in the original argument, the actual $p$-primary Sha subgroup is nonzero. Its order is a square by the nondegenerate alternating Cassels–Tate pairing on the finite odd-primary group. Consequently
$$
 p^2\log(2R)\ll_\epsilon(2R)^{5+\epsilon}.                         \tag{10}
$$
For every fixed $\delta>0$, the original point is excluded for sufficiently large $p$ if $R\le p^{2/5-\delta}$ and the stated small-$t$ and analytic-rank-one hypotheses hold. If $R_1=1$, replace the exponent $5$ by $11/3$ and the window by $R\le p^{6/11-\delta}$. The inequalities retain all other original hypotheses; no new bound on $t$ or on $R$ is inferred from exceptionalness.

The stronger universal rank-one $R\le p^{2-\delta}$ window formerly asserted using the withdrawn full-BSD input does not follow from this page. Higher analytic rank, arbitrarily large compatible contact support, large original pole count, nontrivial two-Selmer groups and the other original branches remain in [open.md](../open.md).

## Publication and repository dependencies

The proof uses Gross–Kohnen–Zagier, *Math. Ann.* 278 (1987), Theorem C and pp. 502–503, 557–558; Gross–Zagier's original height formula; Strömberg, *Math. Z.* 275 (2013), 509–527, Lemmas 5.12–5.13 of the author's version; Edixhoven, *Progr. Math.* 89 (1991), 25–39, Theorem 3 and Proposition 9; Pastén, *J. Number Theory* 254 (2024), 214–335, §10; and Matar–Nekovář with the 2021 correction specified above. Their primary links occur in Parts I and II. The original fixed-angle Weyl proof, original paired-class lower bounds, and the actual two/three-Selmer hypotheses are in the linked R2112 size page. The use of each theorem has been checked at the stated actual target, prime and level.
