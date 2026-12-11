# R2017 — The exact usual primary in the first split coefficient of the actual companion quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md)。以下保留全部证明正文。

# The exact usual primary in the first split coefficient of the actual companion quotient

Keep $A:y^2=x^3+225,\ B:y^2=x^3+2025,\ C:y^2=x^3+25,\ K=\mathbf Q(\sqrt{-3})$. Use [R2012](../notes/2026-12-11-a-split-auxiliary-determinant-and-the-integral-quotient-in-one-free-companion-module.md) and [R2016](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md) for the two points $U_s,U'_s$ on $B$ and their quotient $\Theta_s$. The notation is for one split letter. Use $\mathcal R=\mathcal O_K\otimes\mathbf Z_p$ and write $\bar{\phantom{x}}$ for conjugation of the CM coefficients.

For **every sufficiently large** $p$, inert or split, let $h\ge1$ and choose a split rational prime $s\ne p$ outside the fixed exclusions with
$$
    \mathrm{Fr}_{\mathfrak s}|A[p^h]=1,\qquad
                \delta_s\ne1,\qquad \Delta_s\ne0.                 \tag{1}
$$
The last two tests are the cubic multiplier and the residual determinant of $P_1,P_2$ at a chosen $\mathfrak s\mid s$ as in R2012. Such primes exist in positive density for each $p,h$. Put $m=p^{v_p(s-1)}$, so $p^h\mid m$. Let $\sigma$ generate the full ring class $p$-group of order $m$ and $T=\sigma-1$. The first coefficient $a_{s,h}\in\mathcal R/p^h$ is defined by
$$
                \Theta_s\equiv a_{s,h}T\pmod{p^h,T^2}.
$$
We prove
$$
 \boxed{\displaystyle
    (a_{s,h}\bar a_{s,h})
          =\operatorname{Fitt}_{0,\mathbf Z/p^h}
                                \bigl(\Sha(A/\mathbf Q)[p^h]\bigr).}   \tag{2}
$$
In particular the two valuations of $a_{s,h}$ at a split $p$ agree after truncation at $h$. Writing $v_{p,h}$ for this common valuation, or the truncated valuation at an inert prime, one has
$$
 \min(h,2v_{p,h}(a_{s,h}))
      =\min\bigl(h,\log_p|\Sha(A/\mathbf Q)[p^\infty]|\bigr),       \tag{3}
$$
with infinity admitted. At the bottom this proves the converse to the previous one-way criterion for the inert derivatives of the two cubic twists,
$$
 \boxed{\displaystyle
 c_p\ne0\ \Longleftrightarrow\ \Sha(A/\mathbf Q)[p]=0 ,}          \tag{4}
$$
where $c_p$ is exactly the scalar of [R2002](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md).

## 1. Choice of the primes and the coefficient lattice

The image on $A[p^h]$ over $K(\sqrt[3]{3})$ is the full CM unit group at $p^h$ by the principal-ideal and Chinese remainder argument in Section 6 of R2012 with $p^h$ in place of $p$. Thus the prescribed torsion and cubic conditions are compatible. The two rational Kummer classes modulo $p$ still have independent restrictions to the field $F=K(A[p^h],\sqrt[3]{3})$. Indeed $F/K$ is abelian and contains an automorphism acting on $A[p]$ as the scalar two. Its centrality gives $H^1(F/K,A[p])=0$ by the scalar argument. Restriction from $\mathbf Q$ to $K$ is injective. The joint image on $G_F$ is then all of $A[p]^2$ by absolute irreducibility over $\mathbf Q$ and the independent-class argument of R2012. Adjust a lift of the prescribed automorphism by $G_F$ to give any two independent values. Chebotarev proves the assertion. The Weil pairing gives $p^h\mid s-1$.

In the cyclic group algebra the coefficient of $T$ modulo $p^h$ is intrinsic since the defining polynomial $(1+T)^m-1$ has first coefficient $m$. The same holds through degree two as $p$ is odd. The augmentation of $\Theta_s$ is zero. Write
$$
                   \Theta_s^\dagger=\sum_g\bar u_g g^{-1}
                  \quad\text{if }\Theta_s=\sum_g u_g g .
$$
Consequently $[T^2](\Theta_s\Theta_s^\dagger)=-a_{s,h}\bar a_{s,h}$ modulo $p^h$.

We record why the two individual valuations agree at a split $p$. For the original $B$ point there is a fixed $b\in K^\times$ with $b\bar b=1$ such that, up to fixed denominators, complex conjugation $\iota$ sends $U_s$ to $b\,\rho U_s$ for a ring class translation $\rho$. Here is the argument with this target. Take the full old torus map $Z_2$ of [R1996, Sections 3–4](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md) and the basis conjugation $J=\operatorname{diag}(-1,1)$ of Section 4 of R2002. The map $Z_2^\iota(\,\cdot\, J)$ has the same torus character on holomorphic differentials as $Z_2$. Indeed conjugation changes the square cubic coefficient to its inverse and conjugation by $J$ replaces $t$ by $\bar t$ in the torus, inverting the character again. The local character line at each old prime is one-dimensional by compactness modulo center and torus multiplicity one. The other places are unchanged. Both maps are nonconstant on the full old curve by R1996. Their proportionality of differentials gives a CM scalar $b$ by taking an isogeny right inverse of a nonzero Jacobian quotient onto $B$, just as for (7) of R2002. The constants disappear on all components since the maps kill every cusp. Conjugating twice gives $b\bar b=1$. The conjugate of a downward split line is another such line, hence is obtained by an auxiliary torus unit. That unit preserves the transported old basis, apart from the specified $J$ of the reference basis. This proves the claimed point formula, also after the prime-to-$p$ norm.

In (1) of R2016 write $\iota U'_s=H U'_s$. Conjugation acts semilinearly by $\dagger$ on the ring, so $H H^\dagger=1$, and $\operatorname{aug}(H)=1$ by the norm $(a_s(A)+1)Q$. Thus
$$
                      H\Theta_s^\dagger=b\rho\,\Theta_s .
$$
Comparison of the first coefficients gives $-\bar a_{s,h}=b\,a_{s,h}$, proving the valuation statement since $b$ is a unit outside fixed exceptions.

## 2. Two independent prime ideals and the integral Robert arrays

Let $\mathfrak s_1=\mathfrak s,\ \mathfrak s_2=\bar{\mathfrak s}$. Use both full ray $p$-groups over $K$ before taking the anti-diagonal. They are cyclic of order $m$, give independent extensions $F_1,F_2$, and have generators that may be chosen to project to $\sigma,\sigma^{-1}$. Indeed the field has class number one and six units, so the two groups are the $p$-quotients of the two residue multiplicative groups. The ring class quotient is their ratio. Write $F_{12}=F_1 F_2$. The old conductor contributes no $p$-part.

For $D=A,C$, choose one completion $O$ of $\mathcal O_K$ at $p$ and use the CM lattice $T_D=O(\chi_{\rm cyc}\psi_D^{-1})$ with its chosen embedding. The conjugate convention exchanges the two CM components throughout. Use the full integral Robert system $z_{D,I}$ over $F_I$, $I\subset\{1,2\}$, of [the split-prime calculation, §The integral local functional](../notes/2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md). Its construction is Kummer on the norm-compatible smoothed elliptic units on the ray tower, followed by the CM twist and corestriction, as in [Johnson-Leung–Kings, *On the equivariant and the non-equivariant main conjecture for imaginary quadratic fields* (2009 preprint), §§3.2–3.4](https://arxiv.org/pdf/0804.2828). Take a common rational smoothing integer $c>1$ congruent to one at both fixed conductors. The smoothing multipliers have fixed unit augmentation $c^2-c$ away from fixed exceptions and can be retained compatibly. Both CM conductors have prime support exactly $2,3,5$.

Use the integral study functional $D_p=p\exp^*/(p+1)$ at inert $p$ and $p\exp^*$ on the singular component at split $p$, in fixed differential coordinates. Form $Z_{D,I}$ with coefficients $D_p(\operatorname{loc}_p(g z_{D,I}))$ at the group elements $g$. Take a common unramified coefficient extension if needed. The justification of integrality over every $F_I$ is the one of [R1944, Section 2](../notes/2026-12-11-one-rational-three-torsion-reference-and-the-exact-usual-ideal-at-both-types-of-study-prime.md). At inert $p$ the special fiber over $K_p$ has order $(p+1)^2$. At split $p$ each curve has rational three-torsion, so the Hasse bound excludes order divisible by $p$ for large $p$. No eigenvalue acquires value one modulo $p$ upon raising to a $p$-power. Over the unramified completions the point logarithm lattice is therefore $p$ times the integer ring. Its trace dual gives the integral functional by local duality, with the usual local condition as kernel on the relevant CM component, also modulo $p^h$. For a split study prime the other study place for this component is unrestricted. Taking all translates means that pushing forward an array is applying the same functional to the restriction of the corestriction. This follows from the sum formula for restriction after corestriction even when a study place does not split completely.

Write $Z_D^-$ for the pushforward of $Z_{D,12}$ to the ring class quotient. We claim the ideal equality in its integral group ring, allowing the common coefficient extension,
$$
                   (\Theta_s\Theta_s^\dagger)=(Z_A^-).            \tag{5}
$$
Simultaneous inversion of labels is permitted in (5) when using the opposite Artin convention and does not affect the ideal of the first nonzero quadratic coefficient below.

Here are the comparison details. Use [Kato, *p-adic Hodge theory and values of zeta functions of modular forms* (2004), Proposition 15.9, (15.9.1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143) in the split-prime calculation just cited, now on the anti-diagonal. Fourier evaluation gives the period-normalized values with the two auxiliary Euler factors deleted. At any nontrivial character of this quotient both auxiliary primes ramify, so these are the primitive auxiliary values. Conjugating ideals and inverting the Fourier variable when necessary gives the same twist $L(\psi_D\chi,1)$ for both $D$ as in (3) of R2016. Indeed conjugation inverts the anti-diagonal character. The fixed Betti ideal translates give group elements, and the smoothing factors just described are units. At inert $p$ the study prime is principal with rational generator and splits in the ring class quotient, so its factor $1+1/p$ cancels against $p/(p+1)$. At split $p$ the deleted study factors with the multiplier $p$ give
$$
                (p-\alpha[\gamma])(1-\bar\alpha[\gamma^{-1}]/p),
                 \qquad \alpha\bar\alpha=p
$$
with $\alpha$ the unit root and $\gamma$ the chosen study Artin element. Its augmentation is $\#D(\mathbf F_p)$, a unit, and both factors are integral. See [the two-type comparison, Section 2](../notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md). No division by a local Gauss sum is made in this Fourier evaluation.

The augmentation of $Z_C^-$ is a unit. In fact $L(C,1)\ne0$ by R2011, its fixed algebraic value is a unit outside fixed exceptions, and both auxiliary Euler factors are units since the two Frobenius eigenvalues modulo $p$ are nontrivial cube roots and $s\equiv1\bmod p$. Thus $Z_C^-$ is invertible. The augmentations of $Z_A^-$ and $\Theta_s$ are zero. Formula (3) of R2016 gives the characterwise equality of $\Theta_s\Theta_s^\dagger$ with $Z_A^-/Z_C^-$ times a group ring unit, retaining the fixed algebraic constant there, the Betti translates and the preceding multipliers. The constant has unit image after only fixed exclusions. The equality holds also at the trivial character by the zero augmentations. Fourier inversion in characteristic zero therefore proves (5) integrally. In particular this step needs no characterwise square root.

## 3. Lower indices and the two-prime regulator

Write $R_h=O/p^h$. We apply the canonical rank-one Kolyvagin system over $K$ for $T_A$ with $R_h$ coefficients. Both $\mathfrak s_1,\mathfrak s_2$ belong individually to the auxiliary prime set. They have norm one modulo $p^h$, Frobenius is one on the lattice modulo $p^h$, and the full ray $p$-extension required by the derivative construction is exactly $F_i$. Here triviality on the $p^h$-roots of global units follows from their order six and the norm congruence. No splitting of one auxiliary prime in the other auxiliary field is being assumed.

We specify the two earlier inputs used here. Section 4 of R1944 and Sections 1–2 of [the exact ideal theorem](../notes/2026-12-11-the-exact-usual-fitting-ideal-of-each-full-inert-mixed-coordinate.md) establish generation of this actual corrected Robert system on the full prime set and its determinant evaluation. The basis statement is before specialization to inert auxiliary primes. It uses high weight $1+(p^2-1)p^{h-1}$, the congruent CM twist of the same norm system, and descent of a unit evaluation from a higher component by the Stark system isomorphism. The full auxiliary prime set there is the one in [Burns–Sakamoto–Sano, *On the theory of higher rank Euler, Kolyvagin and Stark systems, II* (2018 preprint), Theorems 4.6, 5.2 and 6.12](https://arxiv.org/pdf/1805.08448). We use the corrected system before comparing to raw derivatives. The determinant argument for the corrected class $k_I$ at any $I\subset\{1,2\}$ gives
$$
               (D_p(k_I))=\operatorname{Fitt}_{0,R_h} M_I ,       \tag{6}
$$
where $D_p$ on global classes includes localization, and $M_I$ is the usual $T_A/p^h$ group over $K$ with the transverse condition at each prime in $I$. At $\mathfrak s_i$ the transverse condition is the kernel of restriction to the local extension in $F_i$. It is complementary to the finite condition because the extension there is totally ramified, has degree divisible by $p^h$, and the local coefficient is trivial.

To recall the determinant step, extend the index to a relaxed core by extra primes killing the residual dual strict group. The relaxed module is free of rank one plus the number of all primes used. Contract a generator of its top exterior power with the singular rows at the extra primes and the finite projections along transverse at $I$, using the finite–singular identifications. The Stark transition and regulator give $k_I$ up to a unit. Append the surjective study row $D_p$ to obtain a square matrix with kernel $M_I$. Smith form gives (6). This calculation uses no assumption about the cross Frobenius values. It works also for $I$ not stable under conjugation since the entire calculation here is over $K$.

For $I=\emptyset$ the two rational points supply a free $R_h^2$ in $M_I$ by CM scalar extension. For $|I|=1$ their kernel at that one finite row contains a primitive free line, by Smith form over $R_h$. Classes zero at a place satisfy its transverse condition. Thus
$$
                     D_p(k_I)=0\qquad (|I|\le1).                 \tag{7}
$$
A free line forces the zeroth Fitting ideal to vanish over the finite principal ring, for example by the elementary divisor decomposition. The assertions about scalar extension follow from restriction to $K$ and the two conjugation idempotents. In the full elliptic module multiplication by $\sqrt{-3}$ interchanges the two eigenspaces and the positive one is obtained by restriction from $\mathbf Q$. Taking either split CM component, or retaining the inert one, gives precisely extension of rational scalars to $R_h$. The same description applies to the usual Tate–Shafarevich quotient.

For $I=\{1,2\}$ we claim
$$
           M_{12}\simeq R_h\otimes_{\mathbf Z/p^h}
                                    \Sha(A/\mathbf Q)[p^h].       \tag{8}
$$
For this calculation take first the full elliptic module. On the two rational points the two finite rows at the split primes are their Kummer values and their conjugates. Over the full CM algebra these two columns form an invertible matrix. Indeed modulo $p$ write the first pair of values in $A[p]$ in a CM basis $e$ with $\iota e=e$, as $b_i+c_i\sqrt{-3}$. Such a basis exists by taking a generator of the positive line and using $\sqrt{-3}$ times it for the negative line. The conjugate pair is $b_i-c_i\sqrt{-3}$ in that basis. The determinant is $-2\sqrt{-3}(b_1c_2-b_2c_1)$, a unit by the perfect alternating form and $\Delta_s\ne0$. This proves invertibility also at depth $h$, including either CM factor.

Any class with the two transverse conditions pairs by global reciprocity with all ordinary global point classes. Away from the two places the local terms vanish by the usual conditions. Since global points fill the two finite spaces, perfect local duality forces both singular projections to vanish. The transverse conditions then force both local values to vanish. Thus the modified group is exactly the strict kernel on the usual group. The localization on the global point submodule is an isomorphism by the same determinant calculation and the fixed rational rank two with fixed finite index of $P_1,P_2$. The strict kernel therefore maps isomorphically to the Tate–Shafarevich quotient. Taking the indicated CM component proves (8).

## 4. Recovery of the second anti-diagonal coefficient

Let $1+X,1+Y$ denote the two ray generators before projection. For a single letter the raw derivative uses $\sum_{a=1}^{m-1} a\sigma_i^a$. For both letters take the product of these full derivatives. In the formula of Burns–Sakamoto–Sano, §6.3 and Theorem 6.12, the corrected element at each index is the descended raw derivative plus determinant multiples of smaller descended derivatives, with the generator tensors retained. Thus after the study functional the raw derivatives of smaller index all vanish by (7), inductively. The corrected and raw two-letter evaluations agree up to generator units. In particular any transposition term involving the two cross Frobenius values multiplies a vanishing **study evaluation**. No vanishing of the underlying smaller cohomology classes is required.

The coefficient $[XY]Z_{A,12}$ modulo $p^h$ is exactly the study functional on the product of the two raw derivatives. This follows by expanding both group elements and using linearity on the translates. Descent uses restriction at the study primes, which preserves the functional by the unramified lattice calculation of Section 2. The same applies to the lower coefficients at lower levels. Hence
$$
          ([XY]Z_{A,12})=(D_p(k_{12})) \pmod{p^h} .              \tag{9}
$$
The axes matter when projecting to the quotient. The Euler-system norm in the second letter gives
$$
     Z_{A,12}(X,0)=
           (1-\beta_2(1+X)^{j_2}) Z_{A,1}(X)
$$
where $j_2$ is the signed cross Frobenius index and $\beta_2\equiv1\bmod p^h$ by (1). The augmentation and first coefficient of $Z_{A,1}$ vanish modulo $p^h$ by the lower norm and (7). Thus the displayed axis vanishes through degree two. The other axis does also by interchanging the letters. This is the axis calculation of the split-prime source with the lower vanishing now supplied by (6)–(7). Inserting $X=T,\ Y=(1+T)^{-1}-1$ gives
$$
          Z_A^-\equiv -([XY]Z_{A,12})\,T^2\pmod{p^h,T^3}.
$$
All coefficients here are well defined because every cyclic order is divisible by $p^h$ and $p>3$. Inversion of $T$'s group element preserves this quadratic coefficient when the lower terms are zero.

Apply (5), (6), (8) and (9). The unit in (5) acts on the quadratic term by its unit augmentation. The determinant ideal therefore agrees with $(a_{s,h}\bar a_{s,h})$ after coefficient extension. Both ideals descend to $\mathbf Z/p^h$ since finite extensions of the integer rings are faithfully flat and Fitting ideals commute with scalar extension. This proves (2).

Finally for any finite abelian $p$-group killed by $p^h$ the valuation of its zeroth Fitting ideal over $\mathbf Z/p^h$ is its length truncated at $h$. For the subgroup of the usual primary killed by $p^h$ this is the total length truncated at $h$, including an unbounded primary by cofiniteness. Section 1 gives (3). At $h=1$, (3) of R2012 reads $a_{s,1}=-2d_s\overline{\xi c_p}\Delta_s$. All its factors other than $c_p$ are units by (1) and fixed exclusions. Thus (2) gives (4).

The equality tests an actual single coefficient of a point quotient. A nonzero square of this coefficient at some admissible depth forces finiteness of the usual primary at that prime. The existence of such a depth for infinitely many distinct $p$ remains open here.
