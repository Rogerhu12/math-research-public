# First facewise closed spectral comparisons against the new physical initial reference

The two meshes at each time use the [facewise nonconforming comparison](../results/R939-a-facewise-crouzeix-raviart-comparison-of-the-entire-closed-spindle-spectrum-keeps-the-true-local-triangle-errors-and-density-bounds.md) with the self-contained constant $49/48$. The numerical ratios are the larger of the two directed comparisons of matched ordered nonzero eigenvalues. Each column compares to its own layout of the one physical initial surface from run 47568014074. At times 4, 7, 8 the moving shapes include both batches of 24 physical updates.

| Time index | First layout | Second layout |
|---:|---:|---:|
| 0 | 0.99389687 | 0.99646246 |
| 1 | 0.99519173 | 0.99776141 |
| 2 | 1.00158777 | 1.00405871 |
| 3 | 1.00490217 | 1.00738118 |
| 4 | 1.00340134 | 1.00590268 |
| 5 | 1.01190579 | 1.01444632 |
| 6 | 1.01437212 | 1.01694598 |
| 7 | 1.01365937 | 1.01835658 |
| 8 | 1.01754509 | 1.02374159 |

Run 47571740375, job 145835907598, solved 18 new elementwise comparison pencils and 12 new conforming pencils, directly reusing six full conforming solutions. It evaluated zero physical points and took 38.987334223 seconds. The condensed formulation agreed with an independent dense example to $9.77\cdot10^{-15}$ and its true vertex-load difference quotient error was $3.04\cdot10^{-10}$. All closed meshes used unit projection weights, so the reported values apply as numerical tests of the triangulations. A smooth physical exclusion would require certified pointwise projection weights and directed spectral counts on all faces. Artifact 15953529553, 306,208,242 bytes, SHA-256 `b7ccea4ef9ef9fa656ce78a259f2c94dcd20b50bfcfcd222f17cef5c7484d14b`, contains all common and broken edge fields, conforming fields, ordered comparisons and the five active physical loads per layout.
