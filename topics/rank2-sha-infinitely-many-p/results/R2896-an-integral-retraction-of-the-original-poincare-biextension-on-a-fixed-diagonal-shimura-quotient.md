# R2896 — An integral retraction of the original Poincaré biextension on a fixed diagonal Shimura quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-integral-retraction-of-the-original-poincare-biextension-on-a-fixed-diagonal-shimura-quotient.md)。以下保留全部证明正文。

# An integral retraction of the original Poincaré biextension on a fixed diagonal Shimura quotient

Let $A:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Use the fixed switch of R2844 and the fixed deep congruence level from R2876. After passing to a connected normal refinement and to a fixed number field $H$ containing its field of definition, there is a finite Galois cover of smooth projective curves $Y\to X$ with deck group $D$ and a surjection $f:J(Y)\to A$ over $H$. One can take a Galois closure by a normal congruence refinement and pull the previous quotient back via the induced norm. The bottom Jacobian is totally toric at the fixed switch and $A$ has potentially good reduction there, so $\operatorname{Hom}_{\overline{\mathbf Q}}(J(X),A)=0$. All deck transformations can be defined over $H$ after a fixed enlargement. We will recover the complete native Poincaré biextension integrally up to one explicit fixed positive multiplier. The construction uses simultaneous deck translation of two sources.

## An integral identity on the original pair

Write $J=J(Y)$, and use the canonical principal polarizations of $J$ and $A$. Let $j=f^\dagger:A\to J$ be the polarized dual. For $d\in D$ let $d_*$ be its Albanese action on $J$ and put $f_d=f d_*$. With $\mathcal P_A$ the rigidified Poincaré biextension on $A\times A$, form
$$
          \mathcal L=\bigotimes_{d\in D}(f_d\times f_d)^*\mathcal P_A
                                \qquad\text{on }J\times J.
$$
This is an actual rigidified line bundle with its two partial addition laws. It is canonically invariant under simultaneous deck translation, which permutes the labeled factors. There is a canonical descent of its underlying line bundle $\overline{\mathcal L}$ to $(J\times J)/D_{\rm diag}$. Indeed each geometric stabilizer acts trivially on the fiber: if $h$ fixes the point, the factors indexed by a cycle of $d\mapsto dh$ are the same line at that point, and their tensor permutation acts trivially. In characteristic zero, finite quotient descent for a linearized line bundle with trivial stabilizer characters gives the assertion. Alternatively, the two-source comparison below can be made directly with the equivariant rigidified biextension before coarse descent. Independent deck actions are not part of this linearization.

Let $a_d=f d_* f^\dagger\in\operatorname{End}(A)$. Define $\deg(0)=0$ and
$$
                           m=\sum_{d\in D}\deg(a_d).                      \tag{1}
$$
We have a canonical isomorphism of rigidified biextensions
$$
                 (j\times j)^*\mathcal L\ \simeq\ 
                                  \mathcal P_A^{\otimes m}.               \tag{2}
$$
For every endomorphism $a$ the pullback by $(a,a)$ corresponds to $a^\dagger a=[\deg(a)]$ under the Poincaré identification changing one argument to the dual, also for $a=0$. Biextension tensor product adds the resulting homomorphisms. This proves (2). The identity deck element gives $a_1=ff^\dagger=[n]$ for an integer $n>0$: the restriction of the polarization by the nonzero map $j$ is a positive polarization of the elliptic curve. Consequently $m\geq n^2$. All data in (1) are fixed once, independently of the angular conductor and of the study prime.

Write $b:A\times A\to(J\times J)/D_{\rm diag}$ for the composition of $j\times j$ with the quotient map. In particular $b^*\overline{\mathcal L}\simeq\mathcal P_A^{\otimes m}$ as line bundles, with rigidifications obtained by pullback. For every $\ell\nmid m$ the integral $\ell$-adic central pairing is recovered with unit multiplier. In torsion degree $\ell^k$ this is the identity
$$
                   \prod_{d\in D}e_{\ell^k}(a_d u,a_d v)
                                   =e_{\ell^k}(u,v)^m,\qquad
                       u,v\in A[\ell^k].                                  \tag{3}
$$
It holds for every $k$, over the indicated base field and with Galois action. The corresponding two-source Poincaré central extension is pushed out by the $m$th power on the central multiplicative group, as follows from the rigidified identity (2). For example these statements apply on evaluation at the original points $P_2,\sqrt{-3}P_1$, allowing division points and rigidifications as in R2888. In particular they compare the biextension on the specified pair even when an individual scalar specialization of a height vanishes. For the real polarized Néron–Tate form one likewise has
$$
                         \sum_d\langle a_d P,a_d Q\rangle
                                             =m\langle P,Q\rangle .
$$

There is an equally direct construction on actual divisors before applying $J$. A nonconstant curve map $\phi:Y\to A$ inducing $f$ exists after a further fixed extension and choice of base point, and an initial multiple may be absorbed into $f$. Under the canonical polarizations $j$ is pullback on $\operatorname{Pic}^0$. Hence $j(P)$ is the class of the actual degree-zero divisor $\phi^*([P]-[0])$ over the field of definition of $P$ and the map. The positive and negative divisors each have degree $\deg\phi$, fixed for all points, conductors and study primes. Changing a translation of $\phi$ leaves its action on $\operatorname{Pic}^0$ unchanged. The simultaneous retraction therefore uses bounded-degree signed divisors for the native pair. It does not require their preimages to be CM points.

## The separate deck traces and the place of the fixed switch

If both deck variables are summed independently, the resulting biextension is canonically trivial. Indeed
$$
       \bigotimes_{d,e\in D}(f_d\times f_e)^*\mathcal P_A
       \simeq \big((\sum_d f_d)\times(\sum_e f_e)\big)^*\mathcal P_A .
$$
For the cover map $\pi:Y\to X$ one has $\sum_d d_*=\pi^*\pi_*$; on divisors the stabilizer multiplicity at a ramified point is exactly the pullback multiplicity. Since $f\pi^*:J(X)\to A$ vanishes, both sums vanish. Thus passage to two unlinked old projections loses the information in (2).

The distinction also has a reduction-theoretic consequence. Pass to a fixed extension on which the Jacobians have semistable reduction and $A$ has good reduction at the switch. The morphisms $f_d$ extend to the Néron models and vanish on the torus in the connected special fiber of $J$: a torus has no nonzero group homomorphism to an abelian variety. Thus the maps on toric character data induced by $f_d$ are zero. Each diagonal summand of the comparison factors through the good abelian quotient of the connected special fiber. In particular (2) supplies no nonzero morphism from the old torus of $J(X)$ to $A$, and the Brandt character in that torus does not evaluate directly on (2).

The two-source native biextension is now present on an explicit fixed diagonal quotient with the nonzero integral multiplier (1). R2892 shows that complete linear CM traces to the rank-two target are torsion, uniformly in the levels. The remaining arithmetic issue is to compare a simultaneous CM specialization in the fixed Brandt problem with the actual divisor lifts above, or to obtain the required upper bound by another method. Neither (2) nor the trace vanishing asserts nonvanishing of the distinguished Brandt angular residue.
