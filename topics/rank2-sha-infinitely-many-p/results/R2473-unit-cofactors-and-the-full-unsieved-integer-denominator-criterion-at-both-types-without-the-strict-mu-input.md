# R2473 — Unit cofactors and the full unsieved integer denominator criterion at both types without the strict mu input

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-unit-cofactors-and-the-full-unsieved-integer-denominator-criterion-at-both-types-without-the-strict-mu-input.md)。以下保留全部证明正文。

# Unit cofactors and the full unsieved integer denominator criterion at both types without the strict mu input

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large study prime $r$ of **either** splitting type. Write $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$, $t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]|$ allowing infinity, and let $B_2(q)$ be the integer binomial moment of the full unaveraged quaternionic class sum at a good split auxiliary $q$. Put $a=v_r(q-1)>0$.

**Theorem.** One has
$$
                     v_r B_2(q)\ge\min(a,t_r).                         \tag{1}
$$
At an anomalous $q$ let $b$ be the maximal full rational torsion depth in $E(\mathbf F_q)$ and $d$ the valuation, truncated at $b$, of the determinant of the reductions of two fixed independent rational points of index prime to $r$, in a basis of $E(\mathbf F_q)/r^b$. Then
$$
           \min\{v_rB_2(q),a,t_r+2b\}=\min\{t_r+2d,a,t_r+2b\}.         \tag{2}
$$
In particular the conclusions for inert primes in [the previous conditional proof](../notes/2026-12-12-one-strict-two-variable-mu-component-suffices-for-all-anomalous-inert-denominators-with-a-preprint-input.md) hold **without** its assumption (H) and without invoking the Burungale–He–Kobayashi–Ota preprint for that assumption. We do not prove (H). Instead we supply the needed global integral determinant and its unit directly on the quotient used for the integer moment.

## Proving the multiplier is a unit

Consider any finite list of anomalous auxiliaries and the angular quotient at each of any available nonzero $r$-power depth. Allow any fixed additional product of regular angular factors. Work in
$$
           A=O[G'\times\prod_q G_q]/(\nu_q:q\text{ anomalous}),
$$
as in [the moving-prime cofactor theorem](../notes/2026-12-12-an-integral-global-cofactor-by-moving-regular-primes-with-no-two-variable-mu-hypothesis.md). Here $O$ is the completed coefficient ring on a single CM line. Use both primes of each auxiliary in the global ramification set. Let $Z$ be the marked CM element with all these auxiliary Euler factors omitted. Write $C_{\rm rel}$ for the global complex with the usual local conditions at the study places and both places at each auxiliary unrestricted. The claim is
$$
                         (Z)=(\det C_{\rm rel})                     \tag{3}
$$
over the indicated quotient, allowing the finite unramified extension for the marking. The determinant is that of the square differential. At the level of the global complex before appending the study row, the smoothed elliptic-unit vector is a **unit** times the cofactor vector in suitable bases.

First add a further regular angular factor of order $r^l$ at a fresh prime $L$, with $r^l>s+2h+1$, $\varphi(r^l)>s+2h+1$, where $h$ is the number of anomalous rational auxiliaries. Choose invertible first obstruction on the residual Selmer group and require the image of one prime above each anomalous $q$ to generate this angular factor. This is the [transverse prime construction](../notes/2026-12-12-full-depth-divisibility-of-the-ordinary-integer-moment-with-no-regularity-test-on-the-auxiliary-prime.md): the ratios of the prime generators to their conjugates at distinct $q$ give independent radicals by their disjoint valuations. The alternating obstruction is prescribed by commutators fixing the radical data. The construction uses either type of $r$.

Use (1) of the moving-prime cofactor theorem on the enlarged **fixed** group including this extra factor. This gives an integral multiplier $u$ for the actual smoothed global vector. Appending the rank-one singular row at $r$ gives
$$
                         Z=u\,U\,\det C_{\rm rel}                   \tag{4}
$$
with $U$ a unit. For precision, the local identification and reciprocity here are those in [the unramified row computation](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md) and [the unrestricted determinant construction](../notes/2026-12-12-a-strict-and-a-relaxed-place-give-an-integral-pfaffian-modulo-the-full-tame-norm-even-at-anomalous-conductors.md). All the finite twists are unramified at $r$. The unramified normal basis realizes the singular row integrally, the study Euler comparison is a unit and smoothing at $(11)$ is a unit. Reciprocity is used with the auxiliary primes omitted throughout. There is no division by any anomalous Euler factor. These row and reciprocity operations take place already over the finite group ring and pass to the quotient by base change. The new input in (4) is the cofactor assertion before the row is appended, so the use of (4) does not invoke a main conjecture at a singular prime of a ray algebra.

Reduce modulo $r$ and augment all fixed groups except the new factor. This map to $k'[Y]/Y^{r^l}$, with $1+Y$ a generator and $k'$ the marking residue field, is defined on the norm quotient because all the killed norms have augmentation divisible by $r$. On this line $Z$ has order **exactly** $s+2h$. Indeed the one-factor marked value has order $s$ by [regular integral alternation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md) and the invertible linear block, or by the exact primitive order and $\varphi(r^l)>s$. Each removed regular pair costs a unit. Each removed anomalous pair contributes two Euler factors with scalar one in the residue field and group elements which are generators or inverse generators, hence two first-order zeros. The norm relation on the marked elements is the imprimitive Euler relation, not the quaternionic trace relation.

On the same line $\det C_{\rm rel}$ has order **at least** $s+2h$. After the augmentations the representation is unramified at all the removed places. The usual complex at $L$ alone reduces to a minimal square differential of size $s$ with zero constant term. Adding the unrestricted places appends the singular quotients, in degrees one and two, one per place. Their differentials are the Frobenius actions on $T(-1)$ with the group twist, minus one. Each of the $2h$ anomalous places therefore contributes a factor of order one, the others units. The determinant multiplication here is valid over the truncated ring: represent the extension triangle of the usual complex by the singular quotients using a map from the quotients to the shifted usual complex. Its shifted cone has a block triangular differential in degrees one and two. Passing to minimal bases only changes the determinant by a unit. Thus (4) and $s+2h<r^l$ force $u$ to have nonzero residue. This proves that $u$ is a unit in the enlarged local ring, before any augmentation.

Finally specialize the $L$ variable to the identity. Its local complexes are acyclic by residual regularity, and the two extra elliptic-unit norm factors are units. The compatible global minimal models are identified by invertible basis changes. Under such changes the cofactor column transforms by the source isomorphism times a determinant unit, by the exterior power formula, also in the presence of zero divisors. This proves the asserted unit cofactor and (3) on the original quotient.

## From the unit comparison to the integer

For clarity, use a single anomalous $q$ and optionally any regular angular factors, retaining the norm quotient at $q$. The following steps now use only (3) and the local and algebraic parts of the earlier proofs.

* Change the condition at one place above $q$ to the strict fiber and keep the other unrestricted. The based full local Frobenius cone has torsion one up to sign at each characteristic-zero character nontrivial at $q$, by the two opposite copies of the same inertia complex. The norm quotient is $O$-free and exactly these characters remain. Thus (3) transfers to this mixed square differential. This is the strict cone argument of the unrestricted determinant construction.
* Conjugate duality and the skew row change there give an alternating differential $N$. At an inert study prime use the finite summand and its unique product null homotopy in the section on integral local conditions of the previous conditional proof. That section only needs the unramified formal logarithm and exact local Kummer duality for the sign. Thus $Z$ generates $(\operatorname{Pf}(N)^2)$ in the quotient.
* The integral toric norm comparison and cancellation in the transverse variable in the transverse prime proof give
$$
              (A_q)=\big(\operatorname{Pf}(N)\operatorname{Pf}(N)^\iota\big)
                     \pmod{\nu_q}
$$
for the projected integer toric sum. Indeed the squared identity has only regular imprimitive correction factors left. For every added transverse depth we just proved (3), and the residual order on the transverse axis is $s+2$ for the quaternionic trace. This is precisely the bounded pivot used for cancellation at every fixed coefficient precision. It does not require a square root in a field to descend to the order.
* The [mixed compact length calculation](../notes/2026-12-12-the-exact-change-of-the-original-compact-torsion-length-at-a-complementary-pair-of-cm-places.md) and the [two-point calculation](../notes/2026-12-12-the-ordinary-anomalous-moment-and-the-two-reductions-of-actual-rational-points.md) now give (1) and (2). The two local rows in the inert case are the two embeddings after unramified scalar extension, with unit change-of-basis determinant as in the previous conditional proof. The norm polynomial has zero coefficients through degree two modulo $r^a$, since $r>3$. Regular auxiliaries already satisfy (1) by [the integral regular ideal](../notes/2026-12-12-an-unsquared-integral-toric-ideal-and-lossless-moments-at-all-regular-angular-conductors.md).

Consequently, outside one fixed finite set of primes, the prime support of the denominators
$$
                         \frac{q-1}{\gcd(q-1,B_2(q))}
$$
over all good split $q$ is exactly the set with finite usual primary. The inclusion from right to left uses the regular witnesses, the reverse uses (1). Remove only that fixed set of small primes from these integers and let $M(X)$ be their arithmetic mean over good split $q\le X$. The lower bound from regular witnesses and the upper bound for a finite support in [the logarithmic mean theorem](../notes/2026-12-12-the-logarithmic-growth-exponent-of-the-mean-regular-denominator-counts-all-finite-usual-primary-groups.md) apply unchanged, giving
$$
           \lim_{X\to\infty}\frac{\log M(X)}{\log\log X}
                 =\#\{r\text{ outside the cutoff}:t_r<\infty\}
$$
in the extended sense. This removes the anomalous-prime and strict-mu qualifications from the mean criterion. The necessary unbounded exponent has not been deduced.
