# Physical time scales and interpolation of spatial forms on the rolling quintic tori

## Changing the volume of the accepted ellipsoid movie inside one time interval

Use the integral coefficient array at accepted index zero of the [ellipsoid and material chart movie](R940-two-independently-shaped-physical-tori-keep-all-435-rolling-intervals-while-lowering-the-sampled-strain-on-one-conformal-metric.md). It has 19 spatial matrix knots and 436 physical surface knots. Write the selected charted world before multiplication by the positive matrix square root as $X_t$. On a matrix edge write $s\in[0,1]$ for its local time, $P(s)=(1-s)P_0+sP_1$, and $Y_s=P(s)^{1/2}X_t$. The saved material chart, the original 435-edge world clock and the fixed comparison metric all enter at their original argument $t$.

For any $r>0$ replace the matrix by $Q_r(s)=P(\theta_r(s))$, where $\theta_r(s)=rs/(1-s+rs)$. Neighboring edges may select their positive numbers independently. Every edge still takes values in the same convex set of matrices $I+\sum b_j(I+a_j a_j^T/|a_j|^2)$ with $b_j\ge0$. In particular, with $b=\sum b_j$, its smallest and largest eigenvalues satisfy $\lambda_{\min}\ge1+b$ and $\lambda_{\max}\le1+2b$. The affine image of a surface of reach $R$ therefore has reach at least $R\lambda_{\min}/\sqrt{\lambda_{\max}}\ge R$. This proves the rolling bound on each complete original time interval. The chart is the same positive degree-one chart, with Lipschitz constant of its displacement at most $10066320/268435456$. Both endpoint images, the initial diameter and the two original signed motion witnesses are the same for every choice of the 18 weights.

There is a literal volume change for this physical array. Its first nonzero spatial coefficient occurs at an interior knot. Its predecessor matrix is $I$ and the new knot matrix is $I+B$, where $B\succeq2^{-28}I$ by integrality and the definition of these nine forms. Use $r=2$ on this edge and $r=1$ elsewhere. At its midpoint the two physical matrices are $I+B/2$ and $I+2B/3$. The ratio of the two enclosed Euclidean volumes at this same marked time is at least
\[
\left(\frac{1+2h/3}{1+h/2}\right)^{3/2}>1+\frac{1}{4\,2^{28}+2},\qquad h=2^{-28}.
\]
The first world is the saved candidate and the second is a different complete family with the original endpoint evidence. The full strain of the second family against the prescribed static tensor remains to be priced.

## Sharp relative Gram distortion on an entire physical edge

At fixed $t$, every ambient nonzero vector $v$ lies in some tangent plane of $X_t$. Choose a support plane whose normal is perpendicular to $v$. As the material direction and material position vary, the extrema of the new squared length divided by the old squared length are therefore exactly the extreme generalized eigenvalues of $(Q_r(s),P(s))$. This uses closedness and immersion. It applies when the underlying charted surface changes at the same time.

Let $\lambda$ range over the generalized eigenvalues of $(P_1,P_0)$. After congruence by $P_0^{-1/2}$, both compared matrices are scalar functions of the same positive symmetric matrix. With $x=s/(1-s)$ their ratio on its $\lambda$-eigenspace is
\[
\frac{(1+x)(1+r\lambda x)}{(1+rx)(1+\lambda x)}.
\]
Its difference from one is $(r-1)(\lambda-1)x/[(1+rx)(1+\lambda x)]$. In the nonconstant case its sole interior extremum occurs at $x=(r\lambda)^{-1/2}$ and has value
\[
A(r,\lambda)=\left(\frac{1+\sqrt{r\lambda}}{\sqrt r+\sqrt\lambda}\right)^2.
\]
Consequently the exact minimum and maximum on the complete edge are the minimum and maximum of $1,A(r,\lambda_{\min}),A(r,\lambda_{\max})$. The result gives a two-sided sharp price for changing the physical clock on all materials, even if the old movie's own extrema against a third metric occur elsewhere.

For a fixed comparison tensor $g$ and a test error $e$, put $q_j(s,p,v)=\langle dX_t v,P_j dX_t v\rangle$. Typical upper inequalities on the complete edge are
\[
(1-s)(q_0-(1+e)g(v,v))+rs(q_1-(1+e)g(v,v))\le0.
\]
There is an analogous lower inequality with sign reversed and $1-e$. Each is affine in the single positive $r$, including when its slope vanishes. The exact simultaneous feasible set is their intersection with $r>0$. On any compact positive search interval it is closed and convex. Different edges require no common choice of $r$. The maximum of the separately minimized closed-edge errors gives the minimax error in this entire product family. At fixed $s,p$, the full directions can also be eliminated by the two diagonal entries and determinant of each signed $2\times2$ matrix. Continuous spatial coverage still has to be supplied for an asserted numerical bound.

## Positive scalar schedules on the two late curvature repairs

For either of the [two independently repaired rolling worlds](R940-two-independently-shaped-physical-tori-keep-all-435-rolling-intervals-while-lowering-the-sampled-strain-on-one-conformal-metric.md#completing-the-two-late-focal-intervals-in-two-different-physical-worlds), the time-dependent physical scale has the form $\rho(t)\sqrt{m z(t)}$. The old late correction $\rho$ is piecewise linear, takes value one outside the four late knots and has its actual constant core on knots 430 through 432. The new positive squared scale $z$ is piecewise linear on all 435 original edges, and $m>0$ is a single optional constant. Each relative Gram matrix is multiplied by $m z(t)\rho(t)^2$. The common target stays fixed.

A directed lower extreme $L$ here means an **upper** bound on the smallest Rayleigh quotient, and a directed upper extreme $U$ means a **lower** bound on the largest. If $U>L>0$, the lower bound $(U-L)/(U+L)$ holds after **every** positive constant spatial rescaling of the original physical family. Taking both rays at a single time gives the same lower bound for all positive time-dependent spatial scales. Rays at distinct material sites are allowed at that time. The [whole-spectrum verifier](../scripts/r940_enclose_a_diameter_constrained_physical_torus_clock_and_price_exact_fixed_and_freely_scaled_whole_spectrum_rays.py) retains the directed denominators, the true log factor, the two directions and their times. It checks $m z(0)D_{\rm cap}^2$ against the squared diameter used in the independent fixed-target curvature proof. The sampled spectrum and any fully covered error window are separate outputs. Its inputs are the selected scale array and the original integer physical controls for the same matrix or harmonic repair.

## Allowing the inverse spatial matrix and the true initial diameter to vary together

Let $Q_t$ denote the positive squared spatial matrix. The physical world is $Q_t^{1/2}X_t$. Write $A_t=Q_t^{-1}$, let $R_t$ be an available rolling lower bound for the underlying $X_t$, and let $z=X_0(p)-X_0(q)$ range through all actual initial chords. For this particular candidate its new diameter satisfies $D^2=\sup_z z^TA_0^{-1}z$. The following are convex constraints in the complete initial and later inverse matrices, including the shared unknown positive scalar $s$:
\[
 A_0\succeq szz^T\quad(\text{each initial chord}),\qquad
 a_tI\preceq A_t\preceq h_tI,\qquad
 \begin{pmatrix}(10R_t)^2 a_t&h_t\\h_t&s\end{pmatrix}\succeq0 .
\]
Indeed the first inequality is equivalent to $s z^T A_0^{-1}z\le1$. The last gives $h_t^2\le(10R_t)^2a_t s$. Feasibility is therefore **equivalent to the complete affine transfer estimate**
\[
 R_t\frac{\sqrt{\lambda_{\min}(A_t)}}{\lambda_{\max}(A_t)}
 \ \ge\ D/10\qquad(\text{every }t).
\]
For the reverse implication use $s=D^{-2}$ and the actual extreme eigenvalues at each time. The underlying surface might have additional reach beyond that supplied by affine transfer. On an interval with one certified $R_t$ lower bound, linear interpolation of the inverse matrices, $a$ and $h$ preserves the displayed constraints. Initial and terminal signed material motions still require their own witnesses when their matrices change.

Given a finite outer convex hull $V$ for the initial surface positions, it suffices to check $A_0\succeq szz^T$ on all vertex differences of $V$. The matrix $zz^T$ is Loewner-convex in $z$. Separate Bézier convex hulls for both material cells can be used for a tighter initial diameter price. A single violated chord can be added as a cut in the construction stage. A final assertion about the entire diameter requires an outer bound on the unchecked pairs.

At a material point use the three-by-two tangent matrix $T$ of the underlying actual chart and fixed metric comparison matrices $0<L\preceq U$. The upper bound $T^TA^{-1}T\preceq U$ is exactly $A\succeq T U^{-1}T^T$. For a lower constraint, choose a three-by-two $Z$ with $Z^TT=I$. The condition $Z^TA Z\preceq L^{-1}$ suffices, and **existence** of such a $Z$ is necessary and sufficient for $T^TA^{-1}T\succeq L$. To see this, write $Z=Z_*+D$ with $Z_*=A^{-1}T(T^TA^{-1}T)^{-1}$. Then $D^TT=0$ and
\[
 Z^TA Z=(T^TA^{-1}T)^{-1}+D^T A D.
\]
All possible $Z$ have the form $T(T^TT)^{-1}+n b^T$, with $n$ a unit normal and $b\in\mathbb R^2$. Thus only two local normal components have to be updated to make this bound exact at a trial matrix. For fixed $Z$ the entire lower and upper bounds are affine matrix inequalities. The same formulas hold with $A=N/d$ for a positive scalar denominator by multiplying the two material windows by $d$. For a fixed diameter the affine range $aI\preceq N\preceq hI$ and $h^2\le (10R/D)^2 a d$ preserve the complete affine transfer estimate.

The harmonic interpolation between the two positive endpoint matrices, $Q_H(s)=((1-s)P_0^{-1}+sP_1^{-1})^{-1}$, gives a second explicit whole movie on the saved chart. On the first nonzero matrix edge the midpoint volume is strictly smaller than the arithmetic movie's, the signed endpoint witnesses stay the same, and the rolling bound follows above with $D$ unchanged. At every material and time $Q_H(s)\preceq P(s)$; compare the two by congruence using $P_0$. Across the entire moving edge, the exact smallest ratio of squared lengths is $\min_{\lambda}4\lambda/(1+\lambda)^2$, at $s=1/2$ when $\lambda\ne1$, and the largest ratio is one. These ratios compare the two physical movies to one another.

The [homogeneous spatial fit](../scripts/r940_release_positive_homogeneous_spatial_matrices_and_their_physical_clock_on_the_retained_ellipsoid_torus.py) uses the direct spatial matrix and a positive time denominator. At fixed error $e$, a whitened material direction $y$ contributes the signed affine rows
\[
 \pm y^TCy+[\pm(|y|^2-1)-e]d\le0,\qquad Q=I+C/d.
\]
It retains the endpoint matrices and uses exact integer semidefinite tests on the quantized time knots. Its independent check evaluates both eigenvalues from the literal new matrices. The inverse-matrix diameter formulation above additionally permits the initial physical matrix to move and requires the resulting endpoint witnesses to be repriced.

## Both signed endpoint motions in the same inverse-matrix program

Fix one set of positively weighted corresponding endpoint marks for each motion sign. Normalize its weights to total mass one and subtract each endpoint's weighted mean. Let $C_0,C_1$ be its two covariance matrices and $H$ the terminal-by-initial cross covariance. For physical forms $Q_i=A_i^{-1}$ the exact minimum mean squared discrepancy after translations and rotations of determinant $\sigma$ is
\[
 \operatorname{tr}(Q_0 C_0)+\operatorname{tr}(Q_1 C_1)
 -2\|Q_1^{1/2} H Q_0^{1/2}\|_*
 +4\,\mathbf 1_{\sigma\det H<0}\,\sigma_{\min}(Q_1^{1/2}H Q_0^{1/2}).
\]
It provides a lower bound on the maximum corresponding-point discrepancy after each such motion.

Choose a fixed positive $U$ and $V=H^T U^{-1}H$. The block matrix with diagonal $U,V$ and cross term $H$ is positive semidefinite. After congruence by the two physical square roots this gives $2\|Q_1^{1/2}H Q_0^{1/2}\|_*\le\operatorname{tr}(Q_1 U)+\operatorname{tr}(Q_0 V)$. Set $W_1=C_1-U$ and $W_0=C_0-V$. At each endpoint split $W_i=W_i^+-W_i^-$ into positive semidefinite parts. At fixed positive reference $Q_i^*=(A_i^*)^{-1}$ a concave lower bound on $\operatorname{tr}(Q_i W_i)$ is
\[
 \operatorname{tr}[(2Q_i^*-Q_i^* A_i Q_i^*)W_i^+]-
 \operatorname{tr}(A_i^{-1} W_i^-).
\]
The first term follows by squaring $A_i^{-1/2}-A_i^{1/2}Q_i^*$; the second term is concave in $A_i$ and its hypograph has a Schur complement formulation. The bound is exact at $A_i^*$. Choose $A_i\preceq b_i A_i^*$ with $b_i>0$. Writing $\delta_*=\sigma_{\min}((Q_1^*)^{1/2}H(Q_0^*)^{1/2})$ gives
\[
 \sigma_{\min}(Q_1^{1/2}H Q_0^{1/2})
 \ \ge\ \frac{\delta_*}{\sqrt{b_0b_1}}
 \ \ge\ \delta_*\left(2-\frac{b_0+b_1}{2}\right).
\]
The first step factors the new cross matrix through the two reference square roots. The second is the affine support of the convex function $(b_0b_1)^{-1/2}$ at $(1,1)$. If the reference cross matrix $K=(Q_1^*)^{1/2}H(Q_0^*)^{1/2}$ has full rank, take $U=(A_1^*)^{1/2}(KK^T)^{1/2}(A_1^*)^{1/2}$ for equality also in the nuclear-norm bound at the reference. In the singular case a positive perturbation of this choice gives the same value in the limit; certified finite approximations retain their actual margins.

Let $m_\sigma$ be no greater than the sum of the two concave lower bounds and the signed correction above. The single $2\times2$ condition
\[
 \begin{pmatrix}m_\sigma & 0.3\\0.3&s\end{pmatrix}\succ0
\]
ensures the corresponding signed discrepancy is strictly larger than $0.3D$. It uses exactly the same global $s$ as the complete diameter and tube conditions. For a terminal chord $z_1$, the lower bound $z_1^T(2Q_1^*-Q_1^*A_1Q_1^*)z_1$ also gives a convex sufficient test that its length exceeds any prescribed multiple of the actual initial diameter. In particular, a strict positive diameter increase supplies a Hausdorff lower bound equal to half that increase. A prior upper bound $D_K$ on the diameter permitted by the independently certified curvature of the comparison target can be imposed by $s\ge D_K^{-2}$. All these conditions admit changes of both endpoint matrices.

There is also a direct rational check after selecting the trial. For rational $Q_0,Q_1,H$ set $M=Q_0H^TQ_1H$, $T=\operatorname{tr}M$, $B=(T^2-\operatorname{tr}(M^2))/2$, and $v=\sigma\det(H)\sqrt{\det(Q_0)\det(Q_1)}$. The four signed quaternion support roots have monic polynomial
\[
 z^4-2Tz^2-8v z+T^2-4B.
\]
Their reality follows from the physical singular values of the two-end cross matrix; $M$ is similar to its symmetric positive semidefinite squared-singular-value matrix. For a positive rational $z$, nonnegative translated cubic, quadratic and linear coefficients together with a strictly positive translated constant are equivalent to every root being strictly below $z$. In particular, the single algebraic radical in this check can be compared to a rational by a sign test and exact squaring. This prices both signed witnesses with both endpoints changed.

### Local normal balls when the uniform affine estimate is too small

If the old initial lower bound on reach is exactly one tenth of its actual diameter, no nonsimilarity at that single surface can preserve the required ratio **by the uniform affine estimate alone**. The new diameter is at least the old diameter times the smallest singular value; the estimate only gives the old radius times the square of the smallest singular value divided by the largest. A new initial diameter computation can recover existing diameter slack. To exploit actual local curvature and contact directions one may instead impose the following constraints at the affected feet.

Write $C=X_1\times X_2$ for the old raw normal. An ordinary ordered chord $w=X(q)-X(p)$ on the image under $Q^{1/2}$ obeys the two signed ball conditions for radius $1/(10\sqrt{s})$ exactly when
\[
 5(w^TA^{-1}w)\sqrt{s\, C^TA C}\ge |C\cdot w|.
\]
For a material direction take $w=X_v$ and replace the multiplier five by ten and the right hand side by $|C\cdot X_{vv}|$. These identities follow by transforming the normal covector by $Q^{-1/2}$. Given a fixed trial vector $b$, the lower support $\ell=2b\cdot w-b^TA b$ satisfies $\ell\le w^TA^{-1}w$, with equality at $b=A^{-1}w$. After requiring $\ell\ge0$, the resulting sufficient inequalities are convex in $A,s$ by the concavity of the four-factor geometric mean on $(\ell,\ell,s,C^TAC)$. Matching the true $b$ individually gives equality of this test at any reference matrix. During construction these constraints can use the actual curved feet that limited a prior trial. A complete certificate must account for every untested pair and focal direction.

On a Cartesian time edge for $X$ and a linear edge for $A$, the exact ordinary check at fixed material feet is nonnegativity of
\[
25s\,[w^T\operatorname{adj}(A)w]^2(C^TAC)
 -(\det A)^2(C\cdot w)^2 .
\]
Its degree in time is at most thirteen. At fixed material direction the focal polynomial uses coefficient 100 and $C\cdot X_{vv}$ in the last term, with the same degree bound. Positive definiteness of $A$ and immersion of the underlying world ensure that clearing the denominators is legitimate.

The [joint physical fit](../scripts/r940_fit_all_inverse_ellipsoids_with_an_unknown_true_initial_diameter_and_both_signed_endpoint_motions_on_the_retained_torus.py) uses both endpoint inverse matrices, every interior matrix, the common inverse squared diameter, both signed registration witnesses and the terminal long chord. Its [directed verifier](../scripts/r940_certify_the_true_initial_affine_diameter_both_signed_endpoint_distances_and_all_interpolated_inverse_matrix_radii.py) transforms outward Bézier control hulls using an exact rational $LDL^T$ decomposition and outward square roots. It prices the actual candidate's initial diameter and both signed endpoint polynomials. The verifier corrects interior inverse matrices by positive scalar factors when needed to prove all time edges by the uniform affine transfer. The local degree-thirteen tests above give a separate option if that transfer does not certify an initial trial. An independent full spatial and temporal spectrum still requires its own covering proof.

### A six-by-six bound for the reflected motion

Write $Q_i^L=2Q_i^*-Q_i^*A_i Q_i^*$ and introduce $t\ge0$. The single affine matrix constraint
\[
 \begin{pmatrix}H^TQ_1^L H&t I\\t I&Q_0^L\end{pmatrix}\succeq0
\]
implies $t\le\sigma_{\min}(Q_1^{1/2}H Q_0^{1/2})$. Replacing both diagonal blocks by the true matrices only increases this block matrix. Its Schur complement and a congruence by $Q_0^{1/2}$ give the claim. At the two reference matrices the best $t$ is the actual smallest singular value. For singular $H$, $t=0$ remains available where the two displayed diagonal blocks are positive semidefinite. The joint fit uses this constraint for the reflected component. It computes the least singular value of the two positive tangents when generating cuts and uses the independent rational comparison of both true endpoint signs after quantization. It saves the complete rational inverse-matrix path even for candidates for which the uniform affine estimate cannot certify the initial radius. Those arrays can enter the local normal-ball checks without repeating the optimization.

### A stronger old rolling radius on the first matrix edge

An anisotropic initial trial that fails the uniform estimate at time zero can still be certified by improving the radius on only the initial edge. Use true cap $D'$ for the changed initial surface. At the first inverse-matrix node let $a_0,h_0$ be directed lower and upper spectral bounds on $A_0$. It suffices to prove an old rolling radius
\[
 R_+\ \ge\frac{D' h_0}{10\sqrt{a_0}}.
\]
Choose the inverse matrices at all subsequent nodes so that the ordinary already proved base radius $R$ transfers to $D'/10$. On the first edge both endpoint inverse matrices then satisfy the transfer condition for $\max(R,R_+)$, and the convexity of the inverse-matrix condition proves the whole edge. Only original Cartesian intervals that intersect this first edge need the stronger old radius. The material chart is positive and onto throughout, so these geometry checks use the original three-dimensional image.

The implementation explicitly stores every rejected initial inverse array and the actual cap it needs. It sends only promising retained arrays to this stricter initial geometry check, reuses a proved radius for all subsequent trials requiring less, and accounts separately for the original intervals covered at the stronger radius and the rest of the movie at the ordinary radius. A timeout or a remaining box supplies no stronger radius.

## Seven true material directions and a finite change of the surfaces

Use the actual selected G119 ellipsoids and positive material charts, with their original Cartesian and material clocks. At any one interior time the seven rational raw tangents \(y_i\) and their six-component outer products admit an exact dependence \(\sum w_i y_i y_i^T=0\). We use nonzero weights, a nonzero target charge \(b=\sum w_i g(v_i,v_i)\), and seven distinct image points. Then every single affine change of that section, including any external similarity, has relative metric error at least
\[
  |b|\big/\sum |w_i|g(v_i,v_i).
\]
A linear program chooses sites. Integer minors, rational cardinal derivatives and directed exponentials establish the resulting bound independently of that choice. This lower bound concerns affine changes at that material registration.

Let \(P=A^TA\) be the actual squared ellipsoid at the chosen time, \(c_i\) the seven actual world points, and \(h\) less than one third of their closest separation. Use the compact ambient field
\[
 V(x)=\sum_i {\rm sign}(w_i)(1-|x-c_i|^2/h^2)_+^4(x-c_i).
\]
It has \(DV(c_i)={\rm sign}(w_i)I\), \(\|DV\|\le1,\ \|D^2V\|\le72/h\). The radial eigenvalue on each ball is \((1-u)^3(1-9u)\), \(0\le u\le1\). Apply \(x\mapsto\alpha\gamma (x+\delta V(x))\) with a continuous pulse supported in the interior of the physical movie. Here \(\alpha=262137/262144\). Write \(R=D_{\rm cap}/10\), let \(b_t\) denote the sum of the original positive G119 ellipsoid coefficients at time \(t\), and set
\[
 S_t=1+\frac{b_t^2}{2(1+b_t)^2},\qquad
 \gamma(t)=\max\!\left(1,\frac{(1+|\delta|)/S_t+72R|\delta|/h}{(1-|\delta|)^2}\right).
\]
The actual reach before applying the pulse is at least \(RS_t\) by the affine singular-value bound. Taylor's formula at an ordered foot, followed by the global chord lower bound \(1-|\delta|\), proves reach at least \(\alpha R\) throughout. The endpoints receive the same fixed similarity, so both normalized signed witnesses and the unmarked normalized witness are retained. Pulses at different interior times can have disjoint time supports.

Set \(a=\sum_{w_i>0}w_i y_i^TPy_i>0\). At the central time the new signed sum of the seven squared lengths is exactly \(4\alpha^2\gamma^2\delta a\). The odd continuous function on the right is strictly increasing onto the real line for \(-1<\delta<1\). Its unique root against \(b\) removes this entire affine obstruction by an actual nonaffine deformation while retaining the full normal tube. A global fixed-metric upper bound still requires checking every material point and every time. The accompanying implementation records an outward interval for the root, the actual retained trials, and their finite-grid prices separately.

## The refined metric and the remaining late curvature cells

The nine saved integer-control candidates from the joint Cartesian and static-metric fit gave four candidates to its original geometric screening. Candidate 2 recovered the same initial diameter cap \(129292423/50000000\) and sampled spectral error \(0.333864381855147\) on its own frozen tensor. Its directed static curvature tests passed before the tube computation. The 435 ordinary two-point tests all closed. The focal tests closed on 433 intervals and left exactly 1,516 original addresses on interval 430 and 1,372 on interval 431. The search selected no candidate. This coverage was independently checked against the original job log.

The continuation restores only these 2,888 original focal addresses with their slab ledger. It keeps the recovered body, the original signed endpoint tests, the actual refined tensor, and the 433 previously closed intervals. If the stronger late focal and ordinary two-foot checks succeed at a smaller radius, a positive dilation on intervals 430 and 431 restores the original physical radius. The dilation ramps on 429 and 432 and fixes both endpoints. Its spectral price must be evaluated on the changed world and its own static tensor. The saved input comes from run 48997276046, artifact 16630149374, ZIP SHA-256 `590ccdbe17c6e4444b5de1f8bd38c907d69ce30b47e385ad017b35b258e71299`.

## Correcting all three metric entries in a single rolling section

When the selected time lies inside an interval with a directed affine reach margin \(S>1\), the same material sites admit simultaneous tensor corrections in all directions. Let \(T:\mathbb R^2\to\mathbb R^3\) be the actual unscaled tangent map at one site, \(G=T^TT\), and write
\[
 H=T G^{-1}(g/\alpha^2-G)G^{-1}T^T,\qquad B(\tau)=(I+\tau H)^{1/2}.
\]
For \(0\le\tau\le1\), the goal is positive definite on the tangent plane, and the identity acts on its normal. In that site's physical ball use the displacement \(\chi(x)(B(\tau)-I)(x-c)\), with the preceding quartic cutoff. At the center the changed metric is exactly \((1-\tau)\alpha^2G+\tau g\). Thus its two signed relative eigenvalue errors each contract by the same factor \(1-\tau\). The separate site maps have disjoint supports.

Choose \(J>0\) to bound every \(\|H\|\) using the two directed \(2\times2\) comparisons \(JG\pm(g/\alpha^2-G)\succ0\). The displacement has derivative at most \(m=\tau J\) and Hessian at most \(72m/h\). It suffices to choose
\[
 0<\tau\le\min\!\left(1,\frac{1-1/S}{(3+72R/h)J}\right).
\]
Indeed \((1-m)^2\ge1-2m\ge(1+m)/S+72Rm/h\). This proves the complete rolling bound with the common constant scale \(\alpha\). On the original affine time grid, endpoint lower and upper eigenvalue bounds \(L_j,U_j\) give \(S^2\ge\min_j(2L_j-1)/U_j\) as an available transfer factor. On each edge, \(\lambda_{\min}(P)\) is concave, \(\lambda_{\max}(P)\) is convex, and \(\lambda_{\min}(P)^2\ge2\lambda_{\min}(P)-1\). The implementation also uses the earlier coefficient-sum bound and takes the better lower bound. A time pulse supported inside this interval returns to the original body at its ends. Only the central time asserts the exact factor \(1-\tau\) at the seven chosen sites. Whole-movie spectral prices are recorded separately.

## A certified 2743/8192 error on the complete marked-density world

The selected anchored-density torus and its direct physical predecessor use exactly the same 436 material times, the same two reference sections, the same fixed positive weight, and the same nine-by-eleven conformal factor. Each has independently closed focal and two-point tests on all 435 intervals. The two integer Cartesian arrays have different verified SHA-256 values. Both admissible normalization factors were exactly one.

On the direct predecessor a dyadic material point and a nonzero integer tangent direction give a directed relative squared-length error greater than \(0.33484460257\). On the selected world the directed rays give \(E>0.32474994010\). Point and direction selection uses floating optimization, followed by exact cardinal derivatives, exact rational contractions and directed evaluation of the fixed exponential factor at the selected point.

For the selected world the complete continuous comparison gives
\[
 (1-2743/8192)g\ \preceq\ G_t\ \preceq\ (1+2743/8192)g
 \qquad (0\le t\le435)
\]
at every material point. Thus \(E\le0.3348388671875\), a strict whole-domain reduction of more than \(0.00000573538\) relative to its direct predecessor on the same \(g\). The earlier \(345/1024\) on the crossover world was an upper bound for that separate body.

The outward interval computation covered all 9,797 material cells and all time edges. It visited 556,984,500 rectangles. The four terminal counts, in order of the three error tolerances \(329/1024,\ 2743/8192,\ 345/1024\) and the unproved class, were \(11,404,741,\ 267,180,583,\ 0,\ 0\). Inherited grades are retained when a later test is skipped. The 6,574 rectangles recorded by the finest-window pending writer are accounted for within those final grades. There is a strict point violation of \(329/1024\) on material cell \((3,70)\), at local coordinates \((0.749969482421875,0.47113037109375)\), slab zero and time fraction \(0.9998779296875\).

The selected initial diameter is at most \(2.58575411\), and the two-sided rolling radius is at least \(0.258575411\). The two signed normalized motions exceed \(0.30869280987\) and \(0.57707921473\). The unmarked image-distance bound exceeds \(0.19078187773\) in world units, or \(0.07378191027D_0\) in units of the initial diameter. The endpoint code divides its signed witnesses by the diameter cap and records the unmarked quantity as half of the absolute chord excess. The conformal target already has a directed absolute curvature bound at the larger crossover diameter and positive curvature mass greater than \(17.79542737\).

The checked control arrays are `01cb66a0c6b868c39fed42021c4d93f32742414d58bd6245b61423211671fe77` for the selected world and `a343bc9575be0f385c575b5e254ed26bae5d6aa14a0a18a2230896b541ffed76` for its predecessor. The coverage and directed-ray output are in run 48996126366, job 150701635102, artifact 16632041832, ZIP SHA-256 `655338ad58bd28e49ab0f021fb9c7337b933b59e349fba89e6cabe937aac543a`.

## A second refined metric admits a complete rolling movie with three new connecting intervals

The earlier refined-metric candidate numbered 1 had seven unfinished curvature intervals. Replacing an initial and a late block with scaled, already rolling Cartesian sections produced sixteen trial paths. The accepted path is trial 8. Its unscaled material metric is the same single refined tensor as candidate 1, distinct from the tensor of refined candidate 2 above. The original positive-curvature-mass test for that tensor had no remainder.

The early branch uses the second verified physical source up to node 5, and the late branch uses the first source at nodes 430 through 432. For each of the other 432 intervals the two integer end arrays equal the corresponding source arrays times the recorded positive scale. At those scales each source rolling bound covers the new initial diameter divided by ten. On the three actual connecting intervals \(5,429,432\), new focal and ordinary two-point tests each terminated with zero remainder. The selected body has both normalized signed motions above \(0.30881111209\) and \(0.57657383499\), together with its validated positive unmarked image witness. The physical lower and upper sampled metric eigenvalues on its own static tensor were \(0.678608331911653\) and \(1.3331657530456036\). Continuous spectral coverage of that body remains open. The integer net and the per-node source tags are in run 48999765697, artifact 16632462271, ZIP SHA-256 `8e48c4b4890608076fca1d44d75a3687fb43a6e85e0a8a7b97deb6dc27296073`.

## Independent intrinsic loads and a saved auxiliary flat chart

On both the anchored-density torus and the crossover torus, exact integer cardinal jets gave a nonzero isothermic closure defect at some material site throughout each of the 435 time intervals. Each interval was covered by an exact dyadic subdivision. This proves the independence of the two marked-period and area variations at every time on both specified physical movies.

Twelve new Cartesian candidates balanced normal loads from those intrinsic quantities against both signed metric errors. None passed the complete rolling test. Trial 7 had finite score \(0.3181703110\). Trial 2 had finite score \(0.3229840757\), both signed motions above \(0.30868174198\) and \(0.57705560706\), and only interval zero still had undecided focal cells, numbering 4,953. All modified intervals passed the ordinary two-point test for that trial. Its unchanged intervals carry the original rolling proof. These receive no full-domain metric bound. The saved coefficients and the interval ledgers are in run 48996527774, artifact 16631837451, ZIP SHA-256 `a97f0f698704343ab86ac40fb9a5b621e525c9ad02a6396b29aad42a11d7026d`.

The auxiliary harmonic-chart computation separately produced actual dyadic control coefficients. Its distortion calculation stopped before evaluating physical displacements. The function \(1+(e+\sqrt{e(4+e)})/2\) is increasing for nonnegative \(e\). The original code passed \([0,e_{\max}]\) to a square-root routine requiring a strictly positive lower endpoint. The corrected code uses the exact value at zero, encloses the square root at the upper endpoint when it is positive, and restores the true range lower bound of one. It recovers the saved chart coefficients before carrying out the remaining chart and physical evaluations. The saved chart comes from run 48998522514, artifact 16631620373, ZIP SHA-256 `a776d8e4722f97b5cfd485e8667d18d74350e038602d61749fbccae73e5a89aa`.

## Interpolating inverse squared ellipsoids on the physically certified world

Start from the anchored torus with \(E\le2743/8192\). On each original Cartesian time edge let \(y(u)=(1-u)y_0+uy_1\) be one physical material tangent. Choose a spatially constant positive matrix path \(A(u)=(1-u)A_0+uA_1\). The new three-dimensional world is \(A(u)^{-1/2}X(u,p)\) and its squared length on that tangent is \(v(u)=y(u)^TA(u)^{-1}y(u)\). The upper bound on \(v\) over the closed edge is exactly the larger of its two endpoint values by joint convexity. The full upper Gram inequality therefore needs only all materials at the 436 knots.

The lower inequality on each fixed material direction also has a test at just two endpoints. Let \(u_*\) minimize \(v\) and \(z=A(u_*)^{-1}y(u_*)\). The linear function \(b(u)=2z^Ty(u)-z^TA(u)z\) touches \(v\) at \(u_*\). It has derivative \(v'(u_*)\), which is zero at an interior minimizer and of the inward nonnegative sign at an endpoint minimizer. Consequently
\[
 \min_{0\le u\le1}v(u)=
 \max_z\min_{j=0,1}\{2z^Ty_j-z^TA_jz\}.
\]
The same \(z\) at the two endpoints is essential. Once this supporting vector has been obtained on an earlier physical path, the two sufficient lower constraints are affine in the next pair of inverse matrices. The upper side has affine constraints for every choice of test vector. For exact checking over all material directions at once, put \(C=T_1\times T_2\), where the two \(T_i\) are the time-affine material derivatives. The lower principal diagonal polynomials of \(T^T\operatorname{adj}(A)T-\ell\det(A)g\) have degree at most four in time. Dividing its determinant by the positive \(\det(A)\) gives
\[
 C^T A C-\ell\,\mathrm{tr}\!\left(\operatorname{adj}(g)T^T\operatorname{adj}(A)T\right)
       +\ell^2\det(A)\det(g),
\]
of degree at most five.

For the actual construction take \(A_j=sI-\sum b_{jh}(3I-e_he_h^T)/2\), with fixed unit directions \(e_h\), \(b_{jh}\ge0\), total \(b_j\le s/2\), and zero coefficients at both endpoints of the movie. Between knots the same constraints hold. The eigenvalues are in \([s-3b/2,s-b]\); the inequality \(s(s-3b/2)\ge(s-b)^2\) follows from \(b\le s/2\). The full affine rolling transfer therefore gives a radius at least the original radius divided by \(\sqrt{s}\), exactly the factor applied to the initial diameter and to both endpoint images. The source checks the curvature condition on the unchanged material target at the new diameter. It records all trial inverse coefficients and an independent finite spectral evaluation; a new whole-domain metric conclusion requires a directed check on the retained array.

## An explicit family with a continuous whole-surface spectral bound

Let \(X\) be the anchored-density torus certified above, with direct predecessor of error strictly greater than \(0.33484460257380\). For any fixed spatial unit vector \(e\), take a continuous \(b(t)\in[0,2^{-19}]\) vanishing at both endpoints. Use
\[
 Y_t=A_t^{-1/2}X_t,\qquad A_t=I-\tfrac12 b(t)(3I-ee^T).
\]
The rolling-radius transfer factor is at least \(\sqrt{1-3b/2}/(1-b)\ge1\). Both endpoint images, the marked endpoints, and the unmarked image witness retain their proved values. At every material point and every real time the induced forms satisfy \(G_X\preceq G_Y\preceq G_X/(1-3/2^{20})\). Consequently the same frozen conformal tensor gives
\[
 E_Y\le(1+2743/8192)/(1-3/2^{20})-1
       =351107/1048573<0.334842687.
\]
This is strictly below the directed lower bound on the anchored body's direct predecessor. At any time with \(b>0\), this change genuinely increases the enclosed volume relative to \(X_t\), by the factor \(1/[(1-3b/2)\sqrt{1-b}]\).

There is a strict geometric margin on this entire family. The initial squared diameter verifier compared a binary64 upper endpoint to \(c^2\), where \(c=258575411/100000000\). Its spacing near \(c^2\in[4,8)\) is \(2^{-50}\), and \(\lfloor 2^{50}c^2\rfloor=7527906746078475\). Thus the actual reach minus the actual initial diameter divided by ten is at least
\[
 (c^2-2^{-50}\lfloor 2^{50}c^2\rfloor)/(20c)>5.12317\,10^{-18}.
\]
The 99 cells of the frozen log factor \(f\) have individually verified nonconstant polynomial restrictions. At each fixed time the entries of \(G_Y\) and of \(g_b\) in \(g=e^f g_b\) are polynomials on the common material refinement. For each \(\lambda>0\), the determinant of \(G_Y-\lambda e^f g_b\) has zero set of area zero. On any open cell where this determinant vanished identically, restrict to a line on which \(f\) varies. Analytic continuation on that line contradicts the dominant nonzero term \(\lambda^2\det(g_b)e^{2f}\) along a complex ray where \(\mathrm{Re}(f)\to+\infty\). The finite cell boundaries have zero area as well. This applies to both extremal signs and excludes exact equality on the whole surface. Together with the strict reach and macro margins, the zero-area peak theorem gives a further strict decrease of the actual complete error from each such movie. The bound on the decrease is qualitative.

## Three terminal-ellipsoid steps and twenty-one matrix-chord candidates

On the harmonic half-density torus, a free initial scale and terminal ellipsoid produced three successive accepted finite steps. The first, third and fourth optimization rounds gave sampled errors \(0.32225580,0.32039541,0.31994671\) on the acceptance grid. The larger independent material and time grid selected the first accepted body, with squared scale \(266292608/2^{28}\). It improved on the best uniform scale of its parent on that independent grid. Both signed lower bounds exceed \(339687599200/2^{40}\) and \(452176920743/2^{40}\), respectively, with the spatial normalization used in the endpoint test. Before multiplying the world by its positive common end scale, the unmarked lower bound is \(2609731510307208089/13743895347200000000\). The accepted positive spatial matrices give the same normalized rolling bound on all 435 intervals. Run 49000567051, job 150716053345, artifact 16632184271, ZIP SHA-256 `05c035dbf4e151f5a0a22afe0e1341e5b406e302ec2daa30059512895d32a1a2`.

On the smaller-diameter integer-shift torus, all 21 new matrix-valued chord trials passed their endpoint tests. Candidate 9 gave the smallest observed spectral price, \(0.3198296995016361\). Its proved initial diameter bound was \(355529353430180300428357/137438953472000000000000\). The compiled curvature and two-point program accepted only signed 64-bit numerator and denominator arguments. Converting this fraction to those arguments failed before the first geometric box was tested. The 55 integer coefficients at each changed knot, candidate-wise endpoint tests and sampled spectra were already saved for direct geometric continuation. Run 49001380294, job 150718700368, artifact 16634205438, ZIP SHA-256 `91e25bfd4099cb6f717e9b2094e60d258ec0372517ffd3db9d977c6e9b4ef5c7`.

## A projection of three saved worlds improves on each source on the same independent grid

Three different rolling bodies share one material clock and the same fixed conformal tensor. On the common independent sampling grid, their errors were \(0.3389106978535823\) for the matrix core, \(0.3357555675024215\) for the harmonic core, and \(0.3212876217878424\) for the integer-shift torus. Changing the Cartesian matrix coefficients of their inter-knot displacements gave twelve actual worlds. Trial 3 gave \(0.317526391327394\) and passed its own endpoint tests. Its new initial diameter is at most \(2.58642505\). The ten newly affected edges are \(0,1,2,3,4,283,284,392,393,434\). Each passed both the focal and complete ordered two-point tests. In particular, the old late correction stays on its own harmonic carrier with true gain \(1025/1024\) and knots \(429,430,432,433\). The other 425 intervals inherit the original rolling proof from their two unchanged ends. This proves reach at least \(0.258642505\) throughout all 435 intervals. The new net, frozen metric and physical ramp were saved together. The smaller grid error is a finite comparison pending an all-material spectral cover. Run 49003355192, job 150725066827, artifact 16634582366, ZIP SHA-256 `fb10451756b4c288f0beddc2ca9f65ce7a1da95016ffae28eaf472dea5e2a6a3`.

## Thirty-seven remaining spectral rectangles on the eighth half-density torus

On the common fixed metric the original physical world, trial 8 and the locally rescaled trial 4 have independent directed lower bounds on their complete errors of \(0.33748661233,0.32726264495,0.34549502151\), respectively. The 435-interval test on trial 8 visited 633,208,466 boxes. It proved 316,697,286 terminal boxes already below \(337/1024\), seven more below \(345/1024\), and left thirty beyond the last classifier. There was no directed violation reported. The 37 exact original rectangles are the only remaining tests at \(337/1024\). Both \(345/1024\) and \(5529/16384\) have thirty remaining. The continuation uses the verified second-difference evaluator on those original addresses, with separate accounting for each tolerance. Run 49000151097, job 150714679097, artifact 16634366911, ZIP SHA-256 `35f78b9eed28da6bc1c3f383e1f848e3da6645378fa351230f24fcb5bf72262e`.

## Releasing the terminal ellipsoid and measuring the available scale on two other tori

On the positive registered chart world, five accepted terminal-ellipsoid changes reduced the working sampled error to \(0.3328574852263918\). The independent finer mesh selected the fifth change, index 4, whose own true signed endpoint lower bounds exceed \(339647709187/2^{40}\) and \(452163220461/2^{40}\). Its complete radius follows from the positive spatial cone and its original initial body. The printed \(0.334384854460107\) on this independent mesh belongs to its **donor**. The selected field improves that particular independent value. Run 49002479518, artifact 16634995663, ZIP SHA-256 `44fbd1ff1124c720db58e9d894f707008a4df39dab436dd2f6dc5945b7130453`.

The distinct matrix and harmonic rolling cores have actual unscaled initial diameters in \([2.586367400715,2.58636740072]\) and \([2.585935498293,2.585935498297]\). Each accepted candidate 1, a nonconstant positive time scale. On the separate fine-grid comparison their errors were \(0.32415735531073553\) and \(0.3234729918577238\), improving their respective best constant-scale values \(0.3251818383631949\) and \(0.3237792893602788\). The harmonic core's unscaled original late curvature still violates its true initial radius by a factor greater than \(1.00015958\). Both new scale paths include the actual previously certified late correction. Run 49004006878, artifact 16634309088, ZIP SHA-256 `abaf21975dfeedf28022e510cdba9936a084b959638a240df82acc160570aa29`.

For the integer-shift torus, a separate covariance-based estimate proved initial diameter at most \(103473295809347/40000000000000\) and a positive normalized logarithmic radius reserve of at least \(751317413/103474047126760\). The second eigenvalue lower enclosure of the shifted-control covariance was zero, so the improvement in this calculation came from its ordinary variance bound. The tested genuinely nonzero ambient shears produced no accepted improvement. Run 49002852329, artifact 16634308176, ZIP SHA-256 `a485d58e9d18b96feebf643e51d8c2e30af0135019728fcd194f656e22802b03`.

## A true active direction on the smaller-diameter integer-shift world

A second graded cover used the exact integer-shift world and transferred the old \(345/1024\) result only across intervals whose two control arrays are unchanged. A strict point violation of \(165/512\) occurs in material cell \((35,65)\) at local coordinates \((0.110687255859375,0.37493896484375)\), on time edge 6 at \(u=0.9998779296875\). Thus its earlier finite price \(0.32128762179\) underestimates its actual maximum.

The 651,671,368 visits left terminal grades \(148023539,177924796,27,10\). The second target \(171/512\) has only 37 undecided terminal addresses, the third target \(345/1024\) only ten. The remaining 30,270 recorded addresses at grade one have already met the second target. The first target's strict counterexample was retained. Run 49000889889, job 150717140330, artifact 16634398066, ZIP SHA-256 `dad1711d60dfd6b975077a9e66068b6365ee2e81d3652df7c5b4179204cf19d9`.

## A physical second-jet prescription at the measured material peak

The active direction on the integer-shift torus supplies an additional material site for the comparison of the accepted three-world projection. On that latter body compare both eigenvalue signs at the new site, its actual previously reported extrema and an independent grid. At a selected site write \(T\) for the two material tangent rows of the raw Cartesian net, \(G=TT^T\), and \(g_*\) for the fixed target divided by the square of the local time scale. For \(0<\eta<1\), put \(G_\eta=(1-\eta)G+\eta g_*\). With \(L,L_\eta\) the positive-diagonal lower Cholesky factors of \(G,G_\eta\), choose the new first jet \(U=BT\), \(B=L_\eta L^{-1}\). The plane and its oriented unit normal \(N\) stay fixed at the prescribed point. In the coframe normalized by \(L_\eta\), the choice \(b_\eta=BbB^T\) preserves the original shape operator and hence both principal curvatures exactly at that point. The second jet
\[
 X^\mathrm{new}_{ij}=\Gamma^k_{ij}(G_\eta)U_k+(b_\eta)_{ij}N
\]
also prescribes the two material derivatives of the intended metric. All three signed errors in the two-by-two Gram are corrected together at the site.

To realize this on the physical spline, use six compact radial-polynomial control fields per separated material center and solve their joint value, first- and second-derivative interpolation equations. The numerical target derivatives only select a new world. Integer rounding, every transition to adjacent knots, and the complete new normal-tube tests use the resulting Cartesian control array. If the initial net moves, the control oscillations bound the increase in diameter, and a directed rational contraction pays this increase together with the final rounding error. The actual harmonic late-time scale and fixed material tensor remain attached to the complete three-world body.

## A strict rolling margin for the three-world projection and a nonaffine volume change

The selected third bank entry, indexed 3, has a certified rolling radius \(R=C/10\) on all 435 intervals, with \(C=51728501/20000000\). Its first frame was built from the harmonic donor. The separate critical-chord enclosure of that donor gives \(D_H\le2585935498297/10^{12}\). In the recorded initial coefficient row put \(a=c_0/32768\). The integer construction has \(0\le c_0<32768\) and gives \(Y_0=(1-a)X_{H,0}+V\), where the oscillation of \(V\), including the coordinate rounding, is at most \(aC\). For the zero row the integer first frames agree. Therefore
\[
 R-\tfrac1{10}\operatorname{diam}Y_0
 \ \ge\ \frac{(1-a)(C-D_H)}{10}
 \ \ge\ \frac{C-2585935498297/10^{12}}{327680}
 \ >\ 1.49399\cdot10^{-9}.
\]
This comparison uses the original rolling certificate at the larger absolute radius. The updated material-jet solver can also bound the actual oscillation directly by summing the three coordinate ranges of the integer control net for \(V\). It uses the smaller of the two valid bounds before setting the first-frame contraction.

One explicit nonaffine family follows on this same torus. Choose a fixed unit world axis and let \(z\) be its signed coordinate. Take \(L\ge R\) large enough to bound \(|z|\) on every line segment between two surface points throughout the movie. Such a bound is given by the maximum raw control coordinate along the chosen axis multiplied by the largest recorded positive time scale. Keep the other two coordinates fixed and set
\[
 z_b=z+b(t)\left(\frac z2+\frac{z^3}{6L^2}\right),
 \qquad 0\le b(t)\le 2^{-29},\qquad b(0)=b(1)=0.
\]
The smooth world map expands the volume Jacobian everywhere when \(b>0\), so at every such time the enclosed volume strictly increases. Its least length multiplier is at least one. On the relevant convex hull its largest differential norm is at most \(1+b\) and its Hessian norm at most \(b/L\). For an old chord \(d\), subtract the new tangent image of its old tangential projection. The absolute new normal component is at most \(((1+b)/R+b/L)|d|^2/2\) by Taylor's theorem and the old two-sided rolling test. The new chord length is at least \(|d|\). Hence the new radius is at least \(R/[1+b(1+R/L)]\ge R/(1+2b)\). Its loss is smaller than \(9.64\cdot10^{-10}\), which the certified diameter margin covers. The unchanged two endpoints retain their original signed and unmarked motion witnesses at the original initial diameter. The material maps remain piecewise polynomial in the spatial variables at each time. The spectral comparison with the single frozen target satisfies \(G\preceq G_b\preceq(1+b)^2G\) pointwise. A tighter maximum error for this deformation requires a separate estimate.

The physical inputs are the third selected projection in run 49003355192 and the harmonic initial diameter in run 49004006878. Their source files, parameter artifacts and original directed checks are identified above.

## Matching all second spatial derivatives of the frozen Gram at a material point

At any genuine material site let \(h\) denote the intended local metric, for example \((1-\eta)G+\eta g_*\) in the raw frame. Once \(U_i\cdot U_j=h_{ij}\), let \(A_{ij}=\Gamma^k_{ij}(h)U_k\). The scalar
\[
 h_{12,12}-\frac{h_{11,22}+h_{22,11}}2
   +|A_{12}|^2-A_{11}\cdot A_{22}=K_h\det h
\]
is determined entirely by the two-jet of \(h\). For a prospective rolling radius \(r\), a second form \(b\) with both absolute principal curvatures at most \(1/r\) and \(\det b=K_h\det h\) exists exactly when \(r^2|K_h|\le1\). In the transported orthonormal frame of the old principal directions one may choose the closest admissible pair. For nonzero \(p=r^2K_h\) write it in dimensionless units as \((s x,s\,\mathrm{sgn}(p)|p|/x)\), with \(s=\pm1\) and \(|p|\le x\le1\). For a given sign and old dimensionless curvatures \((k_1,k_2)\), check both interval ends and the real interior roots of
\[
 x^4-sk_1x^3+s\,\mathrm{sgn}(p)k_2|p|x-|p|^2=0.
\]
For \(p=0\) take either zero principal value and clip the other. With this choice set \(H_{ij}=A_{ij}+b_{ij}N\).

There are eight tangential components of the four symmetric Cartesian third derivatives \(Z_{ijk}\). They obey nine linear equations, one for each pair \(i\le j,\ k\le l\),
\[
 \langle Z_{ikl},U_j\rangle+\langle U_i,Z_{jkl}\rangle
 =h_{ij,kl}-H_{ik}\cdot H_{jl}-H_{il}\cdot H_{jk}.
\]
The repeated use of \(Z_{112}\) and \(Z_{122}\) leaves exactly the scalar compatibility above. For example in normal coordinates the tangential coefficients are \(\partial_k\Gamma^l_{ij}-b_{ij}b_k^{\,l}\). Their full symmetry is the Gauss equation. The four normal third derivatives are free. Thus this prescription matches all three Gram entries and their complete spatial two-jet at the center, including the target intrinsic curvature. A \(C^3\) Cartesian polynomial germ with those jets is obtained by its Taylor polynomial.

The physical implementation compares this prescription and the previous curvature-preserving prescription on the same selected three-world movie. It fits ten compact scalar control fields per material center to the value, the two first derivatives, the three second derivatives and the four third derivatives. Within each material spline cell a six-point one-sided derivative of a degree-five polynomial gives its derivative exactly before floating-point roundoff. The two mixed third derivatives are checked by independent orders of differentiation. Finite differences of the actual target field supply the trial metric two-jet. The program tests the resulting integer Cartesian world for the full signed geometry of every changed interval. This local prescription alone gives no estimate for the error in a transition region.

## The refined-metric physical torus now rolls on all 435 intervals

The second indexed proposal (index 2) on the finer static log metric had 2,888 unresolved focal rectangles in its otherwise complete geometric ledger. Rebuilding the two physical donors, dyadic clock, Cartesian controls and finer metric reproduces its initial diameter cap \(129292423/50000000=2.58584846\) and both signed witnesses. At the original scale a directed focal witness is at least \(1.0022912264\) in units of the cap radius. The actual initial chord exceeds \(2.5853429620\), so the obstruction even at the required true initial radius exceeds \(1.00209529\).

Apply the continuous linear scale ramp with knot labels 429, 430, 432 and 433 and plateau gain \(257/256\). On interval 430 all 1,516 old unresolved focal rectangles close, and on interval 431 all 1,372 close. The whole ordered normal-ball pair calculation on these same two intervals has 210,428 and 1,161,023 visits with zero remainder. On the other 433 intervals the original world already has the full tube. The noncontracting similarity at each time preserves it. The resulting new physical family has rolling radius at least \(0.258584846\). The two signed material-motion bounds exceed \(0.30879515531D\) and \(0.57662707066D\), and the unmarked motion bound exceeds \(0.18803681628\) in world units.

With the actual refined static metric the independent sample ranges from \(0.680794933908552\) to \(1.333864381855147\). Its lower and upper extremes occur at the same tested material point, approximately \((0.03993869805,0.69749016669)\), at clocks 435 and 1 respectively. The finite sample gives the next physical target. A whole-domain spectral bound at this level is pending. The geometric and metric reconstruction was independently checked against the source and the native ledger. Run 49010981727, job 150749912613, artifact 16638025581, ZIP SHA-256 `15cb4258cb08722bfd8302ca45da44ee0bb702bdeb207e2152d318e7298891df`.

## One common material disk for the early upper and terminal lower spectral extrema

On the refined-metric torus the two opposite sampled extrema coincide in material coordinates. A cubic polynomial chart constructed from the target metric two-jet at that site supplies a common patch. The target derivatives can be evaluated directly from \(g=e^fG\), where \(G\) is the Gram of the weighted six-dimensional reference map. Only the first three spatial derivatives of that reference map and the first two of \(f\) enter. The second fundamental form at the center has determinant \(K_g\det g\) and each absolute principal value at most the reciprocal of the required rolling radius.

For a centered tensor-product cardinal quintic with spacings \(h_1,h_2\), the controls reproducing a cubic \(P\) on an interior disk are exactly
\[
 P(ih_1,jh_2)-\tfrac14\bigl(h_1^2 P_{11}+h_2^2 P_{22}\bigr)(ih_1,jh_2).
\]
Indeed the centered basis has partition sum one, vanishing first and third central moments and second central moment \(1/2\) in mesh units. Rounding one template once and using an integral signed permutation with positive determinant for a second pose preserves the exact equality of the two template Grams even after rounding. Independent integer translations center each copy on the physical movie. On a time edge whose endpoint copies have the same rotation, interpolation of those translations leaves all spatial derivatives of the shared patch fixed. In particular the early edges 1 and 2 and the terminal edge 434 can carry exactly the same material metric throughout a disk of positive radius. The physical scale on each of those three edges is one.

The proposed replacement changes material neighborhoods at selected early and late time knots while leaving the initial body untouched. The solver checks integer control differences over an exact circle containing the complete supporting stencil of its interior disk. It compares both complete endpoint motion witnesses and reprices every changed edge, including its transition ring and all far ordered feet. The cubic reproduces the intended target metric through second order at the center before its numerical realization. The common-disk identity concerns the actual rounded template. Certification of a particular moved torus requires the rolling checks in addition to this identity.

## Three different physical comparisons and the integer unit of the returned chord world

On the rolling ellipsoid with its original endpoint-fixed material chart and the common physical scale \(\alpha=262137/262144\), the full-domain comparison has strict point exclusions at \(41/128\) and \(43/128\). For the latter, material cell \((34,65)\), local coordinates \((0.93743896484375,0.33770751953125)\) and fraction \(0.9998779296875\) on edge 2 give a directed failure. The global threshold \(45/128\) has 488 unresolved terminal addresses. The four grade counts are \(16644676,128935137,160391552,488\) over 611,757,206 visits. The unscaled registered input had measured \(0.334384854460107\) on its independent grid. Either sign of the scaled violation implies a true error larger than \(1-(1-43/128)/\alpha^2>0.33590\) on that unscaled input. Run 49002263151, artifact 16636661113, ZIP SHA-256 `2d571fc0ca27342b70c7b223ede563b9ea75231b633b5a421713b32b10e2ac64`.

On that ellipsoid, seven physical feet give directed affine-stress lower tests exceeding \(0.29474660,\ 0.27832621,\ 0.27580063\) at knots 4, 12 and 283 respectively. The tested nonaffine disjoint world perturbations had a fully rolling construction, but their measured full-grid objective did not improve. The gain-zero baseline measured \(0.3344204016693535\), while the smallest positive signed-stress trial, \(1/128\), measured \(0.4246987394826569\). None of the tested gains was selected. Run 49011845320, artifact 16638525310, ZIP SHA-256 `04c70667729e244443292c04c3348dc97cc4e6a2fc8e4051ad31ff87c8d96487`.

A separate output changes the physical shape of the previously proved anchored-density torus by an inverse spatial matrix varying throughout each edge. The accepted row is index 0 with inverse endpoint scale \(16844325/2^{24}\). The uniform endpoint scaling preserves both normalized motion signs and multiplies the absolute unmarked witness by \(\sqrt{2^{24}/16844325}\), giving a bound greater than 0.19040145409 in world units, and the positive-matrix inequalities retain the full rolling radius relative to its new initial diameter. The independent grid improves from \(0.3233449761529328\) to \(0.3193672245601040\), with the new range \([0.680632775439896,1.3187343880361062]\). The previous whole-domain bound \(2743/8192\) belongs to the input physical body. Run 49013151926, artifact 16638921172, ZIP SHA-256 `94721a181f102b1df26a3d4c9266d67aadf0d4450793dc2628daa842dbdab171`.

The saved matrix-chord geometry job separately stopped during input reconstruction before any candidate slab was tested. Its integral material shifts multiply both the original Cartesian numerator and its physical denominator by 4096 before adding the weighted differences. The reference tensor denominator and the clock retain their original values. The corrected recovery verifies the reconstructed integer array and this precise relation between denominators, then applies the previously derived upward initial-diameter argument to the same 21 coefficient arrays. No fit or spectral search is repeated.

## An exact rational time enclosure for the accepted inverse ellipsoid

Let \(A(u)=(1-u)A_0+uA_1\) be the positive inverse spatial matrix on an original clock edge, and \(T(u)\) the two raw Cartesian tangent rows. The true physical Gram on that edge is \(T(u)A(u)^{-1}T(u)^T\). The accepted integer coefficients permit rational evaluation of \(A\) at all 436 knots, including knots interpolated between control labels.

For each of the six symmetric entries, write \((A^{-1}-I)_{ij}=n_{ij}/d\), with \(d=\det A\), \(n_{ij}=\operatorname{adj}(A)_{ij}-\delta_{ij}d\). All seven numerators and denominators here are cubics or lower. Their values at \(0,1/3,2/3,1\) give exact rational cubic Bernstein coefficients, which can be checked at a fifth rational time. If the four denominator coefficients are positive, the entry is a convex combination of the four coefficient ratios. For a subinterval \([a,b]\), evaluate the symmetric cubic blossom at the four endpoint multisets to obtain the same enclosure on that subinterval. Combining exact endpoint supports over the time blocks preserves the stored affine matrix law. The physical interval evaluator adds \(T(A^{-1}-I)T^T\) to both its direct and its correlated Gram expressions. Static metric and world tangents are valued on the same material rectangle.

As a quick global comparison, if \(lI\preceq A\preceq hI\) at all control knots, this holds on all interpolated edges. The previously certified raw torus then gives the new whole-domain bound
\[
 E_{\rm inverse}\le\max\bigl\{1-(1-2743/8192)/h,\ (1+2743/8192)/l-1\bigr\}.
\]
The constants \(l,h\) can be computed exactly by positive-definiteness tests on the small matrices of this accepted row. The remaining physical spectrum is then checked against the frozen material tensor directly.

## Two new rolling tori from harmonic transport and independent period loads

On the anchored-density torus, an auxiliary harmonic chart supplies a tangential displacement. The Cartesian coordinates also change in two normal directions obtained from the physical area and period variations. All twelve resulting control nets were evaluated against the same frozen conformal metric. In run 49012534885 the selected net is trial 2. Its initial diameter is at most \(51714673/20000000=2.58573365\), and the two signed endpoint displacement ratios exceed 0.3087355965410 and 0.5770867000145. The original rolling proof applies to 409 intervals whose two endpoint arrays agree exactly and whose available diameter cap is large enough. All 26 other intervals passed both the continuous focal and ordered two-point tests with zero remaining rectangles. The independent material and time grid gives a maximum metric error of 0.322718967393933. The lower sampled cost 0.3180033780115561 belongs to a different trial. The source is `77f3281d`. The full output is artifact 16638891655, SHA-256 `9dc15dce7334cf0072fa672fb67f8b8de817565b015f57b1215191f03b5890f0`.

A second construction uses the seven previously saved interval ledgers for independent period and area loads. At each time knot it chooses one actual integer Cartesian net. It multiplies the resulting linear world interpolation by the positive scalar which rises linearly from \(2043/2048\) to one over the first five intervals and then stays one. Every changed knot comes after this initial ramp. The first five unscaled intervals therefore have the original reach, and the scalar is everywhere at least its initial value. The new initial diameter is bounded by \((258575411/10^8)(2043/2048)=2.5794412337548828125\). For the selected trial 1, 420 intervals inherit the original rolling bound. Both focal and ordered two-point tests closed on each of the 15 changed intervals, numbered 11, 12, 282–286, 392–394, 428–430, 433 and 434. The two signed endpoint displacement ratios exceed 0.3093078572756 and 0.5778388681157. The finite independent spectrum against the same frozen tensor runs from 0.6820544372994892 at knot 284 to 1.3181807080002974 at knot 1. The continuous whole-surface metric error of either new body needs a separate enclosure. Trial 1 is stored before the time-dependent scale in artifact 16638957362, SHA-256 `6e24b5fcccb3fcfa5210ca6cf94c85c8c73f0f77e441f1a6a7f134bf7412352c`, run 49016412335, source `f8874a67`.

## The eighth half-density torus satisfies the whole-surface error bound 337/1024

The 37 outstanding boxes at \(337/1024\) all close on the original eighth physical torus. Its 436 integer control frames, material reference endpoints, conformal coefficients and clock agree with those of the initial calculation. Across 9,797 material cells the old coverage supplied 316,697,286 positive leaves. Of the 37 unresolved addresses, seven passed the next grade and thirty had passed none. Rechecking all 37 original addresses against the first threshold took 37,695 visits and supplied 18,866 positive leaves. Every address closed, giving 316,716,152 positive leaves in total. The signed directional point enclosures, the original whole-film rolling certificate and the common fixed conformal reference therefore give
\[
 0.32726264495<E_{8}\le337/1024=0.3291015625<0.33748661233<E_{\rm physical\ donor}.
\]
This is a strict improvement of the complete registered metric. The original counts are from run 49000151097. The correction runs from the 37 exact addresses saved there, source `532fcadf`, run 49017885091, artifact 16639258600, SHA-256 `233a814b2e6644ea382a9954ac81add9cd864f54a7540f165ea4ca4426dd43b2`.

## A spatial matrix numerator with its own physical denominator

The positive spatial matrix and its time-dependent denominator were jointly re-fitted on the retained ellipsoid movie. Both act on the original three-dimensional physical world, with the material clock fixed. Two distinct positive-denominator paths improved the independent-grid error from 0.336153453894229 to 0.334290004007201 and 0.33423884693039607. The second path was retained. Its independent extrema were 0.6657725790196413 and 1.334238846930396, both at knot 4 and at different material locations. The whole-film rolling conclusion follows from the spatial cone imposed on the matrix path. The full-domain metric for this selected path remains to be enclosed. The actual saved coefficients are in artifact 16640390345, SHA-256 `517fa207f67d44eea07d0955bee98268f6f01517679d271b04dcacaadbbe08f9`, run 49018068045, source `1aa21570`.

## Exact enclosed-volume comparisons for the two new physical tori

An integer cardinal-quintic torus permits a finite check that a proposed material update changes the unmarked embedded surface. In cell coordinates \((x,y)\), the three coordinates of the position \(X\) have degree at most five in each variable. The integrand \(X\cdot(X_x\times X_y)\) has degree at most fourteen in each variable. The sum of its cell integrals divided by three is the enclosed volume with the sign specified by the material orientation. Translate or rotate the surface and its absolute volume is unchanged. A reparametrization of either orientation preserves the squared integral.

Use the fifteen rational stations \(j/14\) in each cell direction. The interpolatory integration weights solve the moment equations through degree fourteen. In the field of 65,521 elements the stations remain distinct, the moment denominators and the dyadic coordinate denominator are invertible, and all six cardinal values and derivatives can be evaluated directly. The resulting single residue is the exact rational oriented volume reduced modulo the prime. A difference between the two squared residues certifies an actual shape difference and a nonzero difference of the absolute volumes. Equal residues leave the comparison open. For a calibration net \(X=(A(u)R(v),B(u)R(v),D(v))\), direct integration of cell-polynomial coefficients gives \(\int(AB'-BA')=11820\) and \(\int R^2D'=28528\) modulo 65,521. Half their product gives the independent calibration residue 14,947. [Exact volume evaluator](../scripts/r940_exact_signed_volume_of_a_periodic_integer_quintic_torus_modulo_a_prime.py).

For the two complete rolling movies above, retain the initial and final Cartesian controls and the original five-interval scale ramp of the period-loaded surface. At intermediate knots take the actual difference of the two donor control arrays after subtracting its mean. Apply one spatial matrix on the whole array and two independent matrices under periodic smooth weights centered at the measured upper and lower material extrema. All resulting fields change the Cartesian controls before interpolation. Each changed raw interval must meet the original larger rolling radius before the early contraction. This is sufficient because every physical scale is at least its initial value. On unchanged edges both the endpoint controls and scale law agree with those of the period-loaded surface. The fixed endpoint diameter and two signed displacements therefore carry over exactly.

For an additional continuous-time check at finite material stations, the scaled tangent along each half-interval is quadratic in the local time variable. If its three Bernstein coefficients are \(U_i\), its quartic Gram coefficients are \(\sum_{i+j=k}\binom2i\binom2j U_iU_j^T/\binom4k\). Bounding these five symmetric matrices bounds every intervening physical time at that station. The whole spatial domain requires a separate enclosure. [Cartesian construction](../scripts/r940_change_the_rolling_period_loaded_torus_using_spatially_local_matrix_fields_of_its_harmonic_transport_sibling.py).

## Exact volume, unmarked separation and the rolling reserve on individual intervals

For a quintic integer net with spatial coordinate denominator \(d\), the enclosed oriented volume has a common rational denominator
\[
 Q=3(14400d)^3\operatorname{lcm}(1,\ldots,15)^2.
\]
Each scalar component has denominator dividing \(120^2d\) on one cell because both material directions contribute cardinal coefficients. Integrating each monomial in the determinant adds at most one factor of the least common multiple in each direction. The enclosed domain is contained in the axis-aligned box of the control net. If its volume bound is \(U\), the signed integer \(QV\) lies in \([-QU,QU]\). Prime moduli of product greater than \(2QU\) therefore recover the exact volume. The implementation checks one unused prime against the reconstructed rational.

For two connected closed embedded tori of reach at least \(r\), let \(h\) be their boundary Hausdorff distance after fixing any rigid motion. If \(h<r\), the inner and outer components beyond each offset of the first boundary are connected. The second bounded domain contains the deep inner component and misses the unbounded outer component. Indeed, otherwise it would be entirely contained in the collar of half-width \(h\). The collar cannot contain an open ball of radius greater than \(h\), by following the nearest normal to the nearer boundary of the collar. The second enclosed domain contains every open internal tangent ball of radius below \(r\). Taking slightly wider collars and passing to the limit handles equality at their boundary. The normal-coordinate Jacobian and the vanishing Euler characteristic give
\[
 \bigl|\,|V_1|-|V_2|\,\bigr|\le A h+|M|h^2\le A h(1+h/r).
\]
Here \(A\) and \(M\) are area and integrated signed mean curvature of either torus. An explicit area upper bound is the control box enlarged by \(r\) on each side, divided in volume by \(2r\). These inequalities hold after all rotations, translations, and reflections. [Exact integer and geometric bounds](../scripts/r940_recover_exact_enclosed_torus_volumes_and_a_rigid_image_separation_from_integer_cardinal_controls.py).

The complete \(2743/8192\) window of the shared anchored-density parent gives a direct comparison on every material point and time of either returned torus. Bernstein derivative control ranges of the parent at time zero give a per-cell lower bound on its smallest singular value. The two Cartesian derivative ranges of the difference fields give an upper bound on their operator norm on the same cell. The difference field interpolates linearly between knots. If the maximum ratio is \(a\), the length perturbation relative to the fixed material metric is bounded by \(a\sqrt{1+2743/8192}\). The early physical scale is then applied separately. [Integer derivative enclosure](../scripts/r940_bound_the_full_metric_of_a_different_quintic_torus_using_its_exact_integer_derivatives_and_a_rolling_reference.py).

The seven-donor recombination also retains more raw rolling radius on 420 original intervals than the common radius needed after its initial contraction. Let \(s_0=2043/2048\). On those intervals a new SPD spatial matrix \(Q\), acting by \(Q^{1/2}\) on the unscaled Cartesian controls, needs \(\lambda_{\min}(Q)^2\ge s_0^2\lambda_{\max}(Q)\). On each of the fifteen re-certified modified intervals the right-hand coefficient is one. For either value \(\delta\in\{s_0,1\}\), the sufficient convex condition is \(2\lambda_{\min}(Q)-\lambda_{\max}(Q)\ge\delta^2\). Write \(Q=s(t)^2I+c(t)I+\sum b_i(t)(I+e_i e_i^T)\), with the \(e_i\) unit and the nonnegative \(b_i\) and signed \(c\) affine on each interval. It suffices to check the three scalar Bernstein coefficients of \(s^2+c\) against \(\delta^2\). The initial and final spatial matrices retain the two endpoint surfaces and their original macro bounds. The physical Gram on a time interval is quartic. Its Bernstein matrices are affine in the coefficients being fitted, and bounding their Rayleigh extremes at a fixed material point covers every intermediate time there. [Physical fit with interval-specific rolling radii](../scripts/r940_use_the_actual_intervalwise_radius_slack_to_change_the_spatial_ellipsoids_of_the_period_loaded_torus.py).

## A complete fixed-metric window for the integer-shift world

The 37 original remaining material-time rectangles at \(171/512\) have all closed. The degree and tile ledgers in the original run contained 148,023,539 and 177,924,796 positive leaves at the two tighter grades, followed by 27 and 10 unresolved leaves for this threshold. Rechecking just those 37 original addresses took 17,383 visits and supplied 8,710 positive leaves. Together with the strict directed point violation of \(165/512\) on the same integer-shift world, the result is
\[
 165/512<E_{\rm shift}\le171/512=0.333984375.
\]
The complete proof has 325,957,045 positive leaves for the upper bound. Run 49018975008, artifact 16640707772, SHA-256 `885a81ebcf7e7a43f16bbfd256e6c2f5077ac3e4c87d622e9b16783596375ab1`, source `776c178f`.

## A rolling torus obtained by changing the Cartesian jets at measured strain extrema

On the three-world projection the actual selected update is the second-order field with transition width 0.075 and strength 0.04. Eighteen different true fields were priced, including third-order fields. Trial 5 passed the fresh rolling tests on all 22 changed intervals and preserves the certified geometry on the other 413. Its independent metric range on the current grid is \([0.6813100323995598,1.3161786848840393]\), with peak 0.3186899676004402. The sign and location of its lower extremum are those of the new initial surface, while its upper extremum occurs at time knot 5. Its accepted comparison uses the original projection remeasured on exactly these sites with this same clock, scale and reference tensor. The earlier value 0.317526391327394 was obtained on another grid and cannot order the two bodies. Run 49023056660, artifact 16641840105, SHA-256 `abd6c31c15aaaf63c0561a0c75782353d868fc61708277d8c7966e0afdeb1117`, source `f570942a`.

The independent two-end inverse-ellipsoid calculation also verified a stronger raw rolling diameter proxy \(129347507/50000000\) on its first time interval. In run 49018557936 the selected rational matrices were written before an array Boolean failed serialization in the last summary. The [recovery](../scripts/r940_restore_the_selected_two_endpoint_inverse_ellipsoid_from_its_saved_rational_matrices_and_reprice_only_that_movie.py) reads those matrices and validates the chosen source, diameter, signed endpoint witnesses and rolling transfer. It recomputes the missing independent fine price on the saved selected and donor movies. No inverse-matrix direction is re-solved. The original output is artifact 16640638623, SHA-256 `57e4ecb7671b3013b31a40012527ffb6ae07be4d91b1e07bd6606e47836391dd`.

## The accepted matrix-chord torus differs on exactly one of 435 time intervals

The saved matrix-valued chord trial 9 now has its own complete rolling certificate. A representable upper bound on its initial diameter is \(2586816506157/10^{12}\). The true initial-only change leaves 434 Cartesian intervals equal to the integer-shift donor. On its one changed interval, the focal calculation made 26,537 visits and the full ordered two-point calculation made 148,820 visits, both with zero remaining boxes. Its own signed endpoint tests passed. The earlier fine-grid figure was 0.3198296995016361. With the same material tensor, the strict \(165/512\) violation on donor edge 6 also applies to this new body. All edges 1 through 434 already satisfy \(171/512\). The [remaining spectral calculation](../scripts/r940_bound_the_single_changed_spectral_interval_and_exact_volume_polynomial_of_the_matrix_chord_torus.py) starts at every one of the 9,797 material cells of edge zero. Run 49026217407, artifact 16641658193, SHA-256 `c12a36bfc46af2e3737af1fa8c851b47566cf9c56dc6349007a14425993d25b7`.

For this pair of certified embeddings the two signed enclosed volumes are cubic in the first edge's interpolation parameter. They agree at its final knot. Their difference is \((1-t)q(t)\) with \(q\) quadratic. The program also evaluates the two exact volumes at \(0,1/4,1/2\), reconstructs \(q\) and checks its interior extremum. This tests physical shape directly on the entire interval uniform in the material registration.

## The curvature-matched cubic disk and its transition on the refined torus

Two complete Cartesian changes fitted 77 common control points and their proper integral pose to the same interior material disk of radius \(6999/10^6\). On all three time edges 1, 2 and 434 the restrictions are exactly congruent. The large surrounding transition raises the measured upper Gram ratio to 43.45442669532332. The smallest reported peak among the tested attenuated variants is still 1.0952785128414928. No proposed disk or attenuation completed both the physical selection and its rolling checks. This identifies the wide extrapolation from the target cubic as a difficulty for the actual refined torus. The unchanged rolling parent remains the input for a direct fit to its stored physical patches. Run 49025690064, artifact 16642010756, SHA-256 `05ed8c6e99ae72c6ebd0b43ad03f2cd2ab481055b9819868aad41dd68f68d113`.

## The three-world matrix projection has a directed point above its earlier sampled error

Against the fixed material tensor the first complete classifier on the projected world visited 709,114,516 rectangles. Its terminal grades are 142,201,536, 212,448,761, 8 and 62. On slab 4, the material point in cell \((34,65)\) with local coordinates \((0.99993896484375,0.31243896484375)\) and time fraction 0.9820556640625 strictly violates \(329/1024\). Thus the earlier independent-grid value 0.317526391327394 lies below the continuous maximum. The two wider thresholds \(2687/8192\) and \(1371/4096\) respectively have 70 and 62 original addresses pending. Run 49018254648, artifact 16642353025, SHA-256 `8696a94764e670f80dd41891d6568224d2690a9b437a7aa70b82087a132bce53`.

The physical late scale ranges from one to \(1025/1024\). On each remaining box let \([l,h]\) enclose its true range and let \(c\) be the fixed reference multiplier. A check on the unscaled controls with a dyadic \(c'\) and error \(e'\) certifies the desired physical window if \((1-e')c'l^2\ge(1-e)c\) and \((1+e')c'h^2\le(1+e)c\). The continuation rounds the raw tolerance down, checks both relations with exact rationals, and retains the already certified positive leaves of the original scaled classifier. A negative test of the tighter raw window is only a reason to subdivide its particular address. [Scale-aware continuation](../scripts/r940_finish_the_actual_late_scaled_material_rectangles_of_the_three_world_cartesian_projection.py).

## A spatial matrix transfer changes the enclosed volume of a certified rolling torus

The two input movies carry the same marked coordinate grid, initial product, 9 by 11 logarithmic conformal tensor and 436 time knots. The harmonic chart surface supplies the displacements, and the seven-load surface supplies the initial geometry, end geometry and positive early scale. At each differing interior knot before 420 we applied spatial matrices to the difference of their actual integer Cartesian coefficients. The search tested two parameterizations, three amplitudes and two last active knots. It kept trial 0 after a finer, separately sampled two-sided Gram comparison. The spectrum on that grid was [0.6830570069524983, 1.3156835466260475], with error 0.31694299304750173. A complete continuous-material Gram certificate for this new surface is still open.

The changed slabs were 0 through 12 and 282 through 285. Every one returned zero unresolved focal boxes and zero unresolved ordinary two-point boxes. The other 418 retained both literal adjacent nets, the physical time scale and the rolling certificate. The newly checked slabs paid the unscaled radius before composition with the early positive scale. Both endpoint nets and endpoint scales are identical to the seven-load parent. Thus the new movie retains its initial diameter bound 2.5794412337548828125, its complete rolling radius at least 0.25794412337548828125 and both directed endpoint bounds greater than 0.30930785727 and 0.57783886811 times the initial diameter.

Enclosed volume gives a second distinction independent of the material registration and of the orientation of a rigid pose. In local cell coordinates the divergence formula has integrand $X\\cdot(X_u\\times X_v)/3$, of degree at most 14 in each variable for the stored tensor-product quintics. We integrated each actual cell over the prime field with 15 nodes per variable and independently validated the rule on an exactly integrated separable periodic net. The coordinate and quadrature denominators are invertible modulo 65521. At time knot 285, the seven-load parent and the harmonic chart donor gave residues 19700 and 15473, respectively. At time knot 9, the selected new surface and the direct parent gave 63185 and 57006. In each pair the squares differ modulo 65521, hence the exact absolute volumes differ over the rationals. Both dates are after the early spatial scale returned to one. This compares actual unmarked images across the specified movies at each common date.

The actual run was 49031214939, job 150815402301, artifact 16643611064 with SHA-256 `c4833b20165b8eae9f1dd0847a01bad4db6f2466aaf8adfcb29b43fd6caf489b`. [World and source manifest](../computations/r940-integrated-bour-return-and-soft-physical-fields-20261208.json) at commit `8cd61e6c`. The new construction after the failed cubic continuation fits the actual two stored patches to one rational rigid pose. It enforces integer coefficient identities on all 36 functions active on one whole material cell and checks the surrounding complete surface separately.

## An all-time interval on the actual inverse-matrix surface and its 51 remaining boxes

The inverse-ellipsoid surface uses the previously saved choice 0 and the original marked Cartesian net. Exact rational spectral comparisons at all coefficient knots place the positive matrix $A$ between $(1040217/1048576)I$ and $(1052771/1048576)I$ on every intervening time. Its induced form is $T^T A^{-1}T$. The complete prior two-sided tensor window therefore gives this distinct physical surface the full-material, all-time upper error bound $119821/346739$. Its fully covered rolling radius exceeds 0.25805980543521 and its two directed marked motions exceed 0.30869280987154 and 0.57707921473950 times the initial diameter.

Direct comparison against the true inverse was considerably sharper on most of the domain. The native run made 741,210,278 visits. Its four final grade counts were 370,698,185, 4, 2 and 45. At tolerances 2659/8192, 2687/8192 and 1371/4096 the unresolved counts were 51, 47 and 45. No point violation was recorded. The positive grade on each processed box remains available at all larger tolerances. The actual run was 49027416467, job 150803130758, artifact 16644480045 with SHA-256 `e0aad51af3bd3fa78abc13a921cd77fa4858fbea92c86989b5cb295b83551577`.

For the remaining boxes the centered-minor test can use the spatial derivatives of the actual form $T^T A^{-1}T$ and its time derivative. On each physical edge $A'$ is a constant rational matrix, and $(A^{-1})'=-A^{-1}A'A^{-1}$. The stored Bernstein intervals enclose every component of $A^{-1}$ on the box. Sandwiching the input derivative by the enclosed matrix accounts for the rotation of its eigenspaces. The scalar conformal target and its two material derivatives are the same ones appearing in the original tests.

## Exact enclosed volumes separate the chart-loaded and period-loaded surfaces by a definite distance

The closed harmonic-chart surface and the seven-load surface have fully paid rolling balls on every slab. Both are compared with the same frozen material tensor. We bounded the actual new tangent on each of the 97 by 101 material cells against the signed derivative of the globally certified anchored surface. Each Cartesian difference uses integer derivative bounds from the tensor-product cardinal-to-Bernstein transform. The positive singular-value floor for the original initial frame is refined by de Casteljau subdivision whenever its coarse bound vanishes. Taking the convex hull of adjacent true scaled endpoints, or bounding the positive physical scale separately, covers intervening times. The resulting conservative complete errors are less than 0.352951 for the chart-loaded surface and 0.430271 for the seven-load surface. These complement their lower sampled errors.

At each of three knots the signed volumes were reconstructed over the rationals, then compared in absolute value. For the integer spatial denominator $d$, the common volume denominator divides $3(14400d)^3\\operatorname{lcm}(1,\\ldots,15)^2$. The Chinese remainder modulus exceeded twice the bounding-box volume times this denominator. A further independent prime checked each recovered result. The seven-load surface used its true early spatial scale, cubed for volume. For two closed rolling tori at Hausdorff distance $h<r$, their difference of enclosed volumes in absolute value is at most $Ah(1+h/r)$, where one may take the smaller valid area upper bound for the two tori. The area bound follows by enclosing the two-sided tube of volume $2rA$ in the expanded Cartesian control box. This calculation includes arbitrary rigid motions and arbitrary reparameterizations.

| Time knot | Difference of absolute volumes | Lower bound for the distance under all rigid motions |
| --- | ---: | ---: |
| 0 | 0.02275847344195 | 0.00051597840963 |
| 429 | 0.00988208996951 | 0.00017665825160 |
| 435 | 0.00214951851344 | 0.00003790549184 |

The middle column is rounded for display. The final column is rounded down. Each row compares the two different movies at the same knot.

A third actual surface changed the spatial metric of the seven-load movie at interior knots, using the real rolling allowance on each slab. Its matrix $P(t)$ adds positive directional forms and a signed scalar to the old positive scale squared. The program checked the scalar allowance at both endpoints and at the middle Bernstein control of each quadratic. Thus its positive spatial square root yields another complete 435-slab rolling surface, with the original endpoint shapes and scales. An independent sample accepted matrix choice 0. Its inherited all-material, all-time error is at most $88026166385223416936377654064329530444614002560562211900941/201885599195623461583806829788778346584084350169257225486336<0.436021$. The 0.3181807080002972 value printed beside the selected index is the sampled seven-load **parent** under the comparison used here.

Run 49033705780, job 150823450763, artifact 16644158274 with SHA-256 `180bc238ab00d4beaee6278fad00023462906f9505ca8a22df76cfc3a125f542` retains the exact volumes, rational Hausdorff lower bounds, with their residue checks, and the selected rational matrix coefficients.
