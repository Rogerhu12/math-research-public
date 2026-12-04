# Five neighboring points exclude a thick surface throughout a neighborhood of the lower polar annulus

For each of the two complete position files saved by run 47429317943, there is no $C^2$ closed embedded surface of reach at least one tenth of its own diameter whose image comes within 0.002 of **every** point in a specified finite list. The points may choose their nearest points on that new image independently. The assertion uses the positions and one lower-hemisphere reflection. It allows changes of normal, topology-compatible parametrization, reference metric and all other positions.

## Finite position criterion

Let $A,X_j$ be points, $v_j=X_j-A$, and let a candidate surface contain $A',X'_j$ within $\eta$ of these respective points. If its reach is at least $r>0$, choose a unit normal $n$ at $A'$. Both open tangent balls of radius $r$ miss the surface. Expanding their squared distances to $X'_j$ and using $|v_j-(X'_j-A')|\le2\eta$ gives

$$
|v_j\cdot n|\le 2\eta+\frac{(|v_j|+2\eta)^2}{2r}.
$$

If two further stored points have separation at least $d$, their images force diameter at least $d-2\eta$. Set $r=(d-2\eta)/10$. Any candidate meeting the required diameter ratio has to satisfy the displayed inequalities with this $r$.

The vertex calculation uses only integers. Interpret each stored binary64 coordinate as its exact dyadic value. Round $2^{27}v_j$ componentwise to its nearest integer vector $b_j$. Its Euclidean rounding error is less than 1. An upward integer square root therefore bounds $2^{27}|v_j|$ by $\lceil |b_j|\rceil+1$. Apply the opposite rounding to the pair used for $d$. Enlarge the slab half-width by one further unit of $2^{-27}$ for the error in the dot product with a unit normal. Add the cube $[-1,1]^3$. The resulting bounded rational polytope contains every possible unit surface normal. Its squared Euclidean norm attains its maximum at a vertex. For each independent triple of signed bounding planes the verifier forms its integer Cramer numerators, tests membership against every slab by cross-multiplication, and compares the squared norm with 1 before conversion to decimal. Floating convex-hull computations select a short list of slabs. Only the integer intersection of the selected slabs enters the conclusion.

## Measurements and scope

The points used in a row below consist of the center, the listed neighbors and two positions for the diameter. The second diameter point belongs to the horizontally reflected half of the same stored surface. Each row independently rules out the required normal throughout the indicated positional neighborhood.

| Position file | Center index | Neighbors at $\eta=0.002$ | Upper bound on possible normal length |
| --- | ---: | ---: | ---: |
| Grid 0 | 48892 | 4 | 0.979862 |
| Grid 0 | 25908 | 5 | 0.997567 |
| Grid 0 | 27855 | 7 | 0.989754 |
| Grid 1 | 59979 | 5 | 0.977156 |
| Grid 1 | 31501 | 6 | 0.996642 |
| Grid 1 | 33891 | 6 | 0.989038 |

The centers 48892 and 59979 have working coordinates $(0.8,5.2359744158868)$ and $(0.8076923076923077,2.094381762297)$. They locate the interior inward-ball contact seen in the earlier numerical fit. The new exclusions use no surface derivatives. The next tested radius, $\eta=0.004$, yielded no certificate with these choices. It supplies no existence result or upper bound on the distance required to obtain a solution.

This also gives a lower bound on the directed Hausdorff distance from the finite witness points to any qualifying surface. For a reconstructed analytic or numerical input independently enclosed within $e$ of each listed coordinate, the triangle inequality gives the same exclusion for a further uniform perturbation of at most $0.002-e$, provided $e<0.002$. A separate input evaluation supplies $e$ when such a transfer is wanted. The two opening derivatives and the original cap material registration have no role in this argument. A replacement surface may move by more than the certified distance and still violate the reach condition.

## Reproduction

Run 47431660568, job 145386227291, head `e2335f9057049474ec03049e4437a151fb4750bf`. The first workflow revision, run 47431576619, failed before starting any jobs because the package installation command contained an unquoted YAML colon. The corrected workflow completed the position calculation once. Its numerical section took 0.484641933 seconds. Its outer invocation took 0.812609105 seconds.

| Item | Identity |
| --- | --- |
| Integer and rational verifier | `aeffbe017855dec9602215712b916b86e950ed36` |
| Input configuration | `09806e4d1b4d3176d317fd4426ba04db59f44ca6` |
| Successful workflow | `04ee8e4afef8394852c32dbff5284f01b1b2398f` |
| Original two spatial files | `2644e924058b408c9e226551ec03b4caca449aac33c957ffd100c10cb27c99e9`, `5bac7cb7cfef257a1bd56a7ca3495353472353cdfd1e10e42fc50bdfd2abe4cd` |
| All certificates and selected coordinates | 175,666 bytes, SHA-256 `636e1837da9cc105f35c2c259372c7c99c0eb3b9c54edc0a9672822ea2220ce6` |
| Actions artifact | 15893228685, 15,274 bytes, SHA-256 `7491bdcce0d249f240c20fc5043395e94c327c5ed15f97dea84ca48df652eb4d` |

The JSON certificate records the hexadecimal coordinates, exact integer slabs, lower diameter and radius fractions, and the exact numerator and denominator of the maximum squared norm. These allow each exclusion to be checked using just the listed points.
