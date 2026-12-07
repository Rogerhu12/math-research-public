# An unconditional rank-one size bound for the actual cubic CM twist

Let $A=A_b:y^2=x^3+b^2$ with $b$ a nonzero cube-free integer, $M=\mathbf Q(\sqrt{-3})$, and $R=\prod_{q\ge5,\,q\mid b}q$. The finitely many factors at 2 and 3 are absorbed in absolute constants. Suppose $L(A,s)$ has a simple zero at 1. For every prime $p>37$ inert in $M$, including $p\mid b$, one has
$$
 \#\Sha(A/\mathbf Q)[p^\infty]\operatorname{Reg}(A/\mathbf Q)
 \ll_\epsilon (2R)^{31/3+\epsilon}.                                      \tag{1}
$$
The Weyl estimate proved for the fixed Eisenstein angular character in the CM size page improves $31/3$ to $9$. The same proof keeps the smaller actual conductor and period. The group in (1) is finite by Gross–Zagier–Kolyvagin. No rank-one BSD formula enters the argument. Kobayashi's published CM theorem also identifies the $p$-adic valuation of the BSD quotient when $p\nmid b$. That valuation alone gives no real upper bound without control of its prime-to-$p$ denominators.

## A small discriminant satisfying the whole Heegner hypothesis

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

## The actual modular parametrization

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

## The real bound at the original prime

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
