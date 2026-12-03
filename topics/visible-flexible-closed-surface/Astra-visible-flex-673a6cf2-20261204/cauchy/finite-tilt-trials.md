# A prescribed 0.148-radian tilt in an annulus reconstructed from both ends

**Numerical evidence.** The computations below keep the inner normal inclined by $0.148$ radians at every optimization step. The outer normal is vertical. They produce explicit positions across the intervening annulus. The input interval and first target are concrete derivatives of the [run125 flux-gate donor](../../../visible-flex-larger-amplitude/scripts/resume_20261129/r1028_registered_two_height_annulus.py). R1025 and R1303 concern different donors and give no inverse bound for this finite computation.

## Physical height, fixed metric and Cartesian reconstruction

Use $1\le r\le1.9$, $u\in\mathbb R/(2\pi\mathbb Z)$ and prescribe $g=E(r)\,dr^2+r^2du^2$. A single global height $Z(r,u)$ avoids a change of height axis at the middle. With the standard polar Christoffel symbols, its exact scalar Darboux equation is
$$
 Z_{rr}(Z_{uu}+rZ_r/E)-(Z_{ru}-Z_u/r)^2
 -\frac{E'}{2E}(r+Z_rZ_{uu}-Z_u^2/r)=0 .
$$
Indeed $\det\nabla_g^2Z=K_g\det(g)(1-|\nabla_gZ|^2)$ and $K_g=E'/(2rE^2)$. The full Cauchy heights on the inner and outer circles and their radial two-jets are those of $Z=r\sin(.148)\cos u+d$ and $Z=0$, respectively; the inner constant $d$ is an unknown. No step changes the endpoint inclination.

For the first metric use the actual angular clock $\phi(r)=.148\,\mathrm{clock}(r,.22)$ and initial arch $H(r)$ from run125. The starting height is $r\sin\phi(r)\cos u + H(r)\cos(.148/2)$. Set
$$
 E(r)=1+H'(r)^2+\tfrac12 (r\phi'(r))^2
$$
once for all layers. This is the angular mean radial metric of the starting physical run125 seed; it differs from the other metrics discovered later in run125. The Fourier/quintic height increments, including a release of the inner constant, leave the terminal two-jets as above.

At every evaluation, form the regular horizontal coframe with $e=(r^2-Z_u^2)^{1/2}$, $a=-Z_uZ_r/e$, $b=(E-r^2Z_r^2/e^2)^{1/2}$. Its connection is $\omega_u=(e_r-a_u)/b$, $\omega_r=(a\omega_u-b_u)/e$. Integrate $\alpha_r=\omega_r$ independently from the actual tilted and horizontal terminal tangent angles. For each development integrate
$$
 P_r=(b+ia)e^{i\alpha}
$$
from its corresponding true projected boundary position $r(\cos(.148)\cos u+i\sin u)$ or $r e^{iu}$. Center the mean horizontal difference of the two developments at the integration grid's nearest circle to $\sqrt{1.9}$ by a single inner translation at that resolution. The continuous comparison uses the mean at precisely $\sqrt{1.9}$. Blend $P=(1-w)P_L+wP_R$ by the quintic smoothstep on $[1.15,1.70]$. The actual positions tested are $(\Re P,\Im P,Z)$. The computed first and second derivatives include the first and second derivatives of this blend. An actual smooth solution of the scalar equation with positive $e,b$ is globally developable on the annulus: the projected flat connection extends the outer flat boundary with winding one and zero translational period. Its periods stay trivial by flatness of the Euclidean development connection. Inner projected Cartesian data in the exact case are the plane ellipse's data up to a horizontal Euclidean motion, fixed here by reflection orientation and translation. A finite nonzero-residual reconstruction instead pays its actual three physical Gram errors. All observations below are finite radial/angular integrations of the explicit position, with no claim of an interval certificate.

## First target

Two accepted Darboux-residual steps at 50 height coefficients reduced the 181/65 physical spectral Gram peak from $.1524192$ to $.1098679$. Then the actual three Cartesian Gram rows were optimized. The coarse 8-span, mode-6 space accepted five steps, with the next line search failing. Its two retained radial/angular evaluation-grid peaks were $.008205012$ and $.008224679$. The 16-span, mode-10 space has 166 unknowns. It accepted six steps, giving a 721/129 independently integrated peak $.005316016$, near-cut horizontal position disagreement $.000811223$ and tangent-angle chord disagreement $.000816782$. The measured maximum absolute principal curvature was $18.713$ or less on these three finite grids. Every change of space inserts the old quintic knots and retains all old angular modes with their exact mathematical coefficients.

Adding 32-span, mode-14 height controls gives 466 unknowns. On the same fixed geometry, five further accepted steps give the following whole-annulus observations.

| Integration resolution requested, radial/angle | Spectral Gram | Cut positions | Cut frame chord | Max absolute principal curvature |
|---|---:|---:|---:|---:|
| 181/65 | .004636761 | .000712321 | .000702418 | 23.77645 |
| 361/97 | .004637893 | .000712495 | .000684319 | 23.90463 |
| 721/129 | .004637947 | .000712475 | .000695176 | 23.91561 |

Radial integration uses an even number of substeps between every spline knot and every arch breakpoint. The reported frame chord compares two unit planar tangent directions. Each cut observation uses the nearest grid radius, so those three columns do not compare pointwise at exactly the same radius. The true degree-of-freedom refinement improved Gram error while worsening the local focal-radius test. These are far from the full target.

The source from run125 has SHA256 30b262d7b7cc48a7a17d14cc26fbfe7f253866a336382afa796fc2648d8efc02. The reproducible final 166- and 466-word-array SHA256 values in the local environment are 1fbe9b9a160f081967ddac7feaab63435903e0f869ab8b0b37227f584fac4858 and b74ee0fa4d40a4102df6be542fa5ab26917df435a57fd91f7d45c28ccc6495d7. Two memory-limited prototype runs exited 137; the final run used the factored radial/angular basis, stored accepted steps and finished. The earlier dense-basis implementation had a different last-bit lineage.

Run with one BLAS thread, Python 3, NumPy 2.3.5 and SciPy 1.17.0. In this directory and with a writable temporary directory, use

    OPENBLAS_NUM_THREADS=1 python finite_tilt_height.py --steps 2 --output /tmp/front-d.npy
    OPENBLAS_NUM_THREADS=1 python finite_tilt_cartesian.py --steps 6 6 --initial /tmp/front-d.npy --output /tmp/front-c.npy
    OPENBLAS_NUM_THREADS=1 python refine_finite_tilt.py --fit 89 41 --initial /tmp/front-c.npy --output /tmp/front-r.npy

The commands regenerate the coefficient arrays; the arrays are not repository inputs.

## A separate smooth metric with a curvature constraint

For this second problem put $x=(r-1)/.9$, $\phi=.148[1-S_5(x)]$ and $H=.015\cdot64[x(1-x)]^3$, then freeze $E$ by the same displayed formula. It is a different fixed metric. At 16 spans/mode 10, thresholded Gram steps initially gave a dense-grid curvature of 2.15339 despite satisfying the two then-used curvature observations. A subsequent solve includes four separate independent curvature/Gram grids (141/57, 241/73, 361/97, 721/129) as acceptance tests, lowers the warm field by a factor $.8$, and uses a linear minimax program for both signed Gram eigenvalues and all linearized curvature rows. Each candidate is re-evaluated using its complete nonlinear Cartesian position. The threshold 2.15 concerns the moving annulus grids; it does not certify a tube or a whole diameter ratio.

    OPENBLAS_NUM_THREADS=1 python finite_tilt_cartesian.py --arch-height .015 --curvature-limit 2.15 --steps 8 6 --output /tmp/guard-c.npy
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python guarded_tilt_step.py --input /tmp/guard-c.npy --output /tmp/guard-lp.npy --steps 2

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python finite_tilt_xyz.py --height /tmp/guard-lp.npy --steps 3 --output /tmp/guard-xyz.npy

The two accepted minimax steps reduce the four-grid Gram maximum from .104129596 to .093898094 and then .082983028. The corresponding observed curvature maxima are 2.011291, 1.985315 and 2.077197, rounded upwards. The final height coefficient buffer has SHA256 db9afef04ab3039b1dbb9400369d642a3280a2c2a28872fbbbf1e5a18962636d.

The last command keeps the same height-developed reference position and independently releases all three Cartesian components. It uses 140 tensor spline and Fourier coefficients with zero value and first two radial derivatives at both true ends. The Cartesian acceptance step uses a fifth grid (97/43) alongside the four above. Three true updates reduce the maximum Gram observation successively to .06882626, .06544827 and .06458418 (last value rounded upwards). The final Cartesian coefficient buffer has SHA256 03b25acd5ef053d37faee9fdc2c78a19bc4b75c4b3ee51053922ecd350e90ed6. File headers are excluded from both buffer hashes. A subsequent repeat with these emitted coefficients, zero optimization steps and five independent radial integrations gives the following maxima, rounded upwards.

| Requested radial/angular resolution | Physical Gram | Maximum absolute principal curvature |
|---|---:|---:|
|97/43|.063753995|2.13427914|
|141/57|.064150340|2.14697941|
|241/73|.064356292|2.14476944|
|361/97|.064499565|2.14693244|
|721/129|.064584173|2.14753761|

The residuals refer only to the intervening physical annulus and substantially exceed one part per million. The curvature observations apply at sampled points. In particular they give neither a closed registration nor an all-pair tube estimate. A trial to continue the high-resolution solve was interrupted by a host memory limit after writing the third accepted Cartesian coefficient buffer. The zero-step repeat above completed.

### A rigorous metric-error floor for this second target

The final smooth target at $a=1$, $b=19/10$, $w=b-a=9/10$, $\theta=37/250$ admits no map with the prescribed two rigid planar ends and relative Gram error smaller than
$$
 \frac{258489477457}{30476841375000}>0.0084815.
$$
This applies to the full smooth target independently of the optimization spaces and includes arbitrary center translations and in-plane rotations of the inner disk. It accounts for part of the observed finite residual. The two-step Darboux / 466-unknown first target has different radial length, and the numerical floor displayed here does not apply to it.

To see this, let $\ell=\int_a^b\sqrt E\,dr$. Relative spectral error $\varepsilon$ bounds the actual length of each material meridian by $\sqrt{1+\varepsilon}\,\ell$. Apply the antipodal meridian calculation of [R1289 (4)–(9)](../../../visible-flex-larger-amplitude/results/R1289-planar-cuff-pose-bounds-and-the-vanishing-motion-of-uniformly-thick-nested-thin-donors.md) to this upper bound. Explicitly, averaging squared endpoint chords at opposite labels eliminates the term linear in the arbitrary translation $v$ and gives the squared length $|v|^2+w^2+ab|(S-I)e|^2$ for horizontal unit vector $e$. A rotation's axis-perpendicular plane meets the horizontal plane in a line, so the maximum over these $e$ equals the three-dimensional operator norm squared. In particular it is at least the squared change of the vertical unit normal, $2(1-\cos\theta)$. Thus
$$
 (1+\varepsilon)\ell^2\ge w^2+2ab(1-\cos\theta).
$$

For the actual frozen second metric, $\ell^2\le w\int_a^b E\,dr$ by Cauchy–Schwarz. Write $x=(r-a)/w$ and integrate each polynomial in the mean of $E=1+H'^2+(r\phi')^2/2$. With $J_{i,j}=1/[(i+j+1)\binom{i+j}{i}]$ the exact unit-interval integral of $x^i(1-x)^j$, the two respective contributions to the mean are
$$
 (192(.015)/w)^2(J_{4,4}-4J_{5,4}+4J_{6,4})
 =128/86625,
$$
$$
 (30\theta/w)^2(J_{4,4}+2w J_{5,4}+w^2J_{6,4})/2
 =3193877/77962500.
$$
Consequently $\ell^2\le81271577/96250000$. The alternating cosine bound $1-\cos\theta\ge\theta^2/2-\theta^4/24$ gives a squared chord lower bound $399160140941/468750000000$. The ratio of this lower bound to the preceding upper bound, minus one, is the asserted exact floor.
