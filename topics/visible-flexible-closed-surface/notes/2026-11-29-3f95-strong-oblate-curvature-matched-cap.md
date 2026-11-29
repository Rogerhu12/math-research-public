# A physical over-hemisphere receiver with a curvature-matched outer band

Session Astra-visible-flex-3f95e8ce-20261129, 2026-11-29. This records a different closed-cap design problem from the Smyth run. The local strong shoulders still use their material arc. The cap's incoming boundary now has the same orbit size, first arclength derivative, and intrinsic Gaussian curvature as its actual negative-curvature inlet.

## Material input and projected receiver

[The native generator](../scripts/3f95_strong_oblate_native.cjs) evaluates the R327 twelve-harmonic support inverse, smooth curvature return, accumulated turn and Cartesian position on the full material half-sector, with D3 reflection and rotation. It integrates the original quartic through $.11$ and then a genuinely variable negative-curvature metric. In outward physical arclength from the belt, its warp solves

$$
f''=\mu^2 f,\qquad \mu^2=\mu_0^2\exp\!\left[S_3(t)\sum_j c_j\cos(j\pi t)\right],\qquad \mu_0^2=\frac{120(.11)^2}{1+10(.11)^4}.
$$

Here $t$ is the fraction of the chosen coast length, $S_3(t)=3t^2-2t^3$. The two normal curvature coefficients $n,m$ in the orthonormal meridian and orbit frame satisfy $l=(m^2-\mu^2)/n$, $n_s=m_u/f+(f'/f)(l-n)$ and $m_s=l_u/f-2(f'/f)m$. The material position and frame evolve by their Cartesian Gauss equations. The four-stage solver uses reflected, centered fourth-order angular differences. The original zero-control first threefold $P,V,A$ coefficients at angular size 1536 differed from the previous independent 3072 pilot by $1.35\cdot10^{-9},4.26\cdot10^{-8},2.00\cdot10^{-6}$. This generator defines its own numerical input. Its binary fields are independent from the released R350 tensors.

A design may also change return harmonics outside the $.790$ constant-curvature arc. The mean bias fixes the total turn $H=\pi/3$. One cosine amplitude restores the first axial radius $A$. For every positive-curvature profile in this branch the derivative with respect to that amplitude is strictly positive. Indeed, the derivative of the cumulative turn $\beta$ is the cumulative integral of $S_5$ times the decreasing function $\cos(\pi t)$ minus its $S_5$-weighted mean. It is positive strictly between the start of the return and its far end. The derivative of the position moment $A=\int(\sin\beta+\cot H\cos\beta)\,du$ has the positive weight $\sin(H-\beta)/\sin H$. The program solves the numerical moment using $A=.9027109043003549$. Transferring a new shoulder to the exact R327 value would require two enclosing amplitude values for its exact moment. No inherited whole-surface geometry is asserted for a changed return.

Let $D_0$ be the chosen vertical drop, $f_*,p_*$ the measured end warp and slope, and put

$$
x=\frac{D_0p_*}{D_0p_*+f_*\sqrt{1-p_*^2}},\qquad
a=\frac{f_*}{\sqrt{1-x^2}},\qquad b=\frac{D_0}{1+x},\qquad \theta_*=\arccos(-x).
$$

The axisymmetric reference disk has $r=a\sin\theta$, $z=c+bv+E y^2(1-y)^8$, where $v=\cos\theta$, $y=(v-\cos\theta_*)/(1-\cos\theta_*)$ and $0\le\theta\le\theta_*$. The extra polynomial has zero value and slope at the rim and vanishes at the pole. Writing $w=\sqrt{r_\theta^2+z_\theta^2}$, the principal curvatures in the upper outward normal are

$$
k_r=\frac{r_\theta z_{\theta\theta}-z_\theta r_{\theta\theta}}{w^3},\qquad
k_u=\frac{z_\theta}{r w}.
$$

The rim $k_r$ depends affinely with nonzero slope on $E$. The generator sets $E$ so $k_rk_u=-\mu_*^2$ exactly in these real formulas. The intrinsic metric in its own $t=\theta/\theta_*$ is $g=(\theta_* w)^2dt^2+a^2\sin^2\theta\,du^2$. In pole-out arclength its rim slope is $-p_*$. The default drop is one, the source coast length is $.196171875$ and all its warp controls are zero. It gives $f_*=1.0400747871783973$, $p_*=.34223002299301775$, $E=-5.258698478574322$ and two independent evaluations of the same curvature $-1.4498772347406164$ and $-1.449877234740617$.

## Cauchy trace and complete spatial experiment

[The mouth solver](../scripts/3f95_strong_oblate_mouth.cjs) takes the Dirichlet data from the actual squared distance to $C=(0,0,.24)$. With $\rho=|X-C|^2/2$, the rotational reference height makes the mean Dirichlet difference zero. It uses the first $K$ even threefold coefficients of the actual trace for the inhomogeneous data and solves $\det_g(\nabla^2\rho-g)=K_g(2\rho-|\nabla\rho|^2)$ on the full reference disk. The outer ring is reconstructed by the Gauss frame and the complete position is differentiated in angle. Its boundary trace determines a genuine physical set of three Cartesian radial jets. A mixed-type disk has no elliptic existence assertion here. Shape constraints used during a design include the principal curvatures obtained from the actual estimated second form and the positive support factor. The affine step is followed by re-evaluation of the nonlinear field.

The boundary matching reduction, in pole-out arclength on both sides, uses the complete Dirichlet trace and the signed physical Neumann trace. Matching $f$, $f'$, $K_g$, both scalar functions, $h=(X-C)\cdot N>0$ and nonzero orbit normal curvature then permits exact two-jet matching after one rigid placement. The [driver](../scripts/3f95_strong_oblate_closure.cjs) forms the actual rim $\rho$ and $\rho_s$ from $P,V$ on each side. Its discrete trigonometric convolution records coefficient absolute sums through angular orders two and one respectively, as well as direct Cartesian position and velocity discrepancies. The optimization switch uses angular weights and includes the first omitted position modes. A low-dimensional unweighted Neumann experiment went from about $.0199$ to $.00654$ by varying the negative-curvature coast. A different uncontrolled-geometry return design gave an actual reconstructed disk curvature above ten and was discarded.

For the original-return fixed pilot, the independent native table is
`659364cd1373e32f37795bb1c3b44e81dd2488c8c84e7d1d66e6c546f31721cb`, the scalar position-potential coefficient row is
`c99f3831cd288dff0de43e25af3c8cc5728ca29b743fa138428c62f6e2b6a095` and the printed 35-mode outward-rim table is
`c6f6c9b655abfb1fc79f31e35877b2512f3bccc810fa63ca3cf91d03a89420df`.
The five prescribed modes are $.07344972638,.00863958401,.00309190451,.00164191889,.00072117401$. Before any positional repair the entire-disk sampled relative Gram was $.00012037510$. The scalar curvature monitor was $5.520$ and the inlet monitor $4.270$.

[The spatial consumer](../scripts/3f95_strong_oblate_positions.cjs) forms an entire finite 128-span disk using the first 55 threefold harmonics, exact quintic interpolation of the literal binary radial position/velocity/acceleration, and the unique isotropic Cartesian two-jet at its pole. It fits all three exact radial jets of the 65-mode **numerical inlet table** by three separate right Hermite lifts of fixed widths $.18,.16,.065$ in cap $t$. In this prototype the source outside those 65 harmonics is not paid. The complete regular cap is well defined with a boundary. A global attachment to the literal R350 sleeve has not been certified.

Free terms are actual XYZ displacements proportional to $t^3(1-t)^3T_j(2t-1)$ in the full material angle. Their full rim two-jet is zero. Further localized radial bands preserve both endpoints. All spatial optimization leaves the intrinsic warp, finite native donor, three lift widths, and material input fixed. Measurements on the same 128 radial knots by 131 half-sector angles were $.020526771$ before the free XYZ solve, $.010755089$ for 5/5 bands and harmonics and $.007564144$ for 7/7. The last common maximum curvature was $6.145$, axial support exceeded $.7834$, norm was below $1.644$ and the mixed bound below $3.498$. These are samples. The two correction coefficient SHA-256 values in that pilot are `2cad66630f4e4ab5e97c1edee842a1785d3626a0c7d3903ce66cbd44a4a0bb2c` and `7eea4eb223e358b6e031fb31526b5d600df3187c5dcba5be414550760aad7273`. The new construction has not reached the requested tolerance.

~~~sh
node scripts/3f95_strong_oblate_closure.cjs --spatial
node scripts/3f95_strong_oblate_closure.cjs --design --angular 384 --dirichlet 4 --scalar-modes 6 --scalar-bands 7 --epochs 5 --coast-controls 3 --return-controls 3
~~~

The first command solves a single fixed input. The second changes actual physical data before a later metric freeze. Both write short scalar/identity rows to stdout. No disk or field arrays are archived.


The default 35-mode physical rim comparison against the 65-mode native reference gave absolute-sum angular derivative estimates $(.00098133,.0262823,.968785)$ for $\Delta\rho$ through order two and $(.0512817,.732924)$ for $\Delta\rho_s$ through order one. This directly quantifies the missing high-frequency boundary information. The additional $.63$-localized 5/7 spatial field, SHA-256 `93be9791d58f359f624f6d331938274d68e701cb28a31b3b802860c3637df097`, reduced the same full common grid peak to $.005343519$ with sampled maximum curvature $6.3170$.

The second command was run as written. Its first six local weighted Neumann-design norms were $.3298733,.2061674,.1574711,.1384147,.1316273,.1306462$. The last native table was `7a12679c3090b3bb8d2ba5d6c3206ffa830f4d041d3605e256e3127131abe187` and the scalar state `502fe8c8d2ca02b89c53ff6eceb2417641dc4481c7fec15f72e219add1275825`. The full physical signed-trace comparison of the last terminal output gave $(.00083174,.042290,4.46889)$ and $(.034685,1.01664)$. Its full second-order Dirichlet and first-order Neumann discrepancies exceed the default values. An improvement of the finite low-mode design norm does not establish an improved closed surface. This case motivates retaining the measured high-frequency Dirichlet input during the interior solve.
