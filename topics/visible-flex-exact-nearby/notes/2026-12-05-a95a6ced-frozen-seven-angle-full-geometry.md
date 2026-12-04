# The frozen seven-angle input and its own complete negative geometry

Use the `angle` vector in [the coupled phase diagnostic](2026-12-05-a95a6ced-full-turn-coupled-phase-diagnostic.mjs), fixed at commit `52157430edecbd7a88d5ec9f04f84d7e814b69ff`, source blob `aeb7637e7200f533928c61f87231aa3e93b0a771`. Every decimal digit of its coefficients is an exact rational input to the [standalone checker](2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.js). This note proves the continuous waist estimates and the geometric estimates on its genuine negative development. Its angular shooting residual remains a separate diagnostic.

The oscillator has $H=.32$ and $c=2/3-.0000993993685275221$, so $q=c-x^3$. There are no other radial corrections in this input. Its physical clock and mesh are recomputed with this $c$. We use the .022 exponential bump on the R385 triangle normalized to maximum one, $\lambda=.15$, and
$$
 \psi(r)=r+\sum_{j=1}^7 e_j\sin(2jr),\quad
 m=\langle f\psi'\rangle,\qquad
 \rho(\psi(r))=1+.15(f(r)-m)/(1-m).
$$
The true angular bounds are
$$
 \psi'>.91627,\quad \psi'<1.166,\quad
 .0327307<m<.0329970,\quad
 .73395<\rho\le1.15,\quad 2\|\rho_\phi\|_\infty<5.996.
$$
The minimum of $\rho$ follows from the actual negative-vertex convolution integral in [R392](../results/R392-original-stretched-oscillator-full-negative-geometry.md). Interval evaluation of the seven Chebyshev polynomials in $z=\cos 2r$ on 4000 cells gives both clock derivative bounds. The formula $m=\sum j e_j A_{2j}$ uses the actual smoothed cosine coefficients. For $n=6k+2$, they are $(-1)^k(2/3)_k/[(3k+1)k! f_p]$ times the bump multiplier; other positive coefficients vanish. The multiplier is in $[\max(-1,1-(n\delta)^2/2),1]$ by the cosine inequality.

For the slope use the one-sided comparison at the nearest triangle vertex in R391 and the chain rule factor $[(1-m)\min\psi']^{-1}$. Here its dimensionless kernel constant is bounded more sharply. If the convolution center is within $2\delta$ of the vertex, the normalized convolution with the dominant signed side, after distance rescaling, is bounded by
$$
 \delta^{-2/3}\max_{-2\le a\le2}
 \frac{3\int_0^{\sqrt[3]3}P(|a-t^3|)\,dt}{2\int_0^1P(b)\,db}
 <2.31357\,\delta^{-2/3}.
$$
Extend $P$ by zero beyond one. The numerator divides $a$ into intervals of width .01 and $t$ into intervals of width .001 up to 1.443. It bounds $P$ above by its precomputed upper value at the nearest lower .001 grid point to the minimum of $|a-t^3|$ on the cell. The denominator uses the R392 lower rectangles. Integer-valued indices up to $4\cdot10^9$ are represented exactly in the checker, including the cubed grid numerators. The genuine fractional powers, kernel values and sums have outward BigInt bounds. On a convolution window at distance more than $2\delta$ from every vertex, the ordinary pointwise bound in R391 is smaller already. This proves the stated whole-angle gradient estimate.

For the cumulative change in planar support from the pure $e=.02$ R392 waist, let $P_{\rm new}$ and $P_{\rm old}$ be the two $\pi$-periodic solutions of $P+P''=\rho$ about their half-turn centers. At even $2\le n\le20$ compute the cosine coefficient from
$$
 2\lambda\langle f(r)\psi'(r)\exp(in\psi(r))\rangle/(1-m).
$$
Symmetry makes this real. With $w=\exp(2ir)$, $in(\psi-r)$ is the Laurent polynomial $\sum_j (ne_j/2)(w^j-w^{-j})$. Its exponential is evaluated through degree 15, multiplied by the exact Laurent polynomial for $\psi'$, shifted by $n$, then integrated using the above Fourier coefficients of $f$. The error for the exponential is at most $(n\sum|e_j|)^{16}/16!$ by the integral Taylor remainder on the imaginary axis; $|f\psi'|<3$. Both old and new means and the factors $1/(1-m)$ are enclosed. The sum of the absolute support-coefficient errors $|\Delta\rho_n|/(n^2-1)$ through 20 is below $.000736$. For $n>20$, each monotone-quadrant waist has total variation at most $4(1.15-.733)$, so $|\rho_n|\le4(.417)/(\pi n)$. The even sum of $1/[n(n^2-1)]$ beyond $N=20$ is at most $[4N^2(1-(N+2)^{-2})]^{-1}$ by an integral upper bound. This contributes below $.000666$ for the difference of the two supports. In particular,
$$
 \|P_{\rm new}-P_{\rm old}\|_\infty<.001402.
$$
Their circular radii are both $1.15$, so their circular-arc centers on the same symmetry axis differ by at most this quantity. The new retained true angular width is greater than $1.02610$ by direct evaluation of $2\psi(\pi/6-.022)$ with the sine Taylor remainder.

For the actual radial calculation change the coefficient $-3/2$ multiplying $c_k$ in the R392 $Z$ recurrence to $-9c/4$, by $Z_{xx}=-(9/4)x(c-x^3)Z$. The same $1/k!$ majorant follows because $0<c<2/3$. The simple root of $q$ is still in $(.8735,.8736)$. The base solution and pole are still regular to the R383 order: in its hypergeometric expression the parameter $1/6$ becomes $(4/3-c)/4$ for mode one, strictly between zero and the second parameter $2/3$. Its positive beta integral has the same Gaussian dominance at the growing endpoint and exponential tail. In particular $Z>0$, $1/Z\to0$, and the tail bound used for the positive meridian length applies to this actual $c$. No original full mode resonance is used or transferred to the perturbed metric.

Now the initial rectangle $.733\le\rho\le1.15$, $2\|\rho_\phi\|_\infty\le6.47$ has been certified for this input. All transport, shape, drift, injection and upper polar length tests in R392 are rerun with the changed $q,Z,V$ and the same switch $x=.823$. They give the following true inequalities through the original simple root of this changed metric:
$$
 \|II\|<6.86540,\quad |K/k_h|<2.57464,\quad k_h<0,\quad
 s_*<.48940,\quad \delta_{s_*}<.737,\quad m_{s_*}<.1834 .
$$
The terminal $|v|$ exceeds $.18159$, the projected outward displacement exceeds $.10225$, and the unsigned horizontal drift is less than $.18335$. The terminal transport bound gives $|u|\le.496731$ for $u=M/C$. The differentiated variables give $|u_\theta|\le G/(2\inf|v|)<57.430$. The R392 injection, signed-height and physical-period arguments apply on the resulting actual negative belt. Deduct the true support perturbation from the waist support extrema, or add it for an upper bound. The real root radii are all in $[1.036,1.250]$, one is greater than $1.151$, and the root heights obey $0<z<.479$. The actual positive meridian length is less than $1.639287$.

If a regular positive polar realization on this same metric joins both full physical traces with the required axial symmetries, the R392 focal sum at $D=4.055$, $L\le1.640$ and $h=.650$ exceeds $1.6445065$ on the entire trial hemisphere. The completed unmarked family therefore has $D\le4.055$. The opposite supports at phase $.86$ lose at most $4\|P_{\rm new}-P_{\rm old}\|_\infty$ from the R392 bound (two supports and the shift of the center under rotation). This gives whole-image held $>.20567>.05(4.055)$ after taking the minimum with $h/2$. The true circular width exceeds $.86+1.64(.20)^{3/2}$, and $V\le x^2/2$ still follows from $c<2/3$. Thus the fixed grip diameter is greater than $.841$. The full normal-layer implication, if the actual positive shape is below $8$, gives reach at least $.122>.03(4.055)$ as in R392. Small markings further need the R385 regularity hypothesis. This proves neither matching nor thickness of an unconstructed cap.
