# Frozen Green bulk and transfer to the R501 effective profile

**Correction to the northern first integral.** The previous version used $Y(s)$ to propagate the physical radius. For $Y(s)=.4175+.5825\cosh s+.75\sinh s$, the actual equation gives $w\sqrt{Y(2s)}=\mathrm{constant}$. The earlier numbers $.58962774$, $1.41390130$ and $.81381$ came from the incorrect northern integrand. The recalculated values and the updated receipts below use the corrected first integral; the earlier sources and receipts remain in the Git history.

All bounds use the [R501 final field](../results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) and the two independent physical metric parameters at its actual final values. The harmonic input is the frozen FE file, Git blob `06884e98284f039250d88d3af7ae484ebe5567e4`. Denote its actual positive unit-mass convolution by $H_0$, its fixed center by $h_0=5.436612632223241$, and write $Z=-a_0\chi\tanh(H_0-h_0)$, $1.99947<a_0=2A_0/\mathrm{ref}<2$.

## Complete positive bulk and thin ends

On the closed interval $[.5,11.4375]$ the cutoff is exactly one. Uniformly in all material angles the certified integral is
$$
 \int_{.5}^{11.4375}w_b^2\operatorname{sech}^2(H_0-h_0)\,d\tau
 >3.44848891.
$$
The unweighted $w_b^2$ integral on the same interval exceeds $5.94946230$. The per-$2\pi$ flux coefficient in the area density of $\bar g=(g-dr^2)/r^2$ uses $dA_{\bar g}=w^2\sqrt W\,(2v)^{-3/2}\,d\tau d\theta$. The final $r<2.103382623$, $W>.63157593$ give $\sqrt W/(2v)^{3/2}>.08539938993$. Thus the normalized per-$2\pi$ coefficient $a_0\int\chi\operatorname{sech}^2(H_0-h_0)dA_{\bar g}/(2\pi)$ exceeds $.58884454$ at the base.

The directed calculation uses 1400 dyadic cells of width $1/128$ and no scalar or harmonic solve. For each time cell $[a,b]$ include both ends of every frozen affine element meeting $[a-.002001,b+.002001]$. The maximum of $|H_{i,0}-h_0|+\sum_{j>0}|H_{ij}|$ at these vertices bounds the absolute value of the true $H_0-h_0$ throughout the whole cell, since interpolation and convolution have positive weights of unit mass. At this upper bound $x$, $4/(e^x+e^{-x})^2$ is a uniform lower bound for the integrand factor. All input doubles are read at their exact dyadic values.

For the south part set $t=\tau-\tau_S$ and $s=\sqrt{1-.998^2}$. Up to $\tau=4.625$ the [R487 true metric](2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs) gives exactly $w=2e^t/[1+s+(1-s)e^{2t}]$. On $[4.625,6.8125]$, accumulate $\log w$ on 4480 cells of width $1/2048$, enclosing the actual $u$ with the Q160 point evaluator and its flat-switch error. The known true $|u'|=|k|<9.55$ gives midpoint error at most $9.55\Delta^2/4$ per integral. On $\tau\ge6.8125$, all controlled layers have ended and $w\sqrt{Y(2(t-L))}$ is exactly constant, where $Y(s)=.4175+.5825\cosh s+.75\sinh s$ and $L$ is the final frozen knot. The bounded mid-entry $1.39104162<w(6.8125)<1.39815442$ supplies the multiplicative constant. The bound $|u|<1.001$ transfers each midpoint or left-end estimate to the full mass cell. These three formulas match the actual physical parameters, with the same true time origin used in R497.

On the real R501 joint ball of radius $\epsilon\le10^{-5}$ about $v_b+c$, $|c|\le10^{-8}$, use $W>.63157593-.0001201$, $2v<4.424261$ and $w^2\ge e^{-2\epsilon}w_b^2$. The same normalized bulk then exceeds $.58876$. On the two supports of $\chi_\tau$ the base has $r>2.0901,2.0967$, and $w_\mathrm{cut}=e^{-4},\,w_\mathrm{cut}<.0097333034$, respectively. Each cutoff has total variation one. For the perturbed near field bound $w^2/(2v)$ using $w^2\le w_\mathrm{cut}^2e^{1.001+2\epsilon}$ and $2v>r_{\min}^2-2(\epsilon+10^{-8})$. Since $\sqrt W\le\sqrt{2v}$ on real angles, the full normalized sum $a_0\int|\chi_\tau|dA_{\bar g}/(2\pi)$ is less than $.00053520$.

## The effective frozen pairing on the real joint ball

Use the whole-output variant ${\cal B}_2$ of R501, so the effective material curvature profile equals $e^j Z$ with $j=\log(l_b/l)$. Let $H=\nabla^2_{g_b}z$ and $z=v-(v_b+c)$. For the perturbed metric $g=e^{2\gamma}g_b$ write
$$
 E=H_{\theta\theta}+\gamma_\tau(p_b+z_\tau)/w_b^2-(e^{2\gamma}-1),\qquad
 j=\chi[-2\gamma+\log(1+E/C_b)] .
$$
On the R501 ball, $|E|<4.512\epsilon$. The real lower bound $-C_b>.38823$ gives $|j|\le13.7\epsilon$. On the full physical angular width $.005$, use $\Re(-C_b)>.24325$ and Cauchy's estimate to obtain $|j_\theta|\le4110\epsilon$ on the real circle.

One radial derivative has a substantially smaller price than twice differentiating the raw angular scalar by Cauchy's inequality. Direct differentiation in conformal coordinates gives
$$
 (C_b)_\tau=(M_b)_\theta+u_b(A_b-C_b)-K_b p_b,\qquad
 (H_{\theta\theta})_\tau=(H_{s\theta})_\theta+
      u_b(H_{ss}-H_{\theta\theta})-K_b z_\tau .
$$
For example use $p_\theta=w^2M+u v_\theta$ in $\partial_\tau[(v_{\theta\theta}+u v_\tau)/w^2-1]$. The R501 whole-strip bounds and one loss $.005$ imply $|(C_b)_\tau|<270$ and $|(H_{\theta\theta})_\tau|<219\epsilon$. Further,
$$
 \partial_\tau[\gamma_\tau(p_b+z_\tau)/w_b^2]
 =(\gamma_{\tau\tau}/w_b^2)(p_b+z_\tau)
 +\gamma_\tau[A_b+1+H_{ss}-u_b(p_b+z_\tau)/w_b^2].
$$
These terms and $2e^{2\gamma}\gamma_\tau$ give $|E_\tau|<245\epsilon$. For the fixed smooth step $\chi$ one has $|\chi_\tau|\le50$: on $1/5\le x\le4/5$ the unit-step derivative is bounded by $(x^{-2}+(1-x)^{-2})/4\le12.5$, and on the ends its exponential tails give a smaller value. The two transitions each have width $.25$ and disjoint supports. Differentiating the expression for $j$ now gives $|j_\tau|\le9355\epsilon$. All estimates need only the stated second material jets and one angular Cauchy derivative. In particular they require no radial third derivative of the candidate and no derivative of the true Green vector field.

Let $X$ be the actual axial Green vector of this same full metric. Suppose on the support of $\chi$ and its derivative there are bounds $dH_0(X)\ge h\ge0$, $|X^\tau|\le M_\tau$, $|X^\theta|\le M_\theta$, with components in the original material time. Then the actual pairing $\Lambda=-\int d(e^jZ)(X)dA_{\bar g}$ satisfies
$$
 {\Lambda\over2\pi}\ \ge\
 .58876 e^{-13.7\epsilon}h-.00053520 e^{13.7\epsilon}M_\tau
 -2e^{13.7\epsilon}\epsilon(9355M_\tau+4110M_\theta)
      {\mathrm{area}_{\bar g}\over2\pi}.
$$
This follows by separating $e^j dZ$ into the positive $\chi\operatorname{sech}^2 dH_0$ term and the two cutoff terms, then using $|Z|\le2$ for $e^jZ\,dj$. The input constants $h,M_\tau,M_\theta$ refer to the genuine Green vector, including the time scaling $d\tau/ds$ if it was computed in flattened time.

At a genuine augmented closed zero of this second row, [R483](../results/R483-a-scalar-border-that-vanishes-by-the-axial-kazdan-warner-identity.md) gives $K_{\bar g}=1-F/s^2=1+\kappa e^jZ$. Gauss–Bonnet implies $\mathrm{area}_{\bar g}/(2\pi)\le 2/(1-2|\kappa|e^{13.7\epsilon})$ when this denominator is positive. This use of total area applies to that augmented solution. Strict positivity of the resulting right side would imply $\kappa=0$ there. The bulk, both taper costs and the effective-profile price alone do not assert the required Green gradient or build a solution. The [source](2026-12-06-e68bc6c3-amplitude-green-bulk-and-effective-profile.mjs) and [short receipt](2026-12-06-e68bc6c3-amplitude-green-bulk-and-effective-profile-receipt.json) specify the complete calculations.
