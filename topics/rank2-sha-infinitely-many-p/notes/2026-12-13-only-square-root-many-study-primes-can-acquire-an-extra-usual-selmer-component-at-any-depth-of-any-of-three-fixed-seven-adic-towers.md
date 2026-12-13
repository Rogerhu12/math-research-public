# Only square-root many study primes can acquire an extra usual Selmer component at any depth of any of three fixed seven-adic towers

Fix $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$ and $7=\lambda\bar\lambda$. Let $\mathcal T$ be the two one-sided seven-adic towers and the anticyclotomic seven-adic tower. In each tower $T$ take a single fixed layer $T_*$ containing the nontrivial characteristic-zero central zeros in both CM orientations. Then
$$
 \#\{p\le X:\text{for some }T\in\mathcal T,\text{ some layer }F\supseteq T_*
       \text{ has }\operatorname{Sel}_{p^\infty}(E/F)
             \ne\operatorname{res}\operatorname{Sel}_{p^\infty}(E/T_*)\}
                    \ \ll_E\sqrt X .                                   \tag{1}
$$
The primes include both ordinary and supersingular primes. The same bound holds for the usual Tate–Shafarevich groups. In fact (1) bounds the primes dividing *any* characteristic-zero nonzero smoothed primitive Fourier value anywhere in any of the three towers. The trivial character is omitted, and the bound concerns failure to descend from the specified fixed layer.

## A logarithmic height for a whole rational orbit

At depth $b$ of a selected tower, represent a primitive finite character $\phi$ of order $7^{b-1}$ by the finite Fourier value $B_b(\phi)$ of the [one-sided](2026-12-13-one-fixed-layer-supports-the-entire-usual-selmer-group-in-two-one-sided-seven-adic-towers-for-density-one-of-the-ordinary-study-primes.md) or [anticyclotomic](2026-12-13-a-single-layer-supports-the-whole-usual-selmer-group-on-the-anticyclotomic-seven-adic-tower-at-density-one-of-the-original-ordinary-primes.md) table. Fix one old smoother throughout. We have
$$
                             h(B_b(\phi))\ll_E b+1                       \tag{2}
$$
for the absolute logarithmic height. To check the archimedean part, the arguments of each fixed translated rational log derivative are torsion of order dividing a fixed old integer times $7^b$. They avoid its poles. In a fixed period lattice their distance from each old pole is at least a fixed constant times $7^{-b}$. The poles have bounded order and the table has $O(7^{2b})$ terms with coefficients of complex modulus one. This gives an upper bound exponential in $b$ at every complex embedding.

For the finite part, put the fixed curve over a fixed field of everywhere good reduction after adjoining the required potential-good extensions at its finitely many old bad places. Equivalently the following argument can be made over such a fixed local field at each old place. Express each summand as a fixed rational function in the varying division point; its polar support consists of nonzero torsion points of fixed order prime to 7. At every residue characteristic different from 7 the varying point has exact $7$-power order after reduction, while every old pole has order prime to 7 after reduction. At residue characteristic 7 the varying point has $7$-power order or is zero; the old poles stay nonzero and have order prime to 7. Thus no evaluation meets a horizontal pole on these good models. A bounded denominator depending only on the old function clears its vertical poles, uniformly for all $b$; away from finitely many places no denominator is needed. Nonarchimedean addition and root-of-unity coefficients preserve this fixed bound. This proves (2).

For $\sigma\in\operatorname{Gal}(\overline K/K)$ the Galois conjugate of $B_b(\phi)$ is a root of unity times $B_b(\phi^{u_\sigma})$, where $u_\sigma$ is its cyclotomic exponent on $\mu_{7^{b-1}}$. Indeed it permutes the old marked orbit and takes each auxiliary division generator to its unit multiple. Changing the selected generators translates the whole Fourier table. This holds on both one-sided towers and on the ratio character of the anticyclotomic tower. All units $u_\sigma\bmod7^{b-1}$ occur since $K$ is disjoint from $\mathbf Q(\mu_{7^\infty})$. Consequently a single nonzero representative per tower, depth and old orientation accounts for all its primitive powers. One may include the finitely many choices obtained by complex conjugating the entire construction.

## How much height one study prime uses

Put $c(p)=v_7(p^6-1)$. At a split or inert good study prime of residue degree $f=1$ or $2$ over $\mathbf Q$, the finite Fourier Frobenius argument applies with $p^f$, and $v_7(p^{6f}-1)=c(p)$. Suppose that at one place above $p$ some primitive entry in the orbit of the selected nonzero representative is a nonunit. Outside the old primes the entries are integral and the field containing the old data, $E[7^b]$ and $\mu_{7^{b-1}}$ is unramified above $p$. Thus every positive valuation is at least one when $v(p)=1$. Frobenius propagates it to all primitive powers with exponent congruent to the given exponent modulo $7^{c(p)}$. By the Galois description these are at least a constant times $7^{-c(p)}$ of all embeddings over $K$ when the place is fixed. This remains a lower bound if $b-1\le c(p)$. Passing to embeddings over $\mathbf Q$ costs at most the factor two. Therefore the contribution of that rational prime to the height of the inverse of the representative is at least
$$
                             c_0 7^{-c(p)}\log p .                     \tag{3}
$$
Use $h(B_b^{-1})=h(B_b)$ for each nonzero entry. This counts the union of primes over all angles, including nonunits at just one marked valuation.

## Counting the remaining shallow depths

There is a fixed $A$ such that for $X/2<p\le X$ every primitive entry at $b>A\log X$ is a unit, for all three towers. For the one-sided towers this is the rational-function bound $b>2c(p)+O(1)$, valid at both types of reduction. For the anticyclotomic tower it follows from the [ordinary cusp test](2026-12-13-two-square-classes-of-fixed-cusp-coefficients-give-an-all-prime-logarithmic-depth-for-the-genuine-anticyclotomic-cm-selmer-group.md) and the [supersingular correspondence](2026-12-13-the-actual-supersingular-anticyclotomic-parent-orbit-is-a-principal-congruence-hecke-correspondence-and-its-whole-usual-selmer-group-stabilizes-at-logarithmic-depth.md).

For $c(p)\le C$ sum (3) over the remaining representatives. Their total height by (2) is $O((\log X)^2)$, with a bounded number per depth. Thus the total exceptional-prime count on this range is $O(7^C\log X)$. For the other primes, $p^6=1\bmod 7^{C+1}$ leaves six reduced residue classes. The Brun–Titchmarsh inequality gives
$$
       \#\{X/2<p\le X:c(p)>C\}
               \ll \frac{X}{7^C\log(X/7^{C+1})}
$$
when $7^{C+1}<X$. For large $X$ choose $C$ so $7^C$ is within a factor seven of $\sqrt X/\log X$. Both counts are $O(\sqrt X)$. Dyadic summation preserves this order. Fixed exclusions may be absorbed into the constant.

Finally the [primitive CM norm-factor comparison](2026-12-13-the-primitive-cm-norm-factor-removes-both-the-ordinary-and-the-nonanomalous-restriction-from-the-two-one-sided-towers-and-the-unbalanced-two-dimensional-cones.md) converts the simultaneous unit assertion to vanishing of each full nontrivial Selmer summand above the stated fixed layers, without any anomaly exceptions. The old components descend integrally through the prime-to-$p$ degrees. For the usual $\Sha$ use the same direct summands in the Selmer exact sequence or restriction and norm on the Kummer quotient. This proves (1).
