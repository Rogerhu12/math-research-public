# Affine world deformations of an entire registered torus

Fix a known regular world movie $F_t$ and use the same material registration. For a positive $3\times3$ matrix $P_t$, define $Y_t=P_t^{1/2}F_t$ with $P_0=I$. Write the two material tangent vectors of $F_t$ as rows of $T_t(p)$. The full induced metric on the transformed surface is $T_t P_t T_t^\top$. A possible target $H_p$ and a candidate $\epsilon\in[0,1)$ therefore satisfy the two **affine** matrix inequalities
$$
 (1-\epsilon)H_p\preceq T_tP_t T_t^\top\preceq(1+\epsilon)H_p .
$$
Each inequality is an ordinary three-dimensional Lorentz cone in the three independent entries of its symmetric $2\times2$ slack. The tangent may be whitened by congruence using any fixed positive spatial metric. A single shape tensor $P_t$ acts on every material point of that phase. Every candidate $H_p$ acts on every phase at the same material point.

## Thickness throughout time

For a regular closed $C^2$ parent with reach $r$, its ordinary two-point characterization is $ |d|^2\ge 2r\,|n\cdot d|$ at every pair, including its local limits. Under $Y=P^{1/2}F$ this becomes
$$
 d^\top P d\ \ge\ 2 r'\,|n\cdot d|\,(n^\top P^{-1}n)^{-1/2}.
$$
In particular the true reach of $Y$ is at least $ \lambda_{\min}(P)r/\sqrt{\lambda_{\max}(P)}$. The program enforces the two affine matrix inequalities
$$
 (1+u_j)I\preceq P_j\preceq(1+2u_j)I
$$
at each time knot. They imply $u_j\ge0$. The squared inequality $(1+u_j)^2\ge1+2u_j$ proves that the affine map preserves every previously valid lower bound on reach. Between knots use the same two nonnegative degree-five interpolation weights for $P_t$ and $u_t$. Both matrix inequalities persist on every full interval. Every stored matrix and scalar certificate can be interpreted as dyadic rationals, and the seven principal minors of each of the two matrix differences are checked using integer arithmetic. The entire time family has a continuous positive matrix square root. As $P_0=I$, its true initial diameter is unchanged. The conclusion is relative to the true reach of the selected parent.

For possible less restrictive geometry constraints, the rightmost factor in the two-point inequality equals $\min_{z\cdot n=1}\sqrt{z^\top Pz}$. The minimum is attained at $z=P^{-1}n/(n^\top P^{-1}n)$. At a parent $P_*$, keep this $z_*$ fixed and use the affine tangent upper bound to the square root at $z_*^\top P_*z_*$. This gives a sufficient affine constraint with exact contact at $P_*$ for that pair. The full-interval test in the present run uses the uniform matrix inequalities above.

## An affine constraint for all orthogonal alignments

Choose a finite set of marked material points and nonnegative weights of total mass one. Let $A,B$ be the weighted-centered initial and terminal point arrays, $C=\sum_iw_i A_iB_i^\top$, $S_B=\sum_iw_i B_iB_i^\top$, and $U_A=\sum_iw_i|A_i|^2$. The square of the best weighted alignment over all orthogonal motions and all translations is
$$
 m(P)=U_A+\operatorname{tr}(PS_B)-2\operatorname{tr}\sqrt{CPC^\top}.
$$
This also handles reflected alignments. Its square root bounds the material supremum from below. For every $S\succ0$, the square of the Frobenius norm of $S^{1/2}-S^{-1/2}(CPC^\top)^{1/2}$ gives
$$
 m(P)\ \ge\ U_A+\operatorname{tr}(P S_B)-\operatorname{tr}S
                -\operatorname{tr}(S^{-1} C P C^\top).
$$
This affine lower bound remains valid for singular $C$. The code selects a positive regularized square root of $CC^\top$ once, imposes the affine lower bound, and independently evaluates the actual final alignment. It does not keep any marked world positions fixed.

## Numerical scope

The finite problem uses thirteen physical matrix knots, free metric entries at exchanged material fibers, and an additive normalized slack for a proposed $\epsilon$. After the solve, the whole material sample is repriced with an independently computed positive metric center at each point. The final target is one globally analytic Fourier log-Cholesky field reconstructed from the physical finite-time centers on a separate regular grid. The true transformed positions and their six jets are available at arbitrary phases. A further shifted grid measures the full relative spectrum for that one fixed target, actual focal and rolling diagnostics, both endpoint diameters and the same terminal material witnesses. The inequalities checked only at sampled material points or sampled phases are numerical diagnostics. The exact dyadic matrix check has a separate whole-time conclusion about the affine transport of reach.

## The selected physical parent and the geometry gate

Both predecessor runs have returned. The [fourteen-step shape](R940-the-actual-eleventh-torus-advances-in-physical-conformal-and-material-shear-directions-with-a-free-terminal-marked-witness.md) has a finer-grid focal deficit of .00008664219. The [scalar calibration of its eleven-step ancestor](R940-optimal-phase-similarities-and-a-single-spatial-scale-of-a-torus-metric-are-controlled-by-directed-cycles.md) selected unit physical scale at every time. The new job reads the fourteen-step coefficients, checks all six derivatives against the saved analytic-material rows, and restores its eleven-step ancestor from the verified source bank. It considers an initial-time correction along the actual difference of these two physical fields and a separate positive temporal similarity. Both use specified monotone quintic transitions with fixed duration. The selected correction is evaluated at the original bad sample, at independently refined focus locations, at refined initial diameter witnesses, and on a second shifted material grid. This is a finite numerical repair test. The job advances the full metric constraints only when it finds positive physical clearance and the same eight-point material witness still exceeds .3 times the new initial diameter.

The two zero-frequency material directions absent from the preceding Fourier increment are also released. A time-dependent material-origin translation $p\mapsto p+d(t)$ is a diffeomorphism of the complete parameter torus and leaves every world image fixed. The search checks the actual endpoint witnesses again after each translation. The subsequent affine world solve uses that single registered shape and its complete material derivatives. Any invertible global affine map factors into a translation, an orthogonal map and a positive square root $P^{1/2}$. The first two factors leave these intrinsic, reach and quotient-displacement tests invariant.

## Total area limits a nonshrinking correction

Write $A_t$ for the area of the original physical phase. The two eigenvalues of the tangent-plane restriction of $P_t$ lie in $[1+u_t,1+2u_t]$. Consequently
$$
 (1+u_t)A_t\le A'_t\le(1+2u_t)A_t .
$$
On a two-dimensional material surface, a common relative error $\epsilon$ implies $(1-\epsilon)A_H\le A'_t\le(1+\epsilon)A_H$, where $A_H$ denotes the area of the one fixed target. With $P_0=I$ put $\lambda=(1+\epsilon)/(1-\epsilon)$. In particular
$$
 0\le u_t\le\lambda A_0/A_t-1 .
$$
For prescribed $u_t$ with $u_0=0$, the exact **area-only** feasibility test is the nonempty intersection, over all phases, of the intervals $[(1+u_t)A_t/(1+\epsilon),(1+2u_t)A_t/(1-\epsilon)]$. Sufficiency at the level of total area follows by choosing $P_t$ to be a scalar in the indicated interval of permissible eigenvalues. For continuous $A_t,u_t$, clamping a scalar to the endpoints gives continuous choices. This area condition imposes no pointwise Gram identities.

If the original phases have exactly the same area, an exactly common metric in this sufficient nonshrinking cone forces $u_t=0$ and $P_t=I$ at every phase. There is also a quantitative version for fixed material maps. Let $\mu=\sup_t A_0/A_t$. From $(1+u_t)G_t\preceq G'_t\preceq(1+2u_t)G_t$, any corrected $\epsilon$-common metric implies that the original Gram tensors have a common, globally rescaled target with relative error at most
$$
 \frac{\lambda(2\lambda\mu-1)-1}{\lambda(2\lambda\mu-1)+1}.
$$
Indeed $G_t$ lies between $(1-\epsilon)H/(2\lambda\mu-1)$ and $(1+\epsilon)H$; rescale $H$ by the arithmetic midpoint of these two spectral bounds. For $\mu=1$ this upper estimate is $3\epsilon+O(\epsilon^2)$. It pertains to the same material registration in both comparisons. A physical family known to have equal total area thus needs additional affine directions whenever its intrinsic error substantially exceeds this scale.

## Releasing the initial shape and allowing contraction

For general positive $P_0,P_T$ the orthogonally aligned squared witness is
$$
 m(P_0,P_T)=\operatorname{tr}(P_0 S_A)+\operatorname{tr}(P_T S_B)-
 2\operatorname{tr}\sqrt{P_0^{1/2} C P_T C^\top P_0^{1/2}},
 \qquad S_A=\sum_i w_i A_iA_i^\top .
$$
For each $S\succ0$ one obtains the simultaneous affine lower bound
$$
 m(P_0,P_T)\ \ge\
 \operatorname{tr}[(S_A-S)P_0]+
 \operatorname{tr}[(S_B-C^\top S^{-1}C)P_T].
$$
Apply the root-trace inequality above to $X=P_0^{1/2}C P_T C^\top P_0^{1/2}$ with trial matrix $P_0^{1/2}S P_0^{1/2}$. This handles rank-deficient $C$. Fix a diameter scale $\bar D$ and require each initial chord $d$ to satisfy $d^\top P_0 d\le\bar D^2$; this remains affine. Radius $r=.1\bar D$ can then be used for all phases without unnecessarily restricting their diameters.

The normal of the affine surface is $P^{-1/2}n/|P^{-1/2}n|$. Its second-form entries are $s(P,n)II_{ij}$, where $s(P,n)=(n^\top P^{-1}n)^{-1/2}$. Use the affine upper support $\ell(P)$ to $s(P,n)$ from the two-point formula above. The two matrix constraints
$$
  TPT^\top\pm r\,\ell(P)II\succeq0
$$
imply both true focal inequalities even for an indefinite $II$. The true matrices are convex combinations of $TPT^\top$ and the corresponding constrained matrices with coefficient $s(P,n)/\ell(P)$. These affine focal and two-foot conditions can admit tangent contractions and a changed initial shape. Sampled constraints in this larger family still require an independent continuous geometry check. The running nonshrinking experiment and this larger admissible direction set are distinct.

### Directional opposite-ball separation with contraction allowed

Let the current centers of two tested opposite balls differ by $d+\sigma r(n_i+n_j)$, where $d=x_j-x_i$, both normals have unit length, and $\sigma$ is $+1$ or $-1$. Choose $z$ to be that nonzero vector normalized. Write $P=A^TA$ with $A$ invertible and $s_i=(n_i^TP^{-1}n_i)^{-1/2}$. The deformed center difference, projected onto the unit vector $Az/|Az|$, has numerator

$$
 z^TPd+\sigma r\sum_{a=i,j}(z\cdot n_a)s_a .
$$

Thus a sufficient condition for true separation is a lower bound on this numerator by $2r\sqrt{z^TPz}$. To construct convex constraints about the actual parent $P=I$, write $c_a=\sigma r(z\cdot n_a)$. If $c_a>0$, introduce one scalar $y_a$ with $\begin{psmallmatrix}P&y_an_a\\ y_an_a^T&1\end{psmallmatrix}\succeq0$. Its Schur complement gives $|y_a|\le s_a$, so $c_ay_a$ is a lower bound. The same scalar can be shared by every contact at this station and phase. If $c_a<0$, use the lower bound $c_a[1+n_a^T(P-I)n_a/2]$, from concavity of $s_a$. Replace the right side by its affine upper bound $2r[1+z^T(P-I)z/2]$. The resulting single affine row and at most two shared positive-semidefinite constraints contain a feasible choice at the parent whenever the actual pair is separated. The affine row measures a numerator. Dividing it by the actual positive $|Az|$ gives a lower bound for the signed distance margin. This normalized bound equals the actual margin and its first derivative at the parent when the positive auxiliaries follow $s_a$. The unnormalized row has the same first derivative at an active contact where the parent margin vanishes. Direction differentiation adds no derivative at a nonzero vector aligned with its supporting unit normal. As an independent implementation check, 5,000 deterministic 3D deformations gave a minimum actual margin minus normalized lower bound of 0.00004553, parent error below $1.8\times10^{-15}$, and centered directional disagreement below $6.7\times10^{-10}$. The convex sign inequality itself uses the unnormalized row.

The program excludes self feet and short sampled secants from this finite directional exchange. Imposing a fixed support direction at identical feet could constrain a true equality artificially. Remote checked pairs give individual sufficient conditions. Certification of the entire surface still requires a near-diagonal argument and all untested remote feet over all times. The same contraction-enabled source assembles the two focal pencils, ordinary-ball rows, actual initial diameter, all-time common tensor rows, and the lower bound with two free endpoint affinities. It is not the nonshrinking stage of run 48061962448.

Implementation `scripts/r940_build_directional_focal_chord_initial_diameter_and_two_moving_endpoint_constraints_for_affine_surface_deformations.py`.

## Returned physical repair and all five nonshrinking affine exchanges

The physical source is the actual fourteenth torus from run 48054893824. Refining an initial diameter chord in its four material coordinates gave length 9.48742476165. A separate time-and-material optimization found a curvature radius of 0.94845591965 at $(t,u,v)=(0.09408206539,0.87362704575,0.33542666355)$. These two tested features already miss the radius requirement by 0.00028655651. The earlier 95-phase grid saw a smaller deficit.

The repair interpolated 22 percent toward the preceding physical field at the initial time. This interpolation vanishes at time 0.076375. A time-dependent similarity grows from one to 1.000276494527 by time 0.0205625. Both transitions use the specified quintic clock. The actual repaired field passed two independent spatial grids, the two time-and-material local optimizations, the initial-diameter probes, ordinary rolling-ball searches and opposite-ball searches with minimum measured surplus **0.00005215220**. These optimizations are finite numerical tests. All-time interval reach remains open on this actual field. The following material-origin movement changes registration and preserves each image exactly. Its thirteen control translations have maximum absolute coordinate 0.0013125.

On this new registered family all five nonshrinking affine cone solves returned a solution. Their full working-set errors were 0.14156807436 to 0.14156807441, while the identity control achieved 0.14156807342. The retained control is the identity at every time. The unrestricted local common metric on the definitions gave relative error 0.14068551049. Using the single smooth spatial metric on 119 independent phases and a shifted $133\times61$ material grid gave relative peak **0.14980759754**, maximum absolute log eigenvalue 0.16229259928 and RMS log 0.05742491497. The worst relative error was at time zero and material $(0.70145112782,0.38483606557)$. The freshly weighted full-$O(3)$ mark calculation gave 2.90683716462. The direct 93-phase geometry check gave sampled initial and terminal diameters 9.48542511344 and 12.04528594834, focal radius 0.94876462738 and rolling radii 1.14389755506, 0.94919283319, 0.94917251387. The smaller 0.00005215220 margin above includes the separate refined tests and has precedence over the coarser margin.

Native **48061962448**, job **147462076113**, used 2709.28 scientific seconds. Artifact **16171418886**, 20,734,568 bytes, SHA-256 `3790a879c0e3b09b34a2076352260bd7cfebdb341153dfd6649a2f6a04b89ef3`, contains the true 48 tables, repair parameters, all thirteen material origins, affine controls, smooth spatial metric, selected mark labels and their weights, plus both physical ledgers. This physical repair is the input to the [contracting, nonprojective and registered continuation](R940-principal-angles-between-two-affine-tangent-metric-response-spaces-bound-the-error-for-every-pair-of-world-affinities-and-every-common-metric.md).
