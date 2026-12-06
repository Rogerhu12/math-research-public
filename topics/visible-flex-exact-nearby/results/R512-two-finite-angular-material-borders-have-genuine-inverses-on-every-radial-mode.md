# Genuine inverses of two material angular projections with every radial degree of freedom and both polar graphs

Fix the R497 physical state and its R494 polar fillings. The state and material-clock SHA-256 values are `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` and `86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8`. In the annular equation take the R501 self-adjoint Gauss derivative at auxiliary multiplier zero, both true **raw** polar Dirichlet derivatives, and the actual frozen distributed KW and physical amplitude columns. The two scalar rows are the center and the fixed material amplitude anchor. Use $d\tau\,d\theta/(2\pi)$, the full $H^1$ norm on the material field, and the Euclidean norm on the two additional coordinates $(16\,\delta\eta,\delta\kappa)$. For $m=3$ or $7$ restrict the material angles of the field and test to $\cos(3j\theta)$, $0\le j\le m$. Every $H^1$ meridional function in those modes is allowed.

In both cases the resulting operator is bijective onto its whole dual product space. The following strict upper bounds apply to the indicated linear problems at the actual unmatched physical state. The Newton response uses the actual signed Gauss and two-cap source at zero multiplier and both actual gauge residuals.

| Maximum material index $m$ | Reduced nodal inverse | Whole radial $H^1$ inverse | Actual nodal Newton norm | Actual whole $H^1$ Newton norm |
| --- | --- | --- | --- | --- |
| 3 | $2743.60$ | $4678.08$ | $1.905\cdot10^{-7}$ | $2.485\cdot10^{-7}$ |
| 7 | $1648.10$ | $3086.18$ | $1.234\cdot10^{-7}$ | $1.686\cdot10^{-7}$ |

The bounds concern these two physical angular projections with both projected raw polar graphs. The angular frequencies above the chosen cutoff, the physical metric and phase border, and full nonlinear estimates in the required higher-derivative norms remain separate.

## The same grid as the rigorous third-singular thresholds

Let $N$ denote the nodal continuous $P^1$ space on the 19,601 original elements of the [whole material border](../notes/2026-12-06-e68bc6c3-R487-low-schur-complete-material-border.md), and $Z$ the closed subspace of complete meridional functions zero at every one of these nodes. The center and anchor use nodes, and the two polar functionals vanish on tests in $Z$. Interpolation gives a topological direct sum in each of the two finite angular spaces. The widths satisfy $h<1/1449$, allowing for the binary64 construction from densities $1450$ and $2600$. Set $s_0=(1449\cdot3.14)^{-1}$ and $s_\theta=3ms_0$. The exact zero-endpoint Poincaré inequality on every element and angular Fourier orthogonality imply
$$
 \|z\|\le s_0\|z_\tau\|,\qquad
 \|z_\theta\|\le s_\theta\|z_\tau\|,\qquad
 \|z\|_{H^1}\le H_Z\|z_\tau\|,\quad H_Z=\sqrt{1+s_0^2+s_\theta^2}.
$$
Use the positive sign of the radial quadratic form and write its principal entry as $D=-B_{\theta\theta}/W^{3/2}$. The actual [R506 correlated estimate](../notes/2026-12-06-e68bc6c3-R487-low-schur-correlated-radial-feedback.md) gives $D>.1005324265$, $|S|\le1.780000544(.435415165)$ on the real axis by the strip maximum principle. The same absolute conformal coefficient bounds give $|G|<20$, $|V|<45$. Thus on this grid the exact lower bound in derivative norm is
$$
 a_Z=.1005324265-2(1.780000544)(.435415165)s_\theta-20s_\theta^2-45s_0^2.
$$
This is $>.09738581$ for $m=3$ and $>.09294976$ for $m=7$. Lax–Milgram applies on $Z$ through both turning circles. This calculation uses the actual coarser grid of the finite material inertia certificate. The denser infinite-angular grid in another R496 calculation has its own constants.

## Residuals of the actual two lowest directions

The [corrected polar-sign selection](../notes/2026-12-06-e68bc6c3-R487-low-schur-selected-polar-sign-audit.md) supplies two pairs of dyadic nodal trial vectors. The [two-direction validation](../notes/2026-12-06-e68bc6c3-R487-low-schur-ritz-two-direction-validation.md) lifts them by quintics on every meridional element, prices the eight required physical coefficient functions through index $14$ on all $11,906$ common radial intervals with complete angular alias and radial remainder bounds, and evaluates the actual signed bulk, scalar, and two-mouth residuals. The latter include both true raw graphs. Run 47694145376 gives the four Gram bounds and the separate upper bounds before the meridional Schur correction. The superseded first numerical selection with a reversed northern principal sign is excluded, as is the preliminary workflow that stopped in its Python parser before evaluating the physical field.

Let $b=.065167$ or $.085861$ be the original bound on the positive nodal-field correction. More specifically, the [true meridional element source](../notes/2026-12-06-e68bc6c3-R487-low-schur-true-meridian-elements.mjs) computes $b_D,b_T,b_V$ by directed upward rounding of $3k_D^2/c_0,3k_T^2/c_0,3k_V^2/c_0$, where $c_0\le.01348$ and the $k$'s multiply the derivative, tangential and value norms of a nodal field against $\|z_\tau\|$. The maxima of these three quantities in the original receipts are bounded by the displayed $b$. Cauchy–Schwarz on the three terms and summation over the meridian therefore give $\|A_{ZN}\|_{H^1\to Z_\tau^*}\le\sqrt{.01348 b}$. The transposed mixed block has the same bound: the annular weak field form is symmetric and all endpoint forms vanish on $Z$. For the observed zero-nodal derivative-dual residual $e_Z$ of a selected lift, its missing field feedback consequently costs $\alpha e_Z$ with $\alpha=\sqrt{.01348b}/a_Z$. This gives $\alpha<.304343$ and $<.366012$. In the transpose the additional Euclidean parameter cost is at most $\beta e_Z$, where
$$
 \beta={\big(\|b_{\eta/16}|_Z\|^2+\|b_\kappa|_Z\|^2\big)^{1/2}+s_0(4.282\cdot10^{-8})\over a_Z}.
$$
The two column norms are obtained separately by the signed cell primitive on $Z$. The extra term allows the R501 amplitude normalization. Hence $\beta<.004130$ or $.004601$. All other directed components of the observed residuals keep their original prices. In addition to the measurement and Gram errors, each final dilation interval below pays $4.282\cdot10^{-8}$ for the R501 column transfer. The same amount is subtracted from the previously certified third threshold, covering the zeroed multiplier convention.

Let $B$ be the resulting exact nodal border with the radial zero-nodal variables eliminated and $\mathscr D=\left(\begin{smallmatrix}0&B^*\\B&0\end{smallmatrix}\right)$ in the direct sum of the specified Riesz metrics. For each trial pair the norm of its dilation residual divided by its actual norm bounds the distance from its proposed singular value to $\operatorname{spec}\mathscr D$. The following outward-rounded intervals are disjoint and strictly positive, and each upper endpoint is below the corresponding **same-grid** third-singular threshold.

| $m$ | First positive interval | Second positive interval | Third singular value strictly exceeds |
| --- | --- | --- | --- |
| 3 | $[.00036448590,.00048847628]$ | $[.00261975141,.00274954469]$ | $.00295920717$ |
| 7 | $[.00060676000,.00081475467]$ | $[.00131039400,.00158913824]$ | $.00167380717$ |

The self-adjoint dilation has an eigenvalue in each interval. These are two distinct positive singular values, and the rigorous third threshold leaves room for at most two singular values below it, including zeros counted with multiplicity. Hence there is no zero singular value. This proves the two nodal inverse prices with no assumption on the dimension of a guessed kernel.

## Reconstruction of every meridional component

For any right hand side of unit dual product norm, restriction to $Z$ has derivative dual norm at most $H_Z$. With the mixed-block price $\alpha$ above, its contribution to the nodal right hand side after elimination is at most $\alpha H_Z$. The direct restriction to nodal fields and the Euclidean gauge rows has norm at most one. Thus the nodal solution $x$ (including the two parameters) has norm at most $\|B^{-1}\|(1+\alpha H_Z)$. Reconstructing $z$ by its true coercive equation costs
$$
 \|z_\tau\|\le H_Z/a_Z+
 \alpha\|x_{\rm field}\|+\beta\|x_{\rm par}\|.
$$
The latter two terms are bounded together by $\sqrt{\alpha^2+\beta^2}\|x\|$. Adding the nodal field and parameters to $z$ proves the whole inverse bound
$$
 [1+H_Z\sqrt{\alpha^2+\beta^2}]\,\|B^{-1}\|(1+\alpha H_Z)+H_Z^2/a_Z.
$$
This reconstruction also proves surjectivity and uniqueness on the entire continuous radial domain. For the actual signed source use the previously paid true reduced bounds $6.940697\cdot10^{-11}$ and $7.485998\cdot10^{-11}$. Its $Z$-restriction has derivative-dual norm at most $s_0(7.608\cdot10^{-9})$, by the R497 complete physical $L^2(d\tau\,d\theta/(2\pi))$ bound for $w^2F/W^{3/2}$. The polar and gauge terms have zero $Z$ action. Substitution gives the Newton estimates in the first table.

## The complete angular body and polar source

The second same-state observation, run 47694235643, directly encloses **both** true cap residuals on the angular tails $j>7$ and $j>46$. At an endpoint, sum the signed raw coefficient intervals above the cutoff through $560$ with the Wiener weight $1.01^j$, add the explicit analytic Dirichlet and nonlinear cap tails, and allow the full conormal product remainder. The $H^{-1/2}$ norm of the tail follows from its weighted sum by the factor $1/[1.01^{J+1}\sqrt{2\sqrt{1+9(J+1)^2}}]$. No difference of two upper bounds is used. The resulting joint annular dual costs after the two-cut trace are $<3.325884\cdot10^{-15}$ and $<2.296820\cdot10^{-16}$. Add the corresponding R506 body tails $8.558236730916943\cdot10^{-13}$ and $8.440183761193832\cdot10^{-13}$. Therefore the complete body and cap source above index 7 costs $<8.591496\cdot10^{-13}$, and above 46 it costs $<8.442481\cdot10^{-13}$. Orthogonality with the already certified signed $j\le7$ source gives
$$
 \| f_{\rm body}+f_{\rm south}+f_{\rm north}\|_{(H^1)^*}<6.662252\cdot10^{-11}
$$
at auxiliary zero. The full-angular source estimate by itself gives no inverse for the omitted angular modes.

[Actual two-run inputs, outputs, hashes and four native synchronization receipts](../notes/2026-12-07-e68bc6c3-R487-low-material-two-observer-receipt.json) · [Q160 interval combination](../notes/2026-12-07-e68bc6c3-R487-certified-low-material-inverses.mjs) · [Final spectral and response prices](../notes/2026-12-07-e68bc6c3-R487-certified-low-material-inverses-receipt.json)

## Sharper particular source at the measured terminal radius

Using the already certified R497 terminal log-radius in the nonlinear northern cap, the complete body and both true caps now give full-angular weak dual norm $<2.251637\cdot10^{-11}$. For these same two R512 inverses, the actual $m=3,7$ whole radial $H^1$ particular Newton responses are respectively $<6.140770\cdot10^{-8}$ and $<5.205175\cdot10^{-8}$. Their nodal norms are $<4.706522\cdot10^{-8}$ and $<3.809083\cdot10^{-8}$. [Signed terminal-radius proof and receipts](../notes/2026-12-07-e68bc6c3-R487-final-radius-particular-response.md)

## Using the forcing on the isolated left singular directions

For these same two inverses the actual signed forcing gives whole radial $H^1$ bounds $2.585952\cdot10^{-8}$ and $3.398475\cdot10^{-8}$. The bounds include the entire meridional complement and both cap graphs. [Actual directional source, isolated singular vectors and continuous reconstruction](../notes/2026-12-07-e68bc6c3-R487-signed-source-on-the-two-actual-left-directions.md)

## Physical jets of the same corrections

The three actual metric jets of the $m=3,7$ particular corrections now have maxima $<3.095\cdot10^{-6}$ and $<3.884\cdot10^{-6}$. On the entire material bridge the raw tangential second derivatives divided by $w^2$ are $<1.13501\cdot10^{-6}$ and $<6.98572\cdot10^{-6}$. [Directed metric column, complete angular trace estimates, and the other scalar jets still required](../notes/2026-12-07-e68bc6c3-R487-particular-metric-and-tangential-jets.md)

## Nonlinear polar fillings along the actual direction

Both complete R484 fillings exist on the physical projected Newton paths up to step $.45$ for $m=3$ and $.069$ for $m=7$. The $m=3$ southern filling persists up to step one. [Full Dirichlet-chart continuation and actual endpoint prices](../notes/2026-12-07-e68bc6c3-R487-actual-two-cap-step-allowances.md)

The subsequent weighted polar Hamilton estimates prove that all four genuine caps persist throughout the full step $0\le s\le1$. For $m=7$ the actual south and north full R484 traces stay below $.001365$ and $.000239$, respectively. [Both complete caps on the unit steps and the true polar Green bounds](../notes/2026-12-07-e68bc6c3-R487-complete-polar-collars-on-the-two-full-projected-steps.md)


## The signed weak residual of two complete smooth physical trials

At this same base, the two actual whole radial particular responses now have material $H^1$ product norms $<5.833365\cdot10^{-9}$ and $<3.889043\cdot10^{-9}$. All three actual metric jets cost $<8.938545\cdot10^{-7}$ and $<5.917428\cdot10^{-7}$, respectively. The complete true pure angular second derivatives on the bridge cost $<2.507\cdot10^{-7}$ and $<7.764\cdot10^{-7}$ after division by $w^2$. The separate six-jet bound $1.006\cdot10^{-9}$ belongs to the explicitly validated smooth trials; a global true radial or mixed Hessian estimate is still required. [Common 31503-cell true weak residual, frame identities and all true-response prices](../notes/2026-12-07-e68bc6c3-R487-specific-material-newton.md)
