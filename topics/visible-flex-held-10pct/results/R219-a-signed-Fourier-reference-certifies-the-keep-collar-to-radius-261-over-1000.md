# R219. A signed Fourier reference certifies the exact keep collar down to radius 261/1000

The arclength-normalized c434b384/3fc5c41a spatial Cauchy two-jet of R208 generates a periodic embedded isometric annulus for the original keep metric c9ab1417 on $261/1000\le r\le R$. It reaches the slightly smaller dyadic radius $1175396611318677/4503599627370496=.2609904761904762\ldots$. The full Fourier Galerkin sequence below converges to this same original spatial solution in angular coordinates and with all angular derivatives on smaller strips. The upper bound on the spatial normal tilt gives $\nu_z>.7989476$ throughout. The solution agrees with R216 where their domains overlap. A global closed isometry requires further interior and exterior continuation and matching.

## Signed initial data and original residuals

Write $t=\log(R/r),\ n=II_{\theta\theta}/r,\ m=II_{r\theta},\ b=-1/(16n),\ v=m/n,\ c=d\psi/d\theta=\mu/|\Gamma'|,\ E=1+w^2,\ Q=rww_r,\ q=Q/E$. The raw angle $\psi$ is the source angle of the genuinely normalized rim. The original Codazzi system becomes
$$
 b_t+cv b_\psi=c b v_\psi+b\ell,\qquad v_t+cv v_\psi=-256cq b b_\psi+(1-q)v+v\ell,
 \qquad \ell=(v^2+256q b^2)/E. \tag{1}
$$
Substitution gives the two original equations and $rII_{rr}=(m^2+q)/n$ wherever $b\ne0$. We use the bilateral Wiener norm $\|u\|_s=\sum|u_k|e^{s|k|}$. Both exact and reference $b$ are even and $v$ odd, with period $\pi$. R210 gives $\|c\|_{.075}\le C<1.000001066$ and $\|c-1\|_{.075}\le C-1$. The latter follows from the nonnegative real mean $c_0=\langle |\Gamma'|\rangle\langle1/|\Gamma'|\rangle\ge1$.

The numerical reference stores the real Fourier coefficients of $\widehat b$ and imaginary Fourier coefficients of $\widehat v$ at raw frequencies $0,2,\dots,224$ and their radial derivatives, with exact conjugate symmetry. Its radial interpolant is the signed cubic Hermite polynomial in each interval. All stored binary64 numbers are interpreted as dyadic rationals. Two shared radii are interpreted as the precise physical window ends $.285=57/200$ and $.28=7/25$. Each neighboring cubic uses the same state and derivative there. The reference can be freely approximate. Its signed initial errors and complete two-dimensional residuals below are what enter the bound.

Let $P=|\Gamma'|^2,H=|\Gamma'\times\Gamma''|^2,J=(\Gamma'\times\Gamma'')\cdot\Gamma''',A=3P'H-PH'$, and $D=E\mu^2H-P^3$. At the true rim the coefficient functions are
$$
 b=\frac{\sqrt E\,P^{3/2}}{16\sqrt D},\qquad v=\frac{E\mu P^{3/2}}H\left(\frac J{\sqrt D}-\frac A{2D}\right).
$$
The exact Laurent input is ddd20b9f. The R210 half-plane argument for $P,H,D$ on strip .075 gives bounds $|b|<4, |v|<64$ there. The signed initial checker evaluates the raw Laurent polynomials at the 2048 exact roots of unity, using directed dyadic half-angle square roots and interval multiplication. It encloses the true $\mu$ by the trapezoid mean with an alias error bounded by $2\sup|\sqrt P|e^{-.075(2048)}/(1-e^{-.075(2048)})$. Up to raw frequency $K=912$, it subtracts the actual stored real or imaginary Fourier coefficient, including its sign, from the full interval DFT coefficient. For the latter one uses the negative sine. A function bounded by $M$ on .075 has absolute coefficient alias at most $2M e^{-(2048-K).075}/(1-e^{-2048(.075)})$. Frequencies beyond $K$ contribute at most $2M e^{-(K+1)(.075-.055)}/(1-e^{-(.075-.055)})$ in the .055 norm. This proves the entering errors
$$
 \|b-\widehat b\|_{.055}<.000004770,\qquad \|v-\widehat v\|_{.055}<.000076707.
$$

On every cell the code constructs the actual polynomial $w,w_r$ from all thirteen prescribed windows and forms $E,Q$ exactly up to the explicitly tracked coefficient remainders. For $c=1$, after multiplication by $E^2$, the two outward-radial residuals of the reference are the finite signed polynomials
$$
 E^2(r\widehat b_r-\widehat v\widehat b_\psi+\widehat b\widehat v_\psi)+\widehat b(E\widehat v^2+256Q\widehat b^2),
$$
$$
 E^2(r\widehat v_r-\widehat v\widehat v_\psi)-256QE\widehat b\widehat b_\psi+(E^2-QE)\widehat v+\widehat v(E\widehat v^2+256Q\widehat b^2).
$$
All radial powers in $\xi=(r-r_{hi})/(r_{lo}-r_{hi})$ and all Fourier product coefficients are retained. For real $r$ the time residuals have the same absolute norm as their outward-radial versions. To bound them for true $c$, divide by $E^2\ge1$, then add $(C-1)(VB_1+BV_1)$ and $(C-1)(VV_1+256Q_*BB_1)$, respectively. Here $Q_*=\sup|q|$, and $B,V,B_1,V_1$ are full certified norms of the reference and its first angular derivatives. Denote the resulting bounds by $R_b,R_v$.

For clarity, the integer arithmetic in keep_angular_reference_boxes.py represents each bivariate coefficient in units of $2^{-160}$, retaining the common real or imaginary phase. It sums absolute radial coefficients, valid for $0\le\xi\le1$, and uses rational upper bounds for every exponential weight. A polynomial product with stored norms $A,B$ and error bounds $e_A,e_B$ gets error $Ae_B+Be_A+e_Ae_B$ plus the weighted sum of the absolute rounding errors of its exact integer product. Sum and differentiation use the triangle inequality and the exact degree bound, respectively. Multiplication of two wide arrays encodes the signed integer coefficients in an integer base larger than twice the maximum possible convolution coefficient, with row length equal to the full result width. Thus no angular exponent wraps into the following radial row, and centered digit extraction gives the exact integer convolution. Eleven sets of full bounds from .055 to .005 are saved in units of $10^{-15}$, rounded outward. This validates both original residuals over all continuous radii and angles of each of the 153 reference cells.

## Stability around the signed field

In the ordinary chart let $d=\beta\|b-\widehat b\|+\|v-\widehat v\|$. On a fixed cell bound $B_*=B+d/\beta,V_*=V+d$. For the full Fourier sections of (1) the coefficients of differentiated errors in this weighted norm are bounded by
$$
 L_s=C[V_*+\max(\beta,256Q_*/\beta)B_*].
$$
Use the moving norm radius with speed of decrease at least $L_s+.001$, so that the derivative of the exponential weight absorbs these terms. After subtracting the original two equations, the remainder obeys
$$
 D^+d\le\big[C(V_1+\max(\beta,256Q_*/\beta)B_1)+1+Q_*+V_*^2+256Q_*B_*^2
 +(\beta B+V)\max(V_*+V,256Q_*(B_*+B)/\beta)\big]d+\beta R_b+R_v.
$$
Indeed the last summand inside the bracket differentiates the original $\ell$ between the true and reference states, with $E\ge1$. Multipliers on the known angular derivatives give the first term. On changing weights the previous error is multiplied by at most $\max(1,\beta_{new}/\beta_{old})$.

Every complete cell contained in $[.2665,.2833]$ uses the hyperbolic variables $u_\pm=v\pm h b$, $h=16\sqrt{-q}$. Its eight rational metric subcells verify $q<0$ throughout. Let $a=(1-q+h_t/h)/2,d_0=(1-q-h_t/h)/2$. Then
$$
 (u_i)_t+c u_j(u_i)_\psi=a u_i+d_0u_j+u_i^2u_j/E,\qquad \{i,j\}=\{+,-\}.
$$
Set $e=\max_i\|u_i-\widehat u_i\|$, $H=\sup h,\ U=V+HB+e$. In each equation subtract the spatially constant transport velocity $(\widehat u_j)_0$, which is real for every real radius. Its Fourier action is imaginary on each coefficient, and hence contributes zero to its modulus derivative. Only the known varying part and the actual error consume width. It suffices to decrease $s$ at speed at least
$$
 V+H\|\widehat b-(\widehat b)_0\|+(C-1)(V+HB)+Ce+.001.
$$
The remaining comparison reads
$$
 D^+e\le[\max(1-q,h_t/h)+3U^2+C(V_1+HB_1)]e+R_v+H R_b.
$$
For the real linear source the diagonal plus the absolute off-diagonal coefficient is exactly $a+|d_0|=\max(1-q,h_t/h)$. The cubic is Lipschitz with constant $3U^2$. The reference derivative receives the actual difference in velocity. The two chart conversions cost at most $\max(1,H/\beta)$ on entry and $1+\beta/\inf h$ on exit, by directly adding and subtracting the two components. In the ordinary chart $\beta=\max(\beta_0,16\sqrt{Q_*})$, with $\beta_0=.07$ above the entrance and .2 below it.

The rational checker selects an available reference weight at least as large as the entering radius. It obtains $Q_*,h_t/h$ from the same directed original metric formulas as R215, bounding each radial cell by eight subintervals. It first encloses the error over the whole cell by a constant supersolution box for its scalar integral inequality and then advances its sharper endpoint. It charges the full upper time width $(r_{hi}-r_{lo})/r_{lo}$ both to error and strip loss. Its positive final guard and global bounds over the first 140 cells are
$$
 s_{end}>.00027675,\quad \Re b>.4872603,\quad\|b\|<1.514663,\quad\|v\|<.279181.
$$
The lower bound uses the signed lower bound of the reference constant Fourier coefficient on each full cubic, minus its complete nonconstant norm and the actual error of $b$. In particular the limiting shape can be inverted on the complex strip. The largest reference residual on the strips used is below .014529. It is the integral stability estimate, including both actual entering errors, that proves existence.

## Full limiting solution and spatial annulus

For a raw angular cutoff $N\ge224$, project both complete right sides of (1) after their evaluation and project the exact initial functions. The complete reference lies in the projection. Fourier projection contracts every norm used above and commutes with the time-dependent real linear change $v\pm h b$. Therefore the original finite sections satisfy all the uniform bounds and exist through the prescribed endpoint. On a strip narrowed by $\epsilon$, their angular derivatives are uniformly bounded by the larger norm divided by $\epsilon$. On narrowing by another $\epsilon$, the omitted tails of the unprojected right sides are uniformly $O(e^{-\epsilon N})$. To compare two sections in the common moving norm shifted inward by $2\epsilon$, use the same bounds for differentiated differences, since the two complete fields both lie in the certified reference boxes. All remaining difference terms are Lipschitz on the smaller strip, using the preceding derivative bound. The real constant transport still costs zero. Projection tails and the initial tails give, by scalar integration on each of the finitely many cells and the same bounded changes of chart, a Cauchy estimate $O_\epsilon(e^{-\epsilon\min(N,M)})$. This holds for every $0<2\epsilon<s_{end}$. Compactly inside the limiting strip all angular derivatives converge and the integral form of the original time equations passes to the limit. The same difference estimate without projection tails gives analytic uniqueness locally and hence along the shared domain with R208/R210/R215/R216. These angular refinements use the regular two-field Cauchy evolution. The unrelated annular boundary-value fields do not enter the argument.

The real spatial integration is the R208 radial frame integration with precisely its original three-dimensional initial frame and two-jet. Exact Gauss and both Codazzi identities propagate the entire angular frame equations, so the angular period and spatial initial position give one single-valued isometry. For the horizontal displacement, horizontal unit angular tangent, and loss of normal vertical component one may bound the three cell increments by
$$
 (r_{hi}-r_{lo})\sqrt{1+\sup|w|^2},\qquad
 \Delta t\,n_* V_*,\qquad
 \Delta t\,n_*[V_*+V_*^2+256Q_* B_*^2],\quad n_*=(16\inf\Re b)^{-1}.
$$
The second and third inequalities follow from $|m|\le n_* V_*$, $|(m^2+q)/n|\le n_*(V_*^2+256Q_* B_*^2)$, and $E\ge1$. The resulting horizontal position error from $R(\cos\psi,\sin\psi)$ is below .034338, and the horizontal angular tangent differs from $(-\sin\psi,\cos\psi)$ by less than .004593. Thus every horizontal angular slice has winding one and strictly positive polar-angle derivative. At a fixed polar angle its radius increases strictly with material $r$, by the positive horizontal determinant $r\sqrt E\,\nu_z$. This proves embedding.

The small signed receipts are keep-angular-reference-signed.json and keep-angular-reference-barrier.json. Regenerate the intermediate reference with keep_angular_reference.py (one OpenBLAS thread, NumPy 2.3.5 and SciPy 1.17.0), then run keep_angular_reference_signed.py, keep_angular_reference_boxes.py and keep_angular_reference_barrier.py. The last checker binds both recomputable intermediate SHA-256 hashes, the original geometry and rim, the entering certificate, and all four source hashes.

| Item | SHA-256 |
|---|---|
| keep_angular_reference.py | `4bb3ecf39f945a74199e09a4e97068a74aeb2185328deb58c3f7bf60c0739455` |
| keep_angular_reference_signed.py | `564e698bf1053dc45d7712e6cf7a68cd07e8dd8628754af88c845cb41711271e` |
| keep_angular_reference_boxes.py | `f3fb2b6689120f552bbcfff1fc73a16ef9f752f28223544c029cf6f92fab47ed` |
| keep_angular_reference_barrier.py | `ac5da5a2284ce909a4ef74f781eb938a88a7e1105ec2234b3427bdabd1989858` |
| keep-angular-reference-signed.json | `75b1a6b878d9c26b91e2951d18fd46e18b7fdd0358e1a3cfd6ece34afd9f2558` |
| keep-angular-reference-barrier.json | `c847be5c1f0ee69543504157c8f691ed2e2efa0e40dff22b3028922f528934d4` |
| Recomputed numerical reference | `9d6c5714b75dbb1b2c6592757173fb3bd22be1cc8bb0f3152d7e232279c5f861` |
| Recomputed 153 complete residual rows | `df7b8a55f7ba79b625e356a335e80d6ee147cc15d4dadfd16702e3fd97cba159` |

## Complete reproducibility identities

The following are SHA-256 identities of the four retained sources and the recomputable outputs; generated receipts and arrays are not stored in the repository.

| File | SHA-256 |
| --- | --- |
| `keep_angular_reference.py` | `4bb3ecf39f945a74199e09a4e97068a74aeb2185328deb58c3f7bf60c0739455` |
| `keep_angular_reference_signed.py` | `564e698bf1053dc45d7712e6cf7a68cd07e8dd8628754af88c845cb41711271e` |
| `keep_angular_reference_boxes.py` | `f3fb2b6689120f552bbcfff1fc73a16ef9f752f28223544c029cf6f92fab47ed` |
| `keep_angular_reference_barrier.py` | `ac5da5a2284ce909a4ef74f781eb938a88a7e1105ec2234b3427bdabd1989858` |
| `keep-angular-reference-signed.json` | `75b1a6b878d9c26b91e2951d18fd46e18b7fdd0358e1a3cfd6ece34afd9f2558` |
| `keep-angular-reference-barrier.json` | `c847be5c1f0ee69543504157c8f691ed2e2efa0e40dff22b3028922f528934d4` |
| original_rim | `ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3` |
| original_geometry | `80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30` |
| spatial_rim | `196f47ce36c4c91b097d6c8459471c0e047a9b2be061d200b6fcde759b6d0b39` |
| reference | `9d6c5714b75dbb1b2c6592757173fb3bd22be1cc8bb0f3152d7e232279c5f861` |
| all_residual_rows | `df7b8a55f7ba79b625e356a335e80d6ee147cc15d4dadfd16702e3fd97cba159` |
