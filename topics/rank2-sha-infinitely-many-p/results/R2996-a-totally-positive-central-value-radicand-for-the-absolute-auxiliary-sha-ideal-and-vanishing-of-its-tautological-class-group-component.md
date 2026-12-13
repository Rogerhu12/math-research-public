# R2996 — A totally positive central-value radicand for the absolute auxiliary Sha ideal and vanishing of its tautological class group component

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-totally-positive-central-value-radicand-for-the-absolute-auxiliary-sha-ideal-and-vanishing-of-its-tautological-class-group-component.md)。以下保留全部证明正文。

# A totally positive central-value radicand for the absolute auxiliary Sha ideal and vanishing of its tautological class group component

Keep the retained split conductors $q$, angular orders $p$, dihedral angular fields $F/K$ and augmentation varieties $J_W$ for $W=A,C$ of [the common two-curve construction](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md), with $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, $C:y^2=x^3+25$. Write $M=K(\mu_p)$, $H=M^+$, $\Delta=\operatorname{Gal}(F/K)$, and $G=\operatorname{Gal}(H/\mathbf Q)$. Choose a generator $s$ of $\Delta$ and orient the CM type. Put $I_W=[\Sha(J_W/\mathbf Q)]_H$, the usual finite group's zeroth Fitting ideal over $\mathcal O_H$.

There is a fixed positive real CM period $\Omega_W$ for each original elliptic curve with the following properties. Choose one primitive angular character $\chi$ and put
$$
             x_W=L_K(\psi_W\chi,1)/\Omega_W,\qquad z_W=x_W^p.
$$
Use the labeling of [the individual conductor pole formula](../notes/2026-12-13-the-exact-ramified-tame-pole-of-each-individual-cm-value-and-of-every-low-degree-moment-of-the-true-one-sided-period-product.md), interchanging the angular labels throughout for the opposite orientation. Then $x_W\in FM$, $M(x_W)=FM$, and $z_W$ is a totally positive element of $H$. At each $w\mid q$ in $H$ let $d_w/p$ be the tame Lie jump at its lift to $M$ above the chosen base place of $K$. These $d_w$ range over $1,\ldots,p-1$ exactly once. There is a fixed finite set $S$ of rational primes, independent of $p,q$, such that
$$
                    I_W^p=(z_W)\prod_{w\mid q}w^{d_w}
                         \qquad\text{in }\mathcal O_H[1/S].           \tag{1}
$$
In particular (1) includes the place above $p$. The exponent of its right side there is $p$ times the actual order-ideal length. One can use narrow ideal classes in (1).

Identify $G$ with $(\mathbf Z/p)^\times$ by taking the lift fixing $K$ in $M$, and let $\sigma_j$ send $\zeta_p$ to $\zeta_p^j$. Orient the prime $w_0$ so that $d_{w_0}=1$. Then
$$
       \prod_{w\mid q}w^{d_w}=w_0^{\,N_p},\qquad
       N_p=\sum_{j=1}^{p-1} j\sigma_j^{-1}.                            \tag{2}
$$
Write $\omega_H$ for the Teichmüller character of $G$ in this identification. Unconditionally
$$
              \mathrm{Cl}(H)[p^\infty]^{\omega_H}=0.                    \tag{3}
$$
This is the only character on which the numerator $N_p$ can be nonzero modulo $p$. On the $p$-primary part of the class group of $\mathcal O_H[1/S]$, in additive notation,
$$
       [I_W]_p-\frac{(1-e_{\omega_H})N_p}{p}[w_0]_p
                                 \quad\text{is killed by }p.            \tag{4}
$$
The operator displayed in (4) belongs to $\mathbf Z_p[G]$. Formula (3) is a class group upper bound for the particular real cyclotomic character picked by the tame jumps. It is an assertion about the field $H$, whose cyclotomic coefficient group is smaller than the full original CM division group.

## One algebraic eigenvector behind the individual values

Choose a rational invariant differential and a fixed $K$-Betti basis for $W$ in the trace-integration convention of [Burungale–Flach, Definition 1 and Theorem 1.2](https://arxiv.org/pdf/2206.09874). We may choose the Betti basis on the rational plus line for complex conjugation, since $W$ and the differential are defined over $\mathbf Q$. The traced integration functional of a real differential at the fixed complex place belongs to the same plus line. Adjusting its rational sign gives a positive real period $\Omega_W$. The chosen bases are integral and primitive away from a fixed set.

Over $F$ the split angular differential lattice is that of $W$ tensored with $J^\vee=\mathbf Z[\Delta]/\mathbf Z\sum s^i\simeq\mathbf Z[\zeta_p]$, the same angular factor as in Betti cohomology. Choose the same integral cyclic generator $b$ of this factor on both sides. For a rational $M$-basis $\omega$ of $H^0(J_W/K,\Omega)$, its coefficient along the selected primitive split line relative to $\omega_W\otimes b$ is an algebraic number $\alpha\in FM$. Indeed expand over $F$ in the integral angular lattice and evaluate at the chosen root of unity. Its period relative to the corresponding Betti basis is $\alpha\Omega_W$. The equivariant theorem gives
$$
                        y=L_K(\psi_W\chi,1)/(\alpha\Omega_W)\in M^\times
$$
in the chosen embedding. Varying the embedding fixing $K$ gives the corresponding conjugates of $y$. The elements of $\operatorname{Gal}(M/K)$ extend to $FM$ fixing $F$, since $F/K$ ramifies at $q$ and $M/K$ does not, and $F/K$ has prime degree. With these extensions the conjugates of $\alpha$ are exactly the corresponding split coefficients. Thus $x_W=y\alpha$ is a single element of $FM$ giving the individual central values under these embeddings.

The descended basis $\omega$ is fixed under $\Delta$ acting semilinearly on the split differential module. Its primitive coordinate transforms under $\Delta$ through a primitive scalar character, the inverse of the action on the chosen split basis. Hence $x_W^p\in M$ and $M(x_W)=FM$ since $x_W\ne0$. The same degree assertion also follows from the nonintegral local conductor valuation of denominator $p$. In the chosen complex embedding $x_W$ is positive real: the twisted values on the retained primitive orbit are nonnegative and nonzero. The other embeddings of $H$ are all obtained by the automorphisms fixing $K$ on $M$. Their images of $z_W$ are the $p$th powers of the other positive normalized values. This proves $z_W\in H^\times$ and total positivity.

## Integral differential comparison away from the moving conductor

At a coefficient prime $\mathfrak l$ of $M$ outside fixed old primes and of residue characteristic different from $q$, use a place of $FM$ over $\mathfrak l$. Normalize its valuation to restrict to the integral valuation of $M_{\mathfrak l}$. The local base extension used to split the cyclic twist is unramified. Over it the integral differential lattice is that of the original good elliptic curve tensored with $J^\vee$, and the integral Betti angular factor has the same generator $b$. Consequently the local order of $\omega$ relative to the Néron generator on this $M$-line is $v_{\mathfrak l}(\alpha)$. This remains true above $p$: $b$ is a generator of the *integral* module $J^\vee=\mathbf Z[\zeta_p]$, and an unramified extension of the base integer rings stays finite étale on tensoring with the coefficient integer rings. No division by the order of $\Delta$ or rational primitive projector is required in this comparison. The fixed inverse different of $K$ is a unit outside three.

With period $\alpha\Omega_W$, the valuation of the fractional period ideal in Definition 1 is the negative of this order. Point groups are zero and the rational component groups have support only at fixed old primes, by the common two-curve construction. The equivariant rank-zero identity therefore gives
$$
       v_{\mathfrak l}(x_W)
                  =\operatorname{length}_{\mathcal O_{M,\mathfrak l}}
                                        \Sha(J_W/K)_{\mathfrak l}.
$$
At each prime over $q$ the same calculation acquires the excess Lie index $d_w/p$, already computed with a minimal tame eigenuniformizer in the individual pole formula. The local length is $v_q(x_W)+d_w/p$. One may use the prime of $M$ above the chosen CM orientation for each $w\mid q$; $z_W$ is real, so this suffices.

As proved in [the all-place point quotient comparison](../notes/2026-12-13-one-real-heegner-point-quotient-generates-the-square-root-of-the-relative-usual-tate-shafarevich-order-ideal-at-all-large-coefficient-places.md), $M/H$ is split or unramified at all the places in question, including above $p$. Quadratic restriction and étale semilinear descent identify each $M$-length over $K$ with the $H$-length over $\mathbf Q$ at the place below. Multiplying the valuation formulas by $p$ proves (1). The labeling in (2) follows since the prime $\sigma_j^{-1}w_0$ uses the embedding composed with $\sigma_j$, which takes the chosen first tame eigenvalue to its $j$th power.

## The tautological class group vanishes

Let $\omega$ denote the usual mod-$p$ cyclotomic character and $\chi_K$ the quadratic character of $K$. The character $\omega_H$ on $G$, reduced modulo $p$ and inflated to $\operatorname{Gal}(M/\mathbf Q)$, is $\omega\chi_K$. Indeed absolute complex conjugation changes both factors by a sign; multiplying an automorphism by this conjugation when necessary gives its representative fixing $K$.

Suppose the mod-$p$ class group of $M$ has a quotient of this character. Since $\operatorname{Gal}(M/\mathbf Q)$ has order prime to $p$ this is equivalent to its indicated isotypic part being nonzero. Unramified class field theory gives a cyclic extension of $M$ of degree $p$, stable under the coefficient Galois group and unramified at all finite primes, with conjugation action $\omega\chi_K$ on its degree-$p$ group. By Kummer theory its radical line in $M^\times/M^{\times p}$ has character $\omega(\omega\chi_K)^{-1}=\chi_K$. It is therefore fixed pointwise by $\operatorname{Gal}(M/K)$. Every such fixed class is represented by some $b\in K^\times$: taking the norm of a representative raises its class to $[M:K]=p-1$, which is invertible modulo $p$. Unramifiedness forces every valuation of $b$ in $M$ to be a multiple of $p$, since the valuation of its $p$th root is integral in an unramified extension. Because the ramification indices of $M/K$ are prime to $p$, every valuation in $K$ is a multiple of $p$ as well. The class number of $K$ is one, and its units have order dividing six. Thus $b$ is a $p$th power already in $K$, a contradiction. Extension of ideals injects the $p$-primary class group of $H$ into that of $M$ by the degree-two norm. This proves (3) by reduction modulo $p$ and Nakayama. Passing to an $S$-integer quotient preserves the vanishing, and ordinary and narrow class groups have the same $p$-part at odd $p$.

Finally the scalar of $N_p$ on a mod-$p$ character $\lambda$ is $\sum_{j\ne0}j\lambda(j)^{-1}$, zero unless $\lambda(j)=j$. Thus $(1-e_{\omega_H})N_p/p$ is integral over $\mathbf Z_p$. Equation (1) in ideal classes, followed by (3), gives (4). This computation removes the possible tautological reflection term from the ideal-class obstruction. It leaves the order-prime valuation of the principal central-value factor, which must still be controlled to reach the original rank-two infinitude statement.
