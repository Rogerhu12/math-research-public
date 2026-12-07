# Weighted second derivatives of the actual radial Newton field on both polar collars

Use $v_b-q_m+\Gamma a_m,w_b e^\Gamma$ at the two R540 control values, with the exterior auxiliary column frozen at the corresponding positive-quintic field. The phase conclusion of R540 applies to its positive-quintic input. See the [physical source sign and shooting coordinates](2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md) and the selected intervals of [the physical shooting proof](2026-12-07-e68bc6c3-R540-first-order-physical-foot.md). The linear operator is the smooth-state derivative of the projected physical density $w^2F/W^{3/2}$, the original R539 slope-primitive cuts, the two scalar gauges and the two columns with coordinates $(16\,\delta\eta,\delta\kappa)$. Both moderate controls stay fixed. Write $z$ for the field component of the solution. The angular space contains $\cos(3j\theta)$ through $j=m$. Radial time and the two R484 nonlinear cap responses are continuous. The metric defines the orthonormal meridional and circular frame.

Put $t=0$ at either cutoff, increasing into the annulus. The southern collar extends to $T=2.3999999999$, the northern one to $T=3.0599999999$. The following upper bounds apply to **each** of $|(\nabla^2 z)_{ss}|,|(\nabla^2 z)_{s\theta}|,|(\nabla^2 z)_{\theta\theta}|$, for every physical angle and all points on both indicated collars. The compact source is the actual change of the physical Gauss row on adding the two moderate shells, with the physical R540 tangent operator still used. The whole source includes the original Gauss load, both polar discrepancies and both gauge rows.

| Angular cutoff | Source | South whole | North whole | South $0\le t\le1.2499$ | North $0\le t\le1.7977$ |
|---:|---|---:|---:|---:|---:|
|3|Whole|$.000123247$|$.000107296$|$.000044278$|$.000056034$|
|3|Compact|$.000002303$|$.000001992$|$.000000795$|$.000000985$|
|7|Whole|$.000447375$|$.000357828$|$.000062915$|$.000077124$|
|7|Compact|$.000008779$|$.000006997$|$.000001164$|$.000001373$|

The receipt gives the function and the two gradient bounds separately. These are estimates for the actual first **linear** correction at the negative-quintic comparison field. The middle interval, the increase of the nonlinear residual, and simultaneous maintenance of the two phases under node correction need their own estimates.

## Projected equation and full boundary operator

In material conformal time denote the two components of the gradient numerator by $p=v_\tau,a=v_\theta$, and the three frame entries of $\nabla^2v-g$ by $X,M,C$ in meridional, mixed, circular order. Write $J=W^{-3/2}$, $V_3=2K+3F/W$. On every radial section $A_m=P_m(-CJ)|_{E_m}$ has smallest eigenvalue at least $D_*=\inf_\theta(-CJ)$. Subtract $A_m$ times the angular eigenvalue term from the radial equation for $G=z_{tt}+z_{\theta\theta}$. Direct differentiation of $FJ$ gives coefficient bounds for
$$
 (a_1,b_1,c_1,d_1,e_1,g_1)=D_*^{-1}
 \big(\|J(X-C)\|_\infty,\|2JM\|_\infty,
 \|J[u(X-C)+V_3p]\|_\infty,\|J[2uM+V_3a]\|_\infty,\|JV_3\|_\infty,1\big).
$$
This uses the inverse of the **projected multiplication matrix**. No reciprocal is put inside the angular projection. The change of direction at the northern endpoint has modulus one. In normalized $L^2_\theta$ put $Y=\|z_{\theta\theta}\|/w^2$, $Z=\|z_{t\theta}\|/w^2$, $P=|\langle z_t\rangle|/w^2$ and $H=\|G\|/w^2$. The first nonzero angular frequency is three, so
$$
 H\le(a_1+d_1/3)Y+(b_1+c_1/3)Z+c_1P+e_1\|z\|+g_1\|f\|,
$$
where $f$ is the total normalized field load after moving the two parameter columns to the right. The new [coefficient computation](r508_physical_material_integral/outer_radial_green_coefficients.py) uses the original integrated, balanced degree-seven time polynomial, the full physical Möbius angular reconstruction on 128 closed angular boxes, the true outer metric, and the componentwise $q_m$ bounds. The moderate shells vanish throughout both collars. It covers 5834 southern and 7478 northern closed radial intervals. Five nested collar lengths on each side retain spatial information. The exact southern sphere profile and northern $\mathcal D=.4175+.66625e^{2s}-.08375e^{-2s}$ profile are used at the original physical metric scale. In the shorter specified collars $w(T)>.19,.20$. For instance integrate the lower bounds for $d\log w/dt$ from the nested coefficient receipt against their lengths, starting at $e^{-4}$ and $>.00973327$. On both collars $.97<d\log w/dt<1.002$.

Let $E$ be the appropriate true product-norm estimate from the [four signed responses](2026-12-07-e68bc6c3-R540-four-certified-material-responses.md). The center and angular-amplitude evaluation rows impose constraints on the solution. Along the collars the physical amplitude's log-scale derivative $g$ is zero on the south and constant with $|g|<1.234$ on the north. Its remaining normalized column is
$$
 gJ[-2(X+C)-4Kv+F(-2-3(2v-W)/W)] .
$$
The real bounds $D=-CJ<3.17$, $J<2$, $|v|<2.213$, $|K|<3$ suffice. In particular, $|J(X-C)|<.107\cdot3.17$ by the measured first coefficient. This bounds $2|J(X+C)|$ by $(2\cdot.107+4)3.17$ and $4|JKv|$ by $4\cdot2\cdot3\cdot2.213$. The very small normalized residual term uses $W>.6313$ and $|F|<2.02\,10^{-8}$. Thus $133|\delta\eta|$ is a conservative spherical-collar price. The frozen auxiliary profile divided by $w^2$ has modulus $<11$ on these collars by the R536 normalization, $\sqrt{2v}<2.105$, $v>.315$, $|Z_{\rm KW}|<2$ and the frozen-profile factor $<1.00001$ here. Thus use $\|f\|\le4.017\,10^{-8}+20E$ for the whole source, and $\|f\|\le20E$ for the compact source. The field trace obeys $\|z(t)\|_2\le1.000008E$ on the full cylinder. The same bound applies to $\||D|^{1/2}z^\circ(T)\|_2$ by the one-dimensional energy trace bound on each nonzero harmonic (the nearer original endpoint is at least $2.3999$ away).

For completeness the closed cut equation is also used in this estimate. Write $h=z(0)$, $g^*=(DP[h]-|D|h)/w_c^2$, and $g=(z_t(0)-|D|h)/w_c^2$; this last $g$ is the Robin discrepancy rather than the metric column above. The [whole genuine polar derivative](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md), with $|d_0|\in[2.09,2.13],u_c>.9997,\rho/w_c\le1,$ gives
$$
 \||D|g^{*\circ}\|_2<.123Y(0)+.000093\|h\|_2,\quad
 |g^*_0|<.057Y(0)+.480\|h\|_2,\quad
 \|g^*\|_2<.098Y(0)+.481\|h\|_2 .
$$
Indeed $(u^2-n^2)/(1+u/n)=n(u-n)$. In converting from the weighted coefficient sum take weight $1.01^j$, $\sum_{j=1}^m1.01^{2j}$ and cosine norm $1/\sqrt2$. The resulting estimates above include the entire output of $DP$.

Let $e$ be the projected prescribed endpoint load divided by $w_c^2$, $e_0=\|e\|_2$, $e_1=\||D|e^\circ\|_2$. In differentiating the [R539 slope primitive](2026-12-07-e68bc6c3-R539-primitive-node-jacobian.md), the multipliers of the annular and cap derivatives are the actual endpoint values $D_a,D_c$ of $D=-CJ$. At the genuine end
$$
 D_c=\frac{Q}{w_c W},\qquad Q=\rho(1+a_0+A),\qquad W=d_0^2(1+D_{\rm cap})^2 .
$$
Use $d_*=H_0/d_0^2>.139$, $|\rho/(w_cH_0)-1|<.00005$, $\|a_0+A\|\le.003039$ and $\|D_{\rm cap}\|\le.0000012$. Then $|D_c/d_*-1|<.0031$, $|D_a/d_*-1|<.004$, and $|D_c-D_a|/d_*<.000004$. For the last two estimates the actual slope interval has length $<4.5\,10^{-10}$, $w_c>.0097$, $w_c^2|D_p|<.112$. Its other derivatives satisfy $|D_v|<.57$, $w_c^2|D_a^{\rm partial}|<.00069$, $w_c^2|D_b^{\rm partial}|<.11$ with $b=v_{\theta\theta}$. Subtract $d_*(g-P_mg^*)$, retain the factor $D_c-D_a$ on the common principal trace $|D|h/w_c^2$, and absorb $.004$ times the unknown norm. This gives, up to the orientation sign on $e$,
$$
 \|g-P_mg^*-e/d_*\|_2
 \le .00080Y(0)+.00390\|h\|_2+.0290 e_0 .
$$
In particular $\||D|g^\circ\|_2\le.15Y(0)+.09\|h\|_2+7.25 e_1+.62e_0$ and $|g_0|\le.060Y(0)+.50\|h\|_2+7.4e_0$. These use $n\le21$ only on the **projected remainder**.

For the whole physical source take the actual signed polar moments individually from the R506 low-source receipt, converting to the squared norm with $2\sum_{j=1}^m$. Add the change in the primitive on moving from $v_b$ to $v_b-q_m$. The R536 bounds for $\|q\|_\infty,\|q_\tau/w\|_\infty,\|q_\theta/w\|_\infty$ are respectively $2.849424\,10^{-12},2.047814\,10^{-11},2.437\,10^{-12}$. The full mean and nonmean estimates for $g^*$ above show that the normalized change costs at most
$$
 .23\big[2.2918\,10^{-11}/w_c+.098(3m)(2.437\,10^{-12})/w_c+.482(2.849424\,10^{-12})\big]+2\,10^{-11}.
$$
Here $.23$ bounds the physical cut multiplier, and $2\,10^{-11}$ pays both the initial conversion to the primitive ($.112\Delta^2/(2w_c^4)$) and its multiplier change against the old slope discrepancy. Multiply this change by $3m$ for its nonmean derivative norm. For the compact source there is no independent polar load. In both problems add $3|\delta\eta|$ to the northern normalized $e_0$, and $3(3m)|\delta\eta|$ to $e_1$. Indeed R484 gives $\partial_{\log w}P=2(P-DP[v])$ with $\|P\|_2/w_c^2<3.14$, $\|DP[v]\|_2/w_c^2<1.10$ from the mean formula and $U=T$ for this input. With $D_c<.147$ in the north this costs less than $1.55|\delta\eta|$; the short primitive's remaining metric derivative is below $.001|\delta\eta|$. On the south the physical metric column vanishes.

## Positive Green estimate with radial resolution

For $n=3,6,\dots,3m$ the inward Robin and outer Dirichlet Green kernel has magnitude
$$
 \frac{e^{-n|t-s|}-e^{-n(2T-t-s)}}{2n}.
$$
The outer trace term is $h_{T,n}e^{-n(T-t)}$. The prescribed inward Robin term is $-w_c^2g_n(e^{-nt}-e^{-n(2T-t)})/(2n)$. These give the angular second derivative and mixed derivative kernels with the angular and radial derivatives taken before estimation. The reflected term can be discarded for the angular derivative and must be added for the mixed derivative. The mean satisfies $(z_0')'=G_0$ and starts at $w_c^2g_0$. Bound $w(s)^2/w(t)^2$ by $\exp(2.004(s-t)_+-1.94(t-s)_+)$. Use the maximum of the diagonal Fourier multipliers for the $L^2_\theta$ norms.

Split each collar into 240 equal closed subintervals. For each output subinterval form the positive upper matrices from these three kernels and the smallest certified containing outer coefficient collar. The incoming Robin data depend on $Y(0)$; its own first kernel row has coefficient at most $.15/2$, which is absorbed first. The resulting affine upper inequality $H\le K H+f$ for the 240 maxima of $\|G/w^2\|$ has positive matrix with maximum row sum below $.301,.382$ on the south for $m=3,7$, and $.081,.107$ on the north. Fourteen iterations from zero, followed by the norm of the last increment divided by $1-\|K\|_\infty$, enclose the full solution. Signed Fourier, radial or analytical tails are never discarded in the closed polar graphs.

Finally $|z_t|/w^2$ in the angular $L^2$ norm costs $P+Z/3$, and $\|z_\theta\|_2/w^2\le Y/3$. The frame Hessians divided out of the $w^2$ conformal factor have respective bounds $H+Y+1.002(P+Z/3)$, $Z+1.002Y/3$, and $Y+1.002(P+Z/3)$. Conversion of these three finite even or odd Fourier rows to the physical angular maximum costs $\sqrt{2m+1}$. The [directed scalar program](2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs) rounds positive operations outward at 42 decimal places. Its [input](2026-12-07-e68bc6c3-R539-outer-polar-coefficient-receipt.json) and [output](2026-12-07-e68bc6c3-R539-outer-polar-green-prices-receipt.json) are short and contain no regenerable fields.

## Using the signed first singular space and the strict northern end radius

Keep the two positive Green kernels unchanged. Use the [signed particular correction](2026-12-07-e68bc6c3-R539-signed-first-projection.md), the actual individually signed [terminal-radius cap moments](2026-12-07-e68bc6c3-R487-final-radius-cap-source-receipt.json), and both sides of the outer trace. For each $n\ge3$, the minimal energy to attain $z_n(T)$ on the full annulus of length $L$ is at least $n[\tanh(nT)+\tanh(n(L-T))]|z_n(T)|^2$. This follows by minimizing the flat meridional energy separately on the two intervals, with free opposite ends. Here each distance exceeds $2.3999$, giving $\||D|^{1/2}z^\circ(T)\|_2<.707108E$.

The original coefficient receipt also bounds all physical loads more tightly in this outer region. Since $D_*(t)\le-C(t,\theta)J(t,\theta)$ at each angle, its first two coefficient bounds imply $|X-C|<.107|C|$ and $|M|<.0182|C|$. Apply $XC-M^2=KW+F$ with $0<K<3,W<4.426$, $|F|<2.02\,10^{-8}$. Thus $|C|<3.860, |X|<4.274, |M|<.071$ and $X<0$. In meridional arc length, $|\partial_s(p/w)|=|X+1|<3.28$ and $|\partial_s(a/w)|=|M|<.071$. The arc distance from the cut is below $(.207-.0097)/.97<.204$. The original cut values give $|p|/w<.124, |a|/w<.000310$, $v>2.2117$ there. Integration first gives $|p|/w<.794, |a|/w<.015$, then $v>2.049$ and $W>3.46$. Thus $J<.156$. The shell-free $q_m$ has each physical Hessian entry below $1.006\,10^{-9}$. Its variation of the physical determinant costs at most $(3.860+4.274+2\cdot.071+4\cdot10^{-9})1.006\,10^{-9}$ and its change of $KW$ is bounded by $3[2(2.849424\,10^{-12})+2(.795)(2.047814\,10^{-11})+2(.016)(2.437\,10^{-12})+10^{-20}]$. With the original $|F|\le1.885\,10^{-9}$ this gives $|FJ|<1.70\,10^{-9}$.

On both collars the strong normalized amplitude coefficient above costs $<9$ per physical $\delta\eta$; the normalized frozen auxiliary costs $<.26$ by $\sqrt{W_b}<2.105,v_b>2.04, |Z_{\rm KW}|<2$. The Euclidean input norm uses $(16\,\delta\eta,\delta\kappa)$, so the two-column load is below $.70E$. The near-end cap normalization and remaining forcing estimates retain their original allowances.

| $m$ | South whole | North whole | South $t\le1.2499$ | North $t\le1.7977$ |
|---:|---:|---:|---:|---:|
|3|$5.464\,10^{-6}$|$4.244\,10^{-6}$|$6.591\,10^{-7}$|$5.191\,10^{-7}$|
|7|$5.5330\,10^{-5}$|$4.2306\,10^{-5}$|$2.195\,10^{-6}$|$1.503\,10^{-6}$|

These bound each of the three actual Hessian components for the **whole** smooth-state Newton load. Running the same [scalar program](2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs) with the option `--restored-parameters` gives the [improved directed receipt](2026-12-07-e68bc6c3-R539-outer-polar-signed-strong-receipt.json).
