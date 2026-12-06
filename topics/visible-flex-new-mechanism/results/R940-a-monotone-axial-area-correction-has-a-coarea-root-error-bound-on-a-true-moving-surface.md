# A monotone physical height correction for the retained closed spindle areas

Fix an oriented closed embedded surface Σ and two physical heights a<b on its upper half. Let B(z)=64s³(1−s)³ for s=(|z|−a)/(b−a)∈[0,1] and B=0 elsewhere. Then B≥0, max B=1 and the signed primitive P(z)=∫₀ᶻ B(t)dt is odd. The physical map (x,y,z)↦(x,y,z+cP(z)) is a proper diffeomorphism for c>−1. It fixes the lower hard piece whenever |z|<a there. Each upper hard cap with z>b translates by 16c(b−a)/35. The reflected lower cap translates by the opposite amount.

Let w²=1−N_z², let v=1+cB, and write A(c) for the area of the transformed surface. Direct application of the cofactor to the original unit normal gives

$$
  A(c)=\int_\Sigma \sqrt{1+(v^2-1)w^2}\,dA,\qquad
  A'(c)=\int_\Sigma\frac{Bv w^2}{\sqrt{1+(v^2-1)w^2}}\,dA.
$$

The derivative is strictly positive on any connected surface crossing the open support in height. For c in a compact subinterval of (−1,∞), let m be a common positive lower bound on v. The coarea formula and Cauchy–Schwarz give the quantitative estimate

$$
 A'(c)\ge \min(1,m)\,\frac{\left(\int B(z)\,\mathcal H^1(\Sigma\cap\{Z=z\})\,dz\right)^2}{\int_\Sigma B\,dA}.
$$

Indeed v/√(1+(v²−1)w²)≥min(1,v), and the weighted integral of |∇Σz| is the weighted integral of level lengths. The derivative lower bound turns any certified two-sided area error into an upper bound for the coefficient error in a bracket containing the true root.

For a continuous family of these embedded surfaces, the area and its derivative depend continuously on the family in its C² topology. If a pair of coefficient endpoints brackets the common target area throughout, there is exactly one coefficient at each time. The root depends continuously on time. The bracket may be certified with true positive quadrature error bounds or direct geometric estimates. Roots determined from finite quadratures are recorded separately until such bounds are available.

In the current physical trial, the widest profile has b−a=11/20 and |c|≤4/25. Hence the largest possible polar displacement is 704/17500<.040229. The fixed initial diameter, unchanged four waist marks, and previously certified opposite-pole height comparison leave terminal material amplitude >1.163668241 and unmarked Hausdorff amplitude >.00864. These bounds use the exact hard-region locations on the preceding family and the new area field's identity or rigid translation there. The remaining curvature, rolling-ball, common-metric and continuum area conditions are independent tests.

The Cartesian map preserves the first two spatial coordinates. Each height derivative is multiplied by v. For material indices i,j, the second height derivative becomes v z_ij+c B'(z)z_i z_j. The program checks the area computed directly from the transformed two-jet against the cofactor formula. It reports both separate roots and the minimax root on the two positive area rules (the mean of the two signed residuals equals zero), then reads the other area quadratures, true Gram errors, signed principal curvatures and both ordered ball signs on the same physical candidate.
