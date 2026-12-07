# The complete angular weak error of both physically locked nonlinear trials

At each of the two actual irrational parameters in [R536](../results/R536-two-nonlinear-physically-locked-trials-with-complete-projected-weak-error-bounds.md), take the full material $H^1(d\tau\,d\theta/(2\pi))$ dual on all angular frequencies with both exterior cap jumps and both gauge equations. The norm of this nonlinear residual is $<3.023725\,10^{-10}$ for the $m=3$ trial and $<2.922868\,10^{-10}$ for the $m=7$ trial. This includes arbitrary radial variation and the higher angular tests omitted from the original table. The cap normalization, scalar, metric, actual shell parameter and zero auxiliary are exactly those of R536. The field and both physical Dirichlet fills are reflection-even and threefold, so the same full dual norm results if all material Fourier signs and frequencies are allowed.

On $j\ge J$, the following bounds include every radial coefficient. The last two columns apply an additional physical angular multiplier $\langle3j\rangle=\sqrt{1+9j^2}$ to the actual residual.

| $J$ | $m=3$ | $m=7$ | $m=3$, one angular loss | $m=7$, one angular loss |
|---:|---:|---:|---:|---:|
|1120|$6.900\,10^{-18}$|$9.771\,10^{-18}$|$2.319\,10^{-14}$|$3.283\,10^{-14}$|
|2049|$5.219\,10^{-25}$|$7.391\,10^{-25}$|$3.208\,10^{-21}$|$4.543\,10^{-21}$|
|4097|$1.978\,10^{-40}$|$2.802\,10^{-40}$|$2.432\,10^{-36}$|$3.444\,10^{-36}$|

## All angles on the real circle

Let $Q$ keep $j>m$, assign both gauges to its orthogonal complement, and set $n=3(m+1)$. In the weak decomposition of R536 the unperturbed R512 complete material load has norm below $2.251637\,10^{-11}$; for $m=7$ its actual $Q$ part costs only $8.591496\,10^{-13}$ including the two genuine caps. The nonlinear body, the old-$F$ differences and the density reset were already priced in full $L^2$ or full weak flux before testing. Including the polar Taylor remainder from R536 these cost at most $2.55\,10^{-15},6.05\,10^{-15}$ respectively.

For the remaining linear field use the actual R512 coefficients at zero auxiliary. The correlated R506 bound gives $.1005<D<3.169$, $|S|<.776$, $|G|<20$, $|V|<45$ for the radial, mixed, tangential and potential entries. If $z$ is any of the two finite-frequency fields $q_m,d a_m$, put $p=\|z_\tau\|$, $a=\|z_\theta\|$, $v=\|z\|$ in full spacetime $L^2$. The $Q$ part of its weak annular row is bounded by
$$
 L(p,a,v)=\sqrt{(1.535p+.776a)^2+(.776p+20a)^2}+45v/n .
$$
Indeed a constant part of $D$ times $z_\tau$ pairs to zero with $\partial_\tau Qy$. Choose the midpoint of the indicated real range. The potential uses $\|Qy\|\le \|Qy\|_{H^1}/n$. For $q_m$ use the actual R536 physical slope bounds times $\|w\|_2<2.467609$ from [R510](../results/R510-a-material-weak-remainder-for-the-annular-self-adjoint-newton-step.md), and $\|q_m\|\le\sqrt{11.97}\|q_m\|_\infty$. This costs $2.164\,10^{-10},1.902\,10^{-10}$.

In this integration-by-parts representation the remaining cap action for the linear field consists of the actual polar normal derivative times the fixed bridge radial factor and the bridge tangential derivative. The annular outgoing radial term is already accounted for in the weak integrals. The product containing the polar derivative maps each $m\le7$ trace in $H^{1/2}$ to all of $L^2$ with norm $<3$ by [R514](../results/R514-two-complete-radial-borders-at-the-physically-locked-point.md): $.227(\sqrt{21}+5.846)<3$. The cap trace size is $<2.9\,10^{-12}$ at each end. The tangential action costs $<.776\,w_{\rm cut}(2.436718\,10^{-12})$. Thus the joint high cap price is at most twice their sum times $1.000008/\sqrt n$, using the R512 trace inequality. The compact field vanishes near the two boundaries.

For the wide mollified shape Jensen's inequality and integration of the three original piecewise-linear derivative intervals give
$$
 \|d'\|_2^2\le4h^3\ell^3/3,\quad
 \|d\|_2^2\le2h^5\ell^5,\quad
 \|d'\|_1\le2h^2\ell^2,\quad
 \|d\|_1\le2h^3\ell^3 .
$$
For the second inequality use $\|d\|_\infty\|d\|_1$. Apply $L$ to the norms of $d a_m$ using the actual cosine and angular derivative sums of R536. For the metric part use the three [true weak metric coefficients](2026-12-07-e68bc6c3-R487-locked-metric-response-rows.mjs) at the R512 center. Its derivative-test coefficient $-W^{-1/2}$ has distance less than $.394$ from a constant on the whole real range $.63144<W<4.425$. The full value-test coefficients on this shell, where $\chi=1$, are
$$
 D_g=-W^{-3/2}[pC-aM+(F/C)p],\qquad
 G_g=w^2W^{-3/2}\{-2(X+C+2Kv)+F[-2-3(2v-W)/W]+2(F/C)(C+1)\}.
$$
Here $p=v_\tau,a=v_\theta$. The [closed shell observer](2026-12-07-e68bc6c3-R487-negative-strong-phase-step-receipt.json), $|2v-W|<2.55$ and $|K|<2.477$ give $|D_g|<4.66$, $|G_g|<108$. The derivative- and value-test costs together are at most $.394\|d'\|_2+1.000000001(\sup|D_g|\|d'\|_1+\sup|G_g|\|d\|_1)$. Multiply this and the compact field price by the appropriate R536 bound on the true $|x_m|$. The [calculation](2026-12-07-e68bc6c3-R536-complete-angular-forcing.py) adds the original projected and new complementary dual costs in quadrature.

## Complete nonlinear density and cap jumps after angular translation

Write $\varphi=3\theta$. At $|\Im\varphi|\le.017$, [R496](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) gives $\Re W>.5689$, $|W|<7.001$, $|X|<8.152$, $|M|<1.141$, $|C|<7.525$, $|p|/w<1.511$ and $|a|/w<.512$. [R497](../results/R497-a-continuous-complete-angular-residual-for-the-final-physical-scalar.md) gives $|F|<2.7927\,10^{-8}$ on the enclosing Möbius strip; $|v|<4.774$. The finite Fourier sums of the R536 correction and its physical first and second derivatives inflate by at most $e^{.017m}<1.127$. For $\eta=q_m+x d a_m,\gamma=xd$, let $T$ be the full scaled Hessian increment from the determinant identity of R536. The two diagonal absolute bounds are obtained by adding their respective $\operatorname{Hess}\eta$ bounds to $|\gamma'|(|p|/w+|\eta_\tau|/w)/w+|e^{2\gamma}-1|$. The mixed increment uses $|\gamma'|(|a|/w+|\eta_\theta|/w)/w$. Set $D=W_1+W_2+2(v+\eta)(e^{2\gamma}-1)$ in that identity. Then
$$
 |e^{4\gamma}F'|\le |F|+|C||T_{11}|+|X||T_{22}|+2|M||T_{12}|
   +|T_{11}T_{22}|+|T_{12}|^2+|K D|
   +|\gamma''|(|W|+|D|)/w^2.
$$
Directly expanding $W'=2(v+\eta)-e^{-2\gamma}[(p+\eta_\tau)^2+(a+\eta_\theta)^2]/w^2$ leaves $\Re W'>.5688$. Price the outside region on length at most $11.970$ and the compact region separately on length $.003438$. This gives translated $L^2$ bounds $B_m=3.045\,10^{-6},4.312\,10^{-6}$ for the actual normalized density $w'^2F'/W'^{3/2}$. All powers of the complex support use the branch positive on the real circle.

For the actual jumps use physical cosine Wiener weight $R=1.04>e^{.035}$. The [complete translated cap calculation](2026-12-07-e68bc6c3-R487-locked-complete-low-feedback.md) gives both initial normalized R484 Dirichlet sizes $<.0023$ on this weight, the base jumps jointly $<.010$ on width $.04$, and the two fixed radial multipliers have Wiener norm $<1.57$ there. For the short real trace segment $v_b+tq_m$, $0\le t\le1$, set $P=1.04^7 w_{\rm cut}\,2.436718\,10^{-12}$, $B=21P$. The normalized trace increment is bounded by $B/(w\rho |d_0|)$; using $w>.0097,\rho>.005,|d_0|>2.07$ keeps the entire path in R484's $.003$ ball. The R514 center inversion continues to preserve its $.03$ disk by the same numerical margins as the earlier R536 real parameter interval. The original weighted R484 differential inequalities apply on this weight by the same submultiplicative convolution norm. Integrated along the trace they give
$$
 \|(\Delta P_w)^\circ\|_R\le P+[.0431B+.00027\mu]/3,\qquad
 |\langle\Delta P_w\rangle|\le(.0141B+1.001\mu)/.9997,\quad
 \mu=(w\rho/|d_0|)\|q_m\|_\infty .
$$
Add the complete annular normal slope change of $q_m$ with weighted norm at most $1.04^7w_{\rm cut}\|(q_m)_\tau/w\|_{\rm coeff}$. The shell is absent here. Both actual jump changes after the fixed R512 normalization and joint trace contribute $<2\,10^{-12}$ on the $.035$ strip. Take $C=.0101$ for both translated jumps including the trace price.

Finally, for $J\ge128$ split the positive and negative physical frequencies and use Parseval on the two translated circles. The $Q_J$ part of the dual norm is bounded by
$$
 \sqrt2\left(\frac{B_m e^{-.017J}}{\langle3J\rangle}
      +\frac{C e^{-.035J}}{\sqrt{\langle3J\rangle}}\right).
$$
The two denominators use the annular material test norm and the actual boundary $H^{1/2}$ trace respectively. For one more angular derivative multiply each term by $\langle3J\rangle$, since the corresponding polynomial-exponential weights decrease throughout this tail. The directed rational sums in the [short receipt](2026-12-07-e68bc6c3-R536-complete-angular-forcing-receipt.json) use the unrounded $B_m$. These are forcing estimates at the two new locked physical trials. They do not provide the missing mixed-operator inverse at either trial.
