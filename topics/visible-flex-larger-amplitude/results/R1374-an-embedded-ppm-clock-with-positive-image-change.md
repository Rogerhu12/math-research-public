# R1374 — All-time embedding, positive image displacement and a strict small-amplitude bound for the ppm clock

For the R1373 checkpoint `ce3b6533276a2601590165c8936d788bc2cbf6db76ce34642921eee289612f2a`, every actual phase of the finite analytic torus movie is an embedding. The images at $u=0$ and $u=\pi$ have different enclosed volumes and therefore have positive Hausdorff distance even after optimal Euclidean alignment. These are properties of the finite comparison world whose complete material metric error is below one part per million.

Write the Cartesian world in its rotating orthonormal cylindrical frame as $P=(R,T,Z)$. Put $S=P_s,\ Q=P_\theta+(-T,R,0)$, $N=-S\times Q$, $\rho=\sqrt{R^2+T^2}$ and $c=129/200$. Let $\alpha$ be the actual Cartesian azimuth of $P$, and let $e_r(\alpha)$ denote its actual horizontal radial unit vector. The checker covers the entire radial circle by 8,192 closed cells. In each cell it bounds the angle-time mean and every signed angular-time Fourier amplitude of all nine entries of $(P,S,Q)$ by the directed root-of-unity transform and radial derivative remainder of R1373. Taking the sum of the nonconstant amplitude bounds covers all angular and time phases. It obtains
$$
R>0.27890789064,\qquad
(P-ce_r(\alpha))\cdot N>0.01772274551681.
$$
The core vector is expressed in the same frame as $P$. The second inequality is enclosed by first testing $(P-(c,0,0))\cdot N$ and debiting at most $c|T|(|N_r|+|N_\theta|)/R$, since $|(R,T)/\rho-(1,0)|\le |T|/R$.

The toroidal direction map is
$$
P\longmapsto\big(\alpha,\arg((\rho-c)+iZ)\big).
$$
Its Jacobian in material coordinates equals, up to sign, $(P-ce_r(\alpha))\cdot N/[\rho((\rho-c)^2+Z^2)]$. The positive support excludes the core circle, so this is everywhere a local diffeomorphism. The first angle is $\theta+\arg(R+iT)$, and $R>0$ makes it homotopic to $\theta$. In each of the 8,192 cells the checker proves one of four conditions on the full cell. Either $\rho>c$ where $\cos s>0$, or $\rho<c$ where $\cos s<0$, or $Z>0$ where $\sin s>0$, or $Z<0$ where $\sin s<0$. Hence the straight-line homotopy from $(\rho-c,Z)$ to $(\cos s,\sin s)$ stays nonzero. The toroidal direction map is homotopic to $(s,\theta)\mapsto(\theta,s)$, of absolute degree one. A local diffeomorphism from a compact connected torus is a finite covering, and here it has exactly one sheet. The original map is injective and is an embedding at every phase.

To distinguish images use the signed flux
$$
V(u)=\int_{T^2} Z\,dX\wedge dY
=\int_{T^2} Z\,[R_s(R+T_\theta)+T_s(T-R_\theta)]\,ds\,d\theta.
$$
An exact integer convolution first computes the coefficients of the expression in brackets, then multiplies by $Z$ and keeps precisely zero radial and angular frequency. All coefficients divided by $4\pi^2$ are Gaussian rationals. Conjugate symmetry is checked exactly. The constant term is negative and the only nonzero positive time frequencies are $1,2$. In particular
$$
\frac{V(\pi)-V(0)}{4\pi^2}
=-\frac{995192413282703830066222547316190349269094282149883358231672366709910968053315703}
{65185151242703554760590262029100101153646988597309960020356494379340201592426774597868716032}.
$$
Both values have the same strict negative sign. By the divergence theorem the absolute flux is the bounded region's volume at each embedded phase, and the two unsigned volumes differ by about $6.0272\times10^{-10}$. Consequently no isometry in $E(3)$ identifies the two images. In computing the infimum of their Hausdorff distance one may restrict translations to a bounded set, since both images are compact. Compactness of $O(3)$ then gives a strictly positive minimum.

The material motion remains small even when all phases are included. Remove the ambient rotation by $\tau$ from the material field $F_\tau(s,q)=X(s,q+\tau,4\tau)$. Only atoms with $2j+4k\ne0$ can change. If $L_i$ is the sum of the absolute stored coefficients of those atoms in cylindrical component $i$, then $\delta_{\rm mat}\le 2(\sum_i L_i^2)^{1/2}$. The actual half-turn pair at $s=q=u=0$ has chord $2r_*>2.74991802$. Direct dyadic comparison gives $\sum_iL_i^2<(0.01015\,r_*)^2$, thus $\delta_{\rm mat}/D<0.01015$.

The native root independently read both full kernels and reran them to actual exit0 on the same ce3 word. The original audited embedding and volume source SHA-256 values were `76f8e7877f5353e786f0c52fb732c35ee6ad80b7d09b25380fd9096fe8f147d1` and `6dfaaebed3e0f822cf53b7a88ecc247656b4bae9fc9d4a11a0ef8ff430449584`. The published versions add explicit rejection of an aliased radial grid/nonpositive core and of equal endpoint unsigned volumes. These guards do not change any accepted arithmetic. The complete sources are [embedding](../computations/clock_embedding_certificate.py), [exact volume](../computations/clock_exact_volume.py) and [all-time material upper bound](../computations/clock_material_displacement_bound.py).

The independent native embedding run gave support numerator `92021755871594281189240035154654` and radial numerator `1448172564421824136132488347535033`, both over $2^{112}$, with all 8192 degree cells accepted. The exact upper-bound calculation gave
$$
L_0=\frac{24714729646474497318197569497}{2535301200456458802993406410752},\quad
L_1=\frac{12256917672607834441328124977}{2535301200456458802993406410752},\quad
L_2=\frac{5526900069813847040618032363}{633825300114114700748351602688}.
$$
The actual half-turn chord is $228454251148664538192546840863577375/83076749736557242056487941267521536$. The squared strict margin is the positive rational
$$
\frac{231689853518321276235110553917955382652347828451533025403325827878449}
{706738825911353731833319000297167406330993558750247583248642480517047910400}.
$$

[R1376](R1376-a-certified-full-time-normal-tube-for-the-ppm-clock.md) now separately proves the full movie has reach at least .275. Fixed-metric convergence remains open. The all-time material upper bound excludes this particular finite world from the macroscopic completion criterion. Its embedding and volume certificate are not automatically transferred to a corrected world with a different coefficient identity.

~~~sh
mkdir -p runtime
python computations/generate_larger_clock_state.py computations/contact_cubic_torus_seed.py --kind symmetric --out runtime/physical-jet-initial.npz
python computations/clock_physical_metric_error.py runtime/physical-jet-initial.npz runtime/canonical.npz --write-canonical --certify-positive
python computations/clock_full_gram_bound.py runtime/physical-jet-initial.npz runtime/canonical.npz --radial 2048 --epsilon .000001
python computations/clock_embedding_certificate.py runtime/physical-jet-initial.npz --radial 8192
python computations/clock_exact_volume.py runtime/physical-jet-initial.npz
python computations/clock_material_displacement_bound.py runtime/physical-jet-initial.npz
~~~


## Completed public cold geometry replay

[Run 47739626449](https://github.com/Rogerhu12/math-research-public/actions/runs/47739626449), job 146367594013, completed successfully. The root read the returned numerical log. Its actual pull/read commit was 72071b15839eb459904b06b1f7fcac7c075d767a, with empty differences for all three README files. It regenerated the public f618 world and 9ece canonical tensor already identified in the R1373 public receipt.

On that actual public word the all-time embedding numerator was 92021755871594281219206024111667 over $2^{112}$, with all 8192 degree cells accepted. The exact signed flux difference divided by $4\pi^2$ was
$$
-\frac{995192413282639046505767742402068200711990386233693273944782106542318152267593389}
{65185151242703554760590262029100101153646988597309960020356494379340201592426774597868716032}.
$$
Both endpoint fluxes are strictly negative, and the exact material upper bound again passed at $203/20000$. The generated public input has its own literal coefficient identity, so its rational numerators are retained separately from ce3. Artifact 16025396089 has 43810 bytes and ZIP SHA-256 6a2d3bf8d2e9b1ec810f802bd47eeffe6431c2a7c71015a0fafb47366d0c8fac.
