# R3271 — Stable joint global divisibility of the two true Heegner rows and nearly full division fields of two actual points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-stable-joint-global-divisibility-of-the-two-true-heegner-rows-and-nearly-full-division-fields-of-two-actual-points.md)。以下保留全部证明正文。

# Stable joint global divisibility of the two true Heegner rows and nearly full division fields of two actual points

Keep the fixed $E=E_1/K$, the split study prime $p=\pi\bar\pi$, and the genuine top-level point logarithms of the [one-orbit construction](../notes/2026-12-13-a-single-top-tame-orbit-gives-the-exact-relative-heegner-logarithm-test-at-linear-height-in-the-depth.md). Let $v_{D,b}$ be their elliptic point tensors on the [exact anticyclotomic fields](../notes/2026-12-13-the-exact-anticyclotomic-field-of-the-original-logarithm-tensors-and-integral-descent-of-points-by-one-diagonal-involution.md) $F_b$, for $D=B,C$. At a fixed $p$ the two tensors have a common integral scaling independent of $b$. Their two-dimensional global saturation, with coefficients at the specified place, stabilizes exactly as $b$ increases.

In particular there are finite lists of actual points for each row in $E(F_b)$, with length independent of $b$ and Néron–Tate heights $O_p(1+b\log p)$, giving the two logarithms after a fixed algebraic coefficient combination. At each $b$ one can choose a point $P$ from the first list and $Q$ from the second such that for every $n\ge1$
$$
 [K^{\rm ab}([\pi^n]^{-1}P,[\pi^n]^{-1}Q):K^{\rm ab}]
                       \ \ge\ p^{2n-C_p}.                              \tag{1}
$$
The same constant $C_p$ applies at every depth. The base in (1) already contains all torsion. The underlying global Kummer image contains $p^{C_p}E[\pi^n]^2$. This permits simultaneous independent residue tests at auxiliary primes splitting any prescribed finite abelian extension of $K$.

## Integral point tensors and their trace

Choose one isogeny over the old ray of modulus $Mp$ from each original ordinary modular quotient to a power of $E$, as in the [original quotient-field calculation](../notes/2026-12-13-the-two-minimal-elliptic-quotient-fields-of-the-original-ordinary-newforms-and-the-integral-cm-lattice-at-every-prime.md). Transport the fixed differential on the modular product to that power by the rational inverse. The resulting finite list of algebraic coefficients is fixed in $b$. The single modular point of the one-orbit construction maps to a tuple of points on $E$ of heights $O_p(1+b\log p)$ by functoriality of heights for fixed homomorphisms. These coordinates are in a ray field of modulus $Mp^a$, for a sufficiently large $a$ depending on $b$, after enlarging the fixed old $M$ if needed. Indeed the starting marked CM elliptic curves and their finite torsion frames belong to abelian CM division and old ray fields, the translations are rational isogeny correspondences defined with finite cyclotomic marking, and their levels outside $p$ and the original levels are fixed. One may first adjoin the full division points of order equal to a sufficiently large fixed old multiple times a power of $p$ to realize their finite-level images.

Express the fixed coefficients using a basis of their $K$-span. Clearing fixed coefficient denominators, group terms to write each scaled tensor as the sum of these independent coefficients times true elliptic points, using integer CM endomorphisms for the regrouping. Each coordinate is individually invariant modulo torsion under the group over $F_b$, since the tensor is invariant there. Apply the fixed integral descent $M(1+\tau)$ of the exact-field calculation to every coordinate. It replaces each by a point of $E(F_b)$ with the stated height bound, at a fixed common tensor scale $2M$. Taking one further integer multiple makes all the remaining fixed algebraic coefficients integral at the chosen place.

Thus for a number field $L\supset K$ and one fixed integer $m>0$, both independent of $b$ at the chosen $p$, we may use
$$
 w_{D,b}=m v_{D,b}=\sum_j a_{D,j}P_{D,j,b}
       \quad\text{as point tensors},\qquad P_{D,j,b}\in E(F_b),
$$
with $a_{D,j}$ integral in $R=\mathcal O_{L_{\mathfrak P}}$, $\mathfrak P\mid\pi$. Include $\alpha=\bar\pi/\omega(\bar\pi)$ in $L$. In the Galois action on the point factor there is the exact trace identity
$$
                   \operatorname{Tr}_{F_b/F_{b-1}}w_{D,b}
                          =\alpha w_{D,b-1}\qquad (b\ge2).              \tag{2}
$$
Indeed at every wild character of order dividing $p^{b-2}$ the scalar in Fourier inversion for the top orbit is divided by $p$ and multiplied by $\alpha$ on passage from $b-1$ to $b$. The other factors depend only on the exact conductor of that character. Trace multiplies these lower character tensors by $p$ and kills the primitive upper ones in the actual anticyclotomic Galois action. This proves (2). Multiplying $m$ on the two rows by a common fixed integer has no effect on this comparison.

## Global saturation

Set
$$
 M_b=(E(F_b)/E(F_b)_{\rm tors})\otimes_{\mathcal O_K}R,\qquad
 \mathcal I_b=\{(c,d)\in\operatorname{Frac}(R)^2:
                           c w_{B,b}+d w_{C,b}\in M_b\}.
$$
The two rows are independent as point tensors, already at $b=1$, by their different old cubic characters. This remains true after completing their finite coefficient field, since it is a linear statement in a finite-dimensional space of algebraic points modulo torsion. Thus $\mathcal I_1$ is a lattice, and (2), with $\alpha\in R^\times$, gives
$$
             R^2\subset\mathcal I_b\subset\mathcal I_{b-1}
                                           \subset\mathcal I_1.
$$
The sequence is eventually constant because $\mathcal I_1/R^2$ has finite length. This bounds all integral dependencies of the two global rows, uniformly in their wild depth.

There is no additional $\pi$-saturation of the underlying rational points anywhere in $K^{\rm ab}$. More precisely, if $P\in E(F_b)$ and $[\pi^n]S=P$ for $S\in E(K^{\rm ab})$, then $P\in[\pi^n]E(F_b)$. Choose an element $\tau$ of $\operatorname{Gal}(K^{\rm ab}/F_b)$ acting as $-1$ on $E[\pi^n]$. Such an element exists by CM reciprocity, using an old-normalized principal generator congruent to $-1$ at both primes modulo $p^{\max(n,b)}$. Every $g$ over $F_b$ in this abelian group has $(g-1)S\in E[\pi^n]$, so $(1+\tau)S$ is fixed by every such $g$. It gives a division of $2P$ over $F_b$. Since $2$ and $\pi^n$ are coprime in $\mathcal O_K$, Bézout gives the asserted division of $P$. The same diagonal element shows $E(F_b)[\pi]=0$; over $K^{\rm ab}$ its entire torsion subgroup is divisible. Consequently the corresponding inclusion modulo torsion stays injective after reduction modulo $\pi^n$ for every $n$.

## Genuine mixed pairs and Kummer images

Choose an integral basis of $(E(F_b)/{\rm tors})\otimes_{\mathcal O_K}\mathbf Z_p$ at the selected factor. In this basis $\mathcal I_b/R^2$ measures the two elementary divisors of the two rows of the coordinate matrix over $R$. Put $c=\operatorname{length}_R(\mathcal I_1/R^2)$. Some two-by-two minor of the matrix at each $b$ has $\mathfrak P$-valuation at most $c$. By expanding that minor bilinearly in the $P_{D,j,b}$ with integral coefficients, some actual pair $P,Q$, one from each stated list, has a minor of $\mathfrak P$-valuation at most $c$ in the same basis. Its entries are in $\mathbf Z_p$, so the sum of the two $\mathbf Z_p$ elementary divisor exponents of the pair is at most $C_p=c$ (and one can divide $c$ by the local ramification index and take the integer part).

Over $K^{\rm ab}$ the $\pi^n$-Kummer pairing on the full $\mathbf Z_p$ lattice from $E(F_b)$ has image its full dual modulo $p^n$. Indeed the annihilator consists precisely of classes divisible by $\pi^n$ in $E(K^{\rm ab})$, and saturation just proved gives zero annihilator. Perfect duality for $(\mathbf Z/p^n)^r$ gives surjectivity. Restricting to the pair $P,Q$ now gives (1) by its two elementary divisors, and its image contains $p^{C_p}E[\pi^n]^2$. Here any chosen division points may be used since all the torsion is already in the base.

For any finite abelian extension prescribed in advance, take the finite normal closure over $K$ of its compositum with $F_b$, the required torsion and the chosen division fields. An element of $G_{K^{\rm ab}}$ giving a prescribed pair in the displayed subgroup fixes all the prescribed abelian data. Chebotarev realizes its conjugacy class at a positive-density set of good primes, with a choice of a prime upstairs giving the indicated element. The reductions of the two points thus have the prescribed $\pi^n$-Kummer residues. This describes global independent readings on the actual two sources and at auxiliary primes. The original central test still requires a strict inclusion at the study completion; global saturation alone does not imply it.
