# The normal-height distribution of signed Gaussian curvature on the cap

For an oriented $C^2$ disk immersion $X$, choose a world unit vector $e$, a continuous normal $N$, and a positive orientation of the material boundary $\Gamma$. Let $\sigma=\pm1$ compare the material normal with $N$. Use $S=-dN$ and $H=\mathrm{tr}(S)/2$. Writing $v=e\cdot N$, the constant, linear and quadratic coefficients of the vector area of $X+dN$ give
$$
\int v\,dA=\frac{\sigma}2\oint (X\times dX)\cdot e,\qquad
\int Hv\,dA=-\frac{\sigma}2\oint (N\times dX)\cdot e,\qquad
\int Kv\,dA=\frac{\sigma}2\oint (N\times dN)\cdot e.
$$
The identities follow by applying Stokes to the position curve and its small normal offsets. The coefficient argument also follows directly from the vector-valued exterior products of $dX,dN$ and requires only continuous second derivatives of $X$. An immersion and an oriented normal suffice.

The third identity is one member of an entire measure equality. Assume the boundary normal avoids both $e$ and $-e$, as on the actual Gamma20 rim, and let $d\phi=(N\times dN)\cdot e/(1-v^2)$ on that boundary. With $d_N$ the degree of the Gauss map at the north pole using the material orientation,
$$
\int f(v)K\,dA=\sigma\left[2\pi d_N\int_{-1}^1 f(t)\,dt-
\oint_\Gamma\left(\int_{-1}^{v} f(t)\,dt\right)d\phi\right].
$$
One proof takes the spherical primitive $-(\int_{-1}^{v}f)\,d\phi$ on the complement of the north pole and restores the entire spherical integral once for each signed covering. Smooth approximation, or the degree formula for pullbacks of two-forms, extends the equality across critical normal values. The signed measure is therefore absolutely continuous in $t$ with density $\sigma[2\pi d_N-\oint_{v\ge t}d\phi]$. Setting $f=1$ and using the warped disk identity $\int KdA=2\pi(1-C'(L))$ determines $d_N$. The positive and negative masses of this one-dimensional measure separately give lower bounds on the positive and negative curvature budgets of any compatible cap.

For each Legendre polynomial $P_j$ of positive degree the boundary expression has no polar denominators:
$$
\int P_j(v)K\,dA=\frac{\sigma}{j(j+1)}
\oint P_j'(v)(N\times dN)\cdot e .
$$
This follows from $\int_v^1 P_j(t)dt=(1-v^2)P_j'(v)/[j(j+1)]$. In isotropic coordinates with conformal factor $\rho=\rho_0e^w$, the curvature density is especially simple, $K\rho^2=K_0\rho_0^2-\Delta w$. The implementation differentiates the two vector-area fluxes and twelve curvature modes on the saved full Cartesian pole-frame state. The constraints use the actual spatial rim and its measured normal for their right-hand sides. They act in addition to the local signed-connection, Gauss, diameter and entire pole-return equations. [Source](../scripts/r940_impose_the_full_signed_area_and_mean_curvature_fluxes_and_the_zonal_gauss_measure_of_the_actual_rim_on_its_regular_pole_world_return.py)

## Directed result for the true Gamma20 rim

The 8192 complete angular intervals in run 48399903045 all returned directed enclosures. The boundary normal satisfies $-0.583348<N_y<-0.0394805$. The material orientation sign is $-1$. The integral defining the integer degree at the north pole lies in $[-1.043310,-0.956903]$, so that degree is exactly $-1$. In particular every compatible complete disk has the exact signed curvature distribution
$$
\int_{N_y>a}K\,dA=2\pi(1-a),\qquad 0\le a\le 1.
$$
The intrinsic total curvature is in $[6.95763694,6.95796713]$, the projected signed area is in $[30.08025586,30.11710995]$, and $\int H N_y\,dA$ is in $[-10.70587086,-10.63009196]$. The 12 other signed curvature moments have directed enclosures in the receipt. This uses the actual binary Fourier coefficients of the frozen spatial rim, exact rational geodesic curvature and the earlier certified normal branch. The calculation encloses the Frenet frame, its derivative and all integrands on each interval with a directed Fourier transform and a cubic Taylor remainder. Job 148646415044, artifact 16333114143, 909 bytes, SHA-256 3bf7a9975dc4f1da3c849d7a8fbae118f96b052dd24be3a4d834b7906ea1325e. [Directed circle source](../scripts/r940_certify_the_normal_hemisphere_degree_and_signed_area_and_curvature_fluxes_from_the_entire_actual_gamma20_fourier_rim.py)

The independently integrated signed-field solver used 4096 and 8192 angular stations for its boundary loads. The real differential of all fourteen moments had relative discrepancy $9.09\,10^{-11}$. On the independent 105 by 182 disk, the maximum scaled difference between the boundary and interior fluxes was 0.24482702. The section integrated $K$ over its positive vertical normals to 6.98381443, compared with the required $2\pi$. Finite quadrature contributes uncertainty to this diagnostic. The returned shape focal price was 1.20094876, its Cartesian pole angle spread 0.13978976 radians, and the centered diameter estimate 10.63105327. The signed-field update has therefore not produced a compatible physical cap. Run 48399389630, job 148644575176, artifact 16331273757, 1,458,471 bytes, SHA-256 cc4e6518100a87e4d136f1915a89702811985b231528090650a60c93b1d0e087.

## Linear constraint on the actual circumference profile

Keep an actual surface and its registered material angles fixed and choose the increasing radial length coordinate $\ell(v)$. Measure its true normal height $n=N\cdot e$ and its physical mean curvature $H$ at the inverse material coordinates. For any candidate common metric $d\ell^2+C(\ell)^2d\theta^2$ to equal this world's first fundamental form one must have
$$
\int C(\ell)\int n\,d\theta\,d\ell=P_e,\qquad
\int C(\ell)\int H n\,d\theta\,d\ell=M_e,\qquad
-\int C''(\ell)\int f(n)\,d\theta\,d\ell=\mu_e(f).
$$
The right sides are fixed by the true boundary. All three constraints are linear in the circumference spline. The target has boundary jets prescribed at both ends and every span can simultaneously satisfy $|C''|\le K_{\max} C$. At a trial maximum absolute logarithmic spectral error, the two full Gram inequalities provide linear upper and lower bounds on $C$ at each material station by their Schur complements. The enclosed north-normal distribution also gives $\mu_e(((n-a)_+/(1-a))^4)=2\pi(1-a)/5$ for $0\le a<1$. These smoother tests preserve the exact hemisphere information while avoiding endpoint discontinuities in the physical bank. The intended quantities here are exact first fundamental form identities. A defect in a curvature moment alone does not supply a $C^0$-only spectral error bound. [Complete joint physical and radial pricing source](../scripts/r940_fit_one_actual_warped_disk_metric_to_the_fixed_rim_gauss_normal_measure_the_two_signed_fluxes_and_every_physical_gram_window.py)

The corresponding physical-area test is stable under the pointwise $C^0$ Gram tolerance. If $(1-\epsilon)g\preceq G_X\preceq(1+\epsilon)g$, both relative eigenvalues lie in that interval and $|dA_X/dA_g-1|\le\epsilon$. For any measured physical scalar $W$, $|\int W\,dA_g-\int W\,dA_X|\le\epsilon\int|W|\,dA_g$. This applies to $N\cdot e$, $H_X N\cdot e$, and $K_X f(N\cdot e)$, using the *physical* mean and Gaussian curvatures of the fixed surface. All their numerators and denominators are integrals against the candidate circumference $C$; the latter two use physical curvatures, with no differentiation of the candidate metric. A rigorously integrated ratio would bound the ordinary $C^0$ metric error for this registered physical surface and candidate. The distinct $-C''$ equations above apply to exact matching.


## Horizontal material coordinates for northern Gauss supports

The strict southern boundary-normal interval allows deformations supported on any compact subset of $n\cdot e>\delta>0$. This gives a concrete $C^2$ material parameterization even when differentiating the original Gauss map twice would require a missing third world derivative. Take $h\in C^4(S^2)$ supported in this open hemisphere, $U=h n+\nabla_{S^2}h$, and $B=\nabla^2_{S^2}h+hI$ on the tangent plane. Write $S=-dN$ in physical tangent coordinates. The usual support deformation $Y_t(q)=X(q)+tU(N(q))$ satisfies $dY_t=(I-tBS)dX$ and has the same normal at $q$. Assume $\|tBS\|<1$ throughout the path under consideration. This is a local immersion and frame statement. The two-sided global tube and the diameter still require their own estimates for the new world. An earlier implementation prices Gauss support functions and normal radii on a different closed torus. [Previous support source](../scripts/r940_repair_both_true_principal_radii_by_anisotropic_gauss_supports_that_fix_every_certified_terminal_material_point.py)

Let $\pi$ be projection onto $e^\perp$. For each material label $p$ continue the solution of $\pi Y_t(q)=\pi X(p)$ from $q=p$ at $t=0$. Wherever the support can act, $N(q)\cdot e>\delta$ and $d(\pi Y_t)$ is invertible. The inverse function theorem in $(q,t)$ determines the branch locally even if different sheets have the same horizontal projection. Continuation has no endpoint in the compact active set unless the differential degenerates. More explicitly, on that set the inverse differentials have a uniform norm bound in a smooth background metric, so the continuation has uniformly bounded speed and a unique limit at each finite time. Near the boundary of the enlarged open set $N\cdot e>\delta$ the support vanishes and $q=p$ continues uniquely. Reversing the continuation from any final label shows that this material change is a bijective $C^1$ diffeomorphism. The complete circle and an open collar are fixed.

The resulting material position has the form $\widehat X_t(p)=X(p)+b_t(p)e$. Locally the image is a $C^2$ graph over $e^\perp$: its unit normal is $C^1$ in these graph variables, and its height gradient is the horizontal part of $-N/(N\cdot e)$. The resulting $\widehat X_t$ is $C^2$ in the original material variables. All six jets can be obtained from the original two jets. With $n=N(q)$ and $S_t=S(I-tBS)^{-1}$, they follow from
$$
(b_t)_i=-\frac{n\cdot X_i}{n\cdot e},\qquad
(b_t)_{ij}=\frac{\langle S_t(\widehat X_t)_i,(\widehat X_t)_j\rangle-n\cdot X_{ij}}{n\cdot e}.
$$
The fixed-label time derivative is $\partial_t b_t=h(n)/(n\cdot e)$. These formulas apply on the active hemisphere and the position equals $X$ outside. At the join the support and its needed derivatives vanish. Continuity in time in the $C^2$ topology follows from the displayed second derivative formula, compactness and uniform transversality on the support. The topological Gauss-degree calculation supplies the strict support separation for this actual rim. A nonconstant support function alone does not establish the common metric or the tube for the deformed whole cap.


## A nonzero northern support returns the fifth physical cap

The 32 northern support axes and cuts, and the single solved direction, were stored by run 48412981147, job 148693303865, artifact 16339741669 (2,352 bytes, SHA-256 08e28002f34a58d6e420459bd653e04bbe967234a597166d3a0bf07aa2edfac5). The least supported vertical normal component is above 0.101823. The complete field uses the horizontal graph and its actual C² material lift described above. The annular chart scale in this instance is zero.

The original work-grid rule stopped all four fractions before the independent check. Run 48413940073, job 148696753260, artifact 16340865543 (2,647 bytes, SHA-256 de3b3a2c946f2cc5b8da5b99d81ff39d335e5c792627bb7774f71b2ec58be100), recovered all four missing independent spectra from that very direction without recomputing it. Full scale reduced both the independent log peak and RMS, but the extra material at $(s,\theta)=(0.5650684931506849,6.072869480997843)$ had focal ratio 1.00214286177.

Run 48416711231, job 148706688967 (artifact 16341733654, 970 bytes, SHA-256 7269e13a8aedd87d4cb65094fc273fe57c7767f305734eb579d97001be83fe75) recovered the partial fractions at that actual omitted site. In order $0,1/8,1/4,1/2,1$, the ratios were 0.99590430, 0.99667903, 0.99745521, 0.99901191, 1.00214286. At half scale the complete extra focal check reached 0.99951330; the four sampled ordinary/opposing ball ratios were 0.99446655, 0.99446655, 0.99575673, 0.99575673 on 24,552 world sites. The sampled centered diameter was 10.09626486. The independent 103 by 167 log peak was 0.14656726483 instead of the same parent's 0.14656942381, and RMS was 0.08380330051 instead of 0.08381205201.

This fifth physical cap is defined by exactly one half of the archived `attempted_ray` on the fourth physical cap, with the same archive's axes and cuts. It improves the independent measure and passes the stated finite geometric checks. Its all-material tube and one-ppm common metric remain open. The distinct continuation that placed 32 localized world directions on its fourth parent has a different coefficient state.
