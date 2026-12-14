# Whole matrix constraints for the free quartic controls

Use the [first physical table of 285 controls](./R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#all-285-physical-bernstein-controls-allowed-to-move). The issue in the deeper steps was the gap between the costs at the old selected directions and those of the actual updated surfaces. The following local projections keep complete signed matrix constraints at a selected set of labels and times. They are exact projections in a split linearized problem, with no claim of global nonlinear convergence.

## Simultaneous spectral projections at the true physical contacts

For the first 285-row table, allow **all** interior time controls and all endpoint rows to change, sharing each interior knot and restricting the last row to the symmetric subspace. At a sample point whiten by the reference two-frame. Identify a symmetric matrix with the triple
$$
 (a,x,y)\longleftrightarrow
 \begin{pmatrix}a+x&y\\y&a-x\end{pmatrix}.
$$
The Euclidean quadratic cost of a triple is half its squared Hilbert-Schmidt norm. For the two whitened physical derivatives $u,w$ and a variation $U,W$ their exact Gram derivative in these coordinates is
$$
 (u\cdot U+w\cdot W,\ u\cdot U-w\cdot W,\ u\cdot W+w\cdot U).
$$
In the exchanged half the last component changes sign. The variation at a time $\tau$ of a link has the five quartic Bernstein weights $\beta_k(\tau)$ on its five controls. Each incidence in the split linear problem has factor $\sqrt{\beta_k}$ on the physical variation and another $\sqrt{\beta_k}$ on assembly. The sum of squares of the assembly weights is one.

At each selected label take four upper and four lower matrix contacts. For each sign $\sigma_i\in\{1,-1\}$ take the first two largest violations at the current fitted tensor, exclude their neighborhoods in the same half of the sampled clock, then take two more competitors. The complete matrix enters the next step. For tolerance $e$ and comparison $I+z$, write $H_i=G_i-I$ and $B_i$ for the Gram derivative. In a local physical increment $x$ the signed order condition becomes
$$
 \sigma_i(H_i+B_i x)-eI+c_i z\preceq0,\qquad c_i=-\sigma_i-e.
$$
In terms of a cumulative displacement, subtract the linearization offset from $H_i$ first. This is an exact matrix constraint on the linearized position problem. It is used to produce new real positions, whose nonlinear Gram matrices need separate tests.

For a triple $y=(a,v)$ with $r=|v|$ set $p=(a+r)_+$, $q=(a-r)_+$. The projection onto the positive cone is
$$
 \Pi_+(y)=\big((p+q)/2,\,(p-q)v/(2r)\big)
$$
with zero second entry at $r=0$. Indeed the eigenvalues are $a\pm r$ and projection clips them separately. With the tensor incidences $c_i z$ represented as separate variables $t_i$, their common least-squares projection on the sharing subspace is $t_i=c_i(\sum_j c_j t_j)/(\sum_j c_j^2)$. At a signed residual $R_i$, including that incidence, the smallest Euclidean correction to the lifted constraint subtracts $\Pi_+(R_i)/2$ from the tensor incidence and $\sqrt{\beta_k}\Pi_+(R_i)/2$ from each physical incidence. The divisor is $1+\sum\beta_k=2$. This permits simultaneous changes of both eigenvectors at every projection, with a single comparison shared by the eight selected signed rows.

## Eliminating the common comparison inside the projection

For the same lifted physical incidences one can instead minimize over the common comparison **inside** the local projection. Let $R_i$ now omit the free tensor. At a fixed $z$ the closest corrections subtract $\sqrt{\beta_k}P_i$ from the physical incidences of constraint $i$, where $P_i=\Pi_+(R_i+c_i z)$. This follows by Cauchy-Schwarz and $\sum\beta_k=1$. Thus the remaining problem has only three real variables, regardless of the number of active poses.
$$
 f(z)=\tfrac12\sum_i\|\Pi_+(R_i+c_i z)\|^2,\qquad
 \nabla f(z)=\sum_i c_i P_i .
$$
The formula is the gradient of squared distance to the negative cone. The function is convex and coercive because both signs occur. If a unit limit direction of $z$ gave zero leading term then both signs of that direction would be negative semidefinite. Therefore a minimizer exists and its physical projection is unique by strict convexity in the physical corrections. The minimizer in $z$ can fail to be unique.

At an indefinite triple $(a,v)$ let $u=v/|v|$. The derivative of the positive part is
$$
 \tfrac12(1,u)(1,u)^T+
 \frac{a+|v|}{2|v|}\begin{pmatrix}0&0\\0&I-uu^T\end{pmatrix}.
$$
On the positive or negative definite regions the derivative is respectively the identity or zero. Multiply each derivative by $c_i^2$ and sum to obtain a Newton matrix. The numerical code uses limiting derivatives on the boundary, diagonal regularization and backtracking.

There is a direct error bound on the physical projection even with a singular Newton matrix. Put $b=\sum c_iP_i$ and $S_i=P_i-R_i-c_i z\succeq0$. Add $E_i=\Pi_+(b)/(1+e)$ to one upper contact and $E_j=\Pi_+(-b)/(1-e)$ to one lower contact, with zero additions elsewhere. Then $Q_i=P_i+E_i$ are positive semidefinite with $\sum c_iQ_i=0$. The corrections $P_i$ minimize squared cost among the corrections for the chosen $z$. The feasible dual value $\sum_i\langle Q_i,R_i\rangle-\frac12\sum_i\|Q_i\|^2$ follows by minimizing the Lagrangian in each physical incidence and in $z$. Since $\langle P_i,S_i\rangle=0$ the primal minus dual cost is
$$
 \tfrac12\sum_i\|E_i\|^2+\sum_i\langle E_i,S_i\rangle .
$$
Twice this bounds the squared error in the projected physical incidence vector by strong convexity. The two contacts receiving the corrections can separately minimize their inner product terms. This is an exact mathematical bound with exact inputs. A floating evaluation of it in the search supplies a diagnostic, and cannot certify either the entire physical path or the inactive constraints.

## The first 79208 signed matrices on the free quartic controls

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/94dc26c5014c9ec7b418596b03ae0fcbb0945d30/topics/visible-flex-new-mechanism/scripts/r940_full_matrix_cone_projections_on_the_true_quartic_controls_with_movable_local_metrics.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/94dc26c5014c9ec7b418596b03ae0fcbb0945d30/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49307029216](https://github.com/Rogerhu12/math-research-public/actions/runs/49307029216), job 151714131605. Archive 16768100503 SHA-256 ae33e23d180f72fa3843acc7e141cfdfeb0237ec41cbe3d7035370381eeb6d42. The cone-quartic.npz SHA-256 is 5cf578fd158eacc543b322d6b05ccbbecf14450f16b7cdb5ed8bf08fc33ceb27, control digest f33abd3f0362c2fa11b5e027233e160a27e2092929ce202cf0a9014941e4c470.

The source reads the first physical table of 285 controls, before its separate compact repairs, with row-major little-endian binary64 digest 6d8ad583b9fefbe9eb48a0aeb1eebdca50e45bc7b297ae11a64257aa31e28193. The target in the update is 73.5 ppm, the regularization input is .28, and each proposal gets 125 solver iterations. All old selections are retained. The count of 9901 selected labels includes repetitions. A comparison of step fractions $0,.08,.16,.32,.64,1$ uses the actual updated positions on the same 600 by 5 by 9 grid throughout, with a price of 75.558285 ppm on the starting table. The next set of competitors is sought on a *longer* trial step $\min(1,\max(.28,1.8s))$ for accepted fraction $s$. Thus a zero step can still expose fresh constraints.

| Separation grid | New labels | Signed matrices so far | Accepted fraction | Comparison ppm |
| --- | ---: | ---: | ---: | ---: |
| 360 by 3 by 6 | 341 | 2728 | .08 | 75.427871 |
| 420 by 4 by 7 | 596 | 7496 | .08 | 75.426004 |
| 480 by 4 by 8 | 765 | 13616 | 0 | 75.426004 |
| 540 by 5 by 9 | 2325 | 32216 | .16 | 75.247937 |
| 600 by 5 by 10 | 2860 | 55096 | .16 | 74.965459 |
| 720 by 6 by 11 | 3014 | 79208 | .16 | 74.795746 |

The 960 by 9 by 14 audit returns **76.28029145 ppm** at $(v,\phi)=(.26914444444,.62013729985)$, with sampled focus .999323628 and maximum displacement .000124842371. The validation digest is 9b0310c31809eadebcd8378cab8fff977beefd30b4b85aecea329087a4a1faf9. The audit using the ordinary middle tensor instead gives 120.963714 ppm. Even after taking full signed matrices at all selected contacts, the finer grid costs about 1.48 ppm above the final step-selection grid. The price on that coarser grid would give a misleading improvement over the independently certified 75.75 ppm motion. These numbers give no continuum enclosure and the metric is still allowed to move in the search.

## Recovering all 285 real time controls without retaining their full Jacobians

The preceding updates allow a starred time to have no influence on a material point if its signed matrix was never selected there. The following change makes it possible to visit **every** time of the quarter-link grid at **every** sampled material point in the split normal equation. It also allows direct verification of the physical adjoint and of the recovered positions.

Fix the current motion, including the 123 compact terms, with the added degree-four displacements, and take one half of its time domain. Use the 285 displacement values at $i+j/4$ as independent variables, including the single copy of each joint, with the last pose restricted to the exact exchange subspace. This is a linear bijection onto the position control space. In fact, on each of 71 links, let $T_{jk}=\binom4k(j/4)^k(1-j/4)^{4-k}$ for $0\le j,k\le4$. The kernel of $T$ is zero by the five distinct roots test for a quartic. The first and last rows copy the endpoint, so that $T^{-1}$ gives compatible adjacent controls and preserves the middle constraint. The whole path is then determined. Its intermediate price needs a separate test.

For a triple $q=(a,x,y)$ and whitened derivatives $u,v$ let $J,K$ denote the linear maps that send the physical displacement coefficients to the first and second whitened derivatives. All spatial maps, including their pole terms, are shared by time columns. The triple derivative $B$ has Euclidean transpose
$$
 B^Tq=J^T((a+x)u+yv)+K^T((a-x)v+yu).
$$
This follows by expanding the three dot products above. Given the signed right sides $r^+,r^-$ for a single time and a label, the two signed increments are $B\xi,-B\xi$. The contribution to the normal equation is $2B^TB$ on the left and $B^T(r^+-r^-)$ on the right. The left side is exactly the full Frobenius convention with diagonal entries and $\sqrt2$ times the off-diagonal. It can be factored once per time, including the separate geometry penalties. The right side can be formed for all 285 columns by sparse multiplication with the same six scalar derivative matrices. This avoids retaining 285 copies of the signed Jacobians.

For each pair of reflected material positions, place the 285 triples and their partners, with the reflected off-diagonal negated, into one group of 570. Duplicate with both signs to obtain 1140 matrices. Negating the off-diagonal for the reflected partner is an orthogonal involution, so this regrouping preserves Euclidean lengths for a grid avoiding a self-reflected angular station. The three-variable common tensor minimization above applies without any change of dimension or selection of contacts. Only its number of terms changes. The sign copies are distinct split variables and agree up to sign again in the physical projection. Newton iterations, regularization and the addition of the quadratic term of the Gram matrix at the previous step are numerical choices. No exact solution of the nonlinear equations or of a continuous-time projection follows from this identity.

## One global quartic projection for all 569 eighth-link samples

Separate the spatial and temporal constraints before factorization. Let $P$ be the $569$ by $285$ interpolation matrix evaluating the same cardinal quartics at $j/8$ on each link, counting joints just once. Its even rows form the identity. The intermediate physical variables now consist of 569 rows of displacement coefficients. Each derivative block, including that for the last symmetric pose, can be factored independently.

For any *single* positive definite spatial matrix $D$ use the time-copy cost
$$
 \sum_{i=0}^{568}(X_i-Y_i)D(X_i-Y_i)^T.
$$
The nearest shared quartic to $Y$ is
$$
 X=P(P^TP)^{-1}P^TY.
$$
Indeed write $X=PZ$. The normal equations are $P^T(PZ-Y)D=0$, so $D$ cancels, and $P^TP$ is invertible because of the even rows. This remains one joint projection across the whole half, even for a penalty with coupled angular and radial derivatives. Projecting each link and averaging its ends afterward would give a different map. The exchange symmetry remains in the last spatial block, and the time-copy block imposes only the shared quartic condition.

Concretely a split step with time state $Y$, projected state $X$, and penalty $D$ adds $D$ to each spatial normal equation and $D(2X_i-Y_i)^T$ to its right side. Compress the resulting physical rows by $(P^TP)^{-1}P^T$ and convert each set of five cardinal values back to true Bernstein controls. At finite iteration the compressed last pose may need to be projected again onto the exchange subspace. All prices used for step selection must then be recomputed on that recovered physical motion. The original linear algebra applies to a split linearization, so finite transpose defects, time-copy errors and changes of the quadratic terms are recorded as diagnostics.

## Local elimination of 14196 common comparison tensors

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/0004bf1fd70b34e6937e49dde29ddb665d3616a3/topics/visible-flex-new-mechanism/scripts/r940_a_three_variable_newton_elimination_inside_each_material_matrix_projection_on_the_quartic_sphere.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/0004bf1fd70b34e6937e49dde29ddb665d3616a3/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49308561908](https://github.com/Rogerhu12/math-research-public/actions/runs/49308561908), job 151719588100. Archive 16767324145 SHA-256 d9e991d6d7c7fa7b0b149404c4b8c950b9fa7a8084b3b98307f7e296317326ba. The reduced-quartic.npz SHA-256 is 8e4f05e8d1674c5c9633c03ea6aed737eb2ed6df63ee2dc27d96535dfc541fb6, control digest 589fdc454008bedfa2ce4dbdffb1dcb7a316fdc8212925df2d06311762c5df66.

Use the initial 285-row table of the 79208-matrix trial. The preliminary run 49307683448 omitted the positive-cone helper from the error diagnostic. The source above restores it. Solve the three-variable projection at every update with 98 splitting iterations per proposal, target 72.5 ppm and regularization .16. The 25 logged projection checks have gradient norms at most $3.32\cdot10^{-10}$ and physical projection error diagnostics at most $1.46\cdot10^{-7}$ in unscaled units. The last reported check at iteration 80 of the fifth proposal gives $6.49\cdot10^{-13}$ and $9.63\cdot10^{-9}$ as corresponding upper roundings. These are floating evaluations.

The successive signed matrix counts were 19872, 40952, 61928, 87232 and 113568. On the 560 by 5 by 9 step grid the price falls from 75.558286 to 75.189777 ppm with fractions .05, 0, .05, 0 and .1. In contrast, the five full steps would give 85.86433, 92.67648, 96.87085, 82.88864 and 80.67937 ppm. The independent 960 by 9 by 14 evaluation is **76.404196 ppm**, at the same $(.26914444444,.62013729985)$ as in the split comparison run, with sampled focus .999595898 and displacement .000123399. The audit digest is 55a3b7d83f2f4d3ce451168cf12266fae97e8a56ec5793ba7ceb11ada8c54597. Smaller inner projection errors did not give a better observed outer price in this trial.

## Full 4651200-sign check at the 285 cardinal positions

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/729efc2f81ae09bae6b821a34e0ffdc36abc3474/topics/visible-flex-new-mechanism/scripts/r940_entire_material_grid_projection_at_all_quarter_link_times_of_the_physical_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/729efc2f81ae09bae6b821a34e0ffdc36abc3474/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49321515650](https://github.com/Rogerhu12/math-research-public/actions/runs/49321515650), job 151765814349. Archive 16773702579 SHA-256 04e16d85691fb9a966325babe6c05ec0a2ba05677e526034ab4b391c4de37a9d. The whole-grid.npz SHA-256 is 24f2ae0a087b8366a76a39259aded1ba1c735085a05273a1b41a91a04a3a1c7b, control digest f33abd3f0362c2fa11b5e027233e160a27e2092929ce202cf0a9014941e4c470.

The first execution 49320057611 missed the compression of the final right side to the last 828 exchange columns. The second 49320634077 stopped at the quadratic-term assertion when the mask amplitude overwrote the focal row weight. The cited source projects both sides, uses distinct names for those amplitudes and checks the focal row weight.

There are 8160 full-grid labels including both sides of the sampled octant, 285 cardinal times and two signs per time. Group the 4651200 sign constraints in sets of 1140. A nested 20-interval angular partition with 29 radial knots supplies 1629 free coefficients per time before exchange. The random adjoint check passed and the tested prolongation error on six jets of a sine coefficient vector was below $6\cdot10^{-10}$. The spatial solve uses regularization .00035 and the trial target 65 ppm. In 80 iterations the sampled root mean square of the positive eigenvalue excesses above this target fell from .83977 to .14031 ppm. This average includes the zero excesses. The maximum price against the current iterated comparison was still 86.36464 ppm. The quadratic term reached about 1.96 ppm in triple coordinates.

Using the initial signed-matrix table, the larger of the 540 by 5 by 8 whole price and 960 by 9 by 14 belt price for the seven fractions $0,1/32,1/16,1/8,1/4,1/2,1$ was respectively 76.28029, 76.52282, 78.09972, 82.25103, 91.52849, 111.29931, 153.11845 ppm. The selected fraction was **zero**. The file therefore stores the unchanged table as x and the separately rejected increment as proposal with digest 212907f836d6a6a3f3a4027b799df61bc85679e6a26c8074b4b3d09b8f3c8eae. For diagnosis only, the independent whole 960 by 9 by 14 audit applied a one-eighth step and obtained 82.205777 ppm with focus .99942127, audit digest 0d9239e9886885ee9fd61404111d8a53b735e1a5f284725f0777cafbf0b028bf. No change of the certified input is made.

## The shared dual of the physical pressure update

Use the actual physical tests selected on the 285-control motion, including the alternate contacts, focal rows, size rows and extra independent limits on one pose at a time. Write $x_i$ for a correction **from the current accepted position coefficients**. The end row is already restricted to the exchange subspace. Combine every occurrence of a physical control in a given test before taking a transpose. In particular, two directional contributions can cancel on the same control. Let $A_i$ be the resulting map into the row space with zeros elsewhere, $b$ the current excess over the requested thresholds, $\chi$ the indicator of the common-metric rows and $R_i$ a positive definite cost matrix. Consider the finite linearized problem
$$
 \min\quad \frac12\sum_i x_i^TR_i x_i+\kappa u,
 \qquad b+\sum_i A_i x_i\le u\chi,\qquad u\ge0.
$$
The geometric constraints get none of this slack.

For $\lambda\ge0$ with $\lambda^T\chi\le\kappa$, minimizing the Lagrangian over $x,u$ gives the dual lower bound
$$
 \lambda^Tb-\tfrac12\lambda^TK\lambda,\qquad K=\sum_i A_iR_i^{-1}A_i^T.
$$
Specifically each minimizing increment is $-R_i^{-1}A_i^T\lambda$. At these increments the actual **linearized** excesses are $b-K\lambda$. Thus both the derivative and the lower bound can be evaluated with the same independent spatial solves. If all geometric entries of $b-K\lambda$ are nonpositive then the candidate gives the primal upper bound
$$
 \tfrac12\lambda^TK\lambda+\kappa\max(0,\max_{j:\chi_j=1}(b-K\lambda)_j).
$$
If any geometric entry is positive, this expression is only a trial price. In particular the lower bound is specific to the stated quadratic cost and current finite linearization.

For any positive diagonal scaling $\lambda=Dy$, let $d_j=D_{jj}$. The Euclidean projection of $v$ in the $y$ variables uses $(v_j)_+$ on the geometric rows. On the common-metric rows it uses $(v_j-\theta d_j)_+$ where $\theta=0$ if the budget holds already, and otherwise
$$
 \theta=\max_{k\ge1}
 \frac{\sum_{j\le k}d_j(v_j)_+-\kappa}{\sum_{j\le k}d_j^2},
$$
ordering these rows by decreasing $(v_j)_+/d_j$. Indeed the optimality equation $\sum d_j(v_j-\theta d_j)_+=\kappa$ has exactly one positive solution when the budget is exceeded. For each prefix the displayed ratio is at most that solution, with equality on the active prefix. This gives a direct projected-gradient step on the negative dual. The new real positions still need fresh tests with the true nonlinear Gram matrices.

## Full 18572160-sign check with shared time consistency

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/78ae62df563aecb04a3e28c8a5496c7a15728765/topics/visible-flex-new-mechanism/scripts/r940_couple_all_material_sites_and_eighth_link_time_stations_through_a_common_quartic_space.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/78ae62df563aecb04a3e28c8a5496c7a15728765/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49323547940](https://github.com/Rogerhu12/math-research-public/actions/runs/49323547940), job 151773095035. Archive 16774881405 SHA-256 3fc020c0cdc90ee45e171edd809fef5e5d56e4749f92f34b3454195c5941cac0. The whole-eighths.npz SHA-256 is 52efea738d57bcf644289ad01cfdca90cff97f2aa0862a2df02df0faf8cae212, control digest 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe.

Use the [accepted two-grid field](./R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#double-grid-step-acceptance-on-the-full-quartic-position-table). There are 16320 full-grid material labels, 569 physical times and 18572160 signed rows. On a nested 1629-variable spatial correction at each time the temporal penalty is .09 times the shared differential norm, the spatial regularization .0014 and the selected target 71.8 ppm. After 86 updates the rms positive excess fell from .100852 to .009127 ppm and the worst signed price against the iterates was 75.939590 ppm. The largest final time-copy error in coefficient units was $2.20\cdot10^{-7}$ rounded up. Exchange projection after the temporal least-squares recovery cost $4.27\cdot10^{-12}$ in the extended coefficients at the last station.

After conversion back to the actual physical quartics the larger of the 640 by 5 by 8 whole grid and the 1080 by 10 by 16 belt on $64\le k<82$ returned 75.123524, 75.184438, 75.245547, 75.502570, 76.923749, 80.792642 and 89.211937 ppm at fractions $0,1/32,1/16,1/8,1/4,1/2,1$. The first three maximizing labels all had $(v,\phi)=(.2408,.63122741280)$. Again **none of these positive fractions was accepted**. The unmodified table is stored as x. The tested correction proposal is stored separately with digest e3679af3f79a6ffc2e45bec7fbe365ce89713a669e921e9d205d4beee14eee9f. The independent full 1080 by 10 by 16 audit at fraction $1/8$ gives 75.502573 ppm and focus .999970465 with digest 1e7ecee84fe67fba0c242296ff42c36f74eba5c456f3ed356f836d4a92795ba7. Thus even the smaller rms and shared time correction do not show descent at the pressure maximum.

## Full signed matrices with a second high-resolution acceptance grid

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/18a3dc8495868fd37b71ddd756b6a7765296cdfa/topics/visible-flex-new-mechanism/scripts/r940_signed_matrix_steps_on_two_grids_from_the_first_complete_cone_table.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/18a3dc8495868fd37b71ddd756b6a7765296cdfa/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49316238318](https://github.com/Rogerhu12/math-research-public/actions/runs/49316238318), job 151746899111. Archive 16777161285 SHA-256 9e9002aaefc8cb7b1c4e75f55e8f2f2a6a046626fa0fd87f3aeb60d22786ce2e. The signed-belt.npz SHA-256 is 3a613ed1d15423e61c8d7c107d8e4b9cc1a12e2e7d945e84515c46a5daf789be, control digest f661c2161157614eda80a18b60c56e8033a7cd7d7654daf7e81263e408bd9ed7.

Restart from the 79208-matrix table, retaining the same 285 physical control rows, and change the operating point at each phase. The extra grid on $72\le k<81$ has 960 angular intervals, 9 samples per radial cell and 14 time subdivisions. The first grid for step acceptance is 600 by 5 by 9. Take the maximum of their actual nonlinear prices. With 110 inner iterations, target 73.2 ppm and regularization .22, the signed matrix counts in the five updates are 3656, 17000, 36456, 57224 and 79904. The accepted fractions .5, .25, .125, .125, .125 take the initial 76.280290 ppm to 75.406091, 75.174242, 75.088503, 74.862739 and 74.721195 ppm.

The independent 1080 by 10 by 16 grid returns **75.13352411 ppm** at $(.2312,.41887902048)$, sampled focus .99970219, displacement .000127347, normal variation .00244516, initial radius 1.49322102 and gap .89648647. Its audit digest is 86246d72fdd54c6f1ec91dacc011f4cd473bafe82b483708ed430ff2c26d9ae7. The same grid gives a slightly smaller 75.123521 ppm for the [scalar supporting-row updates](./R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#double-grid-step-acceptance-on-the-full-quartic-position-table), but at $(.2408,.63122741280)$ with a larger focus. These are two distinct 285-row physical positions in exactly the same basis. Both comparisons still use sampled free metrics.

## Mixing both physical search results before the maximum

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/65216b18d7663524262ad57d4bee1fef847582d6/topics/visible-flex-new-mechanism/scripts/r940_mix_two_full_unrounded_quartic_tables_before_paying_the_independent_metric_and_focal_prices.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/65216b18d7663524262ad57d4bee1fef847582d6/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49330260335](https://github.com/Rogerhu12/math-research-public/actions/runs/49330260335), job 151797156918. Archive 16782475481 SHA-256 3c980694e35da83ee79ba4e2b1c87713d41ec59c930635204acbe04d483ab1de. The mixed-controls.npz SHA-256 is 36b7dfd2a3c0d020a219df81dc94891fc14a424a6dc0c48edab1444ea9a2a0a3, control digest 2bdd1d61587d633c78f9bde158c5d30c461f5ef24bc0ad997d5d29dbc86432d8.

The preliminary run 49329856180 stopped before evaluation at obsolete solver argument reads. In the corrected source the input positions are the scalar-row table of digest 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe and the full-matrix table of digest f661c2161157614eda80a18b60c56e8033a7cd7d7654daf7e81263e408bd9ed7. Take the first plus $s$ times their difference, in the direction of the second. Each sampled Gram matrix is quadratic in $s$, so the three physical evaluations at $0,\tfrac12,1$ determine its full dependence. At each of the 17 choices $s=j/16$ compute the free price again. Interpolation of the separate prices would not test the resulting position.

The 740 by 6 by 10 whole grid rises from 74.804107 to 75.175299 ppm. The 1080 by 10 by 16 grid on $48\le k<86$ falls from 75.123526 ppm to 75.096320 at $s=11/16$ and then rises to 75.133519. Their maximum is minimized at the same tested fraction $11/16$. A new 1200 by 11 by 16 whole audit gives **75.136688 ppm**, with a maximizer at $(.12199090909,.24478242759)$, sampled focus .99955964, displacement .000128615, radius 1.49322167 and axial gap .89648642. The audit digest is aae7a0deacd3242b8e34527fc4a7a8d5f15fb3462958738f58c976e2816759cf. Mixing the controls displaced the largest sampled price again. The difference of the two selection and validation grids precludes inferring a gain over either input from these figures.

## Full signed-support dual updates on the two-grid physical table

**Sampled trial.** [Source](https://github.com/Rogerhu12/math-research-public/blob/741751b94447c648a33eeab6234473226bd1037f/topics/visible-flex-new-mechanism/scripts/r940_solve_the_entire_physical_quartic_pressure_bundle_in_the_shared_dual.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/741751b94447c648a33eeab6234473226bd1037f/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49327257070](https://github.com/Rogerhu12/math-research-public/actions/runs/49327257070), job 151786380485. Archive 16784848227 SHA-256 dabcf084c35390d5be9dae76711666424c223fb58f12f01bee9f0b77129a2dd2. The dual-motion.npz SHA-256 is 1c0c9b36c72f2c307105bc43186b2c19837853292b2398c214fa1ac5ea6c6102, control digest 2f77e5dfbd3959c69f756b01f82e83ecacc6af03c64be82eee763a9d34879e0d.

Start from the two-grid table of digest 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe. Use target 71.5 ppm, position penalty factor .1 and shared upper slack cost .01. Dual projections use diagonal scaling and a quadratic descent test. The last iterations at each of five stages give these diagnostics. The objective column reports the dual value divided by the slack cost and multiplied by $10^6$. This is the *change* from the target in the finite linearized problem.

| Stage | Positive metric multipliers | Iteration 192 objective | Iteration 192 geometric violation in weighted millionths | Accepted fraction | Comparison ppm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 795 | .1844 | .6467 | .125 | 74.720467 |
| 2 | 11502 | 2.0267 | .2864 | .03125 | 74.683530 |
| 3 | 21289 | 2.2048 | .5926 | 0 | 74.683530 |
| 4 | 30611 | 2.2566 | .5849 | 0 | 74.683530 |
| 5 | 39811 | 2.2801 | .4929 | 0 | 74.683530 |

The geometric rows are still violated in all five final iterates. The proposal selection uses an earlier iterate when it gives a better weighted maximum. Neither the displayed lower diagnostics nor the trial costs certify a nonlinear bound. In particular floating normalization can exceed .01 by roundoff. The actual independent 1080 by 10 by 16 test gives 75.128483 ppm at $(.12209,.24434609528)$, sampled focus .99961602, displacement .000131053, radius 1.49322147 and gap .89648636. Its digest is 859273056717429f858bb290c385d6c0f2299022744f6a030c73f5cc0a1352c4. The independent peak is again close to the point near angle cell 37.
## Continuing the 94 nonuniform spans across the wider fine belt

**Sampled diagnostic.** [Source](https://github.com/Rogerhu12/math-research-public/blob/f2d20541013df69b46bc75e7bbf11af2b01c361a/topics/visible-flex-new-mechanism/scripts/r940_continue_the_nonuniform_actual_94_span_corrections_across_the_complete_pressure_belt.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/f2d20541013df69b46bc75e7bbf11af2b01c361a/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49342979369](https://github.com/Rogerhu12/math-research-public/actions/runs/49342979369), job 151843081672. Archive 16796108663 SHA-256 3f6cc4de6b1c5f523b38c2bb0d4c4fb4d284cb5ecbad05c97bf463e70bec9e5f. The refined-spokes.npz SHA-256 is 8f6e2ff4eb083cfbafcee41f9c2b8d974a33fad095f0c59a895b4ed44a9be8db, control digest ac79b85059f6568497d6621d75883ba6dee4be346eaf4cea18e5522bda4d06b2.

Continue from the nonuniform control digest 6a74b354e662dc675265eb918061b1405436c243cf4a51d36149f12b9696c082 on top of the fixed bundle digest 5504bc9d14e5dc92751a91a7300e6e7348ed910c91598b66ca45106f12029c41. The active spatial field is the second 285 by 6134 table. Use six rounds of 112 iterations with target 71.8 ppm, regularization .19 and slack cost .014. The trial combines a 680 by 6 by 10 whole grid and a 1080 by 10 by 16 test of radial cells 65 through 84. Only the first round is accepted, with fraction .0625, giving 75.032542 ppm on the combined mesh. The remaining proposals are rejected even as the number of inspected constraints rises from 12928 to 89663.

The independent 1200 by 11 by 17 audit gives 74.939776 ppm with free common comparison at each label, against 121.042452 with the ordinary center. The maximizing label is $(v,\phi)=(.296636363636,.776235184824)$. The sampled focus is .99914579, displacement .000126745, normal change .00246555, starting radius 1.49322148 and marked gap .89648625. Audit digest 875aba482a79087b004bfa3d48a520ea3f0c773130efa510fd682cabb5dc7152. This trial uses different positions from the [eleven replacements](../results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes). It does not improve their certified comparison.
## Recovered sampling mismatch in the first compressed pressure pass

**Numerical diagnostic.** [Source](https://github.com/Rogerhu12/math-research-public/blob/39fc6252f56729a39b9a710173fea3a8e8460a10/topics/visible-flex-new-mechanism/scripts/r940_retain_true_quartic_derivative_histories_over_the_material_grid_for_repeated_pressure_updates.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/39fc6252f56729a39b9a710173fea3a8e8460a10/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49338734202](https://github.com/Rogerhu12/math-research-public/actions/runs/49338734202), job 151827719675. Archive 16798474988 SHA-256 4a7d1fe5fe4b38971327599d3a77c5685b70be7b8f81a96a09843e3af51de106. The compressed-pressure.npz SHA-256 is 63f8b74be1c0ec6f292c8799fca0cade072ee0f97ad107b7ce7c66cec2fc0234, control digest e50c64cfe471d9be1bf4ab4a4d466020f5dda28266edaa79d27832dab07a5990.

This experiment used the earlier control table beginning fa157ff7, before the table beginning 214acae5 and before the eleven compact changes. It selected 33,872 labels from a 1,080 by 10 per span survey, then took eight steps of fractions 0.125, 0.25, 0.25, 0.25, 0.25, 0.75, 0.25, 0.5. The 73.72377 ppm seen in the last step selection is a proxy. The routine `evaluate_ops` produced increments of Bernstein controls and these were added to the array of **values at the five quarter clocks** in both `inspect` and `choose`. A quartic value at one of the three interior quarter clocks is a weighted sum of all five controls. Recovering it by selecting just one control changes the actual motion between its end poses. The interpolation test on the raw seed alone did not test this added term.

The separate `audit` directly applies the actual Bernstein increments. At 1,200 angular divisions, 12 subdivisions per radial span and 16 per independent time link it found 75.571709612 ppm at material coordinates (0.2863333333, 0.6728244266), with sampled focus 0.998218162, displacement 0.000129007, change of unit normal 0.002668042, initial radius 1.493221723 and initial axial gap 0.8964862578. Even the correctly evaluated fine sample does not improve the later certified construction. The [corrected program](https://github.com/Rogerhu12/math-research-public/blob/45dbb33d546e0029cfef2531382c794464315761/topics/visible-flex-new-mechanism/scripts/r940_resample_quartic_bernstein_updates_at_the_quarter_link_clocks_of_the_retained_pressure_histories.py) evaluates the increments at all five quarter clocks before interpolation. None of the 74.75 ppm interval checks use this compressed search routine.
## The corrected retained pressure histories

**Numerical diagnostic.** [Source](https://github.com/Rogerhu12/math-research-public/blob/45dbb33d546e0029cfef2531382c794464315761/topics/visible-flex-new-mechanism/scripts/r940_resample_quartic_bernstein_updates_at_the_quarter_link_clocks_of_the_retained_pressure_histories.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/45dbb33d546e0029cfef2531382c794464315761/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49355835177](https://github.com/Rogerhu12/math-research-public/actions/runs/49355835177), job 151889271305. Archive 16799683280 SHA-256 bb3542eff216bfec1d0cf74081d98f8cf8e0525d63ba9c3d6c767653db4f249a. The cardinal-pressure.npz SHA-256 is 0ba8494d0c22e7570a148b41d837aad679f4dbf66822de2fdebfb7909254e632, control digest c410dd0b3dccdd9f53f37415db6052eb0c4881da1be79e05ab91bb1dbafee5e8.

On the earlier table beginning fa157ff7 this run evaluates each new quartic control increment by its Bernstein combinations at the five cardinal clocks before using the local interpolation bank. The consistency probe was below $6\cdot10^{-18}$. The retained 33,872 labels from 1,080 angular intervals and ten samples per radial span gave 73.6537803 ppm at step eight, with a total of 245,999 active rows. The independent Cartesian audit at 1,200 angular intervals, twelve samples per radial span and sixteen subdivisions per link produced **75.9685984 ppm**, at $(.17225,.6309365246)$. The sampled focus was .99822512, displacement .000129013, normal difference .002710905, initial radius 1.493222007 and axial gap .896486258. The new audit is worse than the one obtained with the earlier proposal mechanism. The omitted labels and intermediate samples still matter. This route does not replace the certified eleven-change input.
