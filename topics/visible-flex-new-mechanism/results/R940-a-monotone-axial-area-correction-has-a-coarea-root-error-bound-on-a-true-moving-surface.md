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

## Signed integral mean curvature under the same vertical speed

Use the outward normal and the second form $II_{ij}=-N\cdot X_{ij}$, so an outward-oriented round sphere has positive mean curvature. Put $J(X)=\frac12\int_\Sigma\operatorname{tr}_g II\,dA$. On a closed oriented $C^2$ immersed surface set $m=N_z$, $\xi=\nabla_\Sigma z$, $w=|\xi|^2=1-m^2$ and $h=II(\xi,\xi)$. For a $C^2$ height map $z\mapsto f(z)$ with $b=f'(z)>0$, there is an exact formula involving the speed and the old two-jet,
$$
2\{J(X_h,f(z))-J(X_h,z)\}
=\int_\Sigma\bigl(w\operatorname{tr}_g II-h\bigr)
 \int_1^{b(z)}\frac{s^2}{m^2+w s^2}\,ds\,dA .
$$
The formula also holds for a compact surface with boundary when $b=1$ along the boundary. It covers the actual free bridge between its unchanged or rigidly translated hard collars. The inner kernel stays bounded at horizontal tangent planes and its geometric coefficient there is zero.

To derive it, put $D_s=m^2+w s^2$ and work in an orthonormal frame for the source. The new metric is $I+(b^2-1)\xi\otimes\xi$, the area factor is $\sqrt{D_b}$ and the normalizing factor in the normal covector is $\sqrt{D_b}/b$. The new second form times that normalizing factor is $II-m(b'/b)\xi\otimes\xi$. Thus twice the new integral has density
$$
 b\,\operatorname{tr} II
 -\frac{b(b^2-1)}{D_b}h-\frac{mb'w}{D_b}.
$$
For $F(m,b)=\int_1^b D_s^{-1}ds$, integration of $\operatorname{div}_\Sigma(m F\xi)$ removes $b'$. Here $\nabla m\cdot\xi=h$ and $\operatorname{div}\xi=-m\operatorname{tr} II$. For $w>0$, differentiating the scalar integrand gives $w(F+mF_m)=m^2F+1-b/D_b$. Also $b-1-m^2F=w\int_1^b s^2/D_s\,ds$. These identities give the asserted formula and continuity gives its value at $w=0$. The flux on a boundary where $b=1$ vanishes because $F=0$ there.

At a regular level, $w\operatorname{tr} II-h$ is $w$ times the normal curvature in the horizontal tangent direction. If this is nonnegative throughout, then $J$ is nondecreasing and convex in the pointwise positive speed. Its first derivative with respect to the endpoint of the inner integral is $b^2/D_b$ and its second derivative is $2bm^2/D_b^2$. For convex horizontal sections in physical support coordinates with $p=\partial_z h_{\rm support}$, the coarea formula and signed turning angle reduce the right side to $\int dz\,d\phi\int_1^{b(z)}s^2/(s^2+p^2)\,ds$. This recovers the integral-mean-curvature term in the previously registered positive-center parallel area formula. The Cartesian formula remains applicable after general physical perturbations have changed the horizontal sections.

In a time-differentiable exact isometric bending the total signed mean curvature of a closed surface is constant under the usual smooth variation hypotheses. For completeness, the first variation with normal speed $v$ is $J'=\int K v\,dA$. The divergence-free cofactor of the shape operator has eigenvalues $\kappa_2,\kappa_1$. Contracting it with $\dot g=2vII+\mathcal L_{V^\top}g$ and integrating on the closed surface gives $4J'$. Using this as a quantitative error test along a nearly isometric path additionally requires control of its stress variation in time. On the present finite physical trials the quadratures serve as signed geometric diagnostics. The two spatial derivatives and the prescribed common metric tolerance alone provide no such estimate.
