# A finite rational square root on the final optical bridge

For the phase-corrected scalar with state SHA-256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, write $W=2v-|\nabla v|^2$. Consider the true negative band on the complete complex angular strip $|\Im y|\le .035$. The six rational iterations
$$
 R_0=7/5,\qquad R_{j+1}=\tfrac12(R_j+W/R_j)
$$
satisfy $|R_6-\sqrt W|<3.54\cdot10^{-18}$. A seventh iteration reduces the bound to $2.36\cdot10^{-36}$. All intermediate denominators have modulus greater than $.237$. The corresponding errors in the time-integrated normalized angular velocity are below $3.33\cdot10^{-16}$ and $2.22\cdot10^{-34}$, respectively.

The directed [final bridge enclosure](2026-12-06-e68bc6c3-R487-low-schur-root-bridge-strip.md) gives $\Re W>.56833697$, $-\Re B_{\theta\theta}>.1423236$, $w>.9987$ and $|u|<1.001$. The [paired enclosure](2026-12-06-e68bc6c3-R487-low-schur-paired-first-receipt.json) bounds $|W|$ by $7+.000932924<7.000933$. Set $s=\sqrt W$ with positive real part, $c=7/5$, and $t=|s|/c$. Then $.537<t<1.891$ and $|\arg s|<\pi/4$. The minimum of $2t/(1+t^2)$ on this range occurs at an endpoint and exceeds $.825$. Hence $|(c-s)/(c+s)|<.52$ by the quotient of $1\mp[2t/(1+t^2)]\cos(\arg s)$. The Cayley quotient of $R_{j+1}$ is the square of the quotient of $R_j$. Its modulus is below $.52^{2^j}$, so
$$
 |R_j-s|<\frac{2(2.647)\,.52^{2^j}}{1-.52^{2^j}},
 \qquad |R_j|>|s|\frac{1-.52}{1+.52}>.237.
$$
These are uniform inequalities on the whole strip. $R_j$ denotes the exact rational function. A directed evaluation can use a joint numerator and denominator, or successive complex divisions.

For the positive optical foot let $C=w^2B_{\theta\theta}$ and $M=v_{\tau\theta}-uv_\theta$. Its velocity in a real monotone time $\sigma$ and complex angle $y$ is
$$
 b=\tau'(\sigma)J(y)\frac{-M+\sqrt{-k}\,w\sqrt W}{C},
 \qquad J(y)=\frac{3(1+a^2+2a\cos y)}{1-a^2},\quad a=.43 .
$$
Replacing $\sqrt W$ by $R_j$ costs the same bound on the negative optical foot. The complete R487 turning brackets give $\tau_+-\tau_-<1.561$. Since $u_\tau=-k$ and $k\le0$ throughout this band,
$$
 \int_{\tau_-}^{\tau_+}\sqrt{-k}\,d\tau
 \le\sqrt{(\tau_+-\tau_-)(u(\tau_+)-u(\tau_-))}<1.769 .
$$
Also $|J|<7.54$ on this strip. It follows that $\int\sup_y|\delta b|\,d\sigma<94\sup|R_j-\sqrt W|$, with the slightly sharper two prices announced above verified by the rational products. For an Eulerian material-label trial $Y$, its transport residual therefore needs at most this cost times $\sup|Y_y|$ for the square-root substitution. The other residual terms and the odd-label error require their own enclosure. [Integer checker](2026-12-06-e68bc6c3-amplitude-final-optical-square-root.mjs)
