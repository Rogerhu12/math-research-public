# Removing the entire dyadic reducible exception by a radial difference

**Theorem (proved).** In the four dyadically ramified families of [the all-level multiplicity theorem](R2119-unconditional-in-the-inert-level-nearly-quadratic-singular-multiplicity.md), its lower bound (1) holds counting only lines with **irreducible** residual representation, at every sufficiently large inert $p$. In particular, in [the distinct prime alternative](R2119-a-nearly-linear-number-of-distinct-singular-primes-or-one-exponential-tail-prime.md) one can omit alternative 1 without any exception in $p$ or conditioning on $q\bmod p$. This applies with no assumption on $\operatorname{ord}_p(2)$.

## 1. A difference in the principal exponent

Let $\xi$ be the primitive principal generator, $\omega=\xi(4)$ in the residual field. Put $M_s$ equal to the initial reduced angular matrix at exponent $s$ in the proof of the all-level theorem, on its respective progressions and fibre indicators. Replace each block by
$$
                              (1-\omega^s)M_s .                      \tag{1}
$$
If a line at an admissible $s$ has reducible semisimplification, its two characters have values at two with sum $\pm(\xi^s(2)-\xi^{-s}(2))$: the cyclotomic character at two is $-1$ in characteristic three. On the other hand the trace of a Frobenius lift at the ramified two is zero modulo three, by the Steinberg ratio or interchange of cubic eigenspaces in [the residual inversion calculation](R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md). Consequently $\omega^s=1$. Thus (1) vanishes identically at every such label, including its possible irreducible lines. At the other labels the previous upper ranks hold with only the irreducible failures charged. It remains to justify that the sampled lower rank survives.

## 2. The two lists of radial values

Use the graph presentation in §1 of the all-level proof, with the same three-power indicators. For each edge of each graph with radial label $\lambda=\xi(r_h(x))$ keep the original edge and add a copy with label $\omega\lambda$ and negative coefficient. This gives exactly (1). If the inverse convention for $\xi$ is used in the graph, the added multiplier on the norm ratio is $1/4$ instead of four. Either way it is different from both signs for $p>37$.

The bound on the number of edges at each radial value is doubled; take $2M$ in place of the graph bound $M$ **throughout** the sampling and progression choices. The only other input requiring verification is isolation in the middle matrix. Retain the unmodified isolated graph $h_0$. At a competing left node the input is $t x$ with $t\in\ker\kappa^D\cap\ker\varrho$, using the notation of [the fibre proof](R2119-retaining-three-power-angular-fibres-at-the-entire-actual-conductor.md). The first list gives precisely the collisions already counted. For the new list equality would require
$$
                            r_{h_0}(x)=c\, r_h(t x)
                       \qquad(c=4\ \text{or}\ 1/4).
$$
This costs at most two directions, since proportionality identically would make $h t h_0^{-1}$ a similitude of the quadratic norm with multiplier its determinant divided by $c$. In dimension two the determinant identity for a nondegenerate quadratic form gives that the square of the multiplier is the square of the determinant. Thus $c^2=1$, impossible. There are still only $O_M(g_0 D)$ exceptions on the isolated graph. Multiplicities per angular node change by at most a factor of two. All arguments for interpolation, submodularity and sampling now apply unchanged with the doubled bound.

In both cases of the all-level proof the step $D$ remains bounded, the estimates hold on increasing their absolute constants, and the lower expected rank is still $\gg p$. Its upper bound can use only irreducible losses by §1. This proves the strengthened multiplicity assertion. The exponential tail and the count of distinct factors in §2 of the distinct prime alternative used only those irreducible systems, proving the claimed dichotomy.
