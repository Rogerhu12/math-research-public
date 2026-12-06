# Two finite checks on the scope of the stabilized source comparison

The exact degree-82 comparison in the [R141 second supplement](../results/R141-second-supplement-the-degree-82-reference-leg.md) reads the original 137 section after adding a reference leg at the same argument. It does not read the original 137 angular quotient measure. Two exact finite witnesses prevent replacing one reading by the other without a further argument.

Use the literal original angular products and their real and imaginary coordinates in the two published Brandt certificates. Normalize the logarithm by the primitive generator 3 in each field. In the following table the first-moment entries are pairs in $\mathbf F_p^2$.

| Auxiliary $Q$ | Study $p$ | Original $\mathcal B_{137}$ in $\mathbf F_Q^\times$ | $j(\mathcal B_{137})$ | $j(\mathcal B_{219})$ |
|---|---|---|---|---|
| 113 | 7 | $(112,1)$ | $(0,0)$ | $(4,0)$ |
| 353 | 11 | $(185,1)$ | $(9,0)$ | $(0,0)$ |

The [reproducer](../scripts/r141-original-first-moment-counterexamples.mjs) executes both original finite-state certificates, with all source states and original angular factors. It then takes the actual discrete logarithms in the specified fields. The first 137 product has both coordinates to the 16th power equal to 1; in the second row its first coordinate to the 32nd power is 187, not 1. The original 219 integral moments are respectively $(4,0)$ and $(0,0)$. Root independently reran both full tables and logarithms.

Thus neither implication between the vanishing of the two original first moments holds for every allowed finite pair merely from the fixed source relation. This statement does not rule out a relation after additional fixed exclusions or at sufficiently large study primes, and it says nothing by itself about the main infinitude question. The degree-82 formulas themselves remain valid. The separate rank statement in the first R141 supplement excludes $Q=113$ because its auxiliary permutation degenerates there; that exclusion is not used for this degree-82 comparison.
