# A signed parallel world direction on the whole regular disk

This boundary formulation for the corrected Γ20 disk permits the vertical normal component to change sign. Let $g$ be a smooth oriented disk metric and $S$ a $C^1$ symmetric shape operator. Use the metric connection on $E=TM\oplus\mathbb R$

$$D_X(Y,a)=(\nabla_XY-aSX,\;Xa+\langle SX,Y\rangle).$$

Use the true rim components of a fixed ambient unit vector as boundary data. Seek $V=(T,\nu)$ on the whole disk with $D V=0$ and $\det S=K_g$. The norm of $V$ stays one. Symmetry gives $d(T^\flat)=0$ and hence $T=\nabla h$ for a single height $h$, up to translation. The two equations are $\operatorname{Hess}_g h=\nu S^\flat$ and $d\nu=-S^\flat(\nabla h,\cdot)$. Related vertical-vector compatibility equations appear in [Daniel, *Commentarii Mathematici Helvetici* 82 (2007)](https://doi.org/10.4171/CMH/86). The earlier [regular polar height calculation](R940-the-regular-polar-twofold-mode-has-an-exact-mean-response-and-two-additional-natural-morse-tail-lines.md) uses planar development on the region where projection is regular.

## Curvature at a vertical tangent

The skew curvature operator $R^D(e_1,e_2)$ annihilates $V$. Its axial vector is therefore a scalar multiple of $V$. The normal component of that axial vector is, up to the fixed orientation sign, $K_g-\det S$. The whole curvature thus vanishes where $\nu\ne0$ and on the closure of this set. On the interior of $\{\nu=0\}$, $T$ is parallel of unit length and $ST=0$. The metric is flat there. Write $S=\mu\,T^\perp\otimes T^\perp$. The remaining Codazzi equation is precisely $T\mu=0$. Impose it on every such open region. These hypotheses make $D$ flat on the entire disk.

Parallel trivialization on the simply connected disk sends $X\mapsto(X,0)$ to a closed world-valued one-form, by zero torsion of $\nabla$ and symmetry of $S$. Its primitive gives an isometric immersion with the specified shape. If $g,S$ match the true annular solution on an open edge region, one frame and one point fix their relative rigid placement. Agreement of the metric through its first jet and the full boundary shape also fixes the frame and curve along the seam by their ordinary differential equations, and matches both second jets. Global fields, actual embedding, reach, and diameter must still be obtained.

Two parallel sections with perpendicular true boundary values force the curvature to vanish everywhere without special handling of an open vertical set, since no nonzero skew operator on three-space annihilates two independent vectors. With one section, a small numerical residual gives no uniform Codazzi estimate by division at $\nu=0$.

In the regular conformal Cartesian coordinate $g=e^{2L}(dx^2+dy^2)$ put $T=p e_1+q e_2$. Then

$$\begin{aligned}
D_x V&=(p_x+L_yq-e^L\nu S_{11},\ q_x-L_yp-e^L\nu S_{12},\ \nu_x+e^L(S_{11}p+S_{12}q)),\\
D_y V&=(p_y-L_xq-e^L\nu S_{12},\ q_y+L_xp-e^L\nu S_{22},\ \nu_y+e^L(S_{12}p+S_{22}q)).
\end{aligned}$$

These six rows include the pole. They do not divide by $\nu$ or require a global horizontal graph.

## Radial development from a regular pole

A backward Darboux integration must close its Cartesian frame as well as its position. In the outward meridian and latitude frame, let $A(0,\theta)$ have columns $(E_r,E_\theta,N)$. If $R_\theta$ rotates the first two coordinates through $\theta$, regularity requires $A(0,\theta)R_{-\theta}$ to be independent of $\theta$. A common pole position without this first-jet condition permits an angular singularity. Conversely, when both close and the radial metric and shape fields are regular in Cartesian coordinates, the forward radial development has one smooth pole. Its second radial coefficient is $\langle S_0 u,u\rangle N_0$ for $u=(\cos\theta,\sin\theta)$, which is the restriction of a single quadratic form.

A useful norm bound for the actual integrated position uses the full Gauss–Codazzi defect, including both Codazzi components. Write $g=dl^2+C(l)^2d\theta^2$ and $b(l,\theta)=\|R^D(e_r,e_\theta)\|_{\rm op}$. In dimension two this is the Euclidean norm of $K-\det S$ and the two orthonormal Codazzi components. Trivialize $E$ by radial parallel transport from a fixed Cartesian pole frame. The remaining angular connection discrepancy $A_\theta$ in this trivialization vanishes at the pole. Its derivative is, up to sign, the orthogonal conjugate of $C(l)R^D(e_r,e_\theta)$. Integrate $F_l=Ue_r$ from the pole, where $U$ is this trivialization. Symmetry of the second form and zero torsion give

$$\big|F_\theta-C(l)Ue_\theta\big|\le\int_0^l(l-s)C(s)b(s,\theta)\,ds.$$

Indeed, differentiating the vector on the left before taking its norm gives $\pm A_\theta Ue_r$. Both its initial value and the initial angular connection discrepancy are zero. Orthogonal transport has operator norm one throughout. If the terminal rim and its full frame obey the boundary structure equations, reverse integration gives the corresponding bound $\int_l^L(s-l)C(s)b(s,\theta)\,ds$ for the rim-developed world. Where both developments agree, one can take the smaller bound. Divide by $C(l)$ to give $d$; the relative Gram operator error of the pole-developed position is at most $2d+d^2$. The radius limit at the smooth pole is zero for bounded $b$. This estimate concerns the full surface metric and has to be combined with independent boundary and reach checks.

The first actual signed solve used the seventh registered equal-meridian world, run 48392944892, job 148621475382, artifact 16330076217 (1297251 bytes, SHA-256 e0c2612d6b7f950e25fa1f577966e9ec5677737fed01a318a36aa10808192f3a). Along the sampled true rim the vertical normal component ranged from −0.567198 to −0.0398517; on the whole input it reached +1 and −0.756090. The complete connection Jacobian directional check was $7.32\times10^{-10}$ relative. On the independent 93 by 184 grid the connection RMS was 0.058398, Gauss RMS 0.23200, focal ratio 1.20847, pole enclosing radius 0.184918 and centered diameter estimate 13.43067. The sampled curvature of the released target also reached 1.00339. The initial position dispersion was 0.618981. The signed system is usable through the vertical fold, but this numerical field still fails the physical and common-metric tests.

## The measured whole Cartesian pole frame

The full frame returned in 40.1 seconds by run 48394294971. Its directional differential had relative error $2.49\,10^{-8}$. On the independent 97 by 172 disk the maximum angle from the mean orthogonal pole frame was 0.04078949 radians and the enclosing radius of the returned pole positions was 0.07033334. The centered diameter estimate was 10.25904767. The oriented section's connection and Gauss residuals had RMS 0.06621905 and 0.28246180. The sampled one-sided double primitive divided by the angular radius reached 7.57461. The smaller two-ended estimate 3.19257 requires matching endpoint frames and does not certify this input. The saved data include the actual three-dimensional frames and separate positions for every terminal meridian. Artifact 16327354949, 1,271,238 bytes, SHA-256 611e094828c5181c5a522800ffeaa7d4dcffb2a32bf070dc87df225b4225e796. [Source](../scripts/r940_enforce_one_actual_cartesian_pole_frame_the_full_centered_diameter_and_the_true_two_sided_radial_development_defect_on_the_signed_disk.py)

## Four physical steps with the whole curvature-limited radial target

Run 48390010861 kept the actual wider collar and released eight smooth world-position directions together with the entire clamped radial warp. The independent log-spectrum peak fell from 0.15087640 to 0.14645022. The two working peaks ended at 0.14311087 and 0.14365248. Four accepted steps used fractions $1/4,1/8,1/256,1/4096$. All thirteen candidates at the next direction failed the acceptance rule. The sampled cap focal ratio was 0.99951330, the finer local maximum at the accepted fourth step was 0.99998826, and the four sampled ball ratios were at most 0.99575673 on the 24,552-site price. The centered diameter estimate was 10.09623382. The radial endpoint equations had floating residual $5.93\,10^{-10}$ and the maximum signed Bernstein inequality residual was $1.14\,10^{-13}$. These figures are numerical prices on the updated surface. A continuous reach certificate for the earlier 60th surface cannot be transferred to this one. Job 148610915656, artifact 16328944694, 25,693 bytes, SHA-256 de67a3333d39263db248b4f2609cece808a886a55247587505ec10743596de10. [Source](../scripts/r940_release_the_entire_clamped_sublength_warp_during_the_physical_world_projection_of_the_global_regular_pole_solution.py)
