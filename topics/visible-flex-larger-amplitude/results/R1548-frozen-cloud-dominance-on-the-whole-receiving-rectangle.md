# R1548 supplement — the frozen rectangle meets its actual finite convex parent

**Status: proved within the stated scope.**

At the initial time $h_0=3/16$, use the exact finite, half-turn symmetric 49-by-8192 center array selected in R1545 and the word-zero rectangle of R1548. Use the frozen binary64 angle, modulo $\pi$, whose round-trip decimal is $2.820613741122938$. The signed inward graph of R1548 replaces an actual patch of the full compactly smoothed convex parent. On the entire closed rectangle its parent is exactly the stated ball-plus-two-ellipsoids generator. The directed support lead over the competing full weighted log-sum-exp is greater than $0.00012960$.

## The two supports

For a unit vector $n=(t_x,t_y,1)/s$ in the registered upper frame, $s=\sqrt{1+t_x^2+t_y^2}$, remove the common ball support $R=.197$ and multiply the residual support by $s$. The generator then has value

$$
L(t)=z_c+\sqrt{a^2t_x^2+d^2t_y^2+b^2}
          +\sqrt{d^2t_x^2+A^2t_y^2+e^2}.
$$

Here $a=.075,b=.016,A=.29,e=.00016,d=.00013$, $z_c=.5325-R-b-e$. The R1548 input convention treats the stored floating parameters as their exact binary values. The $10^{-12}$ guard below also covers evaluating the elementary constant sums as binary64. The competing residual at a unit normal is the logarithmic support
$\eta\log(1+\sum_j\exp(Y_j\cdot n/\eta+\log w_j))$, $\eta=1.2\,10^{-7}$. The origin has weight one. Its excess over the support of the center set including the origin is bounded above by

$$
\eta[\log(401409)+\max(0,\max_j\log w_j)]<0.000001548329 .
$$

The centered generator's horizontal position is $\nabla(L+Rs)$. Each component is strictly increasing in its own nonnegative slope and nonincreasing in the other. At $(.4,.002)$ each component strictly exceeds the corresponding half-width $(.13,.27)$. Thus on the two upper faces of $[0,.4]\times[0,.002]$ the derivative of the Legendre objective for any point in the corresponding positive graph rectangle points outward (the derivative into the box is nonpositive on its lower faces). Equivalently, minimizing the strictly convex objective on this compact slope box supplies its unconstrained minimizer, with coordinate slope zero allowed on a lower face. Reflections cover the full physical rectangle. These facts also justify excluding a slope cell $[a,b]\times[c,d']$ whenever the first physical coordinate at $(a,d')$ exceeds .13 or the second at $(b,c)$ exceeds .27.

## Integer and interval certificate

Quantize each exact IEEE input coordinate by $Q=2^{27}$, the rotation sine and cosine by $E=2^{30}$, and slopes by $T=2^{32}$. The frozen angle lies in $[2.82061374112,2.82061374113]$. Directed sine and cosine put each rounded rotation coefficient within $2/E$ of the true coefficient. Rounding input components and output horizontal components gives error less than $5/Q$ per rotated coordinate. Taking both horizontal absolute values gives a simultaneous upper bound for all four reflected directions. The resulting integer support table on slopes includes 200705 distinct triples. For each center difference its linear form over a slope rectangle attains its maximum at a corner. An actual table row that dominates a competitor at all four corners permits removing the competitor. If two rows agree they are retained by the pruning test. The initial integer anchor pruning leaves 1383 rows. All comparison arithmetic fits signed 64-bit integers: coordinate differences are at most $4Q$, $t_x\le13T/32$, $t_y\le17T/8192$, and the vertical multiplier is $T$.

On every retained closed slope cell take the supporting tangent plane to the convex function $L$ at its midpoint. Subtract the maximum of the remaining integer linear forms divided by $QT$. This gives a concave lower function for the unrounded support difference up to the explicit quantization error. Its minimum occurs at a corner. Subtract $5(1+t_{x,\max}+t_{y,\max})/Q+10^{-12}$; divide the positive lower bound by the upper bound on $s$; then subtract the logarithmic excess above. All support, sine, cosine, square-root and logarithm endpoints are directed in 100-bit Arb. The original $13\times17$ closed mesh excludes 77 cells by the physical-coordinate check and certifies all remaining 144 cells. No cell needed additional division; the smallest reported lower bound was $0.00012960856238$.

The parent switch has half-width $10^{-5}$ in unit-normal support. The strict lead makes the smoothed parent support equal to the generator support in a neighborhood of every normal belonging to the physical rectangle. Their support positions and all derivatives in use therefore agree there. Therefore the compact R1548 graph meets this actual parent with the specified two-jet. The parent support everywhere dominates the generator support, so the entire generator and each of its radius-$R$ inner balls are contained in the parent. A vertical ray below an original graph point stays in that generator ball for vertical distance $2R n_z$. Here $n_z\ge(1+.4^2+.002^2)^{-1/2}$, so this distance exceeds .365. R1548's height comparison gives absolute graph change below .16 (the two depression bounds .021 and .014, interaction .062, free depth .03501 and spline sum .02401 suffice). The replacement stays above the lower convex boundary throughout. R1548 already bounded this whole replacement in $B(0,.76)$; R1545's bound for unions with $B(0,.85)$ applies to the same positions and gives diameter below 1.868269 for that union.

## Exact original evidence and scope

The selected center raw SHA256 is `af2bca7ecc79ff6614f97b3056b11dd8e57f339e5232f0150b0f9288736f420e` and logweight raw SHA256 is `c12077859fc03238992f48c2674f4830260e2eae619c5b6808e16429cf1682bf`. Source package `558eec689c07099c016e99c91f6d9ba3b76b1bc8` has 8047 bytes. The original workflow `28b97b5debfe7133f3f57d0e9cd379e026e61644`, trigger `837b7f9e3d24a6d4f02fe2d8ce42d6621580336f`, run `48468325198` and job `148885921802` produced artifact `16364651171`, 7373658 bytes, ZIP SHA256 `0b9ddf82d2bc01ef6abb6182a2a7dbac608f7916abf09c7f474f174e4fff676e`. The complete small original scalar receipt is `ee05902cb8266a3a3a3cafc5b4580c04a8dc943b` (2759 bytes). The exact source verifies the selected raw hash before checking any geometric claim.

The support certificate identifies the real initial finite convex parent along the entire graft. The passage from the hard edge to this parent, a common metric on the connected cap, and the full closed movie still require separate arguments. In particular, a zero step expressed in independently saved frames from an older radial development does not establish a continuous material metric: those frame-based experiments have only their stated sampled meaning.
