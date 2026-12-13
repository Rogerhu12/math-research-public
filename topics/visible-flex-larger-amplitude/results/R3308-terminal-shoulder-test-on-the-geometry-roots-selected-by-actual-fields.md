# R3308. A terminal shoulder test on the geometry roots selected by actual fields

The free terminal trial of R3288 and the refinement of R3300 encounter different curvature limits. The first is on shoulder root $(5,5)$ and the second on $(165,1)$, where the entries denote native radial row and angular sector. In both tests the time layer uses the entire third slab. To improve the terminal trial alone it suffices to restrict a subset of these tests to the physical time range $[15/16,1]$, which contains $[t_{391},1]$.

## Selecting the restricted tests

Use the level-three partition of R3300 with its sixty additional meridian breakpoints. Write $a$ for the R3288 terminal field and $b$ for the full R3300 proposal. The previously selected terminal field is $c=(a+7b)/8$. All operations in this paragraph use $b$ on its own partition. Train on two interior samples per span at shift $.647$, also including up to twenty of the earlier contacts. Take the same R3300 linearization and nonlinear step test. The three proposals start independently. The first starts from zero with the early height columns locked, and uses regularization $.01$. The other two start from $b$, release those columns and use $.002$ and $.0005$. Each trial retains its full result before any geometry attenuation.

Run R3228 with R3264 on $b$ and the three trials. Register the union of native shoulder roots where the full-step curvature comparison reaches $3.02429$, and include $(5,5)$ and $(165,1)$ in all cases.

For every selected root use the R3216 program with the following changes. The slab index is two, with local parameter $\tau=4t-3$. Force two binary subdivisions along the time axis and retain the child with $\tau\ge3/4$. Equivalently discard domains with upper parameter at most $3/4$, the common face of the retained domain still being included there. The input weights are the original positive rational weights and every retained interpolation interval uses the original neighboring grid nodes. The original depth and visit caps remain unchanged. The same algebraic comparison and outward reserves therefore apply over the entire closed physical interval $[15/16,1]$.

Try caps $3.009$, $3.015$, $3.018$, $3.020$, $3.0215$ for the original surface $F$, in that order. All are below the R2245 test coefficient. Require every leaf closed at the selected coefficient before using it. For a passing root the cap is this coefficient plus $10^{-6}$, intersected with the original root bounds. For all other roots keep all previous bounds including the independent R3116 disk estimate. The program checks that the complete set of returned keys is the requested subset of the 20,736 native keys.

## Geometry and terminal replay

Use the same R3212 derivative and Hessian transfer from $F$ to $P$ as in R3264. The original full-clock R3116 bound remains available on every root. Only the old curvature term changes. In particular the reach support, metric denominator, neighbor lists and allowances for derivatives of the physical additions remain fixed.

For each proposal $v$ take the candidates $w=b+r(v-b)$ for $r=1,1/2,1/4,1/8,1/16$. Compute the largest R3228 step $j/2^{24}\le1$ on the ray from zero to $w$, with the new curvature comparison. Search in sixteenths on the segment from $b$ to that admissible field. Stop decreasing $r$ once the entire candidate passes the geometry test. Use the smallest training value among all these segments and $b$. Test the resulting binary vector itself, including attenuation if needed. Call the accepted vector $d$.

Use $c+z(d-c)$ for $z=0,1/8,\ldots,1$, keeping the R3288 knot 391 and all earlier positions fixed. At all intervening times the fields are convex combinations of fields admissible on the same restricted interval. The R3288 endpoint and reach comparisons therefore continue to hold. On each of the three R3300 grids require that the terminal direct price not increase and that both the maximum over all twenty time controls and the maximum over all five direct samples on the last interval stay below $.82$ ppb. Among the fractions passing these tests minimize the largest terminal direct price, then the largest of all nine prices and then the fraction. This comparison includes all the time controls but still uses only the three finite grids in space.

## Accepted restrictions and terminal field

The [program](https://github.com/Rogerhu12/math-research-public/commit/13c571daa6c1f9eacade5216c35701d45e06d0d0) in [job 151132455119](https://github.com/Rogerhu12/math-research-public/actions/runs/49130576939/job/151132455119) selects **21 shoulder roots**. All pass, with 509 accepted leaves in their final tests. Eighteen pass at $3.009$, two at $3.015$ and one at $3.018$. Both $(5,5)$ and $(165,1)$ pass at $3.009$. The last clock interval begins at $.9999247160128233$.

The first proposal originally permitted a fraction below $.506429$. With the restricted caps it passes at full strength. The largest new curvature bound is below $3.024225$ and occurs on shoulder root $(155,1)$. The two unlocked proposals both encounter the disk at radial row 104, sector 4. Their full-step tests there return upper estimates above $3.027$. Both reach an accepted candidate at radius $1/4$ but neither improves the training price of the first proposal, below $.467280$ ppb.

The final trial selects $z=1/2$, giving the three exact weights $1/16,7/16,1/2$ on $a,b,d$. The prices below are upper roundings in ppb.

Test | Shifted | Partition | Refined partition
---|---:|---:|---:
Old terminal | .521968 | .531529 | .528274
Half step, terminal | .509354 | .518349 | .500130
Full step, terminal | .542425 | .534587 | .485766
Half step, last interval controls | .636713 | .693171 | .698936
Half step, last interval direct | .636713 | .693171 | .698936

At the selected half step the three largest terminal samples occur near $s=.36776,4.23503,.24967$ respectively. In particular the limiting sample is on the disk. Further motion along this segment improves the refined partition while increasing the common price on the three grids. The new choice is compatible with all earlier R3272 changes. The terminal comparison still needs an enclosure between spatial nodes.

[Artifact 16683525865](https://github.com/Rogerhu12/math-research-public/actions/runs/49130576939/artifacts/16683525865) gives the following SHA-256 values.

* `terminal-shoulder-cap.json` — `5955732dd14844f518b3acc5c5185c3bd3e53aad87f68c50a0d7076626d3746b`
* `terminal-expanded.npz` — `1e0b0dfdede6e13d5950cc2046cc94a5db03c1880bdfeec9a4a74e2f90fb127f`
* `terminal-expanded-graph.json` — `f85d8fb6b6255eab3a898a2d90129b8e8369faca7ca166f6b1ab8c839e568e8b`
