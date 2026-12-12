# R2289 — Integral transverse Selmer transitions and simultaneous optimal Kurihara components on one conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-integral-transverse-selmer-transitions-and-simultaneous-optimal-kurihara-components-on-one-conductor.md)。以下保留全部证明正文。

# Integral transverse Selmer transitions and simultaneous optimal Kurihara components on one conductor

For $E=389\mathrm a1$ we allow any number $t$ of distinct tame auxiliaries, each with a single Frobenius Jordan block at each prescribed study prime and depth. We give the exact transition law of the complete finite Selmer module on imposing one new transverse local condition. Iterating it computes the distribution of the valuation of the genuine $t$-fold modular-symbol coefficient with respect to successive prime densities. For any finite set of sufficiently large good ordinary non-anomalous study primes, all of the individual optimal Fitting exponents at a specified $t$ and the several chosen depths are attained at **one common conductor** with positive successive density. At many auxiliary factors there is actual simultaneous nonvanishing even modulo all the selected study primes. The minimum number of factors, rather than the existence of nonvanishing somewhere at high degree, measures the original Selmer dimensions.

The [two-place Fitting identity](../notes/2026-12-12-one-mixed-modular-symbol-integer-reads-the-usual-primary-lengths-at-several-primes-on-the-same-conductor.md) verifies the integral main conjecture, its normalization, and the fixed nonzero example at $5$. The [two-place alternating-form computation](../notes/2026-12-12-the-regulator-index-at-nonprimitive-auxiliary-pairs-and-a-circle-limit-for-the-usual-primary-group.md) gives pointwise results when the two rational-point rows have a cyclic defect. We use successive Chebotarev limits below. The innermost limit is over the last prime while all earlier primes are fixed, followed in reverse order by the limits over the earlier primes. Equal-cutoff multivariable limits would require additional uniformity.

## The genuine top component at every number of primes

Use the same real Néron-period-normalized symbols, common denominator $D_E$, and a primitive root at each auxiliary. For a squarefree product $d=\ell_1\cdots\ell_t$ of good primes set
$$
  M(d)=D_E\sum_{u\in(\mathbf Z/d)^\times}
            [u/d]^+_E\prod_{\ell\mid d}\operatorname{ind}_{g_\ell}(u)
       \in\mathbf Z.                                                 \tag{1}
$$
Take least nonnegative indices. For $d=1$ use $D_E[0]^+_E=0$. At $p^e$ with $p\nmid D_E$, put $R_e=\mathbf Z/p^e$. Require each auxiliary's Frobenius to be conjugate to $J=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ over $R_e$. Thus $\ell\equiv1\bmod p^e$ and $E(\mathbf F_\ell)[p^e]$ is free cyclic. Write $S_e(d)$ for the Selmer group on $E[p^e]$ with classical conditions away from $d$ and transverse conditions at all $\ell\mid d$. At our ordinary non-anomalous $p$ with full image, outside the fixed Tamagawa and denominator exceptions,
$$
       \min(e,v_p(M(d)))=\min(e,\operatorname{length}S_e(d)).        \tag{2}
$$

Here is the normalization for $t>2$. Map the local $p$-Sylow generators to $1+X_i$ in $A_t=R_e[X_1,\ldots,X_t]/(X_1^2,\ldots,X_t^2)$. Because $p^e\mid\ell_i-1$ the map is well defined. The coefficient of $\prod_i X_i$ of the ordinary unmodified Mazur–Tate element equals (1) up to a $p$-unit, since a change between the full and Sylow generators rescales each discrete logarithm by a unit. All its proper squarefree monomials vanish. To prove this last assertion, induct on $t$ and project to the face $X_i=0$. The elementary modular-symbol norm relation multiplies the element at $d/\ell_i$ by $a_{\ell_i}-\sigma_{\ell_i}-\sigma_{\ell_i}^{-1}$. Its augmentation is zero modulo $p^e$ since $a_{\ell_i}\equiv2$. The induction hypothesis makes the lower-level element a multiple of the full product of the other variables, which is annihilated by their whole augmentation ideal. Thus every proper face vanishes. This argument covers the mixed cross terms in a Frobenius factor involving two or more remaining variables.

In [Sakamoto, Documenta Mathematica 27 (2022)](https://ems.press/content/serial-article-files/29299), Remark 3.1, the stabilization $(1-\alpha^{-1}\sigma_p)(1-\alpha^{-1}\sigma_p^{-1})$ acts on this surviving product by the unit $(1-\alpha^{-1})^2$. Every proper-divisor transfer in his Section 3.1 modification to $\widetilde\xi$ contains the norm of an omitted variable. It vanishes in $A_t$, because the local norm of order $k$ becomes $k+\binom{k}2X_i=0$ in $R_e[X_i]/(X_i^2)$. Projecting a prime-to-$p$ part only introduces a unit multiplicity. The remaining factors $-\ell^{-1}\sigma_\ell$ have unit augmentations. Theorems 2.20(2), 3.17 and Proposition 3.19, together with Lemmas 3.12–3.14, identify the generated ideal with $\mathrm{Fitt}_{0,R_e}(S_e(d)^\vee)$. The ordinary rank-zero Kolyvagin system is a basis at each $e$ by the integral main conjecture, supplied for $389\mathrm a1$ by Skinner–Urban using multiplicative ramification at $389$, as checked in the two-place result. Elementary divisors give (2). This uses no choice of a residual scalar separately for different conductors.

## A fresh Frobenius evaluates every class with the uniform law

Fix the previously selected auxiliary set $d$ and the finite $R_e$-module $M=S_e(d)$. Its elements are genuine global cohomology classes. Conditional on the new prime $\ell$ having single Jordan linear part on $E[p^e]$, its unramified localization, with the local line identified with $R_e$, has the uniform law on $\operatorname{Hom}_{R_e}(M,R_e)$ up to choice of a generator of that line. In particular every statistic below is independent of this choice.

To prove it let $F=\mathbf Q(E[p^e])$, or the compositum of such torsion fields for all selected study primes. Choose the study primes beyond a fixed bound so that the common linear group on the chosen levels is the full product, by Serre's adelic open image for this non-CM curve. One may also include $5$ at depth one after excluding finitely many other primes: the mod-$5$ projection is full by the fixed-curve computation, and openness contains the unrestricted product on all sufficiently large primes away from $5$. The central element $-1$ in the $p$-coordinate acts invertibly after subtraction of the identity on $E[p^e]$. Sah's identity and inflation–restriction show that restriction of $M$ to $G_F$ is injective.

For $h\in G_F$, simultaneous evaluation of the restricted cocycles is an $R_e$-linear map $M\to E[p^e]$, independent of coboundaries. Its image as $h$ varies is an additive subgroup of $\operatorname{Hom}(M,E[p^e])\simeq (M^\vee)^2$, where the dual is identified with $\operatorname{Hom}(M,R_e)$ using $p^{-e}\mathbf Z/\mathbf Z$. It is stable under the full linear group on the target because all original classes are defined over $\mathbf Q$. The algebra spanned by this group contains the matrix units: subtract the identity from the two elementary unipotents and multiply the two resulting off-diagonal units. Thus the image is $C\oplus C$ for one submodule $C\subseteq M^\vee$. The annihilator of $C$ in $M$ is zero by the injectivity just proved. Perfect finite duality forces $C=M^\vee$. For several distinct study primes the common translation image is the full product of these groups, since a subgroup of a finite product of abelian groups of relatively prime orders is the product of its projections.

Take the finite Galois extension cut out by these translations and linear representations. With a prescribed linear Frobenius $g$ conjugate to $J$, the cocycles evaluated modulo $(g-1)E[p^e]$ give a well-defined $R_e$-linear functional on $M$, even off $G_F$, because coboundaries die in this quotient. Altering the Frobenius lift by a translation adds the quotient of an arbitrary map $M\to E[p^e]$. The quotient to $E[p^e]/(g-1)E[p^e]\simeq R_e$ splits over $R_e$, so this gives every possible functional equally often. Chebotarev proves the assertion for all conjugacy-invariant statistics of the row, and proves product laws at all selected study primes conditional on their linear Jordan classes. Ramification from the already selected auxiliaries causes no disjointness assumption between those auxiliaries or their class fields in this argument. The restriction and the prime-to-prime translation decomposition are what yield independence.

## The integral one-prime transition

For $j\le e$ put $s_j=\operatorname{length}(M[p^j])$, $s_0=0$. If $\varphi$ is the preceding uniform functional and $M'=S_e(d\ell)$, then the full module type of $M'$ is determined by
$$
 s'_j=\operatorname{length}(M'[p^j])
       =s_j+j-2\,\operatorname{length}\big(\varphi(M[p^j])\big),
       \qquad 1\le j\le e.                                           \tag{3}
$$
The differences $s'_j-s'_{j-1}$ count its cyclic factors of length at least $j$.

First justify the change of coefficient level. Since $E(\mathbf Q)[p]=0$, the inclusion $E[p^j]\to E[p^e]$ identifies the global cohomology at level $j$ with the $p^j$-torsion in level $e$ global cohomology. More precisely the image is the kernel of the map to $H^1(\mathbf Q,E[p^{e-j}])$, and its further inclusion into $H^1(\mathbf Q,E[p^e])$ is injective by the same absence of global fixed points. The inverse image of the usual finite local condition is finite, by the Kummer sequence and the injective transition on the corresponding Weil–Châtelet torsion. At a previously changed Jordan prime the unramified and transverse lines give the direct decomposition at both levels. The inclusion respects both lines and on the unramified quotients identifies $R_j$ with $p^{e-j}R_e$ in compatible Jordan bases. Its local cohomology map is injective because the fixed line on $E[p^e]$ maps onto the fixed line on $E[p^{e-j}]$. Thus the transverse condition has its full inverse image too. This proves $S_j(d)=M[p^j]$ under inclusion, and likewise after adding $\ell$. At the new place the finite localization on this submodule has exactly the length of $\varphi(M[p^j])$.

At level $j$ let $u$ be this last length. Strict localization at $\ell$ has kernel of length $s_j-u$. The relaxed local image, in the sum of the two local lines, projects onto the annihilator of the finite image in the transverse dual line. This follows by Poitou–Tate with the other local conditions self-orthogonal, exactly as in the two-place formula. Its induced graph over that annihilator gives an alternating pairing. Here the annihilator is **cyclic** of length $j-u$, so the pairing vanishes identically; all of it is represented by transverse classes. Adding the kernel gives $(s_j-u)+(j-u)$, proving (3).

For an explicit finite law write $M=\bigoplus_i R_e/(p^{a_i})$. On summand $i$ a uniform functional takes its generator to $p^{e-a_i}z_i$, where $z_i$ is uniform modulo $p^{a_i}$ and the coordinates are independent. The length of its image on $M[p^j]$ is
$$
      \max_i\big(\min(a_i,j)-v_p(z_i)\big)_+,                        \tag{4}
$$
with empty maximum zero. This proves a transition depending only on the current elementary-divisor lengths. At every new prime use (3)–(4) independently at the distinct study primes, conditional on the previous primes, and continue. For any terminal finite set of module types this gives the exact conditional **successive** density by induction: with a fixed preceding tuple its successor proportions follow from Chebotarev; the conditional proportions depend only on the finitely many possible types at that step. The unconditional successive density includes a factor $\prod_p[p^{2e_p-1}(p-1)]^{-1}$ per new prime for the required linear Jordan classes. By (2) this computes distributions of the actual top moment, including the case of a zero residue.

## Sharp minima on the same actual conductor

Write the initial $M=S_e(1)$ in decreasing elementary-divisor lengths $a_1\ge a_2\ge\cdots$, padding with zeros. Say that $r_e$ of these have length $e$. Each shorter positive length occurs an even number of times. Indeed Kummer gives a copy of $R_e^2$ with quotient $\Sha[p^e]$, and this inclusion splits by self-injectivity of $R_e$. The reduced part of the usual primary group has a perfect alternating Cassels–Tate pairing for odd $p$ and hence paired elementary divisors. The divisible part, and the truncations of longer finite summands, contribute full blocks.

For every $t\ge0$ of parity $r_e$ the smallest truncated valuation in (2), on conductors with exactly $t$ Jordan auxiliaries at this depth, is
$$
                \min\left(e,\ \sum_{i>t}a_i\right).                  \tag{5}
$$
For the other parity every valuation is truncated to $e$. These assertions hold simultaneously on **one $t$-prime conductor** at any chosen finite set of study primes and depths. The class of ordered tuples realizing all the minima has positive conditional successive density.

For the lower bound, the kernel of the original localization map $M\to R_e^t$ is contained in the Selmer group with all $t$ transverse conditions, since zero obeys each condition. Any image in the $t$ local lines has length at most the sum of the $t$ largest lengths of $M$. Indeed its dual embeds in $M^\vee$ with at most $t$ generators; the number of its cyclic factors of length at least $j$ is bounded by that same number for $M^\vee$, as is seen from the $p$-torsion of the $(j-1)$-st powers of $p$ times these modules. This proves the lower bound even before truncation.

For attainment, choose the functional in (3) to send one generator of a free summand to a unit of $R_e$ and all other generators to zero. Then $s'_j=s_j-j$ at every $j$: this deletes that free summand. Remove the $r_e$ free blocks first, or stop at $t$ if fewer steps are available. With no free blocks left, choose a maximal remaining pair of length $a<e$. Take a functional supported on one of the two summands and of full order $p^a$ there. In (3) the transition adds $j-2\min(j,a)$ to $s_j$, exactly replacing those **two** summands by a single free summand. The next step deletes that summand. Repeating removes the desired largest pairs. Any extra two steps can first add $R_e$ by the zero functional and then delete it. All these finite conditions on functionals have positive probability. At distinct study primes choices can be made independently at each stage. This proves (5) and simultaneous attainment.

For clarity about parity, the integers $s_j-s_{j-1}$ for a module of the indicated paired form all have the same parity as its free rank. After (3) this common parity changes by one, and the property of even multiplicity of every short length is preserved. After $t$ steps of parity opposite to the original free rank, the count of full blocks is odd, so the module still has length at least $e$. This agrees with the true Kurihara-number functional equation in [Kim, Proposition 3.14](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-kim.pdf).

At a fixed study prime write $\rho_p$ for the corank of the usual $p$-infinity Selmer group and write $b_{p,1}\ge b_{p,2}\ge\cdots$ for the lengths of its finite reduced summands, including repetitions. At depths beyond their exponents the list in (5) is $\rho_p$ copies of $e$ followed by this fixed finite list. Thus for $t\ge\rho_p$ of the right parity the minimum at sufficiently large depth is precisely
$$
                 \sum_{i>t-\rho_p} b_{p,i}.
$$
These are the higher Fitting exponents of the usual Selmer dual. At any finite set of study primes where they are finite for that $t$, the exponents are obtained without truncation on one integral $M(d)$ by choosing each depth larger than the pertinent lengths and exponents. For $t<\rho_p$ the truncated minimum is always $e$. This is the simultaneous finite-conductor version of the individual valuation minima in Kim's structure theorem.

## Recurrence, the first possible degree and many-place nonvanishing

Set $n=\dim_{\mathbf F_p} M[p]$. Independently of $e$, (3) for $j=1$ and (4) give the transition
$$
       n\longmapsto n+1\quad\hbox{with probability }p^{-n},
       \qquad
       n\longmapsto n-1\quad\hbox{with probability }1-p^{-n}.        \tag{6}
$$
In particular zero always goes to one. This is the familiar mod-$p$ Lagrangian Markov operator appearing in [Klagsbrun–Mazur–Rubin, Compositio Mathematica 150 (2014)](https://doi.org/10.1112/S0010437X13007896). Their twist-family distribution is a different sampling problem. Here (3) proves the transition for successive transverse conditions on a single fixed curve and (2) identifies the outputs with the actual modular-symbol coefficients.

The birth–death chain (6) is irreducible, positive recurrent and has period two. Its stationary weights are
$$
 \pi_n=C_p\prod_{j=1}^{n}\frac{p}{p^j-1},\qquad
 C_p=\left(\sum_{n\ge0}\prod_{j=1}^{n}\frac{p}{p^j-1}\right)^{-1}.  \tag{7}
$$
Detailed balance follows from $\pi_np^{-n}=\pi_{n+1}(1-p^{-(n+1)})$ and the displayed sum converges. Parity changes at every step; each parity class has stationary mass $1/2$. The two-step chain on either class is aperiodic (there is a positive chance of immediate return in two steps). Thus at times $t\equiv n\pmod2$ tending to infinity, the probability of a terminal zero tends to $2C_p$, regardless of the initial $n$.

The full integral chain (3) also communicates with zero on every paired type described above. A succession of downward moves in (6) has positive probability of reaching $n=0$, which for a finite module means the whole module is zero. Conversely from any type one may add a free summand by the zero functional. To adjoin a pair of short summands of a specified length $a<e$, first add a free summand and then take a functional supported on it with valuation $a$. Formula (3) adds $2\min(a,j)$ to the original $s_j$ over these two steps. Hence every paired type can be built from zero. Its positive recurrence follows since returns to zero are exactly the returns of (6) to zero. Its period is two as well. The resulting loss of the initial state at large $t$ is relevant when interpreting high-degree nonvanishing.

For the fixed curve, $\dim\operatorname{Sel}_p(E/\mathbf Q)$ is even throughout the stated ordinary range. One can see the root number $+1$ directly from Kim's nonzero two-factor example at $5$ and his Proposition 3.14. Kim's Corollaries 1.6 and 1.12 give even ordinary Selmer corank, and the finite reduced elementary divisors are paired. For any chosen finite set $\mathcal T$ of the allowed study primes, the smallest $t$ at which the same actual $M(d)$ can be a unit at **every** prime in $\mathcal T$ is exactly
$$
                 \max_{p\in\mathcal T}\dim\operatorname{Sel}_p(E/\mathbf Q).
                                                                         \tag{8}
$$
At each $p$, a unit in (2) is equivalent to zero terminal module. At least $n_p$ steps are necessary by (6). At any even $t\ge n_p$, choosing the first $n_p$ steps downward and then alternating between zero and one supplies a positive-probability path to zero. These finitely many paths are simultaneously realizable by the Chebotarev product law at each stage. For instance $5$ may be included at depth one as an extra coordinate. For even $t\to\infty$ the conditional successive density that a single $t$-factor integer is a unit at all of $\mathcal T$ tends to
$$
                             \prod_{p\in\mathcal T}2C_p>0.            \tag{9}
$$
Both (8) and (9) concern nonvanishing of one true integer across the chosen study primes.

This recurrence produces nonvanishing for arbitrarily large prescribed finite sets of distinct primes at a degree that is allowed to grow. The original research problem allows finite nontrivial reduced primary groups, so the relevant minimum for it is the untruncated order at degree two in (5). An initial corank four, for example, permits the positive high-degree limit (9) while all two-factor moments vanish at every precision at that study prime. The recurrence supplies no upper bound of two for the initial coranks across infinitely many study primes.
