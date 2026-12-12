# R2224. The limit of the best signed cell energies over all marked material registrations

Fix one physical R2151 sphere or one of its corrected images at a single clock, with the reference material sphere $(M,g_*)$ and target $(S,g)$. At least three distinct source marks have prescribed distinct target marks. For nested finite material partitions with mesh tending to zero, the best largest cell-average Dirichlet half-trace has an exact relaxed minimum. When the physical area has been normalized to the initial one, the limiting value is one if and only if the two marked spheres are isometric. Thus the full family of tangential rearrangements cannot remove a nonconstant exact marked conformal scalar by moving cell boundaries on ever finer grids. An actual change of image can change this minimum.

## The extremal values and the relaxed energy measures

Write $\mu=dA_*$, $A_*=\mu(M)$, and
$$
 e_\phi=\tfrac12\operatorname{tr}_{g_*}(\phi^*g),\qquad
 L_n=\inf_{\phi\in\mathcal D}\max_{C\in\mathcal P_n}\frac1{\mu(C)}\int_C e_\phi\,d\mu .
$$
Here $\mathcal D$ is the class of orientation-preserving marked $C^2$ diffeomorphisms onto the target sphere. Every cell has positive area and boundary of zero $\mu$ measure. The nesting makes $L_n$ nondecreasing and a single fixed smooth registration bounds it above. Let $\mathcal E$ be the weak-star sequential closure of the finite measures $e_\phi\mu$. Then
$$
 L:=\lim_nL_n=\min_{\nu\in\mathcal E,\;\nu\ll\mu}
                 \left\|\frac{d\nu}{d\mu}\right\|_\infty .
$$
This measure identity also holds when $\mathcal D$ has fixed additional admissibility conditions, provided it is nonempty.

Indeed, take registrations within $1/n$ of $L_n$. Their total energies are bounded, so a subsequence of their measures converges. For each nonnegative continuous test function majorize it by its supremum on each cell of $\mathcal P_n$. The resulting Riemann sums tend to its $\mu$ integral and give $\nu\le L\mu$. Conversely, an approximating sequence for any bounded-density measure in $\mathcal E$ converges in mass on every cell of every fixed partition, by the null-boundary assumption. Taking the infimum for that fixed partition and then increasing $n$ proves the reverse inequality.

## The minimizing material map with unrestricted marked registration

For the full class $\mathcal D$ the same number is
$$
 L=\min_u\;\operatorname*{ess\,sup}_{M}
          \tfrac12\operatorname{tr}_{g_*}(u^*g),
$$
where $u$ ranges over marked, degree-one, monotone Lipschitz surjections onto $S$. Monotonicity means that each point inverse is connected. The relaxation permits a disk or a continuum to collapse away from the area-minimal value.

For compactness, put the target in its given Euclidean embedding. A common bound on the total Dirichlet energy gives equicontinuity of the marked homeomorphisms on the source sphere. In a fixed source chart take a Euclidean annulus between radii $r$ and $\sqrt r$. Integration in the logarithm of the radius and Cauchy--Schwarz yield an intermediate circle whose image length is at most $C/\sqrt{\log(1/r)}$. For small $r$ the larger source disk omits at least two of the three distinct marks. A sufficiently short simple curve on the target sphere lies in a small topological disk of diameter bounded by a constant times its length, its smaller complementary side is contained in that disk. The image of the outside of the intermediate source disk contains two uniformly separated target marks and therefore occupies the other side. This bounds the diameter of the image of the small source disk. Finitely many charts with uniform radius and metric comparisons give the stated equicontinuity.

The near-minimizers consequently converge, after extraction, uniformly and weakly in $W^{1,2}$. Their limit is a monotone degree-one surjection fixing the marks. The monotonicity is the compact-surface uniform-limit characterization of Youngs. Local lower semicontinuity gives $e_u\mu\le\nu\le L\mu$. Thus $u$ is Lipschitz and its essential supremum is at most $L$. Conversely, Theorem 1.3 of Iwaniec and Onninen gives homeomorphisms converging uniformly and strongly in $W^{1,2}$ to the monotone map, including for closed surfaces. For each such homeomorphism $h$, choose a shrinking round target-coordinate disk $D$ whose preimage $U$ lies in one fixed smooth source chart. The preimages are Jordan domains shrinking to a point. In these coordinates replace $h|_U$ by the Euclidean harmonic map with the same continuous boundary data. The conformal disk parametrization, Radó–Kneser–Choquet theorem and Lewy's theorem give a smooth diffeomorphism inside $U$. This replacement is a whole-sphere homeomorphism. Its coordinate Dirichlet norm on $U$ is at most that of $h$ by minimality, so its strong derivative error is at most $2\|Dh\|_{L^2(U)}$, tending to zero. Its uniform error tends to zero with the diameter of $D$. [Iwaniec and Onninen, Theorem 1.3](https://arxiv.org/abs/1505.06439)

Remove one point of this smooth patch and its image. Parametrize the resulting two punctured smooth spheres by planes. The modified map is a smooth diffeomorphism outside a compact subset of the source plane. Theorem 1.1(ii), (iii), (v) of Iwaniec, Kovalev and Onninen supplies smooth planar diffeomorphisms converging uniformly and strongly in derivative, equal to the modified map outside one common compact set. They extend smoothly across the punctures. On the remaining compact sets the smooth coordinate changes preserve strong $W^{1,2}$ convergence and uniform convergence. Diagonalization gives smooth sphere diffeomorphisms approximating the original monotone map. Near-identity $C^1$ postcompositions in disjoint target charts move the finitely many approximate marks to the exact marks. Strong convergence gives convergence of energy on each fixed cell, hence $L\le\|e_u\|_\infty$. This recovery class concerns unrestricted marked registration. The measure formula above retains any separately imposed constraints. [Iwaniec, Kovalev and Onninen, Theorem 1.1](https://arxiv.org/abs/1009.0286)

## The threshold and its consequence for the fixed input

Put $\alpha=\operatorname{area}(S,g)/A_*$. Pointwise the signed area Jacobian $J$ satisfies $J\le e$. Degree one and the area formula give $\int_M J_u\,d\mu=\alpha A_*$ for the Lipschitz limit. Consequently $L\ge\alpha$. If equality holds then $J_u=e_u=\alpha$ almost everywhere. In oriented isothermal charts $u$ satisfies the weak Cauchy--Riemann equations. It is conformal, and degree one gives a conformal diffeomorphism of the two spheres. Its continuous dilation has square $\alpha$ everywhere. Thus $u^*g=\alpha g_*$. Such a marked similarity gives the converse by substitution. At the threshold the approximating extrinsic derivatives converge strongly in $L^2$, since their total energies converge to that of their limit. The three specified marks select at most one oriented conformal map.

For $\alpha=1$, this identifies exactly which fixed physical images can attain the limiting unit cell price by material registration alone. The [R2196](R2196-the-marked-conformal-reduction-on-the-complete-fixed-sphere-preserves-both-displacements-and-the-physical-tube.md) normalized conformal density must be identically one. The finite [R2216](R2216-two-trace-free-equations-on-the-complete-original-sphere-fall-below-a-tenth-of-a-ppb-at-both-early-clocks.md) computations of that scalar do not by themselves certify its limiting value. Conversely one cannot infer a positive gap for a fixed image from an upper bound produced by a single finite trial space. This calculation is at one clock, compactness in time and a common family of physical images are further conditions for a movie.
