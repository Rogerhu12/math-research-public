# R4291. Opposite travelling modes with the same transverse period

Use R4275 with $0<\mu<1/2$ and $A_+=\sqrt w\,e^{i\theta}$, and set
$$
 A=B_+ A_++B_-\overline{A_+},\qquad W=\Re(Ae^{i\kappa p}).
$$
Take the two amplitudes nonnegative for convenience. They can independently vanish. Put $S=B_++B_-$ and require $|c|S\kappa^2\sqrt{1+e}<1$. This is a common-reference test. The two orientations share the first wave and the transverse frequency. No independent relabeling of the two phases is used.

The R4275 implicit construction still works, since the equation $A''=\kappa^2 D A$ is real and linear. In the second matrix of its conclusion use
$$
 2P=\big((1-r)/4+r\mu^2\big)(B_+^2+B_-^2),\qquad
 J=\kappa r\mu(B_+^2-B_-^2)/2 .
$$
Here the physical profiles need only be quasiperiodic. For an explicit bounded primitive use R4283 with $W$ as above and
$$
 g'=P-|A'|^2-\tfrac12\kappa^2 D |A|^2 .
$$
Indeed $W_p W_x-W W_{xp}=\kappa\Im(\overline A A')=2J$. R4283's differentiation through the two mixed-coordinate identities is unchanged. For the first diagonal evaluate where $Ae^{i\kappa p}$ is real positive. There $U=|A|$, $U'^2+U^2(\arg A)'^2=|A'|^2$, giving the claimed identity. Isolated zeros pass by continuity, and the identically zero case is immediate.

For existence of $g$ the two square terms separately have R4283 primitives with the appropriate amplitudes. The cross term is $B_+B_- \Re(e^{2i\mu x} h(x))$ with
$$
 h=e^{-2i\mu x}(-2(A_+')^2-\kappa^2D A_+^2)
$$
smooth and periodic. Use the primitive with Fourier coefficients $h_j/(i(j+2\mu))$ before multiplication by $e^{2i\mu x}$. This is bounded with all derivatives, locally uniformly in the strict parameter domain. In particular the exact corrected fast tensor is constant, including when $\mu$ is irrational. Averaging the derivative of a bounded primitive over growing squares gives zero.

### Fitting the three entries

Write $E$ for the residual after including the transported first-wave mean. Work in the unscaled tensor units of R4275. In addition to the second matrix allow a free normal correction $uK$. To get zero the only possible values are
$$
 u=-E_{22}/c,\quad J=-(E_{12}+bu)/c,\quad
 2P=-E_{11}-au-2bJ.
$$
Put $s=2P/((1-r)/4+r\mu^2)$ and $t=2J/(\kappa r\mu)$. Nonnegative amplitudes exist precisely if $s\ge|t|$, in which case $B_\pm=\sqrt{(s\pm t)/2}$. This algebraic assertion precedes the support, height and curvature tests.

### A simultaneous curvature cap

Fix a desired strict bound $k$. On a subinterval $w\in[l,h]$ of $[1-e,1+e]$ use
$$
 Z=|c|\kappa^2\sqrt h,\qquad
 Y=|c|\kappa\sqrt{\max_{l\le w\le h}\{(2-w)/4-r^2(1/4-\mu^2)/w\}} .
$$
The maximum is at $r\sqrt{1-4\mu^2}$ clipped to the interval. Then $|cW_{pp}|\le ZS$, $|cW_{xp}|\le YS$ for all phases by Cauchy on the two sine-cosine pairs. Require $ZS<1-|c|/k$. For each endpoint of the $D$ range and each $\sigma=\pm1$, put $R=|c|(k^2+D)/k$ and require
$$
 R-\sigma(c^2+D+b^2)>
 (Z|R-2\sigma D|+2|b|Y)S
 +\big((\sigma D)_+ Z^2+\sigma_+ Y^2\big)S^2 .
$$
This suffices throughout by concavity of the difference in $D$. Indeed with $q=1-cW_{pp}$ the second R4275 condition reads
$$
 Rq>\sigma(c^2+Dq^2+(b+cW_{xp})^2).
$$
Expand about $q=1$ and apply the two independent bounds. This cap works for either mode alone and for a joint attenuation of both.

### Simultaneous spatial phases

There is a local way of closing both second phases at one clock by varying the scale parameter $A$ of R4283. Here use $A_*$ for that parameter to distinguish it from the complex profile. Fix any smooth first phase $\phi$ as there, with $c_*\ne0$. Then $\omega_*=K_*(J\nabla\phi,\cdot)$ is independent of $d\phi$. On a reduced patch choose a positive integrating factor $\rho$ with $d(\rho\omega_*)=0$. Indeed in coordinates $u,v$ with $\omega_*=U\,du+V\,dv$ this is the linear first order equation
$$
 (V\partial_u-U\partial_v)\log\rho=\partial_v U-\partial_u V .
$$
Integrate from a transversal, since the vector field is nonzero. Choose a constant $0<h<1$. By scaling $\rho$ and reducing the patch arrange $h^2/\rho^2>\max(0,d_*)$. Set
$$
 A_*=\rho^{-2},\qquad\lambda=h/\rho,\qquad
 \beta=A_*-d_*,\qquad r=(A_*-\lambda^2)/(A_*-d_*) .
$$
Then $0<r<1$ and both phase differentials $(\rho\omega_*\pm h\,d\phi)/2$ are closed. This also makes $\mu=h/2$ constant, with all primitive denominators bounded below by $\min(h,1-h)$. Use R4283's length scaling. At other clocks the same initial wave still requires the two discrepancy tests separately. The finite taper, slow derivatives and carrier errors must be paid before drawing conclusions on actual motions.
