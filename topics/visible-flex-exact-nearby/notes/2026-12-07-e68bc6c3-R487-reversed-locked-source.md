# The full signed Newton source after three explicit physical directions

Use the exact locked point, cut normalizations and frozen-profile convention of [R517](../results/R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md). Let $f_*$ be the full weak residual there, including both original gauge values and both genuine nonlinear cap jumps. Write $D_*1$ for the full column of a constant scalar variation, $b_{\kappa,*}$ for the frozen auxiliary column and $b_{\nu,*}$ for the genuine derivative of the southern positive log metric at fixed scalar, in precisely the same weak normalization. Then
$$
 \|f_* -c_*D_*1-\kappa_*b_{\kappa,*}-\nu_*b_{\nu,*}\|_{(H^1\times\mathbb R^2)^*}<2.277057\,10^{-11}.
 \tag{1}
$$
Here $H^1$ has the full material angular variable and measure $d\tau\,d\theta/(2\pi)$. Identity (1) is an all-frequency source estimate; no global inverse is used. In particular let $h_\nu=-B_m^{-1}b_{\nu,*}$ on the sectors $0\le j\le m$, with $B_m$ the [R517 original border](2026-12-07-e68bc6c3-R487-analytic-label-locked-border.md) in $(z,16\,\delta\eta,\delta\kappa)$. The genuine Newton vector satisfies
$$
 \big\|-B_m^{-1}f_* -(-c_*\,1-\kappa_* e_\kappa+\nu_*h_\nu)\big\|
 <\begin{cases}1.068071\,10^{-7},&m=3,\\7.039781\,10^{-8},&m=7.\end{cases} \tag{2}
$$
The two explicit constant vectors have combined norm below $3.100244\,10^{-10}$. The rotation row and the norm of the second derivatives of a Newton correction are independent questions.

**Annular source.** Put $v(t)=v_b+(1-t)c_*$ and $g(t)=e^{2(1-t)\nu_*d}g_b$. The R501 angular output change and its multiplier are exactly the identity and one on this path, since every material derivative of $v(t)-v_*$ vanishes. The auxiliary function is frozen. With the common weak sign, aside from that auxiliary term the body on this path is
$$ P(t)=w(t)^2\,\frac{l(t)}{l_*}\,\frac{F(t)}{W(t)^{3/2}},\qquad l(t)=(-C(t))^{-\chi},\quad C=B_{\theta\theta}. $$
Consequently at $t=0$ the body derivative is the negative of the sum of its $c_*D_*1$ and $\nu_*b_{\nu,*}$ contributions. The polar components of these columns are considered below. The affine identity for the auxiliary input separately accounts for $\kappa_* b_{\kappa,*}$ exactly.

All following estimates are uniform in the entire Möbius strip $|\Im y|\le.045$, all real meridians and the complex disk $|t|\le R=20\,000\,000$. On the base field [R496](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) gives $\Re W>.5689$, $\Re(-C)>.24325$, $|W|<7.002$, $|C|<7.525$, $|M|<1.141$, $|X|+|C|<15.677$, $|v_\tau|/w<1.511$, $|v_\theta|/w<.512$, $w^2<2.966$, $|K|<2.477$. The [R497 degree-194 coefficient envelope](2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) gives $|F_b|<2.80\,10^{-8}$ there. In the full physical parameter box $|c_*|<8.959390\,10^{-11}$, $|\nu_*|<7.860204\,10^{-10}$, and the R507 shape has $|d|<.313,\ |d'|/w<1.108,\ |d''|/w^2<10.45$. In the [exact conformal determinant formula](2026-12-07-e68bc6c3-R487-locked-physical-bulk-transfer.md) substitute $q=(1-t)\nu_*d$, $e=(1-t)\nu_* d'/w$, $h=(1-t)\nu_*d''/w^2$ and scalar shift $(1-t)c_*$. Absolute estimation with $|1-t|\le1+R$ gives
$$
 \Re W(t)>.54014,\qquad \Re(-C(t))>.13236,\qquad |P(t)|<28.156 .
$$
The bound for the fractional boundary multiplier uses $|l(t)/l_*|\le(1-\sup|(C(t)-C_*)/C_*|)^{-1}$, as $0\le\chi\le1$ is real and fixed at each meridian. The right half-planes give single holomorphic branches throughout the disk. The parameter Taylor coefficients at $t=0$ obey Cauchy's inequality. Summing from order two therefore yields
$$
 \sup |P(1)-P(0)-P'(0)|\le\frac{\sup_{|t|=R}|P(t)|}{R(R-1)}<7.038894\,10^{-14}.
$$
The corresponding whole real $L^2$ cost is below $2.435295\,10^{-13}$ because the material length is less than $11.970$. At $t=1$, comparison with the actual base signed source additionally costs $\|l_b/l_*-1\|_\infty\|w_b^2 F_b/W_b^{3/2}\|_2<1.724\,10^{-16}$. Use the above conformal $C$ calculation at $|1-t|=1$ for the relative multiplier and the [full real forcing bound](2026-12-06-e68bc6c3-R497-complete-physical-forcing-norms.md) for the factor $<7.608\,10^{-9}$. This comparison retains the signed base weak source even when its absolute meridional density is larger.

**Polar terms and gauges.** The $\nu$ profile vanishes in open neighborhoods of both old cuts; the auxiliary column has no polar part. In the [signed base weak source](../results/R512-two-finite-angular-material-borders-have-genuine-inverses-on-every-radial-mode.md) the complete angular refinement gives a dual price $2.251637\,10^{-11}$ for the body and both true end jumps together. Both actual gauges cost $<10^{-15}$. A constant shift cancels in the center difference and in the nonconstant amplitude anchor. For the true nonlinear cap load change use the entire real R514 bound, already evaluated for this exact physical window in the [locked border source](2026-12-07-e68bc6c3-R487-analytic-label-locked-border.mjs). Its two-cut dual cost is $<4.804\,10^{-15}$. For $c_*D_*1$ the sole endpoint contribution is the old bridge meridional coefficient times the true cap derivative of a constant. The bridge coefficient is $<.23$ and the combined absolute mean-plus-nonmean normal derivative on either side is $<.000161$ by the [true polar constant row](2026-12-06-e68bc6c3-amplitude-final-physical-constant-cap-rows.md). The two-cut factor $\sqrt2(1.000008)|c_*|$ gives $<4.692\,10^{-15}$. Adding the two polar prices is valid independently of their signs. In particular this step does not require identifying the actual small mismatch with a natural conormal.

Summing the unrounded costs proves (1). Apply the genuine R517 sector inverse norms to obtain (2). The three directions are evaluated at one common locked field. Moving the constant as an actual parameter in a finite Newton update still changes its optical rotation.

[Directed calculator](2026-12-07-e68bc6c3-R487-reversed-locked-source.mjs) · [Short receipt](2026-12-07-e68bc6c3-R487-reversed-locked-source-receipt.json)
