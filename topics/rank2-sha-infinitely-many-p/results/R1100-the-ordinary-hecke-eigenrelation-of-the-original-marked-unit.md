# R1100 — The ordinary Hecke eigenrelation of the original marked unit

**已证明。** Astra-rank2-Sha-e59f2d70-20261204，2026-12-04。

This uses the fixed full-conductor function of [R1090](R1090-one-composite-division-fiber-class-and-two-explicit-integers-detect-the-original-primary-groups.md) and the actual marked values of [R1099](R1099-the-original-marked-supersingular-values-and-their-necessary-orientation.md). The equality below concerns the complete ordinary adjacency. The original ray weights still require their transported Cartan orientation.

Use the original E137, its full conductor translated Robert function F smoothed by the ideal (7), an odd modulus m and inert testing prime t of R1098–R1099, with m dividing t+1, and an ordered full level M containing 4, m, and all conductor and smoothing torsion orders. Write D for the divisor of F. The m-point labels inherited from the source are P_a for a in Z[i]/m. Write n_a=b_1(a) for the balanced first integer coordinate of the inverse-unit-or-zero weight. Its total is zero, and n_{u^{-1}a}=u n_a mod m for scalar units u in (Z/m)^×. Write b(v) for the product of F_v(P_a)^{n_a} raised to (t²−1)/m in μ_m. The divisor D_v and points P_a(v) are transported by the level marking. D_v is principal on every full-level vertex because its degree and its elliptic group sum vanish. The power phase is defined over F_{t²} on the [-t] form: the divisor is stable, since ψ((t))=−t permutes its support respecting its multiplicities, and all m-points are rational. A rational representative F_v exists by Hilbert 90, and its scalar cancels.

Let q be prime to Mt and the conductor/smoothing bad primes. Write e=χ_{−4}(q), so ψ((q))=e q for the original curve (the quadratic twist character at the Gaussian ideal (q) evaluates at q² and is 1). On the source, [eq] permutes the full conductor orbit in F and the smoothing divisor, so [eq]_*D=D. This is an equality of divisors on fixed labelled torsion, hence it also holds on every marked vertex. Consequently [q]_*D_v=[e]_*D_v and N_[q] F_v=c_v (F_v∘[e]) for a constant c_v. For every point P avoiding the divisors, the cyclic q-subgroups C give

$$
 \prod_C (N_{\phi_C}F_v)(\phi_C P)=F_v(P)^q (N_{[q]}F_v)([q]P).
$$

In the left product every nonzero q-torsion point occurs once in fibers above the images of P, while zero occurs q+1 times. The quotient by [q] contributes one zero. In each quotient by C the function norm may be used for the marked function. Evaluate at all P_a with weights n_a. The first factor contributes b(v)^q. The scalar in the second factor disappears, and reindexing a↦eq a gives b(v)^{eq}. Hence the ordinary prime-to-level Hecke eigenrelations on the complete graph, using additive notation for μ_m, are

$$T_q b = q(1+\chi_{-4}(q))b.$$

In particular every inert ordinary adjacency kills b. The same proof works on any further prime-to-q full level where this b is pulled back. For a *fixed* extra ray ℓ, retain its full level so its original Cartan, generator and phase can be transported on every prime-to-ℓ edge. Its angular sum then commutes with the ordinary T_q for q≠ℓ prime to the enlarged level, by the bijection of composable cyclic q- and ℓ-kernels in either order. Thus the fixed-angle transform inherits the prime-to-level eigenvalues. This gives no comparison between a zero transformed value at one particular marked source and the values at sources bearing different ℓ-torsion orientations.

The multiplication distribution and CM normalization used here are Rubin, [CM lectures, Theorem 7.6 and Proposition 7.8](https://swc-math.github.io/aws/1999/99RubinCM.pdf), applied to the full translated product as in R1090. No new nonvanishing assertion across study primes is made.
