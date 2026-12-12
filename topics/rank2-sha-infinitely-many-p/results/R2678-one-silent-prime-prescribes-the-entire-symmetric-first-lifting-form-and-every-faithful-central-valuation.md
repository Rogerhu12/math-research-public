# R2678 — One silent prime prescribes the entire symmetric first lifting form and every faithful central valuation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-silent-prime-prescribes-the-entire-symmetric-first-lifting-form-and-every-faithful-central-valuation.md)。以下保留全部证明正文。

# One silent prime prescribes the entire symmetric first lifting form and every faithful central valuation

Let $E/\mathbb Q$ be the curve of R2, $y^2+y=x^3+x^2-2x$, and write $V=E[p]$, $S=\operatorname{Sel}_p(E/\mathbb Q)$, $s=\dim_{\mathbb F_p}S$. Fix $p\ge5$ sufficiently large that the $p$-adic image is full, $n\ge1$ and a finite collection of places at which splitting is prescribed. For every symmetric bilinear form $B$ on $S$ there is a positive-density set of good primes $q$ with the following properties. We have $q\equiv1\bmod p^n$ and Frobenius at $q$ acts by $-I$ on $V$. Let $L_i$ be the unique degree-$p^i$ subfield of $\mathbb Q(\mu_q)$ for $1\le i\le n$, $L_0=\mathbb Q$, and put
$$
 A_i=\ker(\operatorname{Res}_{L_i/\mathbb Q}E\longrightarrow
                 \operatorname{Res}_{L_{i-1}/\mathbb Q}E),\qquad
 \mathcal O_i=\mathbb Z_p[\zeta_{p^i}],\quad \pi_i=\zeta_{p^i}-1 .
$$
The arrow is the trace, and the kernel is connected. Every prescribed place, $p$ and every bad prime split completely in $L_n$.

1. For all $i$, the usual prime-element Selmer group of $A_i$ identifies with $S$. Upon choosing compatible order-$p$ orientations at $q$, the first lifting obstruction is $B$ up to a common unit and
   $$
      \operatorname{im}\big(\operatorname{Sel}_{\pi_i^2}(A_i)
                    \xrightarrow{\pi_i}\operatorname{Sel}_{\pi_i}(A_i)\big)
                       =\operatorname{rad} B .
      \tag{1}
   $$
2. Choose $B$ nondegenerate. Then for all $i$, $E(L_i)=E(\mathbb Q)$ and
   $$
    \operatorname{Sel}_{\pi_i^\infty}(A_i)=\Sha(A_i/\mathbb Q)[p^\infty]
                         \simeq (\mathcal O_i/\pi_i)^s .
      \tag{2}
   $$
   This assertion allows supersingular large $p$. It imposes no parity or size condition on $s$.
3. At the density-one set of ordinary nonanomalous study primes of R2670, the positive-density set of $q$ can simultaneously be chosen so that for every nontrivial character $\eta$ of $\operatorname{Gal}(L_n/\mathbb Q)$ of exact order $p^i$,
   $$
       v_{\pi_i}(L_{\rm alg}(E,\eta,1))=s,\qquad
       v_p(L_{\rm alg}(E,\eta,1))=s/\varphi(p^i).
       \tag{3}
   $$
   Here $L_{\rm alg}$ denotes the Gauss-sum and real-period normalization of R2670. Each $A_i$ has analytic rank zero, finite whole $\Sha$, and satisfies the $p$-part of the full BSD formula. The entire $p$-valuation of its algebraic central value is the order exponent of its actual $\Sha$. Every local component number is a $p$-unit.

R1635 used an anticyclotomic deformation with a skew CM endomorphism and prescribed an alternating form on a strict hyperplane. Here a rational cyclic scalar deformation at a prime with $H^1(\mathbb Q_q,V)=0$ gives symmetric forms, including their diagonal entries, on the whole usual group. R2674 realized (3) with $s$ critical ramification primes and had trivial $p$-primary groups on every faithful trace kernel. The present fields have a single conductor prime and that prime is silent.

## The first two steps in the actual trace lattice

Write $g$ for a compatible permutation generator. The integral lattice of $A_i$ is
$$
       I_i=(g^{p^{i-1}}-1)\mathbb Z[\operatorname{Gal}(L_i/\mathbb Q)]
                      \simeq \mathbb Z[\zeta_{p^i}]
$$
by multiplication from the quotient by $\Phi_{p^i}(g)$. Tensor with the Tate lattice of $E$. Up to replacing every character by its inverse, $g$ acts by $\zeta_{p^i}$. Let $\chi:G_\mathbb Q\to\mathbb F_p$ be the additive reduction of its exponent. It is the same for every $i$, with compatible choices. Since $\varphi(p^i)\ge 2$, reduction modulo $\pi_i^2$ gives $\mathbb F_p[z]/(z^2)$ with $z=\pi_i$. Relative to the constant and linear terms the action becomes
$$
                h(u,v)=(hu,hv+\chi(h)hu).                         \tag{4}
$$
The lattice modulo $\pi_i^k$ identifies with the actual $\pi_i^k$-torsion by division by $\pi_i^k$. The projection onto the first component in (4) is multiplication by $\pi_i$ on the two-step torsion.

At the split primes the faithful trace kernel is locally a power of $E$, with the indicated integral trace lattice, so the mod-$\pi_i$ finite condition is exactly the usual one. To see this also at $p$, the split Kummer complexes are the Kummer complexes of $E$ tensored with the split free lattice. Reduction by its integral endomorphism $\pi_i^k$ gives the coefficient quotient. For $k=1,2$ it is annihilated by $p$. A split local lift of an $E[p]$ finite class to the constant component of (4) is therefore again finite. At any other good prime away from $p,q$ the extension is unramified and the kernel has good reduction, giving the unramified local condition at these levels. At $q$, the residual $V$ has zero invariants and zero dual invariants, so the local Euler characteristic formula gives $H^1(\mathbb Q_q,V)=0$. All three local cohomology groups vanish for $V$ and hence for each successive extension of copies of $V$ in the $\pi_i$-power torsion. This establishes the stated residual Selmer group, with its ordinary self-dual local conditions.

## A symmetric governing matrix

Use the alternating Weil pairing $e:V\otimes V\to\mu_p$, with additive notation for its values. Take cocycle representatives $x$ of $S$ linearly in $x$. For $x,t\in S$, the class of $e(x\cup t)$ vanishes in $H^2(\mathbb Q,\mu_p)$: local Kummer conditions are isotropic everywhere and global Brauer classes are detected locally. There are bilinear continuous one-cochains $f_{x,t}$ with
$$
  df_{x,t}=e(x\cup t),\qquad
  f_{x,t}(h)-f_{t,x}(h)=-e(x(h),t(h)).                            \tag{5}
$$
Indeed the coboundary of the right side equals $e(x\cup t)-e(t\cup x)$ by alternation of $e$. Choose primitives on the diagonal and one of each pair of off-diagonal basis entries, and recover the other by (5). Enlarge the finite splitting set $\Sigma$ to contain $p$, the bad places and every prime of ramification of a common finite Galois quotient through which the cocycles, cochains and their coefficient actions factor.

Assume temporarily that $\chi|_{G_v}=0$ at $\Sigma$ and that at an unramified $q\notin\Sigma$ all $x$ vanish identically as cocycles on the chosen decomposition group. By (4) a global two-step lift is described by $dy=-\chi\cup x$. The right hand side is everywhere locally a coboundary. At $\Sigma$ and $q$ take $y_v=0$, and elsewhere take an unramified lift by cohomological dimension one of the residue Galois group. These lifts have the required local finite conditions. The local-global kernel in $H^2(\mathbb Q,V)$ is zero. Its Poitou–Tate dual is the everywhere locally trivial subgroup of $H^1(\mathbb Q,V)$: restriction of any such class to $\mathbb Q(V)$ is a homomorphism zero on all Frobenius elements by Chebotarev, and inflation from the residual image contributes zero by the central scalar $-I$. A global cochain $y$ therefore exists.

To correct it to a global Selmer lift it is necessary and sufficient that
$$
                \sum_v\operatorname{inv}_v e((y-y_v)\cup t)=0
                          \qquad(t\in S).
   \tag{6}
$$
Indeed the difference classes are well defined modulo the bottom local conditions. Their inverse image condition from the two-step Kummer subgroup is precisely the bottom Kummer condition: both are kernels of the corresponding maps into the local $H^1$ of $A_i$. Finite-module Poitou–Tate and self-duality give (6). A change of representative for the projected global class can first be lifted to a coboundary. The cochain $e(y\cup t)-\chi\cup f_{x,t}$ is a global two-cocycle by (5) and the Leibniz rule. Its invariants sum to zero. Thus (6) is the invariant sum of $\chi\cup f_{x,t}-e(y_v\cup t)$. At $\Sigma$ this is zero, and away from $\Sigma,q$ it is unramified. At $q$ the cochain $f_{x,t}$ is an unramified cocycle because $x$ and $t$ vanish there. The nonzero tame inertia row of $\chi$ pairs perfectly with the unramified line of $\mu_p$. Consequently the obstruction in (6), in a coordinate of $\mu_p$, is a common nonzero multiple of
$$
                         f_{x,t}(\operatorname{Fr}_q).              \tag{7}
$$
This is symmetric by (5).

## Realization at one conductor prime

We may also require $q$ to split in a fixed cyclotomic field $\mathbb Q(\mu_m)$ with $(m,p)=1$. Set $K=\mathbb Q(V)$ and let $W$ be obtained from $\mathbb Q(\mu_{p^n},\mu_m)$ by adjoining $p^n$-th roots of all rational primes in $\Sigma$. Over $\mathbb Q(\mu_{p^n})$ this extension is abelian: the radical extensions are abelian there and so is the cyclotomic factor. There is an automorphism of $KW$ restricting to $-I$ on $K$ and the identity on $W$. Indeed $K\mathbb Q(\mu_{p^n})$ has perfect group $\mathrm{SL}_2(\mathbb F_p)$ over $\mathbb Q(\mu_{p^n})$, since the abelianization of $\mathrm{GL}_2(\mathbb F_p)$ is its determinant; hence it has trivial intersection there with the abelian $W$. The lift acts trivially by conjugation on $\operatorname{Gal}(KW/K)$, via restriction to $W$.

On $G_K$ the joint values $(x(h))_{x\in S}$ fill $\operatorname{Hom}(S,V)$. Restriction is injective in degree one by $-I$, and the image is invariant under the full matrix algebra on $V$. A proper such submodule would force a nonzero linear combination of the classes to vanish on $G_K$. The same full image occurs on $G_{KW}$. Its possible quotient by this smaller image is both a quotient of the joint image with $-I$ acting as minus one, and an equivariant quotient of $\operatorname{Gal}(KW/K)$ on which the chosen lift acts trivially. This quotient is zero. Modify the lift on the left by an element of $G_{KW}$ so that the resulting $\gamma$ has $x(\gamma)=0$ for all $x$.

For $h_1,h_2\in G_{KW}$ the coboundary formula gives
$$
 f_{x,t}([h_1,h_2])
       =-e(x(h_1),t(h_2))+e(x(h_2),t(h_1)).
      \tag{8}
$$
All $x$ vanish on this commutator. Taking the two evaluation rows supported on different basis vectors of $S$ varies any one off-diagonal symmetric pair. Taking both supported on the same basis vector varies just its diagonal entry by $-2e(u,v)$, which ranges over $\mu_p$. Products of the commutators add these matrices. Multiplying $\gamma$ on the left changes (7) by their sum and preserves all its previous requirements. Chebotarev in a common finite quotient thus produces a positive-density set of rational $q$, choosing a place over each to realize the specified representative. Every old cocycle vanishes on its decomposition group since it is unramified there and vanishes on the representative. Since $q$ splits in $W$, every prime in $\Sigma$ is a $p^n$-th power modulo $q$ and splits in $L_n$. This proves (1), including simultaneous depth.

When $B$ is nondegenerate, (1) is zero. The global $A_i[\pi_i]$ has no invariants. Kummer exactness identifies $\operatorname{Sel}_{\pi_i^k}(A_i)$ with $\operatorname{Sel}_{\pi_i^\infty}(A_i)[\pi_i^k]$: local classes are tested by their images in $H^1(\mathbb Q_v,A_i)$, and there is no rational $p$-power torsion. Thus no element of order $\pi_i^2$ occurs. The full Selmer group is its $s$-dimensional residual subgroup. This gives (2) and rank zero for each faithful factor. By the trace isogeny decomposition, the ranks of $E(L_i)$ and $E(\mathbb Q)$ coincide. For equality of points, the torsion of $E(\mathbb Q^{\rm ab})$ is finite by the open adelic image theorem for non-CM curves: the commutator image contains $\mathrm{SL}_2(\mathbb Z_\ell)$ at almost every $\ell$ and contains an open subgroup of $\mathrm{SL}_2$ at each remaining $\ell$. This follows also by taking commutators of elementary congruence subgroups inside the open adelic image. Add the ramified primes of the finite abelian field of definition of this torsion to $\Sigma$. Every nontrivial subfield of $L_i$ ramifies at $q$, so $E(L_i)_{\rm tors}=E(\mathbb Q)_{\rm tors}=0$. For a point $P$ in $E(L_i)$ and $h\in\operatorname{Gal}(L_i/\mathbb Q)$, $hP-P$ is torsion by equality of ranks, and hence zero. This proves the point assertion.

## Integral specialization of Kato's system

Now let $p$ be an ordinary nonanomalous prime of R2670, outside the finite exceptional set there. Kato's Kolyvagin system for $T=T_pE$ with real Néron period is primitive modulo $p$ by Kriz–Nordentoft, Theorem 5.14, with the same curve-specific hypotheses verified in R2670. Choose once and for all a residual vertex $d$ with $\bar\kappa_d^{\rm Kato}\ne0$. One may use the critical determinant vertex of R2289, R2293 or R2670. Only existence is needed: the integer $d$ supplies test primes for the proof and none divides the conductor of the characters in (3). In the preceding choice of $q$ put all primes dividing $d$ in $\Sigma$ and set $m=d$. This imposes splitting in both directions: each prime dividing $d$ splits in $L_n$, and $q$ splits in $\mathbb Q(\mu_d)$.

Fix a nonidentity $\eta$ with field $L_i$. Put $T_\eta=T\otimes_{\mathbb Z_p}\mathcal O_i(\eta)$. Inversion of $\eta$ changes conventions only and both characters will occur. The integral finite-character twist of Kato's Euler system is the construction in Mazur–Rubin, *Kolyvagin systems*, Remark 3.2.5. Explicitly, at any test field $F$ of prime-to-$q$ conductor one takes the class at $FL_i$, identifies coefficients there after choosing a basis of the character, and corestricts to $F$ with the twisted coefficients. The $p$-cyclotomic variable is allowed as well. The restriction of this class to $FL_i$ is the sum of conjugates of the original class with the character weights. This is an integral transfer, without a character idempotent or division by $[L_i:\mathbb Q]$. The norm relations give the twisted Euler system. For auxiliary primes split in $L_i$ the Euler polynomials and the auxiliary derivative operators are literally the old ones.

Here is the residual comparison at the one vertex that is needed. For every divisor $a$ of $d$, the twisted class over $\mathbb Q(\mu_a)$ reduces modulo $\pi_i$ to the ordinary corestriction of the original class from $\mathbb Q(\mu_a)L_i$. By the Euler norm relation at $q$ it is the old residual class multiplied by $P_q(1)$, since $q$ splits in $\mathbb Q(\mu_a)$. In the usual elliptic Euler polynomial this multiplier is $1-a_q+q\equiv4\bmod p$. The reciprocal convention or the imprimitive special-value convention inserts powers of $q$, which are one modulo $p$. The auxiliary derivative sums commute with this reduction. Their descents are determined by restriction since the residual invariants over these abelian test fields are zero. If one uses the corrected Euler-to-Kolyvagin map, formula (33) of Mazur–Rubin Appendix A expresses its value at $d$ by integral sums of these derivative classes over subproducts $a\mid d$, with coefficients from the auxiliary Euler polynomials and Frobenius elements. Those polynomials coincide at the primes of $d$ since those primes split in $L_i$; the same residual scalar thus occurs in each term. This gives
$$
                    \bar\kappa^\eta_d=4\,\bar\kappa_d^{\rm Kato}
                                      \ne0.                          \tag{9}
$$
One can use only maximal abelian $p$-subfields of the test cyclotomic fields in this comparison, with the same residual scalar. Equation (9) is the integral primitivity required for the twist even though its conductor prime is residual-conductor lowering.

For clarity, the rank-one DVR theorem applies to this twist. Its residual module and residual Cartier dual are absolutely irreducible. The full division image is disjoint from $L_i$: its abelianization is cyclotomic, unramified outside $p$, whereas $L_i$ is totally ramified at $q$. Hence one can take a determinant-one integral unipotent with unit off-diagonal and trivial $\eta$ in the large-image hypothesis. The joint image with all $p$-power roots of unity contains a central lift of $-I$ acting by minus one on both residual modules; this kills the two required degree-one cohomology groups. The residue characteristic is at least five. Use the Kolyvagin primes of the twist, with $d$ among the allowable residual vertices. Surjectivity on the residual unipotent conjugacy class gives the cyclic Frobenius cokernel for the Euler-to-Kolyvagin map, and purity of the Frobenius eigenvalues at good primes gives injectivity of all the required Frobenius powers minus one in characteristic zero. Take the full auxiliary set of good primes outside $p,q$ with old residual Frobenius a nonidentity transvection and $\ell\equiv1\bmod p$. This is the residual admissible set for the twist and contains its deeper test sets. At such primes condition (a) of Theorem 3.2.4 follows by Nakayama, irrespective of splitting; the construction of the twisted Euler system gives the appropriately twisted polynomial there. Thus no general splitting assertion about deep auxiliary primes is needed. The canonical local condition at the tame $q$ has zero cohomology at every finite coefficient level, as proved above. At the fixed bad primes the representation is the old one tensored with $\mathcal O_i$ and $p$ avoids the component numbers. At $p$ it is also split from the twist and the local dual has no invariants by nonanomalous good reduction. Saturation of the compact canonical condition follows from its rational kernel definition at primes away from $p$ and from the full condition at $p$. These verify the hypotheses of Mazur–Rubin §§3.2, 3.5 and 5.2; their Theorem 5.2.15 gives core rank one since $\eta$ is even.

The faithful lattice is free of rank one over the cyclotomic order, so its discrete representation over $\mathcal O_i$ is precisely the discrete twist $W_\eta=T_\eta\otimes_{\mathcal O_i}(\operatorname{Frac}(\mathcal O_i)/\mathcal O_i)$. Its Cartier dual in the compact/discrete convention is the inverse-character discrete twist, up to the principal codifferent (a choice of generator identifies the two lattices). Thus the usual discrete classical groups of both $\eta$ and $\eta^{-1}$ have length $s$ by (2). The corresponding compact classical groups are zero by inverse limits. Indeed at the split $p$ and bad primes their conditions are the ordinary elliptic finite conditions with extended coefficients. At good primes away from $p,q$ both use the unramified condition on finite torsion, and at $q$ all cohomology vanishes. The strict subgroup at $p$ of the inverse discrete twist is consequently finite. By (9) and Mazur–Rubin Corollary 5.2.13, the relaxed compact group $H^1_{\mathrm{rel}}(\mathbb Q,T_\eta)$ is free of rank one and
$$
 \operatorname{length}_{\mathcal O_i}
    \left(H^1_{\mathrm{rel}}(\mathbb Q,T_\eta)/\mathcal O_i\kappa^\eta_1\right)
              =\operatorname{length}_{\mathcal O_i}
                       H^1_{\mathrm{str}}(\mathbb Q,W_{\eta^{-1}}).
   \tag{10}
$$
Here $\kappa^\eta_1$ is the initial twisted Kato class. Comparing full and finite conditions at $p$ gives the Poitou–Tate sequence
$$
 0\to H^1_{\mathrm{rel}}(\mathbb Q,T_\eta)
 \longrightarrow H^1_{/f}(\mathbb Q_p,T_\eta)
 \longrightarrow H^1_{\mathrm{cl}}(\mathbb Q,W_{\eta^{-1}})^\vee
 \longrightarrow H^1_{\mathrm{str}}(\mathbb Q,W_{\eta^{-1}})^\vee
 \to0 .
$$
Combining with (10) yields length $s$ for the local singular lattice modulo the localization of $\kappa^\eta_1$.

Kato's explicit reciprocity in the abelian group ring, in the normalization given in Kim §2.3.1, evaluates the dual exponential of the same unnormalized character-weighted sum. Since $p$ splits in $L_i$, localization of corestriction is the sum over the distinct places above $p$, with each local map of degree one. For a faithful character the Euler factor at $q$ of the primitive twist is one. At $p$ its removed Euler factor is $\#E(\mathbb F_p)/p$ since $\eta(p)=1$. This is also the singular local lattice factor for $\exp^*$ with Néron differential: the formal logarithm has image $p\mathbb Z_p$ on the formal kernel, and passage to the full local points divides this lattice by the $p$-part of $\#E(\mathbb F_p)$. Local duality gives its reciprocal lattice, which is $(\#E(\mathbb F_p)/p)\mathbb Z_p$ up to unit at a nonanomalous prime. Tensor with $\mathcal O_i$ since the character is split at $p$. Thus the local index just calculated is precisely the valuation of the primitive algebraic value. The Gauss sum changing from the additive to the multiplicative-character normalization is a $p$-unit, as its product with the inverse-character Gauss sum is the prime-to-$p$ conductor up to sign. Fixed real-period modular-symbol constants are $p$-units at the study primes by R2670. This proves (3), for every character through the chosen block.

## Arithmetic terms of the rank-zero formula

The integral dual of the faithful trace lattice is isomorphic to it because the codifferent of $\mathbb Z[\zeta_{p^i}]$ is principal and conjugation identifies the two action conventions. Thus neither $A_i$ nor its dual has rational $p$-torsion. Its rank-zero regulator is one. At $q$, the geometric inertia invariants of $A_i[p^\infty]$ are the constant tuples with common coordinate in $E[p]$, since the adjacent trace multiplies the common coordinate by $p$. Frobenius on this finite group is $-I$, and it has no invariants. To see that this computes the $p$-primary component group, over the maximal unramified henselian extension the identity-component points are $p$-divisible (formal étaleness and surjectivity on the connected group over the algebraic closure of the residue field). Their $p$-primary torsion is divisible and contained in the finite inertia-invariant group, hence zero. The component exact sequence now identifies the torsion of the components with the inertia invariants at $p$-power order. Everywhere else $A_i$ has good reduction or is a power of $E$ at an original split bad place. All local component numbers are thus units at $p$.

Write $b=\varphi(p^i)$. The ratio of the real Néron period of $A_i$ to $\Omega_E^b$ is a $p$-unit in the sense of R2674: a $\mathbb Z$-basis of the faithful lattice gives a split isomorphism over $L_i$, integral at every place over $p$, and at a real embedding the top differential changes by the same algebraic factor up to sign. Possible real component conventions contribute powers of two. By Artin factorization and (3), the $p$-valuation of $L(A_i,1)/\Omega_{A_i}$ is $s$. All its faithful characters are nonvanishing, so Kato's abelian-character finiteness as in Stein, Theorem 1.1(2), gives finite whole $\Sha(A_i)$. This uses the prime-to-$p$ integral idempotents away from the group order and rational Tate modules at the finitely many exceptional primes as in R2674. Formula (2) supplies precisely $p^s$, proving the full rank-zero BSD identity at $p$.

In this calculation the $s$ residual coordinates have all moved into the finite group of the rank-zero faithful factor. Thus the construction detects every original residual coordinate with one ramified auxiliary prime. The number $s$ still includes the dimension of the original divisible group's $p$-torsion; the calculation by itself does not bound that dimension as the study prime varies.

Primary references: B. Mazur and K. Rubin, [*Kolyvagin systems*](https://doi.org/10.1090/memo/0799), §§3.2, 3.5, 5.2 and Appendix A (33); C.-H. Kim, [*The structure of Selmer groups and the Iwasawa main conjecture for elliptic curves*](https://arxiv.org/abs/2203.12159), §§2–3; D. Kriz and A. C. Nordentoft, [*Horizontal p-adic L-functions*](https://arxiv.org/abs/2310.20678), Theorem 5.14; K. Kato, [*p-adic Hodge theory and values of zeta functions of modular forms*](https://www.numdam.org/item/AST_2004__295__117_0/), §§12–14; J. S. Milne, [*Arithmetic Duality Theorems*](https://www.jmilne.org/math/Books/ADTnot.pdf), I §§4–7; W. Stein, [*Shafarevich–Tate groups of nonsquare order*](https://wstein.org/papers/nonsquaresha/final2.pdf), Theorem 1.1(2).
