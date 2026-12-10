# The physical 355-mode turning-height row through both positive wings and the negative band

Fix the scalar type-fixed R607 operator at its R609 lock. Prescribe any two real even physical heights $h,k$ of orders $0,\ldots,354$ at the southern and northern turns. Normalize each in $H^{1/3}_\theta$, with $D_n=(1+n^2)^{1/2}$ and physical frequency $n=3j$. Let $T$ propagate the full physical negative Cauchy system from south to north. Let $p_S,p_N$ denote the pressures of the complete original positive Dirichlet problems, including both actual polar graphs, written with the respective shooting signs. The field-to-field block of the two-ended shooting form is, up to its overall orientation,
$$
 A(h,k)=\omega\big(T(h,p_S(h)),(k,p_N(k))\big).
$$
Indeed the northern Dirichlet form transfers the reaction of the arriving height to the northern test pressure by symmetry. Both means are included. This is the physical weak row before the inverse and the finite parameter eliminations. [Physical trace identity, including parameters](2026-12-10-e68bc6c3-R634-the-actual-material-trace-correction-in-the-finite-weak-row.md)

At each true turn write $X=3\theta,\ \phi=3x,\ \phi_X=Q/q$. Define $A_J$ by retaining $|j|<J$ in each curvature *pressure density* and reconstructing it as $p_X=\phi_X(p_\phi\circ\phi)$. Leave the input heights and the full negative propagator intact. The following bounds hold simultaneously for all pairs of physical heights, in the operator norm between the stated 355-dimensional spaces.

| First discarded curvature order $J$ | Southern pressure error, physical $L^2$ | Northern pressure error, physical $L^2$ | $\|A-A_J\|$ |
|---:|---:|---:|---:|
| 16384 | $5.2270\,10^{-13}$ | $4.2317\,10^{-12}$ | .0035050 |
| 24576 | $2.1175\,10^{-22}$ | $1.7143\,10^{-21}$ | $1.41989\,10^{-12}$ |
| 32768 | $8.5780\,10^{-32}$ | $6.9446\,10^{-31}$ | $5.7520\,10^{-22}$ |

**All physical columns.** With $M=5.227/.91952,\ m=1/(1.977\cdot1.008)$, one has $m<\phi_X<M$ on the real circle. In the original two-edge curvature tent bound, the sole dependence on the physical input order $j$ is the exponential of the displacement and the angular derivative of that input. Thus for the normalized cosine $e_j$ one has
$$
 \|e^{.00264|D_\phi|}p_\phi(e_j)\|_2
 \le c_e e^{.009j}
 \sqrt{1+\frac{k_e l_e^2(3\cdot2.011j)^2}{12(1/l_e+l_e/3)}} .
$$
Here the exponential multiplier uses the integer order in $\phi$. The pairs $(l_e,k_e)$ are $(.005999,25),(.014999,60)$. In the displayed upper bound one may take $c_e=(509057,870168)_e\sqrt m/(\sqrt2 M)$, since the prior numerical calculation for $j=0$ included exactly the change-of-chart majorant $\sqrt2M/\sqrt m$. The factor $\sqrt2$ for a normalized nonconstant physical cosine was already used even for the constant test. This uses the analytic tent inequality for general $j$; the measured pressure errors for the individual five columns are used nowhere. Cauchy–Schwarz with the input weights gives a bound $B_e$ equal to the square root of the sum of the 355 squared column bounds divided by $D_{3j}^{2/3}$. The two $B_e$ are below 1335892 and 10815194. The physical $L^2$ error after deleting the curvature tail is $d_e(J)=\sqrt M B_e e^{-.00264J}$, accounting once for the density under substitution. [Curvature estimate and physical normalization](2026-12-10-e68bc6c3-R634-the-ten-complete-physical-pressure-waves.md) · [Two-curvature tent and its actual coefficients](2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.md)

For the complete physical pressure use the unrestricted real curvature map from height $H^{1/3}$ to pressure $H^{-1/3}$, with norm $U_e=846.243,329.548$. The two translated single-line estimates at shifts $\pm.00005$ imply these same real bounds by the three-lines theorem for the diagonal conjugations on finite Fourier tests, followed by density. Setting the optional first-order perturbation to zero preserves the same majorants. Composition of the height with the inverse chart costs at most $\sqrt M$ on $H^{1/3}$: its squared $L^2$ cost is at most $M$, and the squared derivative cost is at most $1/m<M$. Use the measure substitution once more for the output. Splitting its curvature spectrum at $j_0=8192$ gives
$$
 b_e=\sqrt M\left[D_{3j_0}^{1/3} U_e\sqrt M+B_e e^{-.00264j_0}\right].
$$
Thus $\|p_S(h)\|_2<139859,\ \|p_N(k)\|_2<54465$. [Whole positive boundary maps](2026-12-10-e68bc6c3-R634-the-positive-maps-of-arbitrary-moving-turning-heights.md)

The physical height $H^1$ bound is $a=D_{1062}^{2/3}$. The original signed propagation prices are 1143.018 for a height against a pressure and 5649.542 for two pressures. Expanding the two linear errors and their mixed term proves the upper bound
$$
 1143.018\,a(d_S+d_N)+5649.542(d_S b_N+d_N b_S+d_S d_N).
$$
The propagation between the two incidences includes all intermediate angular frequencies and both full halves. The table bounds a truncation error. The retained signed matrix and the exterior Schur interaction still determine its lower singular value. [True physical negative propagation](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md)

**Inhomogeneous incident pressures.** At the same R607 point, apply the physical propagator also to the omitted part of an actual zero-height positive body pressure. In the direction from side $e$, test the result against the opposite full low-height incidence. For a positive-body curvature bound $G_e=\|D^{-1/3}e^{s|D|}g_e\|_2$, this contribution is bounded by
$$
 \sqrt M\,G_e D_{3J}^{1/3}e^{-3sJ}
       (1143.018\,a+5649.542\,b_{1-e}).
$$
Here $D$ in the exponential uses physical frequency $3j$, and $D_{3j}^{1/3}e^{-3sj}$ decreases on the discarded band. Use the complete pressure of the specified body as incoming data; all retained pressure modes and any separate negative volume or scalar sources still enter the forcing row. For the enhanced body at $J=65536$ the two outgoing contributions are below $7.5578\,10^{-10}$ and $1.1836\,10^{-13}$; at 81920 they are below $1.6387\,10^{-14}$ and $1.7188\,10^{-19}$. The corresponding raw-body values at 81920 are $7.2689\,10^{-15}$ and $8.6358\,10^{-20}$. The propagation estimates here use the frozen original negative operator. Applying the same reduction along the moving path requires its corresponding negative propagation. [Positive body pressures](2026-12-10-e68bc6c3-R634-the-two-incident-curvature-pressures-of-the-genuine-body.md) · [Directed calculation](r508_physical_material_integral/r634_physical_pressure_coupling_through_the_negative_band.mjs)


From this directory run `node r508_physical_material_integral/r634_physical_pressure_coupling_through_the_negative_band.mjs` with no arguments.
