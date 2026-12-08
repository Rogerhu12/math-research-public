# R1422. One smooth signed collar for the entire exact positive-cap family

Fix the compact parameter interval $a\in[1/4,4]$, $K_0=1,\ y_*=43/200$. Let $s=0$ denote its rim and measure signed proper arclength outwards. The exact formula in [R1421](R1421-an-explicit-finite-bending-of-a-nonconstant-positive-disk.md) extends analytically past that rim, uniformly in $a$; its functions $r_c,p_c,K_c$ are independent of $a$. Fix any smooth step $\chi$ with values in $[0,1]$, zero on $(-\infty,1/5]$ and one on $[7/10,\infty)$. For a single positive length $\epsilon$ put $K_\epsilon(s)=(1-\chi(s/\epsilon))K_c(s)-\chi(s/\epsilon)/5$, and solve $r'=p,\ p'=-K_\epsilon r$ from the exact rim. This gives one common smooth metric $ds^2+r(s)^2dq^2$, with the original open collar and a terminal open $K=-1/5$ collar.

For all sufficiently small fixed $\epsilon$ the whole cap family extends with that metric through $s=\epsilon$. Take first-form unit components $(\ell,m,n)$ in the outward frame and the positive $dN$ convention. As long as $n>0$ evolve
$$
 \ell=(K_\epsilon+m^2)/n,\qquad
 m_s=(\ell_q-2pm)/r,\qquad n_s=(m_q+p(\ell-n))/r.
$$
The rim has $n\ge K_c(0)/C>0$ uniformly and is analytic in $(q,a)$. Compactness supplies common complex neighborhoods locally in those two variables, with $n$ bounded away from zero. Treat $a$ as a passive space variable with zero coefficient on $\partial_a$. The system, after subtracting initial $(m_0,n_0)$, is quasilinear in the $q$-derivatives with coefficients continuous in $s$ and holomorphic in space and unknowns. Their common bounds and first two space/unknown derivatives on smaller neighborhoods depend only on bounds for $K_\epsilon,r^{\pm1},p$, and the data. There is no $K'_\epsilon$ in them. Extend the bounded curvature continuously outside each endpoint if needed, using the actual cap germ on the inner side, and use a fixed short interval on which the scalar metric ODE keeps $r>r_*/2$. The real-time abstract nonlinear Cauchy–Kowalevski theorem, specifically Nirenberg 1972, Theorem 1.1 and the quasilinear application in §3, gives a common positive existence time on smaller spatial neighborhoods with these bounds. Local uniqueness patches over compact $q,a$ and gives full angular periodicity. Equivalently use $\sigma=s/\epsilon$ on $[0,1]$, when the coefficients and source are all multiplied by $\epsilon$. On a smaller fixed strip the fields stay $O(\epsilon)$ from their rim values in supremum norm, by bounded $q$-derivatives from the analytic strip estimate and integration of the two displayed equations. The $s$ profile is smooth. Repeated differentiation of the evolution gives smooth physical fields, and analytic dependence in the passive variable gives strong time-family regularity for a smooth parameter path.

The resulting Gauss–Weingarten connection is flat by those equations and Gauss. Its Euclidean holonomy is the identity on the generator by the original actual rim frame and positions. Radial development in that same pose thus gives a single periodic actual world and all angular derivatives; uniqueness reproduces the original cap on the initial open collar. The band for sufficiently small $\epsilon$ is embedded together with the cap: compare in $C^1$ with the original analytic cap continued a fixed little past the rim. On the shrinking band the positions and frames are $O(\epsilon)$ close since the shape is bounded. Local injectivity follows uniformly from common coordinate projections and frame continuity near the compact rim. A hypothetical collision away from those projection charts would limit to a collision on the original embedded disk. Both conclusions are uniform for compact $a$.

There is a curvature budget there. At fixed rim $m,n$, the symmetric matrix $S(K)$ changes from $S(K_c(0))$ solely by $(K-K_c(0))/n$ in its radial diagonal entry. Through $K\in[0,K_c(0)]$ it lies between the positive semidefinite $S(0)$ and the original shape. Through $K\in[-1/5,0]$ its largest eigenvalue is at most $C$ and its smallest at least $-1/(5n)$. Here $n\ge K_c(0)/C$, with $K_c(0)>1$; hence this last loss is below $C/5$. Uniform continuity of the actual states and $K_c(s)=K_c(0)+O(\epsilon)$ gives $\sup |II|\le C+O(\epsilon)$. The width supplied by the existence argument is qualitative. A numerical development using $\epsilon=.002$ is separately reproducible by the source; this does not identify that width with a validated uniform lower bound. It gives a new genuine signed-collar route and leaves the rest of the closed family open.

Reference: L. Nirenberg, *An abstract form of the nonlinear Cauchy–Kowalewski theorem*, Journal of Differential Geometry 6 (1972), 561–576, DOI 10.4310/jdg/1214430643.

Primary source: [Nirenberg's original theorem and §3](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-6/issue-4/An-abstract-form-of-the-nonlinear-Cauchy-Kowalewski-theorem/10.4310/jdg/1214430643.pdf). The construction above applies its continuous-real-time analytic-space theorem; it does not assume the smooth transition is analytic in radial time. Root checked Theorem1.1 and the quasilinear application against the original paper.

## Complete finite developments, separate from the existence width

File in circle_front: flexible_cap_signed_collar.js (ba109fe2081df5a38160c421e09211f2b585179d), imports explicit_flexible_cap.js. Cold CLI node flexible_cap_signed_collar.js a .215 .002 Q nr. All twelve budgets naturally returned; K0=1 and terminal K=-.2 in every row. The theoretical uniform collar width is existential; the numerical .002 word is a specific choice. Actual independent angular XYZ differentiation augments the Darboux radial system, and the maximum is taken over the sampled audit rings. These digits describe each finite word.

  a Q nr Gram max_cart_C min_n max_cart_frame_defect
4 128 64 4.527129925102624e-8 9.544857058741991 0.10212814129515917 4.6477609601476255e-8
2 128 64 5.136979730480107e-11 2.5085521204315464 0.4747226158098409 4.082844872194035e-11
1 128 64 1.432187701766452e-13 1.1542507040657857 1.0444592766830936 7.239266172276125e-14
0.25 128 64 4.527130080533848e-8 9.544857058741979 0.10212814129515924 4.647761126208024e-8
4 256 96 6.838924114516143e-10 9.540719397963006 0.10240836449511938 6.89171209727253e-10
2 256 96 2.2604140781368187e-13 2.508646781359883 0.4747226188350398 1.8106093990025253e-13
1 256 96 1.0080825063596421e-13 1.1542767466406054 1.0444592766826368 5.840870252679242e-14
0.25 256 96 6.838922657348423e-10 9.540719397962999 0.10240836449511959 6.89170931035728e-10
4 512 196 3.837902218251088e-12 9.543593257454539 0.10241244332543953 3.867068452395345e-12
2 512 196 2.2715163083830703e-13 2.508738672217927 0.4747226188501124 1.627169738679062e-13
1 512 196 1.8962609260597674e-13 1.1543011534969463 1.0444592766826395 1.2186906788712042e-13
0.25 512 196 3.8380201794474544e-12 9.543593257454548 0.10241244332543784 3.866567129706194e-12

At finest radius R=.4119287540514871,p=.9027132023698504. No global closure or reach inferred.

The implementation's Newton inverse of the cap distance clock, angular finite differences and radial RK4 are numerical evaluations. Its finite jets and small sampled Gram defect do not certify a literal C² seam, continuous reach, a uniform allowed numerical width, or the closed movie. The exact theoretical collar uses the exact inverse clock and the local theorem above.
