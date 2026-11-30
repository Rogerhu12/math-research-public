# R935. A finite Cartesian correction on the full R937 annulus after the material coordinates have been fixed

## 1. One common material through every spatial step

Use the two R937 open wings, with η=1/80, b₊=1/400 and b₋=1/640, the folded grasp of radius .305 and the two marked stationary caps. In the normalized radial variable x=(t−.04)/.78 let a=1/1024. Keep the whole cylinder side x≤a and the whole folded plane side 39(1−x)≤a. Use the R935 positive area maps on the intervening annulus with normalized material y∈[0,1] and angle α modulo 2π. Choose any regular R935 representative X and its one positive material M(y). The choice includes the entire material representation, its angular sampling rule, and any disk interpolation. Keep it on every grid, throughout all iterations and at every phase. At the zero additional shape and area coefficients, the R935 induced reference followed by the specified disk choice is one reproducible starting material. A recorded actual R935 candidate and its original reference can also be used together.

Add a Cartesian vector field V(y,α) with zero complete two-jet on both rims. Use the upper active embedding Q_{−β}(X+V)(y,α+β) for 0≤β≤π. Use its prescribed reflection on the lower active part, the original action on the two known wings, and the original material points on the two stationary caps. These formulas give the same C² joins as X. The hard grip stays pointwise fixed. The new Gram at a phase is the Gram of X+V at the shifted angle. Thus its supremum relative to M over the entire annulus at phase zero also controls every phase, including angles between the finite observations. For any fixed set of sampled angles and β values, the union of the shifted angles is the actual finite set required for their metric. For spatial distances from the fixed caps, use the complete physical shell at the actual phase. The new area density is √det(g_new). A change V made after the original area registration can change both its integral and local value. The complete three Gram rows and their area ratio measure this change directly.

## 2. An exact finite perturbation at selected points

At an interior material point use the row matrix T whose rows are the two Cartesian tangent vectors. Write M=LLᵀ for a Cholesky factor with positive diagonal, B=L⁻¹T and C=BBᵀ. Suppose C is positive definite. Define T*=L C^(−1/2)B. Its Gram is exactly M. In normalized coordinates the closest matrix with orthonormal rows to B in Frobenius norm is C^(−1/2)B. Indeed the singular value decomposition reduces the inner-product maximization over orthonormal rows to the sum of the two positive singular values. The squared minimum change is Σ(√λ_i−1)², where λ_i are the eigenvalues of C.

Write (y₀,α₀) for the selected point. Choose 0<r≤min(y₀,1−y₀) and 0<h≤π. Put E(z)=[max(0,1−z²)]⁴ and
$$
 \chi=E((y-y_0)/r)\ E\!\left({\sin((\alpha-\alpha_0)/2)\over\sin(h/2)}\right).
$$
This is a periodic C³ function whose derivative vanishes at its center. Let d₁,d₂ be the rows of T*−T. Add
$$
 V=\chi[(y-y_0)d_1+\sin(\alpha-\alpha_0)d_2].
$$
The position at the center stays exactly the same and the tangent increment there is T*−T. Along the finite step sV, 0≤s≤1, the normalized tangent is [(1−s)I+s C^(−1/2)]B. Its two relative Gram eigenvalues are exactly [(1−s)√λ_i+s]². They move monotonically toward 1 and are positive even if the initial metric defect is large. Distinct centers with disjoint open supports can be treated simultaneously. This conclusion concerns the chosen centers. Assess a full actual step everywhere else before accepting it.

Allowing independent coefficients for the two terms in each of the three Cartesian directions prescribes an arbitrary tangent change at that point. There are genuine shape variations in the same space: multiply the center's fixed normal vector by χ times (y−y₀)², (y−y₀)sin(α−α₀), or 2[1−cos(α−α₀)]. At the center these preserve the position and both tangents and can prescribe any change of the three components of the second fundamental form. A constant normal bump and the global functions 64[y(1−y)]³T_j(2y−1) times a sine or cosine supply further physical degrees of freedom. Every added field has zero hard two-jets, including the case of a patch whose boundary meets a rim. All phase derivatives follow from the same periodic spatial fields.

## 3. A full-step bound and a computable optimization problem

At any material point write P=Σ a_j L⁻¹dV_j, where V_j are the fixed Cartesian basis fields for this iteration, including their actual spatial directions. The exact normalized Gram after the finite change is (B+P)(B+P)ᵀ. For any ε≥0 impose the two affine matrix inequalities
$$
 BB^\top+BP^\top+PB^\top \succeq (1-\varepsilon)I_2,\qquad
 \begin{pmatrix}(1+\varepsilon)I_2&B+P\$B+P)^\top&I_3\end{pmatrix}\succeq0 .
$$
The first suffices for the lower Gram bound since PPᵀ is positive semidefinite. The second is equivalent to the upper Gram bound by completing the square. With these constraints at every point of either finite grid, one common vector of coefficients satisfies every one of those finite inequalities. With these constraints on the full annulus the same conclusion holds continuously at every phase. At zero step the current maximum relative spectral error is feasible. The lower inequality is a conservative inner approximation of a generally nonconvex lower constraint.

For a fixed 2-vector e of norm one, the upper constraint is the convex quadratic |(B+P)ᵀe|²−1≤ε. At a given step, use a top left singular vector for e and retain its affine supporting plane. The lower matrix yields the affine inequality 1−eᵀ(BBᵀ+BPᵀ+PBᵀ)e≤ε with e a lowest eigenvector of the left-hand matrix. Retain the selected constraints from either grid and solve the resulting bounded linear program. The exact-arithmetic relaxation gives a lower bound on this finite sufficient optimization problem. Evaluate the matrices at **all** sampled points to get its actual feasible upper bound and to find further separating planes. The direct nonlinear Gram can also accept a measured candidate whose conservative lower matrix is too restrictive. The reported floating relaxation and candidate values have no directed-roundoff certificate. The actual acceptance calculation rebuilds the complete world at the trial coefficients and compares the independent true finite Grams and physical quantities. A weighted damped least-squares step and the explicit local polar change are additional candidates on the same material. The analytic three-row derivative comes directly from BPᵀ+PBᵀ and is independently compared to two signed Cartesian trials.

## 4. Complete delivery and continuous verification

The source keeps the actual worst material radius, angle, full 2×2 Gram, full frozen 2×2 tensor and signed relative spectrum on each grid. It reports the maximal error separately for each time and stores the full numerical matrices in the run artifact. A third radial/angular grid and extra intermediate phases are excluded from the optimization and evaluated after the chosen steps at each level. Both signs and orders of tangent-ball tests, all principal curvature observations, the complete reflected and joined marked mesh, the initial mesh diameter, the fixed grip and the phase-zero to π entire-image distance are evaluated on the same corrected shape. For each basis field take its supremum bound from the gate, the radial support length, the angular support length and its Cartesian coefficient. Add the sum to the R935 reference displacement bound. This gives the new conservative diameter bound used for the relative radius and the held-frame displacement test.

For a continuous test, use the original material x,θ of the R937 core and the two reconstructed positive marginals ν,n of the base shape. The registered y solves ∫₀ʸn(v,θ)dv=∫₀ˣν(v,θ)dv, and α=θ+b(y)+∫₀ᶿ[n(y,v)−m(y)]dv/m(y). Differentiate the former twice, dividing by n>0, and the latter by the chain rule. This gives the six real jets of y,α on each raw cell, including both mixed derivatives. Add the resulting full composition V(y(x,θ),α(x,θ)) to the raw spatial six-jet of the same R935 base. Compare its Gram with the pullback of the one frozen tensor by that base coordinate map. The same interval evaluation bounds corrected curvature and length relative to the original R932 reference, and separately checks the two real hard collars. Only a complete partition with all bounds, the full shape comparison, relative diameter, grip and held separation supplies a continuous tolerance certificate. Intersections, unresolved regularity, finite time budgets and failed estimates retain their own status. Exact isometry of a limiting embedding and convergence under further fixed-material refinement require additional evidence.

## 5. Local compression and a negative second variation

Fix the common material metric $g=L L^{\mathsf T}$ and a positive continuous integration density $w\,dx$ on a material chart. Let the rows of $T$ be the two Cartesian tangents of the current $C^2$ immersion $X$, put $B=L^{-1}T$ and write $C=BB^{\mathsf T}$. The material labels and the weights stay fixed along each trial. For perturbations supported in this chart, consider the contribution to the full loss
$$
 {\cal E}(X)=\frac12\int w\|C-I\|_F^2\,dx .
$$
The finite expansion below also holds for any fixed positive quadrature on one or more grids.

For a clamped Cartesian displacement $Z$, let $P=L^{-1}DZ$ in the same row convention as $T$. Along the actual spatial family $X+tZ$, put $R=C-I$, $S=BP^{\mathsf T}+PB^{\mathsf T}$ and $Q=PP^{\mathsf T}$. The integrand after division by $w$ is exactly $\tfrac12\|R+tS+t^2Q\|_F^2$. The coefficients of degrees one through four are
$$
 R:S,\qquad \tfrac12\|S\|_F^2+R:Q,\qquad S:Q,\qquad \tfrac12\|Q\|_F^2 .
$$

**Interior compression criterion.** If $\lambda_{\min}(C(x_0))<1$ at an interior point of the free material, every neighborhood of that point contains a smooth, compactly supported Cartesian displacement $Z$ satisfying ${\cal E}'(X)[Z]=0$ and ${\cal E}''(X)[Z,Z]<0$. Both signs of sufficiently small nonzero amplitudes then lower this fixed-weight loss.

Take the fixed unit normal $b$ to the immersion at $x_0$. For a field $Z=f b$ put $z=Bb$ and $a=L^{-1}df$, treating the coordinate derivative of the scalar as a column. The integrand of the second derivative divided by $w$ is the quadratic form
$$
 Q_x(a)=\|a z^{\mathsf T}+z a^{\mathsf T}\|_F^2+2a^{\mathsf T}R a .
$$
At $x_0$ one has $z=0$. Choose a unit eigenvector $v$ for the compressed eigenvalue and a linear coordinate function $\psi$ with $d\psi=L(x_0)v$. Continuity yields a coordinate disk about the point and a constant $\delta>0$ such that $Q_x(L(x)^{-1}d\psi)\le-\delta$ throughout this disk. Choose a nonzero smooth real cutoff $\chi$ supported inside the disk. For the family
$$
 f_{k,\gamma}=\chi\cos(k\psi+\gamma)
$$
the part with two derivatives of the oscillatory factor is bounded above by $-\delta k^2\int w\chi^2\sin^2(k\psi+\gamma)\,dx$. Bounded coefficients on the support give an absolute bound $C_1k+C_2$ for the remaining terms, uniformly in $\gamma$. The integral of $w\chi^2e^{2ik\psi}$ tends to zero by the Riemann–Lebesgue lemma since $d\psi$ is a nonzero constant covector there. Hence $\int w\chi^2\sin^2(k\psi+\gamma)$ tends uniformly in $\gamma$ to $\tfrac12\int w\chi^2>0$. For each sufficiently large finite $k$ the Hessian is strictly negative for every phase. The first derivative is a linear combination of $\cos\gamma$ and $\sin\gamma$. Choose a phase making it zero. The finite quartic formula proves the assertion for both signs. At this fixed $k$, decreasing $|t|$ makes $tZ$ arbitrarily small in $C^2$. Its compact support preserves both hard open regions and their complete two-jets.

For the radius-.90 broad-shoulder material identified by 5c34bc48, the new operator uses the complete clamped two-dimensional Cartesian spline space on the current registered shell. Each selected grid contributes fixed positive weights throughout the displacement. The assembled Hessian includes the signed residual term as well as the Gauss–Newton matrix. Actual compressed sites seed compact oscillations in the finite spline space. The search enforces zero first variation and uses a positive bending norm to select directions. For each retained negative Rayleigh quotient it checks the first two derivatives against the quartic, considers stationary points and endpoints on both sides of a bounded step interval, and measures the weighted loss directly from the three physical Gram entries. The maximum Gram error, curvature, ordered rolling balls and held displacement are evaluated separately on the physical candidate. An arbitrarily small decrease in this integral need not reduce the maximum error or produce the required geometric margins.

## 6. A finite Cartesian field and a positive angular change at once

Fix the same material $g=m(y)^2\,dy^2+D(y)^2\,dp^2$, with $m,D>0$. Let $X(y,\theta)$ be a currently registered annulus. Add a Cartesian field $U(y,\theta)$ and prescribe longitude $p=P(y,\theta)$, with $P(y,\theta+2\pi)=P(y,\theta)+2\pi$ and $P_\theta>0$. Both changes have identity boundary traces through order two, meaning that all traces of $U$ and $P-\theta$ through that order vanish. The two prescribed open collars beyond the annulus keep their original material labels and maps. The finite immersion of the annulus is $Y(y,p)=(X+U)(y,\Theta(y,p))$, where $\Theta$ inverts $P$ on each latitude. At phase $\beta$ the physical point is $Q_{-\beta}Y(y,p+\beta)$, with the prescribed reflections and stationary caps appended as before.

In coordinates $(y,\theta)$ let $L=\operatorname{diag}(m,D)$ and define the two matrices whose rows represent tangents or target coframe components by
$$
 B=L^{-1}\begin{pmatrix}(X+U)_y\$X+U)_\theta\end{pmatrix},\qquad
 T=L^{-1}\begin{pmatrix}m&D P_y\\0&D P_\theta\end{pmatrix}.
$$
In particular $B$ is $2\times3$, $T$ is $2\times2$, and neither coordinate evaluation needs $\Theta$ in the optimization step. In the fixed material frame the normalized true tangent matrix is precisely $T^{-1}B$. This follows either from differentiating $P(y,\Theta(y,p))=p$ or by checking $T L^{-1}(Y_y,Y_p)^{\mathsf T}=B$ with the Cartesian vectors treated as rows. For all original longitudes $\theta$, the corresponding $p$ covers the full latitude once. Since $g$ is independent of longitude, a bound at all these co-moving points gives the same bound at all material points and all phases. Finite subsets in the two coordinate descriptions can sample different physical points.

Suppose $B$ and $T$ are affine in true controls, as when $U$ and $P-\theta$ depend linearly on their respective coefficients. Fix two anchor matrices $B_s,T_s$ at each sampled point and $0<\eta<1$. The simultaneous constraints
$$
 BB^{\mathsf T}\preceq (1+\eta)(TT_s^{\mathsf T}+T_sT^{\mathsf T}-T_sT_s^{\mathsf T}),\qquad
 (1-\eta)TT^{\mathsf T}\preceq BB_s^{\mathsf T}+B_sB^{\mathsf T}-B_sB_s^{\mathsf T}
$$
are convex in both control blocks. For the first inequality take the Schur complement against $I_3$ in the symmetric block matrix having the displayed right side above $B^{\mathsf T}$ and the upper-right block $B$. For the second take the Schur complement against $I_2$ with upper-right block $\sqrt{1-\eta}\,T$. For any matrix $A$, its tangent expression $AA_s^{\mathsf T}+A_sA^{\mathsf T}-A_sA_s^{\mathsf T}$ lies below $AA^{\mathsf T}$ by the positive square $(A-A_s)(A-A_s)^{\mathsf T}$. Therefore the simultaneous constraints imply *both* true, finite inequalities
$$
 (1-\eta)TT^{\mathsf T}\preceq BB^{\mathsf T}\preceq(1+\eta)TT^{\mathsf T}.
$$
At the anchor the discarded squares and their first derivatives vanish. In particular there is no term linear in a step amplitude missing from either tested inequality. The two convex conditions may be strict sufficient restrictions away from the anchor. The pure positive angular minimax from [R937](R937-convex-angular-registration-and-a-one-dimensional-twist-condition.md) is also available, and its successful finite angular result can supply $T_s$.

For the implementation, use the existing clamped radial cubic basis for both $U$ and $P-\theta$. Periodic cubic densities in $\theta$ sum to one pointwise, their coefficients on each radial row have mean one, and every coefficient is positive. Include a separate clamped angular shift. The remaining radial basis functions are nonnegative and sum to at most one. Its missing weight multiplies unit density, so the evaluation is everywhere positive. Each longitude has degree one. The prescribed lift adds zero relative winding between the two hard circles, so the finite search stays in the component of the input registration. The radial controls deleted at the boundaries give the required zero end two-jets for the angular change and for $U$ separately. Inverting in $\theta$ preserves these jets. The independent replay evaluates the six jets at $p=P(y,\theta)-\beta$, composes them with $P$, and compares the resulting six vectors with the actual Cartesian field in the rotated frame. It also reads the generalized eigenvalues of the registered metric, the two ordered normal-ball signs, curvatures, grip, diameter, seams and full-image separation on the new physical entity. Changing only $P$ preserves every phase image as a set, although remeasuring at the original material labels can change a finite sample of that image. The implementation consequently retains the original physical labels as a separate geometric comparison alongside the new registered grids. The test at the held-out grid is independent of the two-grid choice of controls. A converged numerical matrix separation, or one accepted update, does not supply the continuous spatial and phase bounds.
