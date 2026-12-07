# Complete two turning-circle coefficients of the prescribed nonlinear rotation

At the actual narrower solution of [R556](../results/R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md), put $Q=-wB_{\theta\theta}/\sqrt W$, $q_0=\langle Q\rangle_\theta$, and $\partial_\theta\phi=Q/q_0$. The intervals below hold on the two actual turning circles, for every material angle, with outward time pointing into the positive cap. They use the changing scalar, metric amplitude and root of the same solution.

| Quantity | South | North |
|---|---:|---:|
| Material root | $[4.67141821483118,4.67141821486007]$ | $[6.23092033081568,6.23092033134028]$ |
| $q_0$ | $[1.00700333180310,1.00700515354233]$ | $[.91952686789296,.91952792440710]$ |
| $\|V_{\rm Liouville}\|_\infty$ | $<2.519527$ | $<1.295736$ |
| $\|\partial_\phi V_{\rm Liouville}\|_\infty$ | $<8.763342$ | $<4.641727$ |
| $\|\partial_\phi\log W\|_\infty$ | $<1.403251$ | $<.634193$ |
| $A_1$ | $(.0335866,.0456309)$ | $(-.389676,-.366147)$ |
| $D_1$ | $(.0437064,.0557500)$ | $(-.412955,-.389425)$ |
| $\|A_1-D_1\|_\infty$ | $<.018899$ | $<.045588$ |
| $\|\partial_\phi^i (A_1,D_1)\|_\infty$, $i=2,3,4$ | $<.802282,\ 17.731,\ 520.061$ | $<.613950,\ 5.581,\ 46.877$ |

The receipt contains the signed intervals at orders zero through four, including the correlated difference and $(3A_1+2D_1)/10$. The complete nonlinear scalar still has untested modes above physical frequency nine; these angular coefficient bounds and the natural/raw cap forms in [R559](../results/R559-complete-positive-cap-coercivity-at-the-prescribed-nonlinear-rotation.md) themselves hold at every angle.

**Two moving roots and the mean.** Use the explicit material metric root isolation from [the moving-root proof](2026-12-07-e68bc6c3-R549-projected-moving-roots.md) with $|\delta\eta|<1.335\cdot10^{-10}$. The compact support of $x d_1$ is separated from both roots. At the same physical time the six bounds for $z$ in the original orthonormal metric are the following strict upper bounds. They are 2.24 times groups 33 and 56 of the R539 six-jet majorant, rounded outward. The first derivatives are divided by $w$ and the last three coordinates are the meridional, mixed, and circular covariant Hessians.

| Cut neighborhood | $|z|$ | $|z_\tau|/w$ | $|z_\theta|/w$ | $|\nabla_{11}^2 z|$ | $|\nabla_{12}^2 z|$ | $|\nabla_{22}^2 z|$ |
|---|---:|---:|---:|---:|---:|---:|
| South | $1.338835\,10^{-8}$ | $1.314385\,10^{-7}$ | $2.146525\,10^{-8}$ | $4.693967\,10^{-6}$ | $7.897903\,10^{-7}$ | $1.656483\,10^{-7}$ |
| North | $1.338835\,10^{-8}$ | $9.276409\,10^{-8}$ | $1.364750\,10^{-8}$ | $1.587656\,10^{-6}$ | $3.571917\,10^{-7}$ | $8.672370\,10^{-8}$ |

For the logarithmic density transfer use the separated changes of $B_{\theta\theta}$ and $W$ as in the moving-root proof. Transport the original mean to the new time using the bound $22|\delta\tau|$ from the angular integral of the exact drift equation. Include the original quintic/locked-constant conversion there. The directed root evaluation evaluates the current $w,u$ and the current $q_0$ over each resulting closed parameter/time box.

**Underlying full scalar.** The physical 7232-node degree-96 state is $27\mathrm{cddce}\ldots\mathrm{e203}$, frozen-clock hash $86\mathrm{e3bd}\ldots\mathrm{b8b8}$. The original acceleration jet stream has SHA256 $55\mathrm{b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5}$ and its projected metadata $ \mathrm{ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b}$. The existing directed full-time moment integrals reconstruct every scalar Fourier coefficient up to the *original* Möbius order 96. The southern root lies inside physical piece 741, the northern in piece 3688. Evaluate the local Hermite acceleration polynomial and both of its time integrals in each root box. For $t>6$ include the exact two balanced integral constants $L a/140$ in the first derivative and $(t-6)La/140+L^2(a/280-b/2520)$ in the scalar, $L=6-5.05$. Each final interval is rounded out one further binary64 unit before conversion to exact Q128.

Add the entire finite $q_3+z$ in **material** angle. If $v_*,p_*,a_*,X_*,M_*,C_*$ are the absolute field jet bounds (sums of the six bounds above and the R536 quintic bounds), use $P=w p_*$, $E=w a_*$,
$$
 S=w^2X_*+|u|P,\quad H=w^2 C_*+|u|P,\quad M=w^2M_*+|u|E .
$$
The original-frame radius, including its time displacement, lies in the computed radius interval further padded by factors $1\pm10^{-8}$, since the physical metric change is bounded by $1.235|\delta\eta|$. On the complete comparison neighborhoods $|u|<.046,.391$. For angular order $k\ge2$ the scalar perturbation costs $9^{k-2}H$. For $k\ge1$ its meridional velocity perturbation costs $9^{k-1}M$. For $k\ge0$ its meridional acceleration perturbation costs $9^k S$. At lower orders use $v_*,E,P$ directly. This follows from the Bernstein inequality in the exact material frequency bound nine. The basis of the original scalar is differentiated separately with its rational Möbius Jacobian.

Use 2048 half-angle cells for the Liouville calculation and 1024 for the first principal coefficients, with the R546 interval interpolation remainder on every complete subarc. Add the new physical jet intervals **before** division, accumulation and all four successive $\phi$ derivatives. The root formula uses the true equality $k=0$ throughout the new parameter family, while the ambient physical fields cover the closed possible root interval. This gives the table. The preceding argument concerns the root traces; Taylor bounds away from the root involve a separate radial-third-derivative estimate.

[Root interval and angular coefficient evaluator](2026-12-07-e68bc6c3-R556-current-two-turns.mjs) · [Balanced physical root slices](2026-12-07-e68bc6c3-R556-bounded-turning-data.py) · [Short complete Q128 coefficient output](2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json). To reproduce, set PYTHONPATH to the adjacent r508_physical_material_integral directory, run the Python file with the verified meta/jets directory and a temporary output path, then run the Node file with this temporary output and a receipt path. The full base grids are reproducible from the earlier physical input generator.
