# The five compact correction files retain full embedding, both displacements and cylindrical support

**Proved by interval bounds.** Apply all five stored correction collections below to the [sixteen whole quartic pieces](./R940-the-sixteen-whole-quartic-pieces-form-an-embedded-motion-with-a-uniform-first-derivative-margin.md). Each of the eight regularized cylindrical quantities changes by less than $.001501$ for every time and material point. The new motion therefore remains a $C^2$-continuous family of embedded spheres with
$$
   D_0<2.9868,\qquad X_h\cdot N_h>.396\,|N_h|^2
$$
off the poles, by the [uniform support result](./R940-only-the-principal-curvature-test-remains-for-the-tube-of-the-sixteen-embedded-quartics.md). The three axial intercepts are unchanged at all times. Throughout the exchanged terminal interval $7+1023/1024\le s<8$ both $\delta_{\rm mat}>.30012268D_0$ and $\delta_{\rm E}>0$ still hold, and registered distance is comparable to the unsigned parameter difference. For the tube at $.298699$ the remaining condition is the two-sided principal curvature bound. The estimates here do not control those second derivatives or a one-ppm metric.

## Definition of the corrections

Use [run 49256094850](https://github.com/Rogerhu12/math-research-public/actions/runs/49256094850), [source](https://github.com/Rogerhu12/math-research-public/blob/5fbcf18fecfbabb9d783a142efe82ec566be5a09/topics/visible-flex-new-mechanism/scripts/r940_bound_the_cylindrical_perturbation_of_all_five_latest_collections_of_normal_fields.py), [workflow with the complete archive digests](https://github.com/Rogerhu12/math-research-public/blob/5fbcf18fecfbabb9d783a142efe82ec566be5a09/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml). Generation is described in the [sequence of physical fits](../notes/R940-paired-and-crossing-material-directions-on-the-seventeen-physical-positions.md). The correction data are the following exact binary64 entries. Each row gives the archive ID, number of radial and angular spans and list of pieces on the unexchanged half.

| File | Archive | Spans | Pieces | Corner rule |
|---|---:|---:|---|---:|
| physical-local-foci.npz | 16732002722 | 384 by 240 | 2, 7 | 1 |
| incremental-local-foci.npz | 16733252382 | 384 by 240 | 2, 7 | 0 |
| six-local-foci.npz | 16734447356 | 384 by 240 | 0, 1, 3, 4, 5, 6 | 0 |
| corner-foci.npz | 16733718814 | 768 by 480 | 7 | 2 |
| paired-foci.npz | 16734013063 | 768 by 480 | 1, 7 | 2 |

The SHA-256 digests of the inner files in table order are

- b28ec752e68f9e0544162985e8c9a0d1beb9dd1f1b4c3c7e63d70d2ea08d20e6
- 38793bb79b36b5401e52e3fc4016fab11c313fcd941a3c1b0e707cd036c1f6a9
- ea655421e7affd66b4b310bfc4375dff3032a3a7e5607d5527192801b3b14b3a
- 03b8f48b2c7bb7ede535521aa3ede507ac3021100f08715319bf273958dbba55
- 8428dcb3f650fea4f61cfd211508de9fdac491146a2e1c2a0ee2e8e397ee19a3

For one row and one indicated piece, unpack the sparse indices in order of the three internal time nodes, then radial index $0,\ldots,n$, then angular index $0,\ldots,m$. At each site multiply its stored scalar by its stored three-component vector. Unspecified entries vanish. The field uses centered cubic cardinal B-splines in $nv$ and $2m\theta/\pi$ with these coefficients. Extend by the coordinate mirrors, odd in the normal coordinate of a mirror and even in its two tangent coordinates. Here $v=0$ is the waist mirror. The last three rows vanish identically, so the field is zero to second order at the pole in Cartesian coordinates. The script checks the mirror values and terminal zeros at the level of the factors.

Each corner rule keeps the positive axial intercepts exactly fixed. Rule 0 already has zero entries in the first two rows and nearest two columns at each waist corner. Rule 1 sets both such blocks to zero. Rule 2 imposes on the horizontal component along the corresponding axis
$$
         a_{00}=-\tfrac12(a_{10}+a_{01})-\tfrac14a_{11},
$$
where both indices count inwards from the corner. This is an exact linear prescription on the products. The value of that component at the corner is $(4a_{00}+2a_{10}+2a_{01}+a_{11})/9=0$ by reflected cubic interpolation.

For each piece add these corrections at local times $1/4,1/2,3/4$ with zero change to either endpoint. Use the same quartic interpolation through the five nodes and exchange the resulting whole half as before. This gives the claimed symmetry and endpoint properties.

## Global enclosure

The absolute values of the three internal Lagrange cardinal functions have sum at most $15/8$. To verify this bound, restrict the three quartics to each of eight equal subintervals. A cardinal for node $j$ is a product of the four linear factors $(4s-k)/(j-k)$ for $k=0,\ldots,4$, $k\ne j$. Its degree-four Bernstein coefficient of index $i$ is the sum of products choosing $i$ of the four right endpoints and the rest left endpoints, divided by $\binom4i$. The script computes these numbers as fractions and maximizes the sum of the three absolute coefficients at each index. It then uses the weaker factor two.

A coefficient in row $i\le n-3$ is supported where $\rho=1-v\ge(n-i-2)/n$. The same lower bound holds for the normalized quadratic basis multiplying the forward radial difference at $i$. The reflected first differences have the same absolute values as the adjacent interior ones. Divide each coefficient or forward difference by this lower bound to the required power $p$, then maximize over the three internal nodes and both spatial indices. For a value use $p=1$ on horizontal components. For the radial derivative multiply by $n/2$ and use powers $0,0,1$. For the angular derivative multiply by $2m/3$ and use powers $1,1,2$. These are upper bounds since $L>2$ and $\pi C>3$. The bounds follow from the convex weights for the cubic value or its quadratic difference formula.

All scalar entries have absolute value below $20$, and all orientation entries below $.001$, as checked. For the products, corner substitution, and one forward difference, the absolute floating error is less than $10^{-16}$ by binary unit roundoff $2^{-53}$ and these operand bounds. This padding is added before dividing by the lower bounds for $\rho^p$. The extra relative padding $10^{-10}$ and final absolute padding $10^{-12}$ cover those divisions, multipliers and the short nonnegative sums. Result archive 16735836755 has SHA-256 ba8868a7271d09de02ca3c0af47a2d57eedcee029f385ddda6f6015ce543e256.

| Piece | Upper bound on all eight changes |
|---:|---:|
| 0 | .000476 |
| 1 | .000544 |
| 2 | .001501 |
| 3 | .000664 |
| 4 | .000365 |
| 5 | .000355 |
| 6 | .000588 |
| 7 | .001046 |

This is inside the $.003$ support window on every piece. In particular the global geometry conclusion does not use the spatial sampling of the principal curvature optimization.
