# Curvature measures recover the complete marked-torus metric and give a finite Fourier remainder

Let $F$ be a regular $C^2$ embedding of the oriented marked torus. Use an actual degree-one marked harmonic coordinate map $U$ to the period-one flat torus, allowing the additive origin to move. The [two-period chart identities](../notes/2026-12-08-actual-positive-harmonic-charts-and-a-translation-through-the-complete-dynamic-radius-torus.md) give $g_U=\rho H^{-1}$ with $\det H=1$, constant positive $H$ and $\int\rho=A$. Here $A$ is the physical area and the flat coordinate area is one. Put $\ell=\log\rho$ and let $\mu=U_*(K\,dA)$. The conformal curvature equation on the flat torus gives the distributional identity
$$
 \mu=-\tfrac12\operatorname{div}(H\nabla\ell)\,dy.
$$
Thus the Fourier coefficient of $\ell$ for $k\ne0$ is the true world integral
$$
 \widehat\ell(k)=\frac{\int_M e^{-2\pi i k\cdot U}K\,dA}{2\pi^2 k^THk}.
$$
On the torus the zero coefficient of $\mu$ is zero. Choosing the additive constant of $\ell$ to give $\int e^\ell=A$ determines it uniquely. Hence the two marked periods, the area, and the complete pushed curvature measure on a common translated chart characterize the full common metric. This statement assumes the actual harmonic coordinates. An approximate chart may be used to compute a candidate and requires independent control of its harmonic-coordinate error.

### A uniform tail using the physical curvature bound

Suppose $|K|\le B$ and $\rho\le P$ on the true chart. The density of the signed measure $\mu$ has $L^2(dy)$ norm at most $B\sqrt{A P}$. On a square Fourier cutoff $|k|_\infty\le L$, $L\ge1$, Cauchy–Schwarz and Parseval give
$$
 \left\|\sum_{|k|_\infty>L}\widehat\ell(k)e^{2\pi i k\cdot y}\right\|_\infty
 \le \frac{\|\mu\|_2}{\pi^2\lambda_{\min}(H)L}.
$$
Indeed $\sum_{|k|_\infty>L}|k|^{-4}\le 8\sum_{j>L}j^{-3}\le4/L^2$. The finite low coefficients and this tail control the oscillatory part in the uniform norm without differentiating measured curvatures. If two translated oscillatory parts differ by at most $e$, direct integration of their exponentials traps their constants to within $e$ of the log area ratio. Equal areas then give $\|\ell_t(\cdot+b_t)-\ell_0\|_\infty\le2e$. When the two period matrices differ as well, add their maximum absolute relative log eigenvalue to get a bound on the full metric log spectrum. A certified finite calculation must include bounds for $B,P,H$, the coordinate maps, and every used moment.

### World variations use first derivatives of the displacement

In positively oriented material coordinates $(s,u)$ choose $N=F_s\times F_u/|F_s\times F_u|$. The Gauss map pulls the oriented area form of the unit sphere back to $K\,dA$. For a smooth world variation, set $\alpha_i=N\cdot(\dot N\times N_i)$. Cartan's formula and integration by parts on the closed torus give
$$
 \frac{d}{d\tau}\int_M\phi K\,dA
 =\int_M\dot\phi K\,dA-\int_M(\phi_s\alpha_u-\phi_u\alpha_s)\,ds\,du.
$$
With tangent rows $T$ and $B_{ij}=N\cdot F_{ij}$ one has $N_i=-(B G^{-1}T)_i$ and $\dot N=-T^TG^{-1}\dot T N$. The curvature term on the right therefore uses only the first derivative of the perturbing world field. The variation of a Fourier test function also includes the two periodic harmonic-coordinate responses. This is a statement for smooth variations of the shapes and does not require a derivative of the problem's original movie in time.

### A scalar periodic equation before choosing the material origins

An independent intrinsic implementation solves $\Delta_g v=K$ in the raw material coordinates with $\Delta=\operatorname{div}\nabla$, then takes $v$'s constant to satisfy $\int e^{2v}\,dA=1$. The metric $e^{2v}g$ is flat and has area one, so $-2v=\ell\circ U$. Write $C=J G^{-1}$ with $J=\sqrt{\det G}$. In a conforming periodic discretization $L$ has the bilinear form $\int d\psi^TC\,dv$ and $Lv$ is the load $-\int\psi K\,dA$. The linearized equation has test load
$$
 \int(\psi_s\alpha_u-\psi_u\alpha_s)-\int d\psi^T\dot C\,dv.
$$
Finally differentiate the area-one normalization. These formulas give a second recovery of the log density from the actual physical two-jet and avoid differentiating a numerical inverse-chart determinant. The chart still enters when comparing different physical surfaces at the same material point. Neither a finite moment test nor a finite flattening solve supplies an immersion of a prescribed metric by itself.

## Uniform residual control for all three scalar equations

Use the unit flat coordinate torus for the following estimate, with its Lebesgue measure of mass one. If $C\succeq mI$, $-\operatorname{div}(C\nabla w)=f$ weakly and $\|f\|_\infty\le e$, then
$$
 \operatorname{osc}w\le4S^2 e/m,\qquad S=\frac{1+10^{1/4}}{2\pi}<.443.
$$
No derivative bound on the true solution is needed. For a function $u$ supported on at most half the torus, inverse Hausdorff–Young and Cauchy–Schwarz in frequency give $\|u-\bar u\|_4\le 10^{1/4}\|\nabla u\|_2/(2\pi)$. Here $\sum_{k\ne0}|k|^{-4}\le8\sum_{j\ge1}j^{-3}<10$. The support bound gives $|\bar u|\le \|u-\bar u\|_2\le \|\nabla u\|_2/(2\pi)$. Thus $\|u\|_4\le S\|\nabla u\|_2$.

Subtract a median of $w$. For $k\ge0$ use $u=(w-k)_+$ in the weak equation with $E_k=\{w>k\}$. This gives $\|u\|_4\le S^2(e/m)|E_k|^{3/4}$, hence $|E_h|\le[S^2e/(m(h-k))]^4|E_k|^3$. Set $a=S^2 e/m$, $d=2\sqrt2\,a\sqrt{|E_0|}$ and $k_n=d(1-2^{-n})$. Induction gives $|E_{k_n}|\le |E_0|2^{-2n}$, so $w\le d\le2a$ above its median. Apply the same proof to $-w$. For $f=0$ the energy identity gives the conclusion directly.

Apply this estimate to the residual of a periodic trial for each marked lift, including its degree-one linear part, and to the residual of the flattening potential. All residuals are in raw material coordinates with the same $C=J G^{-1}$. For the lift components one constant vector $c$ may be chosen so that $\|U-\widetilde U-c\|_\infty\le\eta$, where the Euclidean bound combines the two half-oscillations. For the scalar, use the actual area-one correction in both formulas. If $w=v-\widetilde v$, the difference of their normalization constants lies in $[2\min w,2\max w]$. Therefore
$$
 \big\|\ell\circ U-\big(-2\widetilde v+\log\!\int e^{2\widetilde v}dA\big)\big\|_\infty
 \le 2\operatorname{osc}w.
$$
If the trial lift is a degree-one diffeomorphism with inverse Lipschitz constant $L$ in the material coordinates, and the trial scalar on that chart's source has Lipschitz constant $B$, evaluating the trial full density at $\widetilde U^{-1}(y-c)$ adds at most $BL\eta$. The same point localization prices a fixed material witness with a supplied world Lipschitz constant. One can instead anchor a true coordinate value at a specified material point; the component oscillation, in place of its half, then bounds the error on that gauge. Strong residuals for these scalar equations require only the physical metric and its first derivatives, true $KJ$, and the trial functions and their first two derivatives. Integral and rounding errors in the trial area normalization must be included. This gives a quantitative route to the entire log spectrum after the separate period bounds. It does not require bounding a derivative of the error of the true harmonic lifts. Actual 1ppm acceptance would additionally require sufficiently small enclosures and a frozen registered construction.

### Independent full-density and signed curvature calculations on a constant physical parallel

Three periodic Galerkin systems were solved on the actual constant $17/625$ parallel at times $0,7/8,1$. The finest physical layout used $195\times105$ sites and $48\times26$ biquintic controls. At those three phases the largest differences between the complete log-density obtained from the flattening equation and the log-density from the two harmonic Jacobians were .00673335, .01491556 and .03692639. The corresponding eight-mode maximum errors in the curvature identity were $5.454\,10^{-5}$, $1.025\,10^{-5}$ and $3.312\,10^{-4}$. The area at all three phases was 239.470894 to the reported resolution. A nonrigid Gaussian world displacement produced a log-density derivative of magnitude .714 to .747. Differentiating the actual normal second form agreed with finite differences of the discrete physical solve to $5.87\,10^{-10}$ on the finest grid. Independently computed first-derivative normal fluxes agreed to $2.20\,10^{-5}$. The stored two period lifts and scalar potential fix the fields used by the subsequent strong-residual test. These are discrete residuals and comparisons. Native `48136110473`, job `147724913080`, artifact `16201362962`, 92047 B, SHA-256 `f0aa777cad9a4b75b661dbf2aec619d7dca95acde267716a63ef9d6a696196a1`.

### Positive harmonic material coordinates, all endpoint translations and three physical residuals

All $42\times24$ quintic period-lift coefficients at 25 times were rounded to denominator $2^{24}$. Over every spatial knot cell and temporal segment, their determinant exceeds $18577826563242186723600/58366651170721628160000$. The unattenuated global maps therefore give an actual degree-one material registration for the complete parallel movie. On the $64\times40$ endpoint grid the largest two-point bound over all lattice translations was 5.085879. The selected terminal translation is zero. At that origin the registered material displacement bound is numerically 2.974905, compared to $.3(9.4835+34/625)=2.86137$. Across 49 times, full material Gram relative peak .436177, absolute log peak .361985 and log RMS .076798 remain. Maximum residual of the inverse chart samples was $6.83\,10^{-15}$. Run `48136110473`, job `147724913034`, artifact `16203176553`, 4128159 bytes, SHA-256 `5e8e3372a0e8856f0918dd963efeadb5a2890e1074ed8bb31ecd26a83967bcdb`.

A separate third-order material evaluation of the complete original physical world gives the signed parallel's six native jets. Comparison with the previous raw six jets and offset first jets at 10703 independent world labels was below $1.37\,10^{-12}$ and $3.56\,10^{-14}$ respectively. At time 1 the two discrete harmonicity residuals and the curvature-flattening residual reached 1.95473, 3.10392 and 17.46198. These test the frozen $48\times26$ fields in divergence form. The all-domain posterior needs bounds on the entire residual. Run `48137005060`, job `147728091590`, artifact `16202721077`, 706 bytes, SHA-256 `e943e567f532d51f3f96ad331073657c0df35ebbf0925a10fdfd62f905ab41ec`.

The next physical fields have 30 smooth ambient world bumps at each of nine time knots. Their centers and directions are fixed at that knot and their coefficients mix continuously in time. At most four updates with absolute coefficient change .018 give a global ambient displacement Lipschitz bound $30(4)(.018)e^{-1/2}/1.45<.904$ for every such field, since the Gaussian attains its maximum gradient at one width. Consequently the resulting maps are embeddings of the whole certified parallel whenever these bounds hold. The positive scalar that restores the prescribed true area preserves this property. Initial coefficients are fixed at zero. Numerical full-tensor and curvature/remote-radius tests assess each resulting genuinely changed shape.

### Four actual world deformations on the complete positive material atlas

The nine-time, 270-site ambient field accepted four nonzero physical steps. On the separate $109\times61$ material layout at 41 times, the full relative Gram peak changed from .43682938 to .41564841, the absolute-log peak from .36243887 to .34758767, and logarithmic RMS from .07679542 to .07622223. The smallest checked physical curvature/remote radius on this layout fell from .9663150 to .9554832, compared to the sufficient initial-diameter threshold .95379. The terminal marked chord bound changed from 2.9749147 to 2.9539838, and a true finite terminal span sample is 12.0737508. The accepted coefficients give a numerical ambient derivative bound .203689, within the global four-step embedding bound proved above. The independent continuous focal calculation on the unperturbed offset has different physical fields and is not a certificate for the four-step movie. Native `48138277001`, job `147732574944`, artifact `16203962319`, 16009 bytes, SHA-256 `89a1593b9bea84527e4b22a5aaba1eb15bc0f0a5bd45b815ecfd88226e58fef3`.

### The same two exact harmonic-material labels give a directed macroscopic motion

The full positive harmonic charts also preserve macroscopic motion in their own registration. Two labels from the fixed $64\times40$ harmonic-material lattice suffice. The original cardinal quintics have dyadic coefficients; the inverse calculation evaluates the exact rational tensor quintic at each dyadic preimage estimate. The whole determinant bound and a uniform derivative bound give a global inverse Lipschitz constant. The resulting material radii pass through all true world maps and through the offset normal using the uniform raw reach. The independent area enclosure supplies the terminal dilation interval. The difference of the two true chord lengths then implies $\delta_{\rm mat}\ge29604361651/10^{10}=2.9604361651$. This exceeds $.3D_0\le2.86137$ and occurs at time one, where the same images already satisfy $\delta_E\ge1.259919872594$. This is a different material registration from the earlier raw chord proof. All integer labels, rational inverse residuals and directed coordinate intervals are saved. Native `48140066969`, job `147738941126`, artifact `16204371995`, 2163 bytes, SHA-256 `32d4222220ecb12a61bdce22050306dbf889a08886355d4119746172bd5a1662`.

## Joint material and world proposals and the held focal refusal

Keep the nine actual world knots and derive a single positive tensor field from the original four-step geometry at 17 phases. The registered target uses the matrix logarithm of each positive Gram in the initial Cholesky frame and two smooth matrix log-sum-exp envelopes. Pointwise smoothness of the SPD matrix function includes repeated eigenvalues. Spatial regularity of the target depends also on the chosen material charts. For the raw normal registration the evaluated Gram need only be continuous globally, and for the [stopped-flow $C^2$ atlas](R940-a-transverse-world-flow-gives-a-common-global-C2-material-atlas-on-the-regular-parallel-with-exact-marked-positions-and-first-jets.md) the induced Gram is $C^1$. If a smooth target agrees with specified finitely many SPD samples, one can convolve its logarithm and correct each sample by a disjoint smooth bump in the logarithm before exponentiating. For fixed-input refinement both the atlas and the target must be specified before adding held points.

On the nine knots 30 actual ambient coefficients and 42 mark-fixing material coefficients entered the same update. The 13-phase acceptance grid retained three steps. On the independent 33-phase, 5,141-site grid the peak absolute log-stretch changed $.2133462674\to.2047177666$, the maximum relative Gram error $.2378131914\to.2211753765$, and log RMS $.0520712712\to.0472509963$. The two fixed-label half chord difference was $2.9548366058$. The sampled focal radius fell from $.9559206515$ to $.9533048074$, below the working $.954$ and below $.95379$ from the certified initial-diameter upper bound. This is a rejection under the stated geometric gate. The retained coefficients are those of the actual four-step parent; the rejected coupled coefficients are stored separately.

The [coupled world and material source](../scripts/r940_couple_new_true_material_shears_and_world_updates_to_one_entire_smooth_torus_metric_from_the_saved_four_step_movie.py) was submitted in `2eb8863c4194b4cda88e1af7411d118be3d04845`. Native run `48141367333`, job `147743605392`, completed 1,084.33 seconds of scientific work. Artifact `16207513302`, 19,984 bytes, SHA256 `fdd235e68098d4759510f137f120c2a6eaf62970ea846f21ac4efbe655c30e9e`, contains both actual states, the two trial arrays and all accepted/rejected line-search rows. The subsequent [independent material/physical ray test](../scripts/r940_price_the_saved_three_step_torus_proposal_with_independent_physical_and_material_ray_parameters.py) starts directly from these arrays under the same fixed target.
