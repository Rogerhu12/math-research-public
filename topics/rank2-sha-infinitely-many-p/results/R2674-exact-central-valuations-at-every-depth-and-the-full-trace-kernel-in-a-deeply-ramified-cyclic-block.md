# R2674 — Exact central valuations at every depth and the full trace kernel in a deeply ramified cyclic block

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-central-valuations-at-every-depth-and-the-full-trace-kernel-in-a-deeply-ramified-cyclic-block.md)。以下保留全部证明正文。

# Exact central valuations at every depth and the full trace kernel in a deeply ramified cyclic block

Let $E/\mathbb Q$ be the curve of R2, $y^2+y=x^3+x^2-2x$. Write $S_p(K)=\Sha(E/K)[p^\infty]$, $D_p(K)=S_p(K)_{\rm div}$, and $U_p(K)=S_p(K)/D_p(K)$. Let $R=\operatorname{rank}E(\mathbb Q)$, $d=\operatorname{corank}D_p(\mathbb Q)$ and $f=\dim_{\mathbb F_p}U_p(\mathbb Q)[p]$. At the primes used below $E(\mathbb Q)[p]=0$, so
$$
 s=\dim_{\mathbb F_p}\operatorname{Sel}_p(E/\mathbb Q)=R+d+f.
$$

## A cyclic block of any specified degree

Take $p$ on the density-one set of ordinary nonanomalous primes used in R2670, sufficiently large for the integral $p$-adic image to be $\mathrm{GL}_2(\mathbb Z_p)$. Given any integer $n\ge1$ and finite set of prescribed splitting places, there are infinitely many cyclic extensions $L/\mathbb Q$ of degree $p^n$ for which the following statements hold. Write $L_i/\mathbb Q$ for the subfield of degree $p^i$ and $B_i=\operatorname{Res}_{L_i/\mathbb Q}E$.

1. For every character $\chi$ of $\operatorname{Gal}(L/\mathbb Q)$ of exact order $p^i$, $i\ge1$,
   $$
      v_p(L_{\rm alg}(E,\chi,1))=\frac{s}{\varphi(p^i)}.
      \tag{1}
   $$
   The primitive modular-symbol normalization is that of R2670. The sum of the valuations over all nontrivial characters is $ns$. In the construction (1) holds for **every** choice of the new character of order $p^n$ nontrivial of exact local order $p^n$ at every designated prime, as well as for every nontrivial power of that character.
2. At $L_i$ the point group and full usual mod-$p$ Selmer group are the old ones. The inclusion on the entire usual primary group has image $p^i S_p(L_i)$, identifies the divisible subgroups, and adds exactly $i$ to the exponent of each nonzero elementary divisor of $U_p(\mathbb Q)$, with no additional factors. In addition the **entire** group $\operatorname{Gal}(L_i/\mathbb Q)$ acts trivially on $S_p(L_i)$ and on every $\operatorname{Sel}_{p^m}(E/L_i)$, $m\ge1$.
3. Each faithful trace kernel $A_i=\ker(B_i\to B_{i-1})$ and each full trace kernel $C_i=\ker(B_i\to E)$ has analytic and Mordell–Weil rank zero, finite whole $\Sha$, trivial ordinary $p$-primary $\Sha$, and satisfies the $p$-part of the full rank-zero BSD formula. In particular this calculates the $p$-primary of a full trace kernel with its actual integral permutation lattice. Replacing this lattice by the direct sum of the faithful rational constituents without an isogeny correction would not by itself prove the assertion.

The block can replace the prime-degree block at every stage of R2670. Thus one can prescribe any finite exponents $n_j\ge1$ and obtain a single totally real abelian extension with finite cyclic stages of degrees $\prod_{j\le k}p_j^{n_j}$, the $p_j$ distinct. All mixed old-nontrivial times new-nontrivial central values are units at the new prime. The $p_j$ split completely throughout this extension, its finite stages have constant rational points, it has the Northcott and finite local degree properties of R2670, and its maximal divisible $r$-primary group is precisely the original one at every prime $r$.

## Simultaneous high precision at the critical primes

Let $F$ be an old cyclic field of degree $h$ prime to $p$ as in R2670, or set $F=\mathbb Q$. At an induction stage choose $p$ split in $F$, outside the same finite exceptional sets as there, so that $S_p(F)$ and $\operatorname{Sel}_p(E/F)$ are the restrictions of the rational groups and all old nontrivial central algebraic values are units at $p$. Let $B$ be a finite set of rational primes at which the new block is to split, including $p$, the bad primes and primes ramified in $F$. Choose an integer $M\ge n$ with $M(p-1)>s$. We construct $s$ distinct good primes $q$ at which evaluation identifies the original usual $\operatorname{Sel}_p$ with the direct sum of its one-dimensional unramified local lines. At each $q$ impose
$$
  \rho_{p^M}(\mathrm{Fr}_q)\ \sim\
     \begin{pmatrix}1&1\\0&1\end{pmatrix},
  \qquad \mathrm{Fr}_q|_F=\text{a generator}.
  \tag{2}
$$
In particular $q\equiv1$ and $a_q\equiv2\bmod p^M$. Each $b\in B$ is required to be a $p^n$-th power modulo $q$. The primes $q$ split in each other's degree-$p^n$ coordinate fields: in each pair, the class of either prime in the degree-$p^n$ quotient of the other's cyclotomic Galois group is trivial.

Here are details ensuring independence of the high precision and the Selmer rows. Let $V=E[p]$ and let $H/\mathbb Q(V)$ be the field of the residual Selmer cocycles, as in R2670. Its kernel is an $\mathbb F_p$-submodule of $V^s$, with $-I$ acting as $-1$. At the next choice form $W$ by adjoining to $\mathbb Q(\mu_{p^M})$ the $p^n$-th roots of $B$ and all earlier critical primes, together with the previous degree-$p^n$ coordinate fields. This extension is abelian over $\mathbb Q(\mu_{p^M})$. Its further degree over that cyclotomic field is a power of $p$. The group $\mathrm{SL}_2(\mathbb Z/p^M)$ is perfect for $p\ge5$: elementary upper and lower transvections generate it, and commutation with $\operatorname{diag}(a,a^{-1})$ produces all of them upon taking $a^2-1$ a unit. Thus $\mathbb Q(E[p^M])$ and $W$ are disjoint over $\mathbb Q(\mu_{p^M})$. The old $F$, of prime-to-$p$ degree and unramified at $p$, is disjoint from their compositum: any abelian prime-to-$p$ quotient factors through the residual determinant. Consequently the transvection in (2) is compatible with the identity on $W$ and with the desired generator on $F$.

In $J=\mathbb Q(E[p^M])WF$ one can likewise lift $-I$ to the **scalar** $-I$ modulo $p^M$ and to the identity on $WF$. It acts trivially by conjugation on $\operatorname{Gal}(J/\mathbb Q(V))$, by checking the two projection maps. On the other hand it acts by $-1$ on $\operatorname{Gal}(H/\mathbb Q(V))$. Their common quotient has exponent $p$ and bears both actions, so is zero. Therefore $H$ and $J$ are disjoint over $\mathbb Q(V)$. If a nonzero class has not been detected by the previous rows, its restriction to $\mathbb Q(V)$ is nonzero by the central scalar cohomology argument and its image is all of $V$ by irreducibility. We may freely alter a lift of the transvection on $H$ to obtain nonzero coinvariant evaluation. Chebotarev and induction give the claimed square evaluation isomorphism. The identity on all previous coordinate fields and the splitting of the previous rational primes' radicals give the two directions of the cross-splitting condition.

Finally add two or more distinct silent primes $u$ at which residual Frobenius is $-I$, the old field $F$ splits, $u\equiv1\bmod p^n$, and all $b\in B$ are $p^n$-th powers. Require mutual coordinate splitting in both directions with all the preceding primes, including preceding silent primes. This uses the same construction with $-I$ in place of the transvection and no Selmer row requirement. The choices are infinite even after excluding any finite list. Write $T$ for the critical primes and $D$ for the full squarefree conductor. Every choice of full-local-order character at all its coordinates yields a totally ramified cyclic field of degree $p^n$, split at $B$.

## The squarefree coefficient and the other coefficients

Let $\theta$ be the integral plus-symbol theta element projected to the product of the degree-$p^n$ cyclic coordinates at all primes of $D$, in variables $X_v=g_v-1$. Work with its unique representative of individual degrees less than $p^n$ obtained by the monic relations $(1+X_v)^{p^n}-1=0$. The coefficient of $\prod_{q\in T}X_q$ (with all silent powers zero) is a unit modulo $p$.

We justify the residual reciprocity claim at this precision. The ordinary classical mod-$p$ Selmer group with the transverse condition at all $q\in T$ is zero: relaxing at $T$ adds nothing by surjectivity of evaluation and global duality, and intersecting with the transverse lines forces the strict condition, whose group is zero by injectivity. The group strict at $p$ and transverse at $T$ is also zero. The mod-$p$ relaxed-at-$p$ group with these transverse conditions is one-dimensional by the core-rank-one formula. By primitivity and the core vertex property of the mod-$p$ Kolyvagin system, its component here generates that line. In particular its singular localization at $p$ is nonzero. This is the residual form of the stub-generator theorem used in R2670; see Mazur–Rubin, *Kolyvagin systems*, §§4.4–4.5, and Kim, §§2.4–2.5. Equivalently apply Kim Proposition 2.9 at $I_{\prod q}$ and reduce the core generator. The local structures are cartesian at these primes: the finite and transverse lines lift freely at coefficient levels dividing the modulus, since the Frobenius coinvariant module there is free of rank one (a unit off-diagonal entry and determinant of $\mathrm{Fr}-1$ zero modulo the modulus). The usual finite conditions propagate at good primes, at $p$ where $E(\mathbb Q_p)[p]=0$, and at bad primes of Tamagawa index prime to $p$. Kim Theorem 3.11, reduced modulo $p$ with $t=0$, now gives the nonzero mixed logarithm coefficient at $\prod q$. Projection from the full support to $\prod q$ multiplies by the silent Euler factors $a_u-2\equiv-4\bmod p$. Passing from coordinates of degree $p$ to those of degree $p^n$ does not affect the first-power coefficients modulo $p$: they are the discrete logarithms reduced modulo $p$.

The additional splitting is decisive. If $X_q$ is set equal to zero for any critical $q$, projecting away that coordinate multiplies the smaller theta element by the scalar $a_q-2$. Indeed $q$ splits in every remaining coordinate, so the two Frobenius terms in the horizontal norm relation are both $1$. It follows that every coefficient of $\theta$ in a monomial missing at least one critical variable belongs to $p^M\mathbb Z_p$. This is a coefficientwise assertion: projection with $X_q=0$ preserves the chosen monomial basis in all other variables.

Take any character of order $p^i$, with all local entries of exact order $p^i$, $1\le i\le n$. In a fixed embedding at $p$, write $X_v=\zeta_{p^i}^{b_v}-1$ with $p\nmid b_v$, so that $v_{\pi_i}(X_v)=1$ for $\pi_i=\zeta_{p^i}-1$. The omitted-variable terms have valuation at least $M\varphi(p^i)>s$. Among the terms with all critical variables, the sole one of degree $s$ is $\prod_{q\in T}X_q$, with a unit coefficient. All the remaining terms have valuation at least $s+1$. This gives (1) for the entire set of choices and powers. For nontrivial old $\lambda$ each new nontrivial power reduces to $1$ at $p$, and the Euler multipliers are $2-z-z^{-1}$ with $z=\lambda(q)\ne1$ at a critical place and $-4$ modulo $p$ at a silent one. The old-order roots remain distinct on reduction. R2670's mixed unit calculation thus applies unchanged.

## Faithful and full trace lattices

All the adjacent faithful trace kernels over the successive base fields have vanishing $p$-Selmer by the local argument of R2666 and R2670. Indeed the critical places are totally ramified at every stage with residue degree one, and restriction preserves the original mod-$p$ evaluation isomorphism. All bad and $p$-adic places split completely, the two silent places have different residue characteristics, and no other place changes the finite local condition. Applying that argument gives the point and finite-elementary-divisor assertions of 2. It gives the actual $p$-primary vanishing of each $A_i$ over $\mathbb Q$ by Shapiro. In particular the use of deeper Frobenius specifications has not replaced the usual local conditions by a narrower group.

Let $G_i=\langle g\rangle$ be cyclic of order $p^i$ and give $\mathbb Z[G_i]$ its permutation basis. The integral lattice for $A_i$ is
$$
 I_i=\ker\big(\mathbb Z[G_i]\to\mathbb Z[G_{i-1}]\big)
       =(g^{p^{i-1}}-1)\mathbb Z[G_i].
$$
It is free of rank one over $\mathbb Z[\zeta_{p^i}]$, via multiplication by the displayed generator from the quotient by $\Phi_{p^i}(g)$. Its contragredient is integrally isomorphic to itself: the trace pairing identifies it with the codifferent with conjugate action, and the codifferent of this monogenic cyclotomic order is principal. Complex conjugation then gives the required action convention. Thus $A_i^\vee\simeq A_i$ as abelian varieties, using the principal polarization of $E$; no choice of a principal polarization on $A_i$ is required.

The lattice for $C_i$ is the ordinary augmentation ideal $(g-1)\mathbb Z[G_i]$. Its dual is the quotient of the permutation lattice by the diagonal lattice. Multiplication by $g-1$ induces an integral isomorphism from that quotient to the augmentation ideal. Geometrically this gives
$$
                C_i^\vee=B_i/E\xrightarrow[\sim]{\,g-1\,} C_i.
 \tag{2a}
$$
Here $E$ enters $B_i$ diagonally. The two sorts of kernels and their duals have no rational $p$-torsion, since $E(L_i)[p]=0$. In fact the kernels have no rational points other than zero since $E(L_i)=E(\mathbb Q)$ and $E(\mathbb Q)$ has no torsion by R2. Their rank-zero regulators are $1$.

Every nontrivial character is nonvanishing by (1). The abelian-character theorem of Kato, in the form of Stein Theorem 1.1(2), shows each of the two sorts of trace kernels has finite whole $\Sha$. As in R2670, away from $p$ use the integral prime-to-group-order projectors and the finiteness of the finitely many character components. At $p$ rationalize the Tate modules and use cofinite generation. This step proves finiteness of the full trace kernel's $p$-primary group but has not yet computed its order.

### Components

At a designated ramified prime $v$ the residue characteristic differs from $p$, $E$ has good reduction, and inertia acts transitively on the $p^i$ embeddings of $L_i$. Hence inside $B_i[p^\infty]$, inertia-invariant points are exactly the constant tuples $(P,\ldots,P)$ of geometric $p$-power torsion of $E$. The faithful trace to $B_{i-1}$ sends them to constant tuples with entries $pP$, and the full trace sends them to $p^iP$. This gives
$$
 A_i[p^\infty]^{I_v}=E[p],\qquad C_i[p^\infty]^{I_v}=E[p^i]
 \tag{3}
$$
with their actual Frobenius actions on $P$.

For either variety $Y$ these are also the geometric $p$-primary component groups. Over the maximal unramified henselian extension the points of the identity component of the Néron model are $p$-divisible: multiplication by $p$ is invertible on the formal kernel, and is surjective on the geometric points of the smooth connected special fiber. Its $p$-primary torsion is consequently divisible; by (3) it is contained in a finite group, hence zero. Reduction to the component group is surjective over the strictly henselian ring, and the $p$-divisibility just proved gives $\Phi_Y(\overline{k}_v)[p^\infty]=Y[p^\infty]^{I_v}$ equivariantly. Thus (2) gives
$$
  v_p(c_q(A_i))=1,\quad v_p(c_q(C_i))=i\qquad(q\in T).
 \tag{4}
$$
Indeed a transvection with unit off-diagonal has a single free fixed line at each level up to $M$. At a silent place Frobenius has no fixed $p$-torsion, so both valuations are zero. At places away from the designated ramification and the original bad places there is good reduction by the unramified good-reduction criterion, including at $p$ where there is complete splitting. At the original bad places the extension splits, and the trace kernels are isomorphic locally to powers of $E$, whose component numbers are prime to $p$. Consequently the valuations of the entire component products for $A_i$ and $C_i$ are $s$ and $is$, respectively.

### Periods and the leading values

For either trace lattice let $b$ be its rank. The ratio between the real Néron period of its corresponding variety $Y$ and $\Omega_E^b$ is an algebraic $p$-adic unit at each embedding, up to a sign. To check the integral qualification, choose a global generator of the Néron top-differential lattice over $\mathbb Z$. Over $L_i$ the split coordinates and a $\mathbb Z$-basis of the trace lattice identify the kernel with $E^b$. The pullback of the top differential is $u$ times the product of the Néron differentials of $E$, for $u\in L_i^\times$. Since $p$ splits completely, at every place over $p$ this split identification and its inverse extend integrally over $\mathbb Z_p$ (equivalently use the split permutation coordinates of the good abelian schemes). Thus $u$ is a $p$-adic unit at every such place. At a real embedding the same integral lattice identification is an isomorphism of real varieties, so the full real period ratio is the real absolute value of $u$, including the real connected components on both sides. A normalization using the identity components alone only changes powers of two. The primitive Gauss sums are also units at $p$, since the conductors are prime to $p$ and the product with the conjugate Gauss sum is the conductor up to sign.

By Artin factorization, the central value of $A_i$ is the product of the $\varphi(p^i)$ faithful values. That of $C_i$ is the product at all nontrivial characters through $L_i$. Equation (1) and the period calculation give, in the usual rank-zero normalization,
$$
 v_p\!\left(\frac{L(A_i,1)}{\Omega_{A_i}}\right)=s,\qquad
 v_p\!\left(\frac{L(C_i,1)}{\Omega_{C_i}}\right)=is .
 \tag{5}
$$
The products are algebraic under these normalizations; the full conjugate orbits pair their Gauss sums in rational conductor factors. The valuations are independent of the chosen embedding at $p$.

For $A_i$, its usual $\Sha[p^\infty]$ is already zero, its rational torsion and its dual's torsion are prime to $p$, and (4) accounts for the entire valuation in (5). This proves the $p$-part of the rank-zero BSD formula for $A_i$. The variety $C_i$ is $\mathbb Q$-isogenous to $\prod_{k=1}^i A_k$ by the decomposition into rational cyclotomic lattices. The rank-zero BSD quotient is invariant under isogeny for abelian varieties with finite $\Sha$; this is the isogeny formula of Tate and Milne, *Arithmetic Duality Theorems*, I, §7, proof of Theorem 7.3. The formula compares the entire arithmetic quotients, so one can take a single prime valuation without assuming the conjectural leading-value equality at any other prime. We have verified the finiteness hypothesis for both sides and the $p$-part for every factor. It follows that $C_i$ satisfies the $p$-part as well. Its torsion and dual torsion have no $p$-part, and its actual integral component product contributes $is$. Comparing with (5) therefore proves
$$
                 \Sha(C_i/\mathbb Q)[p^\infty]=0 .
 \tag{6}
$$
Finally $g-1$ on $B_i$ factors through $C_i$, which has zero $p^m$-Selmer for every $m$ by its point group and (6). Functoriality and Shapiro show that $g-1$ acts as zero on the full groups stated in 2. This gives the asserted full cyclic action, strengthening the adjacent-group computation.

## Use and scope of the rank-zero formulas

For an old cyclic stage $F$, R2670's argument over $F$ applies to the whole new block. At an old-inert critical prime the new residual unipotent is raised to the prime-to-$p$ power $h$, leaving its coinvariant line unchanged, and unramified restriction is multiplication by $h$ on that line. Along a totally ramified string the residue fields then stay fixed. All silent primes split in $F$. Thus the exact usual groups are the same as in 2, starting at $F$. In particular restriction from the pure new $L_i$ to $FL_i$ is an isomorphism on the entire $p$-primary: it is split injective by the prime-to-$p$ degree and its complementary summand has corank and finite order valuation zero by the identical finite-factor and divisible-corank formulas. The mixed $p$-adic unit calculations apply to all lower nontrivial orders. The cyclic compositum has degree $hp^n$. Induction gives the claimed common tower, requiring splitting at the earlier study primes and at successively more rational places as in R2670. To impose Northcott when the step is not prime, take infinitely many pairwise linearly disjoint candidate cyclic blocks over $F$, for example by varying a totally ramified silent prime outside all earlier candidate supports at every choice. Every nontrivial intermediate field in that candidate ramifies at this new prime, so intersections with preceding candidates are $F$. Each algebraic number outside $F$ of bounded absolute degree and height thus belongs to at most one candidate. The finite exclusion argument applies with degree bound $[F:\mathbb Q]p^n$. At each fixed prime there is still at most one non-coprime finite block, and the direct-sum argument of R2670 gives the same equality of maximal divisible groups over the union.

In the pure block the ratio of finite reduced usual groups has $p$-valuation $if$ at $L_i$. The product of the nonidentity algebraic central values has $p$-valuation $is$, hence the difference of these two exponents is $i(R+d)$. Relative canonical heights on $E(L_i)=E(\mathbb Q)$ scale the base Mordell–Weil regulator by $p^{iR}$. Thus a comparison that uses the finite reduction in place of the full conjecturally finite group would still leave $id$. The unconditional rank-zero BSD identities proved here explain why their terms allow arbitrary $d$: every extra residual Selmer coordinate requires another genuinely ramified critical place, contributing exactly one to the component valuation of every faithful factor. The full trace kernel contributes $i$ at that same place. Its isogeny comparison with the faithful parts is an equality for every possible $d$. To force $d=0$ at infinitely many of the varying primes requires control of the rational identity component beyond these nontrivial rank-zero factors.

Primary sources: B. Mazur and K. Rubin, [*Kolyvagin systems*](https://doi.org/10.1090/memo/0799), Chapters 4–5, and [*Diophantine stability*](https://arxiv.org/abs/1503.04642); C.-H. Kim, [*The structure of Selmer groups and the Iwasawa main conjecture for elliptic curves*](https://arxiv.org/abs/2203.12159), §§2–3; D. Kriz and A. C. Nordentoft, [*Horizontal p-adic L-functions*](https://arxiv.org/abs/2310.20678), including the horizontal norm relations and Theorem 5.14; W. Stein, [*Shafarevich–Tate groups of nonsquare order*](https://wstein.org/papers/nonsquaresha/final2.pdf), Theorem 1.1(2); J. S. Milne, [*Arithmetic Duality Theorems*](https://www.jmilne.org/math/Books/ADTnot.pdf), I, §7.
