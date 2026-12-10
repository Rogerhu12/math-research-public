# R1620 — One rational Mordell-Weil residue for all study primes of an orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md)。以下保留全部证明正文。

# One rational Mordell–Weil residue for all the study primes on a Heegner orbit

Let $E/\mathbf Q$ be $y^2=x^3+225$, of conductor $N=24300$, with complex multiplication by $\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$. Fix a rational modular parametrization $\phi:X_0(N)\to E$ normalized at the cusp at infinity. Fix an imaginary quadratic field $F$ in which $2,3,5$ all split, for instance $F=\mathbf Q(\sqrt{-239})$. In particular $F\ne K$, and its units are $\{\pm1\}$. Fix one of the primitive cyclic $N$-isogeny markings, that is, an ideal $\mathfrak n$ of $\mathcal O_F$ with $\mathcal O_F/\mathfrak n=\mathbf Z/N$. Everything below uses this same fixed modular parametrization and marking.

Write $F[c]$ for the ring class field of conductor $c$ and $P[c]\in E(F[c])$ for the image of the marked conductor-$c$ Heegner point. At every good rational prime $\ell$ inert in both $F$ and $K$, outside the discriminants, put
$$
 m=\ell+1,\quad G=\operatorname{Gal}(F[\ell]/F[1])=\langle\sigma\rangle,\quad
 D=\sum_{j=0}^{m-1}j\sigma^j,\quad
 Y=\sum_{s\in S}sP[\ell].
$$
Here $|G|=m$ and $S$ is a set of lifts of the Hilbert class group in $\operatorname{Gal}(F[\ell]/F)$. The CM newform has $a_\ell=0$. Thus $N_GY=0$ as an equality of points, and $(\sigma-1)D=m-N_G$. Fix a finite set of excluded primes depending just on $E,F,\phi$. In particular we exclude $2,3,5$, primes of the discriminant and class number of $F$, fixed cuspidal and bad reduction factors, and the finite exceptions to the CM image and Mordell–Weil saturations used below. Put
$$
 M_\ell=\prod_{\substack{p\mid\ell+1\\p\ {\rm outside\ the\ fixed\ set}}}p .
$$
A prime occurs once however high its power in $\ell+1$.

There is a unique class
$$
 \mathcal P_\ell\in E(\mathbf Q)/M_\ell E(\mathbf Q),
 \qquad
 \mathcal P_\ell=DY\quad\hbox{in } E(F[\ell])/M_\ell E(F[\ell]).       \tag{1}
$$
Its reduction at $\ell$ is zero in $E(\mathbf F_\ell)/M_\ell E(\mathbf F_\ell)$. For every $p\mid M_\ell$ one has
$$
 \mathcal P_\ell\ne0\bmod p
 \quad\Longrightarrow\quad
 \operatorname{Sel}_p(E/\mathbf Q)=E(\mathbf Q)/pE(\mathbf Q),
 \qquad \Sha(E/\mathbf Q)[p^\infty]=0.                               \tag{2}
$$
Thus both coordinates of one actual rational point modulo $M_\ell$ test the entire radical on this auxiliary prime. The formula below reads those coordinates at two auxiliary Frobenius elements. The result uses the coefficient-$225$ curve itself. The modular curve here and the fixed compact quaternionic curve used for the divided Heegner Taylor coefficient are different sources.

## The local comparison and the rational Selmer constraints

We give the finite-level argument also at $p^a$. We use the construction and the local comparison in [B. Howard, The Heegner point Kolyvagin system, §1.7, Lemmas 1.7.1–1.7.3 and Proposition 1.7.4](https://doi.org/10.1112/S0010437X04000569). For a squarefree product $n$ of auxiliary primes inert in $F$ with
$$
                     a_q=0,\qquad p^a\mid q+1\qquad(q\mid n),
$$
let $D_n$ be the product of the cyclic derivatives. The class $\kappa_n\in H^1(F,E[p^a])$ restricts to the actual Kummer image of the sum of the Hilbert coset representatives applied to $D_nP[n]$. It is finite away from $n$ and transverse at primes of $n$. At an additional admissible prime $v$ the unramified value of $\kappa_n$ at Frobenius and the transverse value of $\kappa_{nv}$ at a generator of tame inertia correspond under an invertible linear map. The assertion holds at the indicated precision by reduction of the local integral comparison. At the rational Frobenius with eigenvalues $+1,-1\bmod p^a$, each eigenspace of the unramified local condition over $F_v$ is a line over $\mathbf Z/p^a$. Passing from the unramified value to the transverse value reverses the complex-conjugation sign. Indeed rational Frobenius acts by inversion on the cyclic $p^a$ inertia quotient, and the local map on the values in $E[p^a]$ commutes with Frobenius. In Howard's formula the isomorphism comes from reduction, projection to the $p$-primary subgroup and $p^{-M_v}(a_v-(v+1)\operatorname{Fr}_v)$ before identification with the Kummer quotient. It preserves the Frobenius splitting. Local duality pairs the finite and the transverse lines of matching complex-conjugation sign perfectly. Their descriptions use the unique prime of $F$ above the rational auxiliary prime.

Here is why these local formulas and their use at auxiliary primes apply for this CM curve. Over $F K$ the image contains the squares of the full CM Cartan on $E[p^a]$ for all sufficiently large $p$; this follows from CM reciprocity away from the fixed conductor and the at most quadratic extension of $K$. Its two characters over $\overline{\mathbf F}_p$ are distinct, and an element of $G_F$ outside $G_K$ exchanges them. Thus $E[p]$ is absolutely irreducible over $G_F$. The division image over $F$ contains a central scalar different from one modulo $p$, for example the scalar $4$ for large $p$. The same scalar argument works over the full $p$-adic division field: its Galois cohomology with coefficients $E[p]$ vanishes in degree one. The Weil pairing already contains the necessary cyclotomic extension. Ring class fields are abelian over $F$, so $E(F[n])[p]=0$: a nonzero invariant subspace would be the whole residual representation, forcing that absolutely irreducible two-dimensional representation to factor through an abelian group. Restriction for the Kummer descent is consequently an isomorphism onto invariants at the torsion level. These properties replace the surjectivity checks in the construction; no full linear group image is attached to a CM curve. The geometric norm and reduction formulas are the classical ones on $X_0(N)$, with the fixed optimal marking. The local Kummer conditions at the fixed old primes agree with the propagated conditions outside the stated finite exceptional set.

We will use the following consequence of Chebotarev, with the elementary proof of [Howard, Lemma 1.6.2](https://doi.org/10.1112/S0010437X04000569). Given nonzero residual global classes in prescribed opposite conjugation eigenspaces, an auxiliary prime can detect both at once. One may also specify just one of the two classes. Require Frobenius to equal complex conjugation on $F K(E[p^a])$. This forces inertia in both quadratic fields, $a_v=0$, and $v=-1\bmod p^a$. The restrictions of the classes to the division field are nonzero by the scalar vanishing just proved. On its residual elementary abelian translation group the evaluations on the conjugation-fixed subspace land in the respective lines. They are nonzero there by absolute irreducibility: otherwise the full image of the corresponding cocycle would lie in a single line. Two proper linear kernels do not cover this subspace. The square of a lift of conjugation can therefore be chosen to give both required evaluations, since $p$ is odd. Chebotarev gives infinitely many such primes outside the ramification of the classes. This argument concerns unrestricted $H^1$ and also applies to a class transverse at the previously chosen primes.

Write $A=\mathbf Z/p^a$. Suppose the usual $\operatorname{Sel}_{p^a}(E/\mathbf Q)$ contains a copy $U$ of $A^d$ with $d\ge \omega(n)+2$, where $\omega(n)$ counts the prime factors. Then
$$
                               \kappa_n=0 .                           \tag{3}
$$
Regard $U$ by restriction as a submodule of the positive part over $F$. Requiring its localization to vanish at $j$ of the admissible primes imposes at most $j$ linear rows over $A$, because the positive finite condition at each is one line. If $j<d$, the simultaneous kernel contains an element of full order $p^a$, by Smith reduction of those rows. Its image in residual cohomology is nonzero. More explicitly, multiplication by $p^{a-1}$ followed by the inverse of the natural inclusion of $H^1(F,E[p])$ detects it; this inclusion is injective since there is no rational $p$-torsion. It agrees with reduction of the original class.

First suppose the negative component of $\kappa_n$ is nonzero. Multiply it by a suitable $p$-power to get a nonzero class killed by $p$; this is the image of a residual class by the coefficient exact sequence. Choose a full-order $x\in U$ vanishing locally at all primes of $n$. By the preceding Chebotarev statement pick $v$ where the negative residual class has nonzero finite value and $x$ has a primitive positive finite value. The positive component of the corresponding multiple of $\kappa_{nv}$ has nonzero singular value at $v$, by the finite-to-transverse relation. The local pairing with $x$ is nonzero there. At $n$ the localization of $x$ is zero; at every other place both local conditions are finite and self-orthogonal. This contradicts global reciprocity. For the positive component of $\kappa_n$, first choose an auxiliary $v$ detecting a nonzero order-$p$ multiple. The negative component of $\kappa_{nv}$ is then nonzero by the same comparison. Apply the previous argument, now requiring $x$ to vanish at both $n$ and $v$. There are fewer than $d$ such rows, so a primitive positive $x$ still exists. This proves (3). The use of sign components just projects the local comparison on the two lines and does not require a global automorphism manufactured from a local comparison map.

In particular a free rank-three subgroup over $A$ suffices for one conductor prime and a free rank-four subgroup for two. If the usual $p$-primary group of the rank-two curve is infinite, its Selmer corank is at least four by the $p$-parity theorem and the positive global root number. Thus the actual one- and two-prime derivatives vanish at every precision $p^a$ dividing all the indicated $q+1$. For the radical statement (2) only the elementary residual alternative $d=2$ or $d\ge3$ is needed.

## Descent to the two rational generators

The conductor-one Hilbert trace of $P[1]$ is torsion: the Gross–Zagier formula expresses its height using $L'(E/F,1)$, which vanishes because $L(E,s)$ itself has order two at the center. Thus $\kappa_1=0$ outside fixed torsion factors. For $n=\ell$, the singular local value of $\kappa_\ell$ at $\ell$ is zero by the comparison with $\kappa_1$. Its transverse local condition has zero intersection with the finite condition, so $\operatorname{loc}_\ell\kappa_\ell=0$. At all other places the class is finite.

Its sign is positive. Complex conjugation on an $N$-isogeny exchanges its two ideal markings, which on the ring class orbit is $W_N$ followed by the class of the level ideal. On the elliptic quotient $W_N$ acts by $-1$ because the sign of $L(E,s)$ is $+1$ in weight two. The translation from the cusp normalization is fixed cuspidal torsion. Conjugating $D$ replaces $\sigma$ by $\sigma^{-1}$ and yields $-D$ modulo $p^a$ since $m=0$ there. The Hilbert trace removes the residual level-ideal translation: $DP[\ell]$ is already invariant under $G$ modulo $p^a$ by the norm identity. This proves the sign on the actual descended class. Restriction and corestriction across $F/\mathbf Q$, of degree two, identify it with a unique class in the usual $\operatorname{Sel}_{p^a}(E/\mathbf Q)$.

Take $a=1$. If $\dim\operatorname{Sel}_{p}(E/\mathbf Q)\ge3$, the class is zero by (3). Otherwise the two independent rational points exhaust that Selmer group by the Kummer sequence. In either case $\kappa_\ell$ is the Kummer image of a unique rational point class modulo $p$. The restriction to $F[\ell]$ equals the Kummer image of $DY$. The absence of $p$-torsion there makes the rational point class unique even from that restriction. Its localization at $\ell$ is zero; the kernel of reduction of $E(\mathbf Q_\ell)$ is pro-$\ell$, giving the asserted zero in the reduction quotient. The Chinese remainder theorem proves (1) for all $p\mid M_\ell$ at once. A nonzero class at a prime forces the dimension-two case, proving (2). Replacing the generator of $G$ rescales each derivative modulo $M_\ell$ by an invertible scalar; changing the Hilbert lifts does not change it modulo $M_\ell$.

## Two simultaneous reduction coordinates

Fix a basis $P,Q$ of $E(\mathbf Q)$ modulo torsion. Write $\mathcal P_\ell=xP+yQ\bmod M$ with $M=M_\ell$. Put $B=F[\ell]K(E[M])$. Over $FK$ this is abelian, since each factor is abelian over its own quadratic base. Over $B$ the joint translation image for a choice of $M$-division points of $P,Q$ is the whole $E[M]^2$.

Indeed, for each $p\mid M$ its image is stable under the CM Cartan squares. Their $\mathbf F_p$-algebra is $\mathcal O_K/p$, including both idempotents in the split case. Any proper image in $E[p]^2$ would annihilate a nonzero linear combination of the two Kummer classes in one CM factor. Restriction from $FK$ to $B$ is injective on $H^1(FK,E[p])$: the quotient Galois group is abelian, acts through the division character and contains an element acting as an invertible scalar different from one. A nonzero indicated combination cannot vanish over $FK$ by Kummer theory there. In detail, $P,Q$ are $\mathcal O_K$-independent, by conjugating a relation and using their rational independence. Their $\mathcal O_K$-span has finite index in its saturation in the fixed group $E(FK)$ modulo torsion, and the primes of that index were excluded. This proves fullness in each $p$-factor. The factors for distinct $p$ have coprime exponents, hence the simultaneous image is their product.

Choose $T\in E[M]$ of exact order $M$. There exist two good degree-one primes, over rational primes splitting completely in $B$, with Frobenius translations $(T,0)$ and $(0,T)$ respectively. Use Chebotarev in the one joint division field, choosing the place above each rational prime. At either place $v$ let $\pi_v$ be the marked CM value of arithmetic Frobenius. It is $1\bmod M\mathcal O_K$. Then the two actually reduced points are
$$
       \left[\frac{\pi_v-1}{M}\right]\overline{DY}
                   =x\bar T \quad\text{and}\quad y\bar T,            \tag{4}
$$
respectively. Indeed on the residue of any division point of the rational combination the operator $\operatorname{Fr}_v-1$ is the indicated translation. The difference between $DY$ and the rational combination is $M$ times a point defined over $F[\ell]$; its reduction is fixed by Frobenius and contributes zero. This proves (4) without a separate probe pair for each rational prime dividing $M$. No upper bound on the two probe norms is needed here.

Finally, the distinct cyclic cohomology obstruction of $Y$ itself should not be substituted for (1). Its class in $\ker(N_G)/(\sigma-1)E(F[\ell])$ is a class in $H^1(F[1],E)$ killed by $m$. At good unramified places this class is locally trivial by smooth reduction and Lang's theorem. At $\ell$ reduction of $Y$ is Frobenius of the conductor-one Hilbert trace, by the Heegner reduction relation, so its prime-to-$\ell$ order divides a fixed torsion order. The formal kernel at $\ell$ is pro-$\ell$. At bad places, unramified local cohomology is killed by the fixed component groups. Thus away from fixed primes this obstruction is in the usual $\Sha(E/F[1])$. On the other hand, when $dY=(\sigma-1)Z$ holds one gets $dDY=mZ-N_GZ$, with a potentially nonzero Mordell–Weil norm modulo $m$. Formula (1) retains that norm information. Proving that the two coordinates in (4) have a nonzero component for infinitely many distinct $p$ remains necessary to obtain the original infinitude statement by this construction.
