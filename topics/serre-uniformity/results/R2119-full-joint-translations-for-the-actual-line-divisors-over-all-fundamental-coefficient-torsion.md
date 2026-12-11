# Full joint translations for the actual line divisors over all fundamental coefficient torsion

Keep the finite list of levels and the constant-subline lattices $T_r$ over $R_r$ of [the independent congruence kernels](R2119-independent-full-congruence-images-on-every-finite-list-of-fundamental-levels.md). Write $\pi_r$ for a uniformizer and
$$
        \mathcal K=\overline{\mathbf Q}^{\bigcap_r\ker\rho_r}.
$$
For each $r$ take an abelian variety equipped with a Galois-equivariant projection of its integral Tate module onto the summand $T_r$. We use the projected $p$-adic Kummer maps, with values in $T_r$. They apply also to the $p$-adic completions of Mordell–Weil modules. Let $L/\mathbf Q$ be finite Galois of degree prime to $p$, with group $\Gamma$. Choose points $P_{ri}$ over $L$, $1\le i\le d_r$, and let
$$
  u_{ri}\in L^\times/L^{\times p}
$$
be the images of their projected Kummer classes by $T_r\to T_r/\pi_r\to\mu_p$.

**Theorem.** Suppose the $u_{ri}$ are jointly independent over $\mathbf F_p$, and their span is a $\Gamma$-submodule with no constituent factoring through $\operatorname{Gal}((L\cap\mathbf Q(\mu_p))/\mathbf Q)$. Then the joint Kummer homomorphism is surjective.
$$
               G_{L\mathcal K}\longrightarrow
                          \prod_r T_r^{d_r}.                            \tag{1}
$$
In particular the joint degree over $L\mathcal K$ for translation coordinates modulo $\pi_r^{a_r}$ is exactly $p^{2\sum_r a_r d_r}$.

The theorem applies simultaneously to any finite list of different full projective first line levels of [the maximal-prime construction](R2119-one-preselected-quotient-for-all-maximal-exceptional-pairs-without-integrality.md), and a nonzero original $S_3$ binary detection at the same $p$, when present. At these levels $d_r=r$ and at the binary level $d_2=2$. One may also insert the binary CM detections for distinct quadratic fields unramified at $p$ or distinct non-Galois cubic fields up to isomorphism with $S_3$ closure, taking one detected copy per type. In this assertion use only one copy if an original and a CM detection have the same type. No linear independence of two copies with the same unit value is presumed.

## 1. The independent radicals survive the torsion field

The Galois group of $\mathcal K$ has a normal pro-$p$ subgroup with quotient $\mathbf F_p^\times$ via the residual determinant. Indeed the common upper unipotent group and the congruence groups are pro-$p$, as is the determinant kernel of reduction on $\mathbf Z_p^\times$. Thus
$$
                  L\cap\mathcal K=L\cap\mathbf Q(\mu_p)=L_0 .
$$
For a Kummer class over $L$ that vanishes on $G_{L\mathcal K}$, inflation-restriction puts it in the image of
$$
            H^1(\operatorname{Gal}(L\mathcal K/L),\mu_p).
$$
Every element of $\operatorname{Gal}(L/L_0)$ lifts to one acting trivially on $\mathcal K$. This lift acts trivially on the coefficient group and by trivial conjugation on $\operatorname{Gal}(L\mathcal K/L)$, as is seen by restriction to $\mathcal K$. Thus the inflation image is fixed by $\operatorname{Gal}(L/L_0)$. There is no nonzero vector of this kind in the specified span by semisimplicity and the constituent hypothesis.

It follows that the restrictions of all the $u_{ri}$ are independent as homomorphisms into $\mu_p$. Here the action over $L\mathcal K$ is trivial, so no coboundaries remain. The image of (1) therefore surjects onto the entire product of the bottom residual coordinates.

## 2. The other coordinates and the higher translations

Let $W$ be the image of (1). This is a closed additive subgroup. It is stable under the joint linear action of $G_L$ on the target, because the selected points are defined over $L$. This follows directly by evaluating each cocycle on a conjugate of an element acting trivially on the coefficients. Over $L$ the joint linear image still contains every element of the normal pro-$p$ subgroup of §1. In particular it contains the independent congruence kernels and an element acting by the same residual upper unipotent with top-right entry one at every level.

Apply that element minus one to $W$ modulo the uniformizers. Arbitrary bottom coordinates yield all top coordinates with zero bottom. Hence the full product modulo the uniformizers is attained. This uses no a priori stability of $W$ under the coefficient rings.

At a single level $r$ and $i\ge1$, take the element acting by
$$
                    \operatorname{diag}(1+\pi_r^i,(1+\pi_r^i)^{-1})
$$
at that level and by the identity elsewhere. It exists by the independent congruence kernel theorem. Its difference from the identity acting on $W$ gives elements supported at $r$ alone, divisible by $\pi_r^i$, and with arbitrary residues there after division by $\pi_r^i$. Indeed the leading matrix is $\operatorname{diag}(1,-1)$, invertible on the two coordinates of every copy. Correcting errors to successive orders at each level and taking limits proves (1). The degree formula follows from the rank two and residue field $\mathbf F_p$.

## 3. Application to actual divisors

Use the compositum of the projective line fields with all their conjugates and of the relevant quadratic and $S_3$ fields. The degree is prime to $p$ because $p\nmid r(r-1)(r+1)$ at the indicated auxiliaries. At a full projective level use a basis of the integral augmentation on the $r+1$ lines. By §§2–3 of the maximal-prime construction its actual discriminant ratios give an injective residual augmentation of dimension $r$ and are precisely the bottom Kummer coordinates. At these auxiliary levels the ring is $\mathbf Z_p$ and the integral summand on the Jacobian has rank two. One can work directly on that Jacobian with the Hecke projection. At the binary level the corresponding assertion, including when $R_2$ is ramified, is §3 of [the two lattices theorem](R2119-the-two-integral-lattices-the-ramification-criterion-and-one-binary-factor-for-all-detections.md). A single nonzero standard evaluation generates the whole irreducible two-dimensional type. Take two translates with independent values. A quadratic detection gives one dimension. In each case passing to the compositum preserves nonzero values by the norm and the prime-to-$p$ degree.

The line augmentations are absolutely irreducible by double transitivity and semisimplicity. Those at distinct auxiliary primes have distinct dimensions. The two-dimensional standard types are distinguished by their kernels, since the $S_3$ standard representation is faithful and the cubic subfields inside a fixed closure are conjugate. The quadratic types are distinguished by their fields. Distinct simple submodules have direct sum here because the types are pairwise inequivalent. None of the higher-dimensional types factors through a cyclic quotient of order dividing $p-1$. The quadratic fields unramified at $p$ are disjoint from $\mathbf Q(\mu_p)$. This checks both hypotheses and proves the simultaneous application.

The conclusion concerns the actual translation group even after adjoining the full indicated linear torsion. It does not assert that these independent division towers force an upper bound on the original exceptional prime.
