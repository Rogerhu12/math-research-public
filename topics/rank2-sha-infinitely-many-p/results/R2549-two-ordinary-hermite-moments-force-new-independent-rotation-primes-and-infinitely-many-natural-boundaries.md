# R2549 — Two ordinary Hermite moments force new independent rotation primes and infinitely many natural boundaries

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-ordinary-hermite-moments-force-new-independent-rotation-primes-and-infinitely-many-natural-boundaries.md)。以下保留全部证明正文。

# Two ordinary Hermite moments force new independent rotation primes and infinitely many natural boundaries

Use $K=\mathbf Q(\sqrt{-3})$ and the actual positive six-divisible section $C=s_{225}$ on $E_1:y^2=x^3+1$. Write $h_i(A)=A^{(i)}(0)$ in the additive coordinate. Take the Chebotarev set $\mathcal P_+$ of the [quadratic genus calculation](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md). It has density $1/32$. Explicitly, $p\equiv1\bmod12$, Frobenius acts trivially on $E_{225}[2]$, and the two translations on halves of $(-6,3),(6,21)$ form a basis there. In every finer progression $1\bmod M$, $12\mid M$, this set has positive relative density.

Take $p$ sufficiently large in this set, $s=(p-1)/2$ and $\chi$ the quadratic character on $\mathbf F_p$, zero at zero. In the ordinary formal coordinate $T$, $z=\Omega\log(1+T)$ formally with $\Omega$ an unramified unit. Let $\mu_C$ be the integral Amice measure of $C$ and put $Z_p=\int\chi(x)\,d\mu_C(x)$.

**Two-moment assertion.** We have
$$
       0\le v_p Z_p\le1,\qquad
       Z_p\equiv \frac{3\Omega^s h_s(C)-\Omega^{3s}h_{3s}(C)}{2}
                                                   \pmod {p^2}.                    \tag{1}
$$
In particular this pair of ordinary Hermite indices never vanishes simultaneously modulo $p^2$ on the stated set, with the linear combination in (1) retained.

**Rotation assertion.** In any prefix solution for $bC$ as in [the compatible rotations with finite first tests](../notes/2026-12-12-compatible-critical-disk-rotations-with-arbitrarily-long-first-tests-at-every-ordinary-prime.md), or in the [original critical disk system](../notes/2026-12-12-one-compatible-unit-disk-solution-of-all-two-type-rotation-equations-and-the-exact-cost-at-every-prefix.md), let $N\ge3s$ and $p$ be retained with $p\nmid b$. There must be an angle $\xi$ active by degree $3s$ which either contracts at the selected place over $p$ or has nonsquare residue there. It can be required to contribute a nonzero input reading modulo $p^2$ in (1) with $C$ replaced by $A_\xi$.

Consequently the square classes of the angle norms, defined below, of **any single infinite solution** have infinite $\mathbf F_2$-rank. With the finite first tests chosen by the [natural boundary criterion](../notes/2026-12-12-a-natural-boundary-at-the-critical-radius-from-finite-ordinary-tests-of-increasing-length.md), an infinite solution convergent on the open disk must contain an infinite sequence of inputs with independent angle square classes such that **every nonzero finite $K$-linear combination** has natural boundary on the unit circle. This excludes even solutions using infinitely many labels but only finitely many independent square classes.

## The actual quadratic coefficient

By the quadratic genus calculation the twist $E_{225}^{(p)}$ has zero two-Selmer group, and its central value is nonzero by the rank-zero converse used there. Its genus character is the pullback of $\chi$ by the split angular ratio. Since $s$ is a multiple of six, the [split angular transfer, equation (6)](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) gives $Z_p\ne0$. Indeed this is exactly $Z_{U,s}(0)$ there up to a fixed normalization unit, and its square has the ramified primitive Katz evaluation times a nonzero scalar. No lower estimate for a reference measure is needed. This argument does not supply the upper valuation in (1).

Choose a primitive $p$th root $\zeta$. Let $D$ be the point $T=\zeta-1$ of the formal multiplicative group mapped by the ordinary isomorphism to the connected kernel $E_1[\pi]$ for $\pi\mid p$ in $K$. Thus $D$ has order $p$. The notation $C([a]D)$ below in a numerical expression means evaluation in the integral ordinary frame, by substituting $T=\zeta^a-1$ in the Amice series. One must not evaluate the formal logarithm first and then substitute zero into the complex Taylor series. Orthogonality gives
$$
        \sum_{a=1}^{p-1}\chi(a)C([a]D)=\tau(\chi)\,Z_p,\qquad
        v_p(\tau(\chi))=1/2.                                                       \tag{2}
$$
The last equality follows by squaring the quadratic Gauss sum. The entire left side can be measured in **one** algebraic fiber, with no extension of high global degree needed for the scalar ratio.

## A height bound in the connected division field

Let $L=\mathcal O(90[O])$, and $U=(\sigma/w)^{90}$ be the section with unit constant in the common reduced frame. Given $a\in\mathbf F_p^\times$, choose $\alpha\in\mathcal O_K$ prime to $p$ with $\xi=\alpha/\bar\alpha\equiv a\bmod\pi$ by CRT on the two factors. Put $D'=[\bar\alpha]^{-1}D$ in $E_1[\pi]$. Transport the value of $C$ at $[\alpha]D'$ into $L_D$ by the rigidified equal-degree identification of $[\alpha]^*L$ and $[\bar\alpha]^*L$ at $D'$. Call the result $C_a$. These are all defined over $K(D)$.

To check the frame, on the formal disk the transported section in the reduced coordinate is the substitution by $\xi$, since the two norms coincide. This formal identity follows from the rigidified sigma multiplication formula: the quotient of the two sigma powers has no extra exponential quadratic factor for equal norms in the reduced frame. Equivalently the two pulled back constant-curvature metrics coincide after rigidification and the corresponding entire frames on the universal cover differ by a holomorphic unit of constant modulus, one at zero. On the ordinary disk the substitution is the integral series $T\mapsto(1+T)^\xi-1$ with the selected embedding of $\xi\in\mathbf Z_p^\times$. It gives exactly $T=\zeta^a-1$ at our point. The identity holds there by convergence in the ordinary frame, with $[\bar\alpha]$ an automorphism on the disk. Thus
$$
             B=\frac{\sum_a\chi(a)C_a}{U(D)}\in K(D)^\times,\qquad
             v_\pi B=\tfrac12+v_p Z_p.                                             \tag{3}
$$
Indeed the ordinary series for $U$ is an integral unit at $D$. This use of the split connected kernel only needs equality of the exponent modulo $p$ on that disk.

Use the rigidified norms from the [height comparison for the two sections](../notes/2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md). Explicitly the finite metrics can be taken on the good models after one fixed extension of potential good reduction. A rigidified equal-degree transport is an isometry: its vertical divisor on an irreducible good fiber is removed by the rigidification. At infinity the metric has constant curvature as above. A fiber vector $e(D)$ whose $p^2$th power corresponds to one by the rigidified multiplication-by-$p$ isomorphism has norm one at every place. Take it after finite extension if necessary. The homogeneous height of the pair
$$
                 \left(\sum_a\chi(a)C_a/e(D),\ U(D)/e(D)\right)
$$
is at most $\log p+O(1)$. The two fixed sections have bounded supremum norms at infinity, where there are $p-1$ terms. At finite places use the ultrametric inequality and the one fixed denominator clearing the sections on the models. This bounds $h(B)$ without estimating any inverse section at an individual complex embedding.

The field $K(D)/K$ has degree at most $p-1$, since the kernel is a cyclic group of order $p$ over $K$ in the sense of a Galois-stable subgroup. At $\pi$ the nonzero connected torsion has ramification degree at least $p-1$: after unramified base change the integral ordinary parameter is an invertible change of variable and a local uniformizing parameter of the elliptic curve at $D$ has valuation $1/(p-1)$. Thus there is just one place of $K(D)$ above $\pi$ with normalized global weight $1/2$. Applying the height bound to $1/B$ gives
$$
                \tfrac12(\tfrac12+v_p Z_p)\log p\le \log p+O(1).
$$
The valuation $v_p Z_p$ is a nonnegative integer by the unramified integral Amice expansion. This proves the upper bound in (1) for all sufficiently large $p$.

## Finite detection and escape from all fixed sets of square classes

On $\mathbf Z_p$ the polynomial $H(x)=(3x^s-x^{3s})/2$ equals $\chi(x)$ modulo $p^2$. At a unit, $x^s$ is congruent to the sign modulo $p$, and the polynomial $(3y-y^3)/2$ fixes both signs with derivative zero there. On nonunits the claim follows from $s\ge2$. Integration gives (1). For any integral input jet of length at least $3s$, its ordinary series has an integral measure extension by the integral coordinate change. Thus its reading $\mathcal L_p(A)$ by the right side of (1) is independent modulo $p^2$ of all higher coefficients. Moreover
$$
                  \mathcal L_p(T_\xi A)=(1-\chi(\xi))\mathcal L_p(A)
                                                        \pmod{p^2}
$$
at the selected place, including $\chi(\xi)=0$ for positive valuation. This follows by the pushforward of the full measure extension under multiplication by $\xi$. Every angle is integral at that place. Applying the reading to the prefix proves the rotation assertion.

For a norm-one angle $\xi=\alpha/\bar\alpha$ set $d(\xi)=N\alpha\bmod\mathbf Q^{\times2}$, independent of the presentation since two choices differ by a rational scalar. On the lists under consideration $d(\xi)$ is the square class of the product of the split rational primes with odd exponents in the label. At any split prime away from its actual factors the quadratic character of the angle is $(d(\xi)/p)$.

Suppose the active classes have finite rank. In these particular lists the labels are products of powers of the two base angles and at most **one** additional prime rotation to the first power. Hence all their prime factors would lie in a finite set: outside $7,13$ every additional factor occurs to odd exponent. Choose $M$ divisible by 12 and by eight times the product of this set. The positive density assertion supplies arbitrarily large retained $p\in\mathcal P_+$ equal to one modulo $M$, so every label is a unit square at $p$. This contradicts the prefix assertion. For arbitrary rational rotation lists the same argument directly excludes finite prime support.

Finally every bounded interval of degrees uses only finitely many angles. Inductively discard their prime factors and those of the earlier selections, and choose an active angle with a fresh nonbase prime, whose input starts strictly above the preceding initial degree and above six. The classes are independent because of their fresh prime coordinates. The inputs are linearly independent by their distinct initial degrees, and no nonzero combination can lie on $KC$, since $h_6(C)\ne0$. The natural boundary criterion applies to each finite combination by the two-place first windows, proving the assertion. Excluding these infinite families of singular inputs is still required to deduce the desired infinitude of successful study primes.
