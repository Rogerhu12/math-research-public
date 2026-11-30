# R1217. The static whole-metric equation for the ellipse sphere, its actual angular spread and transfer of a fitted field's normal tube through every phase

R1216 fixes the material sphere, circular disk interfaces, ellipse waist and analytic comparison movie. Its ordinary geometric source is scripts/resume_20261130/r1216_ellipse_static_seed.py, 8717 bytes, Git object a2d9fd14c214f06c2617239ba650ed54840f8641. The initial metric and the embedding of each free annulus are design variables. The direction in which the starting field most clearly needs a physical correction can be located without any optimization: at two points of the same planar material level, even the best angular-invariant target has more than $.996$ relative error on that static field. An exact static solution would produce all times at once. The statement distinguishes this reduction from existence of the static solution.

## 1. The same closed sphere at every phase

Keep the notation of R1216 and let $P(q,w)$ be its actual analytic upper-annular field plus a static three-component Cartesian displacement. The numerical space uses trigonometric polynomials in the full material angle $q$ of period $2\pi$ and cubic B-splines in $w$, multiplied by $64x^3(1-x)^3$, where $x=(w-.05)/(w_c-.05)$ and $w_c=H+l+.05$. Extend the displacement by zero outside the indicated open interval. Both its radial derivatives through order two vanish at both ends. The angular and mixed boundary traces through order two vanish there as well. The displaced annular image has $C^{2,1}$ local charts wherever it is immersed, because the cubic basis has simple internal knots and all the joined coefficients have locally Lipschitz second derivatives. This regularity of the correction does not remove the original punctate defects of the upper disk graph.

The upper annulus at phase $t$ is $P(q+\tau,w)$, $\tau=\pi t/2$; the lower annulus is its reflection in the horizontal waist plane. The waist is shared via its true signed longitudinal coordinate. The upper and lower caps are each given by the original Cartesian disk embedding followed by the ambient rotation $R_\tau$. Both annuli still have an exactly circular open plane neighborhood on the cap side of $w_c$, of radius at most $.45$. At the actual radius-$.15$ cap interfaces, in the common Cartesian flattening coordinates, the values and both orders of material derivatives agree. At the waist the open, unperturbed vertical ellipse cylinder gives the same agreement. Strong $C^2$ continuity in phase follows from joint continuity of the second derivatives on the compact charts. This applies to each fixed word. It does not require periodicity of the deformation time: it is the material angle that is periodic.

Denote the first form of the unshifted static upper annulus by $I_P(q,w)$. Express both halves in their respective nonnegative $w$ coordinates; pull the corresponding tensor back in signed coordinates at their common waist. The intended annular metric is one SPD tensor $g(w)$ with no $q$ dependence. On each disk use the actual initial metric of that disk in its Cartesian material coordinates. On the immutable waist and collar the target must agree with their actual first forms. These prescriptions fit in the common charts. For every $t$, the caps have exactly their prescribed metric by their own true rigid rotations. Reflection changes no annular scalar products. Therefore the entire relative error, including both caps, every angular seam, and all phases, is exactly
$$\max_{0\le w\le W,\ q\in\mathbb R/2\pi\mathbb Z}
\left\|g(w)^{-1/2}\,[I_P(q,w)-g(w)]\,g(w)^{-1/2}\right\|_{\rm op}.\tag{1}$$
At a fixed phase translation by $\tau$ is a bijection of the entire angle circle with derivative 1. Thus (1) is an identity of continuum suprema, even before taking the supremum over time. A finite angular grid at that phase and a translated finite material grid need not consist of the same points.

For exact isometry of a fixed physical word, the condition is precisely the vanishing of every nonconstant angular mode of all three components of $I_P$ and agreement of their constant part with $g$. If it exists, this *exact* angular-invariant metric is uniquely determined by the field. At a positive error tolerance several SPD choices may work. A miss with one target does not imply all possibilities miss.

## 2. A true two-station lower bound even if all three metric functions are free

For any fixed $w$, two stationary labels $q_1,q_2$, and the same material tangent vector $v$, write $j_i=I_P(q_i,w)[v,v]$. Suppose $j_1+j_2>0$. An angular-independent candidate would have to put $j_1$ and $j_2$ simultaneously between $(1-\epsilon)g[v,v]$ and $(1+\epsilon)g[v,v]$. Hence
$$\epsilon\ge\frac{|j_1-j_2|}{j_1+j_2}.\tag{2}$$
When $I_1+I_2$ is positive definite the best such lower bound over $v$ is the Euclidean operator norm of $(I_1+I_2)^{-1/2}(I_1-I_2)(I_1+I_2)^{-1/2}$. This uses tangent *labels*, not a best ambient alignment of the two positions.

For the actual zero correction set $w=H+l+.025$ in the planar support return. On $q=0,\pi/2$ the true starting normal angle $U$ equals $q$, so its longitudinal variation under the interpolation clock is zero. At both stations $h'=0$. The height is constant. R1216 gives the true speed
$$|F_w|=1+37.5(h-a_*-.5),\qquad .48\le a_*\le .482.$$
At $q=0$ this is at least $39.175$. At $q=\pi/2$ it is at most $1.750$. Taking $v=\partial_w$ in (2) gives
$$\epsilon\ \ge\
\frac{39.175^2-1.750^2}{39.175^2+1.750^2}>.996.$$
These are genuine physical derivatives on an open material plane. The defect is caused by how the outer noncircular and inner circular material levels cross that plane. Choosing three new metric functions while keeping precisely this field cannot remedy it. The new design allows all three Cartesian components to change throughout the open return.

There is also a direction-independent way to inspect the nonconstant angular part of an arbitrary physical word. Let $\bar I(w)$ be the angular mean of $I_P(q,w)$. If (1) is at most $\epsilon<1$ for some target $g$, then $(1-\epsilon)g\le\bar I\le(1+\epsilon)g$, whence the error relative to $\bar I$ is at most $2\epsilon/(1-\epsilon)$ everywhere. Conversely any verified small error relative to a positive smooth $\bar I$ gives an explicit target, independent of time. Here this observation diagnoses an unfrozen design only. Recomputing the mean on successively refined fields and silently using it in place of an already frozen target does not test convergence to that target.

## 3. Physical derivative, its transpose and the route integral

The static design source scripts/resume_20261130/r1216_static_gram_model.py (18141 bytes, Git 2a84cd8e5614bb7ba03f99e8d9d6c2f088fc1c09) uses $(q,w)$ order and a triangular metric parametrization. Put
$$s_g=\sqrt{G_{\rm base}}e^\alpha,\qquad s_e=\sqrt{E_{\rm base}}e^\gamma,\qquad b=\sqrt{E_{\rm base}}\,\beta,\qquad
g=\begin{pmatrix}s_g^2&s_g b\\s_g b&b^2+s_e^2\end{pmatrix}.$$
Here $\beta,\gamma$ use the clamped, enveloped radial basis $M$. The angular column $\alpha$ uses $M_\alpha$, multiplying only its last basis function by $(w_c-w)/(w_c-.05)$ in the active interval. Thus $\alpha=O((w_c-w)^4)$ for all design choices at the round plane collar. R1218 gives the reason in terms of the actual Gauss map of a $C^2$ continuation. Positive finite $s_g,s_e$ give an SPD tensor without independent component clipping. With $U=P_q/s_g$, $V=(P_w-bU)/s_e$, its physical relative symmetric matrix in an orthonormal frame has entries
$$a=U\cdot U-1,\quad d=U\cdot V,\quad c=V\cdot V-1.$$
This triangular frame is related by an orthogonal change to symmetric whitening, so the operator norm in (1) is $\max_\pm|(a+c)/2\pm\sqrt{(a-c)^2/4+d^2}|$. The optimizer uses the three residual components $(a,\sqrt2 d,c)$; their Euclidean norm is the Frobenius norm. The full field report measures the operator norm separately.

For simultaneous variations of $P$ and all three metric parameters the differential is
$$
\delta U=\delta P_q/s_g-U\,\delta\alpha,\qquad
\delta V=(\delta P_w-b\,\delta P_q/s_g)/s_e
 +(b/s_e)U\,\delta\alpha-(\sqrt{E_{\rm base}}/s_e)U\,\delta\beta-V\,\delta\gamma .
$$
Then the residual variation is $(2U\cdot\delta U,\sqrt2(V\cdot\delta U+U\cdot\delta V),2V\cdot\delta V)$. For a dual triple $z$ including the same angular/radial weights, set $A=2z_1U+\sqrt2 z_2V$, $B=\sqrt2 z_2U+2z_3V$. The two physical derivative duals are $(A-(b/s_e)B)/s_g$ and $B/s_e$. The three parameter duals are $-A\cdot U+(b/s_e)B\cdot U$, $-(\sqrt{E_{\rm base}}/s_e)B\cdot U$ and $-B\cdot V$. Acting on these with the true transposes of the derivative or radial bases gives the coefficient adjoint. In particular the three metric columns use $(M_\alpha,M,M)$ in the forward variation and their own transposes in the adjoint. In the per-site three-by-three metric normal block, the $(i,j)$ entry sums the products of the two corresponding radial basis values against the weighted scalar-product response. The angular row and column use the altered endpoint factor, without modifying the separate $\gamma$ path derivative. A coefficient at one site has a $3\times3$ Cartesian normal block using both of its actual derivative columns, including their cross terms. For a Cholesky factor $C$ of the damped block, right-precondition by $C^{-T}$; the dual uses $C^{-1}$. The physical linear damping on $\delta P$ and design coefficients is not replaced by damping on a preconditioned coordinate. Angular weights are held fixed during an individual trial comparison.

R1216's lower-disk path integral is $P_{\rm route}=\int s_e\,dw+r_c$ with the integration range ending at the actual radius $r_c$. Its derivative is $\int s_e\,\delta\gamma\,dw$. It is the Schur complement of this same physical target which determines this length. The positive-part route residual acts with the negative of the derivative on its active side. Quadrature on all physical knot spans gives a finite, separately identifiable measurement. Starting the route at the protected $w=.05$ requires $P_{\rm route}>2.2783$ at relative tolerance $10^{-6}$ with reach at least $.4$. The design goal is $2.34$. A scalar prefreeze increase of the $\gamma$ coefficients can increase the route length, with endpoints unchanged. This is part of the design, and does not prove existence of a surface realizing the new target.

A lawful refinement freezes the full coefficient vector of the metric exactly once after the design stages, including this last recorded scalar choice. A spatial prolongation may initialize a higher-order physical basis by projection, and a later physical refit may change its word, but the target used in all these evaluations must be the same frozen tensor. The model explicitly rejects a design step on a frozen target, rejects nonfinite freeze values, and marks a nonfinite sampled operator-norm field as invalid. A resumed worker records its true starting iteration and next physical damping and computes only the remaining suffix of the same stage; a suffix record alone does not account for any missing earlier iterations. A frozen-stage cost, a training norm, an independent doubled-grid maximum, and convergence of the continuous quantity (1) are different statements.

## 4. Material motion and shape motion on an actual fitted field

For every spatial word, the two protected waist labels used by R1216 still change their mutual distance from $4$ to $2$. Thus $\delta_{\rm mat}\ge1$ before any normalization. A bound on the initial diameter of this actual word is needed to convert it to a fraction of the diameter. For example, let $d_{ij}\in\mathbb R^3$ be its Cartesian vector coefficient at Fourier feature $i$ and radial basis site $j$. The partition of unity, the bound 1 on the radial envelope, and the bound 1 on each trigonometric basis function give
$$
C_0=\sum_i \max_j |d_{ij}|,\qquad D_0(P)\le 4.24+2C_0,\qquad
\delta_{\rm mat}/D_0(P)\ge (4.24+2C_0)^{-1}.
$$
This sufficient bound is sometimes weaker than a direct diameter enclosure for this field. The real coefficient inequality is exact. Numerical evaluation of it with ordinary floating-point arithmetic is not a directed enclosure.

Suppose the actual fitted phase-zero and terminal surfaces are embeddings. The four distinct nonsmooth upper-disk markers of R1216 are still the only points of their respective second-fundamental-form Hölder exponents, as all annular correction charts have $C^{2,1}$ regularity. Their four noncoplanar positions still force the only possible ambient congruence between these two phases to be $R_{\pi/2}$. A global assumption that the rest of the fitted annulus never visits $z=0$ is unnecessary. If it were a congruence, the final embedded surface would contain both the original full open vertical ellipse-cylinder band and the band obtained by rotating it through $\pi/2$. Their waist curves satisfy $x^2/4+y^2=1$ and $x^2+y^2/4=1$. At their four intersection points $x^2=y^2=4/5$ the horizontal normals $(x/4,y)$ and $(x,y/4)$ are not parallel. Both bands therefore could not belong to a common embedded regular surface. The bounded-translation compactness argument from R1216 now gives $\delta_E>0$, allowing every reflection in the minimization.

## 5. From the same fitted, unmarked static body to the complete marked movie

For a conditional continuous all-phase estimate, leave the *same fitted annulus* and the entire lower disk in place and temporarily fill its upper disk by its unmarked plane at height $Z$. Denote this closed $C^2$ surface by $\Sigma_*$. Assume an actual two-sided bound $\operatorname{reach}(\Sigma_*)\ge r_*>.165$ and that it is embedded. These are hypotheses about the new fitted field. A bound for the unchanged ellipse seed does not discharge them.

The plane disk through spatial radius $.45$ is protected, including the annular plane part. The graph modification on it has support in radius $.12$, and R1216 gives
$$h_0=.00000722>\|h_m\|_\infty,\qquad
\eta=.00048>\|\nabla h_m\|_\infty,\qquad K_h=.046>\|D^2h_m\|_\infty.$$
The same constants hold after every in-plane rotation of the graph. A supported point $x=(p,Z)$ with $|p|\le .12$ has distance at least $d_0=.33$ from any point $y$ of $\Sigma_*$ outside this protected plane disk. In fact if $|y-x|<.33$ then $|p_y|<.45$. There is a protected plane point $x'=(p_y,Z)$ with normal $e_z$. The original two-sided normal inequality applied to the vertical chord $y-x'$ gives either $y=x'$ or $|y_z-Z|\ge2r_*>.33$, a contradiction. It follows that the perturbed disk cannot collide with any other point, and its own single-valued graph remains an embedding. The static annular image is identical at all phases, so this constructs exactly the required images.

Consider every ordered chord in the modified surface. If both arguments belong to the full protected disk, convexity of its plane domain and Taylor's formula give
$$
|\tilde\nu_x\cdot(\tilde y-\tilde x)|\le (K_h/2)|p_y-p_x|^2
 \le (K_h/2)|\tilde y-\tilde x|^2.
$$
If neither argument is affected, use the old bound $1/(2r_*)$. The remaining chords have one argument in the supported graph and the other outside the protected disk, hence old length $d\ge d_0$. Their new length is at least $d-h_0$. The unit normal changes at the graph endpoint by at most $\eta$: indeed the distance from $e_z$ to $(-v,1)/\sqrt{1+|v|^2}$ is at most $|v|$. At an unchanged endpoint it does not change. Consequently the absolute normal numerator for either order is at most $d^2/(2r_*)+\eta d+h_0$. The equal-squared-distance argument used in R1216 therefore gives, for the entire orbit,
$$
\inf_t\operatorname{reach}(F_t(M))\ \ge\
\min\left(r_*,\,1/K_h,\,
 \frac{(1-h_0/d_0)^2}{1/r_*+2\eta/d_0+2h_0/d_0^2}\right).\tag{3}
$$
For example, a certified $.46$ bound for this fitted unmarked body gives a bound exceeding $.459$ on every marked phase. One may combine (3) with a certified initial diameter for this same word, or with $\operatorname{diam}\Sigma_*+2h_0$. The moving marker has not been removed from the shape-displacement calculation. This is a proof about every signed normal chord and all phases subject to the stated static assumptions, not an inference from finitely many normals on mesh vertices.

## 6. What the finite observations measure

In the static geometry reporter, sampling the stationary image of each whole annulus and then sampling the separately rotated caps tests the images at the requested phases. The material meshes instead evaluate the actual $q+\tau$ on both halves and rotate the Cartesian cap material, thus preserving material addresses. The lower image and its normals are the reflected ones (the signed material orientation reverses across the waist). The waist vertices occur once. Each cap triangulation reuses the annular boundary index ring and has its own unique Cartesian center, with opposite face orientation on the bottom. An abstract connected, oriented mesh of Euler characteristic 2 and correct edge incidence does not by itself establish that its triangles do not cross in space. A direct triangle-contact observation, if made, concerns that finite PL realization. In the ordered-vertex normal quotient the relevant quantity is $|p_j-p_i|^2/(2|\nu_i\cdot(p_j-p_i)|)$ with $i\ne j$, in both argument orders, together with focal radii from the same physical six-jets. These finite queries do not by themselves supply the static hypothesis of (3).

The full original computation has separate jointly varying design stages, a recorded freeze, subsequent spatial stages with that same target and independent fixed-target physical refits, plus full phase records and actual mesh identities. This paper establishes the static reduction, the necessary physical movement of the zero word, conditional visibility on an embedded fitted word, and the all-phase geometric transfer. The existence of a word or convergent fixed-target sequence achieving one part per million with the required actual embedding, reach and normalized motion remains open here.
