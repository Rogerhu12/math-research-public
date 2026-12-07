# Third meridional derivative and both full positive Taylor envelopes at the nonlinear rotation lock

Use the [R556 physical solution](../results/R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) with $|x|<3.25\cdot10^{-6}$, $\|(z,16\delta\eta,\delta\kappa)\|<2.135727\cdot10^{-9}$ and actual moving turns. On each positive side let $a,d$ be the R546 positive-cap radial and angular coefficients in the curvature angle and along its drift, divided by their values at the true turn. Derivatives below are taken along that drift with positive time directed away from the turn. The weak cut and the entire remote ground states at this same solution are [R559](../results/R559-complete-positive-cap-coercivity-at-the-prescribed-nonlinear-rotation.md).

| Positive interval based at the current turn | $\sup|a'/a|$ | $\sup|a''/a|$ | $\sup|d'/d|$ | $\sup|d''/d|$ |
|---|---:|---:|---:|---:|
| South, $0\le t\le.001$ | .100074 | 125.791 | .115820 | 122.075 |
| South, $0\le t\le.003$ | .261390 | 128.416 | .250100 | 124.623 |
| South, $0\le t\le.006$ | .555916 | 130.462 | .533369 | 126.593 |
| North, $0\le t\le.001$ | .399648 | 26.583 | .429452 | 33.261 |
| North, $0\le t\le.003$ | .452515 | 109.297 | .490378 | 125.786 |
| North, $0\le t\le.006$ | .479453 | 109.297 | .526358 | 125.786 |

Each entry rounds up. For example, using the absolute bounds $G,H$ in a rate column and the corresponding second-derivative column gives $|a(t)-1-a'(0)t|\le H e^{Gt}t^2/2$. The second-derivative column already includes the square of the logarithmic rate. The initial coefficients $a'(0),d'(0)$ and their current angular jets are in the [two-turn calculation](2026-12-07-e68bc6c3-R556-current-two-turns.md). The table covers every physical angle and the entire specified positive radial continua.

**Metric and original scalar.** The compact shape $xd_1$ and all its derivatives vanish on both collars. The current material metric is the original R487 metric with its actual remaining change $|\delta\eta|<1.335\cdot10^{-10}$. Align the time range at the true root interval from the two-turn calculation. Subdivide the original scalar mesh on the resulting closed collars at width at most $.000010$. There are 623 southern and 663 northern subintervals. The R487 true radius oracle and the R495 explicit positive curvature oracle give original $w,u,k,k'$ on each interval, where $k=-u_\tau$. Evaluate the same curvature oracle at amplitudes 0 and 1, subtract, and multiply by the signed $\delta\eta$ interval to obtain the complete changes of $u,k,k'$. This works because these metric quantities are affine in the amplitude, even inside the original smooth transition pieces. The change of $\log w$ is smaller than $1.649\cdot10^{-10}$. Reconstruct the original 97 Möbius modes on each material cell by the balanced scalar moments at the two-turn input hashes. Each of 1024 closed Möbius angular arcs uses the full sine and cosine range estimate for every mode. For example if $J=\partial_\theta y$, the third material derivative acts as $J^3\partial_y^3+3JJ_\theta\partial_y^2+J_{\theta\theta}\partial_y$. No angle derivatives of the unknown radial response are taken in the Möbius frequency scale.

**The physical meridional equation.** Use the two R539 frame rows for the R556 zero in the two-turn calculation. Each is valid throughout its entire $.006$ collar. In the original frame recover the ordinary time and angular derivatives, for example
$$
 |z_{\tau\tau}|\le w^2|\nabla^2_{11}z|+|u|\,|z_\tau|,\qquad
 |z_{\tau\theta}|\le w^2|\nabla^2_{12}z|+|u|\,|z_\theta|.
$$
Every additional material angular derivative of a low component costs at most nine. Include the explicit quintic and its piecewise $|q_3'''|<.000141$ on both complete R546 collars. At the finite artificial joins the one-sided estimates are used. The total scalar is $C^3$ by the [meridional regularity identity](2026-12-07-e68bc6c3-R556-total-field-meridional-regularity.md).

Differentiate the exact four projected equations in physical time with the frozen external column. Isolate the unknown $z_{\tau\tau\tau}$ by the positive mass $P_3(-C W^{-3/2})P_3$. Compute the other terms using first-order differentiated intervals. In particular the original $F_\tau$ is evaluated at the same radial and angular interval before taking absolute values. We use R497's $|F|\le1.885\cdot10^{-9}$ for its undifferentiated original factor. To enclose the finite change of $XC-M^2-kW/w^2$, multiply pairs $(A,\Delta A)$ by the exact rule $\Delta(AB)=A\,\Delta B+\Delta A(B+\Delta B)$; the original and finite changes of the parameters are retained in the same products. Write $J_1=w^2/W^{3/2}$. The non-auxiliary term with $z'''$ removed is bounded by
$$
 |J_1(F_{b,\tau}+\Delta F_\tau)|+
 |J_{1,\tau}(F_b+\Delta F)|.
$$
The code also uses the signed sum before taking its absolute value when interval cancellation is available.

On these collars the external normalization includes $l_b/l_x=C_x/C_b$. Bound both this ratio and its derivative, including the $q_3$ angular and meridional derivatives in $C_x$. The smooth factor is $G=w_b^2\sqrt{W_x}/(4v_x^2)$. The bounds cover the original frozen value as well by the same symmetric increments about the baseline. The harmonic multiplier $Z$ has modulus below two. Its true material derivative is below $2.237$ here: the cutoff multiplying $\tanh(H-c)$ is identically one, and over all 847 finite-element intervals
$$
 \max_i\sum_j \left|\frac{H_{i+1,j}-H_{ij}}{t_{i+1}-t_i}\right|<1.118255 .
$$
The physical chart has $2A/\mathrm{ref}<1.99948$. Positive unit-mass C9 convolution does not increase the derivative bound. The auxiliary derivative is thus bounded by the product rule before multiplying by $|\delta\kappa|<2.136\cdot10^{-9}$. The computed complete derivative of the frozen column is below $2.115,3.118$ on the two collars. Dividing by the actual compressed mass and applying the $E_3$ pointwise factor $\sqrt7$ gives $|z'''|<4.854,28.459$ respectively. The direct enclosure of the original $F_\tau$ is the main loss in these two numbers. The old bounds on the shorter negative-side collars remain independent.

**Time and angular form derivatives.** On the same boxes set $b=-C$, $\Delta=XC-M^2$, $h=-uX/b-p\Delta/(Wb)+pk/(w^2b)$ and $g=-u-2p\Delta/(Wb)$. In positive time the rates are $\pm(g+h)$ and $\pm(g-h)$ with the same time orientation applied to their derivatives. Along increasing material time the drift is $M/b$. Apply $\partial_\tau+(M/b)\partial_\theta$ before taking magnitudes, with the third-derivative box restored to the meridional acceleration. For a logarithmic rate $L$, the normalized second derivative is $\dot L+L^2$. Reversing time reverses both differentiations and leaves this second expression unchanged. These are exactly the R546 positive-cap coefficient formulas at the newly determined nonlinear solution.

[Directed metric and parameter intervals](2026-12-07-e68bc6c3-R556-positive-collar-metric.mjs) · [All-angle projected mass and Taylor source](r508_physical_material_integral/nonlinear_positive_collar.py) · [Short directed output](2026-12-07-e68bc6c3-R556-positive-collar-receipt.json) · [Frozen harmonic slope calculation](2026-12-07-e68bc6c3-R556-harmonic-slope.mjs). Use the metric source with the verified physical meta.json and a temporary output, then give the Python program the verified meta/jets directory, that output, a receipt path, and angle count 1024. The intermediate metric table is reproducible and need not be retained.
