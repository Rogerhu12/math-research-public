# R2398. Determine the optimal physical wavelength along a complete transverse segment

**A line calculation at prescribed physical energy.** Work in R2390's physical coordinates, on a compact interval of a fixed $u$-level. Write $B=\mathrm{II}_X$, and suppose $-\kappa g_X<B<\kappa g_X$. Prescribe a nonnegative smooth RMS slope $a=hA$ for the physical first wave. Use the exact cubic minimizer of R2390. The curvature test here is for the leading second form. For a genuine finite wavelength reserve positive margins for the metric and second form remainders.

Define the two *different* allowances
$$
 \rho_-=\big[(\kappa g_X+B)^{-1}_{11}\big]^{-1},\qquad
 \rho_+=\big[(\kappa g_X-B)^{-1}_{11}\big]^{-1}.
$$
The subscript on the inverse denotes its $du,du$ entry. These are exact by the rank-one positive semidefinite criterion for $B-A P_Udu^2$. Increasing profile pieces require $A P_U\le\rho_-$ and decreasing pieces require $-A P_U\le\rho_+$. Put
$$
 I(v)=-\int_{v_0}^v \Gamma^1_{22}a/(2b)\,ds,\quad
 L=\max_v(a/\rho_- - I),\qquad R=\max_v(a/\rho_+ + I).
$$
Then the infimum of admissible wavelength scales among the entire R2390 family of physically sheared slopes of RMS one is
$$
 h_*=\sqrt3(L+R)/\pi .
$$
For this statement take the profile shear to be zero at $v_0$ by absorbing its initial value into the profile, and require invertibility along the whole line, including any unloaded segments.

Indeed let $m,n$ be the maximum positive and negative derivative magnitudes of the initial normalized slope. The shear at $v$ is $I(v)/h$. Thus the two extremal derivatives there are $1/(1/m+I/h)$ and $-1/(1/n-I/h)$ by monotonicity in the original derivative. The exact requirements are
$$
 h/m\ge L,\qquad h/n\ge R
$$
plus positivity of both shifted denominators. By R2425, $1/m+1/n\le\pi/\sqrt3$. This proves the necessary bound. For strict slack choose $l>L,\ r>R$ with $l+r=\pi h/\sqrt3$. Take the odd continuous triangular slope with extrema $\pm\sqrt3$, rising at $h/l$ around the origin and falling at $-h/r$ around $\pi$. Its period is $2\pi$ and its RMS is one. Smooth by even periodic convolution, then restore RMS by a factor tending to one. Strict margins preserve all inequalities. This also covers $a=0$ at either end or in the interior.

**The exact cubic price of this construction.** Let $d=l+I(v)$ and $e=r-I(v)$ and define
$$
 \mathcal C(d,e)=\tfrac13\sqrt{\max(d,e)}\,(\max(d,e)+2\min(d,e))^{3/2}.
$$
In the limit of the smooth triangular constructions the attained relative cubic term including its factor $h^3$ is
$$
 \frac{4|b|}{G_{22}\omega}\,|\partial_v(\omega a)|\,\mathcal C(d,e),\qquad\omega=(-K_X)^{1/4}.
$$
To see this, after shear the normalized triangle has reciprocal slopes $M=d/h,N=e/h$. On $[0,\sqrt3 M]$ its zero-mean first primitive is $U^2/(2M)-(M+2N)/2$. On $[\sqrt3 M,\pi]$ it is $(2M+N)/2-(U-\pi)^2/(2N)$. The expressions match and their total integral vanishes. The odd next primitive vanishes at zero and $\pi$ and reaches maximal absolute value at the unique zero of the first primitive in this half-cycle. If $M\ge N$ this zero is $\sqrt{M(M+2N)}$, giving absolute value $\mathcal C(M,N)$. Otherwise reflect the calculation about $\pi/2$. With a strict denominator margin, uniform convergence after smoothing and shear passes through both integrations. Substitute in R2390.

The function $\mathcal C$ is increasing in each positive argument. Thus letting $l\downarrow L$ and $r\downarrow R$ minimizes all transverse cubic prices simultaneously within this triangular construction when wavelength is free. For each fixed slack first take the smoothing limit. This is a limit of leading coefficients only. A finite-scale test must keep the smoothed profile fixed and include its higher derivatives.
