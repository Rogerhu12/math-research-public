# R3742 — At the least native CM weight the divided global diagonal reduces to the weight-p diagonal on both actual Artin Hecke blocks

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-at-the-least-native-cm-weight-the-divided-global-diagonal-reduces-to-the-weight-p-diagonal-on-both-actual-artin-hecke-blocks.md)。以下保留全部证明正文。

# At the least native CM weight the divided global diagonal reduces to the weight-p diagonal on both actual Artin Hecke blocks

Keep $K=\mathbf Q(\sqrt{-3})$, $q=19$ or $37$, and the original definite period $B_\xi$ for either marking of the [CM diagonal construction](../notes/2026-12-14-the-entire-inert-signed-fermat-period-at-integral-weights-is-the-logarithm-of-a-single-two-dimensional-cm-diagonal-summand.md). For all sufficiently large inert $p$, the least positive power of the norm-one kernel which forgets the full tame norm-one character is $m=(p+1)/2$. At this first weight there are two different integral conclusions.

* The actual logarithmic evaluation of the global diagonal for weights $(2,p+2,p+2)$ is
$$
 \frac{Z^{\rm et}_{\alpha,\xi}(m)}{N^p p!}
    =\frac{-2(-1)^m}{p+1}\,c_*^m P_p(\gamma^{p+1})B_\xi(\gamma^{p+1}-1).
                                                                       \tag{1}
$$
It has valuation at least two before division. It has valuation exactly two precisely when the original bounded signed series has a unit linear coefficient.
* In the actual integral étale Hecke block at the two residual CM systems, the global diagonal class is divisible by $p$. There is a specified division whose reduction is **the unreduced-level $(2,p,p)$ BSV diagonal class modulo $p$**, via natural maps in both coefficient systems and their central twists. This compatibility is at the fixed tame level, before choosing an ordinary $U_p$ refinement. It applies after taking the image lattice in the genuine characteristic-zero CM eigenpacket. The same finite set of excluded primes works for the two markings.

The two statements concern different maps. The last global class does not come with a mod-$p$ integral identification of the high-weight Bloch–Kato logarithm with the low-weight logarithm. In particular its mere divisibility cannot be used to decide the valuation in (1).

## First weight and first normalized logarithm

The torus relation on the primitive shell is $v(\beta)=-T^2/j^2\bmod p^k$, as in the cited construction. Since the first directions realize the full cyclic norm-one group of order $p+1$, $p+1\mid2m$ is exactly the condition for this power of its tame part to be trivial for every first direction. At the least such $m$, $2m=p+1$ is divisible by six, so $D^{2m}$ has trivial finite unit factor and the actual input forms are still
$$
            g=\theta(D^{p+1}C'),\qquad h=\theta(\bar D^{p+1}\bar C'),
            \qquad \xi=C'/(C')^c.
$$
The sign which occurs when $m$ is odd must now be retained: for the two norm indices $A+B=0\bmod p^k$, both $p$-units, $B^{-2m}/(AB)^{-m}=(A/B)^m=(-1)^m\bmod p^k$. All counts, the tail of the even cyclotomic product, and the fixed-weight slope comparison are those in the proof of the cited construction. Its four crystalline Euler factors and numerator are also unchanged on putting $2m=p+1$. This proves (1), including for $p\equiv5\bmod12$. Since $v_p(\gamma^{p+1}-1)=1$ and $B_\xi(0)=0$, reduction of the right side after division by $p$ reads a nonzero unit precisely when $B_\xi'(0)$ is a unit. Also $v_p(p!)=1$. This establishes the first assertion. The other three summands in the characteristic-zero global eigenpacket vanish at this weight for all sufficiently large $p$ by exactly the same root-number, bounded-conductor and Kato argument, since $m$ now tends to infinity with $p$.

## A lattice containing the divided invariant

Write $V=\mathbf Z_p X+\mathbf Z_p Y$, $L=\operatorname{Sym}^p V$ (the symmetric quotient, as in BSV), and $k=\mathbf F_p$. The subspace $U=kX^p+kY^p\subset L/p$ is the Frobenius twist of the standard representation. On matrices in $\mathrm{GL}_2(\mathbf Z_p)$ it is just $V/p$. Let
$$
 L^\sharp=p^{-1}\{v\in L:v\bmod p\in U\},\qquad Q=(L/p)/U.
$$
Thus $L^\sharp/L=U$ by multiplication by $p$, and reduction of $L\hookrightarrow L^\sharp$ embeds $Q\hookrightarrow L^\sharp/p$. These are natural $\mathrm{GL}_2(\mathbf Z_p)$-equivariant maps, also for every prime-to-$p$ isogeny. The standard equivariant isomorphism
$$
           Q \simeq \operatorname{Sym}^{p-2}(V/p)\otimes\det(V/p)
$$
sends $X^{p-i}Y^i$ to $iX^{p-i-1}Y^{i-1}\otimes(X\wedge Y)$ for $1\le i\le p-1$. Indeed the formal derivative of a degree-$p$ polynomial lies in the kernel of multiplication $\operatorname{Sym}^{p-1}(V/p)\otimes(V/p)\to\operatorname{Sym}^p(V/p)$ by Euler's identity. This kernel is the image of $H\otimes(X\wedge Y)\mapsto HX\otimes Y-HY\otimes X$. The derivative has kernel $U$, and the formula identifies its image.

Use $\Delta=X_2Y_3-Y_2X_3$ to orient the invariant in the last two factors at both weights. Now $\Delta^p/p$ belongs to $L^\sharp\otimes L^\sharp$. Indeed the pure monomials acquire two allowed denominators $p$, while all mixed binomial coefficients are divisible by $p$. Upon reduction the two pure terms vanish, because each is $p$ times a product of the enlarged basis vectors. The remaining expression lies in $Q\otimes Q$ and is
$$
  \Delta^{p-2}\otimes(X_2\wedge Y_2)\otimes(X_3\wedge Y_3).             \tag{2}
$$
For the term indexed by $1\le i\le p-1$ the coefficient after the two identifications is
$$
 \frac{(-1)^i}{p}\binom pi i(p-i)
   \equiv i
   \equiv (-1)^{i-1}\binom{p-2}{i-1}\pmod p .
$$
This proves (2) and its primitivity as a coefficient tensor. It also exhibits the effect of the central twist: $\det R^1\pi_*\mathbf Z_p=\mathbf Z_p(-1)$, so the two determinant factors lower the BSV twist $p+2$ to $p$, exactly the twist for degree $p-2$ in both inputs.

## Removing the finite unwanted weight-three systems uniformly

At every unramified prime $\ell$ away from the fixed tame test level $N$ and $p$, the residual good-Hecke eigenvalues on the two high forms are $\ell a_\ell(F_{C'})$ and $\ell a_\ell(F_{\bar C'})$, respectively. Indeed $z^{p+1}\equiv Nz\bmod p$ at an inert prime, and the same holds for $\bar z$. Here $F_{C'}=\theta(C')$ and $F_{\bar C'}=\theta(\bar C')$ are the fixed weight-one forms. The residual Artin representations are absolutely irreducible for $p>3$: the two cubic characters of $G_K$ interchanged by conjugation are distinct modulo $p$. Write $\mathfrak m_2,\mathfrak m_3$ for the good-Hecke maximal ideals with the indicated systems, using normalized Hecke operators with the usual Fourier eigenvalues.

In either input, the localized étale cohomology with coefficients $U$ vanishes in every degree for all sufficiently large inert $p$. One can see this without a moving-weight lift. Take the fixed modular curve of level $N$ and the standard rank-two coefficient system in characteristic zero. Its interior degree-one Hecke eigensystems are those of weight three; its boundary systems are Eisenstein. None has all good eigenvalues $\ell a_\ell(F_{C'})$. Otherwise the semisimple Galois representation would be the cyclotomic twist of the irreducible finite Artin system, by Chebotarev and Brauer–Nesbitt at one fixed auxiliary coefficient prime. For a weight-three cuspform the Hodge–Tate weights at that auxiliary prime are $0,2$, while the Tate-twisted Artin system has weights $1,1$ in the matching convention. An Eisenstein representation is reducible. The same argument works with $\bar C'$.

For every pair consisting of an unwanted eigenpacket and either conjugate of the target system choose a good prime where their traces differ. From the resulting finite list choose an integral linear combination $T$ of the trace operators which separates every such pair. Indeed each forbidden equality is a proper rational linear subspace in the finite space of coefficients, and a finite union of such subspaces cannot exhaust that space. The product of $T-\lambda_h(T)$ over the unwanted systems, including their full Galois orbits with multiplicity, is rational integral. It vanishes there and is nonzero on both target systems. A fixed power kills any generalized eigenspaces. Localization at the target makes the operator a unit outside the finite set of prime divisors of its target norms and the finitely many chosen test primes.

For full integral detail, the cohomology of the standard integral local system is the cohomology of a fixed finite complex of finitely generated abelian groups on the complex modular curve, compatible with the finite Hecke correspondences. Comparison with étale cohomology and reduction therefore introduce only a fixed finite set of torsion primes. These may be excluded. Degree zero for the standard system has no invariant vector and ordinary cohomology vanishes above degree one on the affine geometric curve. This proves the assertion for $U$, which is that same fixed standard system in characteristic $p$. The argument works at the common level needed for all tame translates and old tests.

## Passing the coefficient identity through the global diagonal

For the integral global assertion work over the unramified coefficient ring containing the cubic values; the choice of a supersingular root of $f$ occurs only in the logarithmic formula. Localize the two last geometric cohomology factors at $\mathfrak m_2,\mathfrak m_3$ and retain the $f$ block on the first. The long exact sequence for $0\to L\to L^\sharp\to U\to0$ makes the map of integral cohomology for $L$ and $L^\sharp$ an isomorphism on each of the indicated input blocks. Likewise $0\to Q\to L^\sharp/p\to U\to0$ gives an isomorphism from $Q$-cohomology to that of $L^\sharp/p$ there. In these sequences one may use finite coefficient extensions by scalar extension. On the geometric curve $H^1(L)$ has no $p$-torsion: the only possible torsion is detected by invariants in $L/p$, and $\mathrm{SL}_2(\mathbf F_p)$ has no degree-$p$ invariant in $\operatorname{Sym}^p k^2$. For example invariance under the two unipotent root groups would force a nonzero degree-$p$ invariant to be a multiple both of $X^p-XY^{p-1}$ up to a pure $Y^p$ term and of its version with $X,Y$ interchanged, which is impossible for $p>3$. Full mod-$p$ geometric monodromy follows from the prime-to-$p$ level. Alternatively the exact comparisons may be made with derived tensor products first. Künneth on the three affine geometric curves gives the same comparisons in degree three of the external product.

Apply the actual construction $\kappa=\mathrm{HS}\,d_*(\mathrm{Det})$ of [Bertolini–Seveso–Venerucci, §2, equation (4)](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf). Both pushforward and the Hochschild–Serre edge map are linear in the invariant section and natural for coefficient maps, including reduction. With the enlarged two lattices use the integral invariant $\Delta^p/p$ before pushforward; the same determinant twist makes this an invariant section on the diagonal. Its class is a specified integral division by $p$ of the original class mapped to the enlarged lattices. Pull it back under the integral isomorphisms on the localized block. By (2), its reduction there is exactly the image of the BSV class for $(2,p,p)$ under the two embeddings $Q\hookrightarrow L^\sharp/p$, with the stated twist. Passing to the image of the original integral lattice in any of the designated characteristic-zero CM quotients preserves the divisibility assertion and transports the same reduced class by the induced quotient map. Fixed tame correspondences preserve it as well, using integral realizations away from their fixed denominators.

On the low side the Hecke labels are the residual Artin labels, since the determinant in each $Q$ accounts for the factor $\ell$ at good $\ell$. The equality is in their entire systems away from $Np$. For example the Hasse multiple of $F_{C'}$ and the old Frobenius expansion $F_{C'}(Q^p)$ in weight $p$ have the same good system, and $U_p$ acts on their span with the two distinct roots of $X^2+\chi_{F_{C'}}(p)$. Thus a specific refined ordinary projection on the low side requires its actual map from the high eigenquotient. The comparison above supplies a reduction in global cohomology and does not discard that refinement ambiguity. Proving that its specified first logarithmic digit survives at infinitely many $p$ remains open.
