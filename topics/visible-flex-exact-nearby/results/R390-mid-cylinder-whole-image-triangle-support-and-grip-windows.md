# R390. The inserted cylinder makes the complete triangle waist support available for the held distance

**Proved for the stated genuine geometry.** Use the actual centrally symmetric waist in [R385](R385-straight-cylinder-insertion-preserves-reach-and-reduces-the-finite-amplitude-target.md) with triangular profile normalized to maximum one, convolution with a nonnegative even unit-mass kernel of halfwidth at most $.022$ that is nonincreasing away from its center, relabelling $\psi(r)=r+e\sin2r$ for $0\le e\le .05$, and $.15\le\lambda\le .18$. In the unmarked family choose $\alpha=.995$ and the rotation about the circular arc's center $O$ as there. If the two matching caps are embedded on the stated opposite sides of a cylinder of height $h>0$, the **whole-image** endpoint Hausdorff distance satisfies
$$\delta_{\rm hold}\ \ge\ \min\{1.547\,\lambda,\ h/2\}.$$
The bound only uses points on the middle waist, but measures distance to every point of the opposite complete surface, including both caps. The old exact transfer of full reach is required separately.

Indeed the planar support of the waist about its half-turn center is the unique $\pi$-periodic solution $P$ of $P''+P=\rho$. Its horizontal reflection axes can be chosen so $O$ is on the $x$ axis. After endpoint registration the planar loop is $Q_{-\alpha}\Gamma+t$, $t=(I-Q_{-\alpha})O$. Let $\theta=\arg t+\beta$ with $\beta=.5$. In the two antipodal observation directions the support changes are $P(\theta+\alpha)-P(\theta)\pm |t|\cos\beta$, since $P$ is $\pi$-periodic. The larger absolute change equals
$$ |t|\cos\beta+|P(\theta+\alpha)-P(\theta)|.$$
A supporting waist point of one of the two plane curves in that direction is at least this larger change away from the other planar curve: use the curve attaining the larger support, with the corresponding sign of the chosen direction. Put that point at height zero. Every point of the opposite cylinder has at least the same horizontal separation in that direction. Every point on either opposite cap has absolute vertical separation at least $h/2$ by the reflection/embedding and insertion hypotheses of R385. This proves the reduction to the indicated planar support changes even when a cap's full horizontal projection extends past its waist.

For the Fourier estimate set $f_e(\psi(r))=f(r)$, with $f$ the R385 normalized triangular function. The original unsmoothed even, $\pi$-periodic triangle decreases weakly on $[0,\pi/2]$. An even nonincreasing nonnegative kernel preserves this property: its layer-cake formula is a positive mixture of centered interval indicators; for a centered interval of halfwidth $b$, the distributional derivative of its convolution is proportional to $f_0(x+b)-f_0(x-b)\le0$ on $[0,\pi/2]$, by folding both arguments into that quadrant. This applies in particular to the actual centered exponential bump that decreases in absolute angle, and to iterates of centered boxes. On the first quadrant $\psi(r)\ge r$, $f$ is thus nonincreasing and $\psi$ fixes both ends. Evenness and $\pi$-periodicity therefore give $f_e\ge f$ on the circle. The normalized mean of the difference is exactly $e A_2$, by changing variables in the integral, so every nonconstant cosine coefficient changes by at most $2e A_2$. The original coefficients satisfy $\sum |A_n|\le2$, $1.129<A_2<1.14$, and the other possible indices are $n\ge8$. The new coefficient at $n=2$ is at least $(1-2e)A_2$. For even $n\ge4$, the portion of the support change due to original coefficients is bounded by $2(2-1.129)/63$ times $\lambda/(1-e A_2)$; the relabelling error is at most $2e A_2$ times $\sum_{n=4,6,\ldots}2/(n^2-1)=1/3$ with that same factor. The sum is telescoping. This gives the full (infinite-series) upper bound
$$ \lambda\,[\,2(.871)/63+.114/3\,]/.943 < .06962\,\lambda$$
for the cumulative error in the support change after keeping its sole true second cosine. Positivity of the prescribed radius throughout the parameter range follows directly from $1-.18(2+.05\cdot1.14)/(1-.05\cdot1.14)>.60$.

Modulo $\pi$, $\arg t=\pi/2-\alpha/2$. Thus the absolute second-mode support change is $2\lambda|\widehat f_{e,c2}|\sin\alpha\sin(2\beta)/(3(1-e A_2))$. R385 gives $|O|>1.36\lambda$ throughout this relabelling interval. The total lower bound divided by $\lambda$ is therefore at least
$$
 2(1.36)\sin(.4975)\cos(.5)
 +\tfrac23(1.129)(.9)\sin(.995)\sin(1)
 -[\,2(.871)/63+.114/3\,]/.943>1.547 .
$$
All numerical signs in this comparison follow using $\sin x\ge x-x^3/6+x^5/120-x^7/5040$ and $\cos x\ge1-x^2/2+x^4/24-x^6/720$ for $0\le x\le1$. Those rational lower polynomials already give $>1.54764$.

## Bounded variation version and additional shape controls

If the kernel is only nonnegative, normalized, even and supported in the same interval, its convolution can fail to preserve monotonicity. The weaker but still whole-image bound $\min\{1.50\lambda,h/2\}$ holds. The unsmoothed normalized triangle has total variation $12$. Positive normalized convolution does not increase it; symmetry gives variation at most $3$ on one quadrant. Its plateau remains exactly one on the original plateau minus the smoothing width, and the Fourier support, absolute-sum bound and the stated $A_2$ bounds survive by the multiplier estimates in R385. For the periodic monotone lift $\psi$, Fubini applied to the total variation measure gives
$
 \int_0^{2\pi}|f(\psi^{-1}\zeta)-f(\zeta)|\,d\zeta
 \le \int_0^{2\pi}|\psi(r)-r|\,d|Df|(r)\le 12e .
$
Indeed a fixed $r$ can lie between $\psi^{-1}\zeta$ and $\zeta$ only when $\zeta$ lies between $r$ and $\psi(r)$. Thus each cosine coefficient error is at most $12e/\pi$. The normalized true second coefficient divided by $\lambda$ in the curvature radius is at least $(1.129-12e/3.14)/(1-1.129e)>.994$; the quotient decreases up to $e=.05$. The complete higher support-difference cost is at most $\lambda[2(.871)/63+(.6/3.14)/3]/.943<.097\lambda$.

To retain the offset estimate with the signed Stieltjes measure, set $J_j=\int_0^{\pi/2}\cos(jr)\,d(-f)$ as in R385. Integration by parts, $f(0)=1$, and the same Fourier bounds still give $J_1>1.3625$ and $J_3>-1.20$; no monotonicity enters those calculations. The formula for the axis-coordinate offset still reads $\lambda\int\cos(\psi(r))\,d(-f)/(1-eA_2)$. Taylor's inequality with $|\cos''|\le1$, $\sin r\sin2r=(\cos r-\cos3r)/2$, and variation at most $3$ give the lower bound
$
 \int\cos\psi\,d(-f)\ge (1-e/2)J_1+(e/2)J_3-\tfrac32e^2
 >1.36(1-1.129e).
$
Consequently $|O|>1.36\lambda$ in this case as well. The same two-direction test yields $2(1.36)\sin(.4975)\cos(.5)+(2/3)(.994)\sin(.995)\sin(1)-.097>1.50$ in the normalized planar distance. Thus even the BV version gives $>.225$ at $\lambda=.15$, enough for the displayed $D_*\le4.30$ windows.

For an independent free waist correction $g$ to the **true normal-angle** curvature radius, the quoted numerical constants require rechecking. For example let $g$ be even, $\pi$-periodic, mean-free, and constant $\Delta p$ on the same retained circular arc. If $g_n$ are its cosine coefficients and $W_g=\sum_{n=2,4,\ldots}|g_n|/(n^2-1)<\infty$, the support gains $(1+\partial_\zeta^2)^{-1}g$ and the center offset changes by at most $|\Delta p|+W_g$. For $\alpha=.995,\ \beta=.5$ the planar lower bound therefore drops by at most
$
 2\sin(\alpha/2)\cos\beta (|\Delta p|+W_g)
 +2\sum_{n=2,4,\ldots}\frac{|g_n|\,|\sin(n\alpha/2)|}{n^2-1}.
$
Use the new actual radius $p+\Delta p$ in the grip chord, verify the new curvature radius is positive and the surviving angular aperture exceeds $\alpha$. This bound also follows directly from the same opposite-support formula at the previously chosen two directions, taking the absolute value of the translation projection; the center stays on the reflection axis. A correction prescribed before a clock change must first be converted to the true curvature-radius difference. In particular the original triangle bounds do not apply unchanged to an arbitrary exterior-arc correction.

## Quantitative diameter and grip windows

The arc has radius $p=1+\lambda$ and normal-angle width $w>1.003$. The registration leaves a genuine common closed cylinder rectangle of any angular width $w'<w-.995$, with nonempty interior and diameter at least $\sqrt{h^2+[2p\sin(w'/2)]^2}$. In particular one can use $h$ alone. The full original ordered-pair tube of radius $r$ transfers to the inserted surface by R385. For any chosen upper bound $D_*$ on its unmarked complete diameter it suffices that
$$ D_*<20(1.547)\lambda,\qquad h>D_*/5,\qquad r>.03D_*.$$
Then $h/2>.1D_*$ and the held test is strict. One may certify $D_*$ directly; $B+h\le D_*$ is another sufficient condition if $B$ bounds the old diameter before insertion.

| $D_*$ | $h$ | sufficient $B$ via $B+h$ | needed old global $r$ | reciprocal curvature ceiling at $.03D_*$ |
|---|---|---|---|---|
| $4.10$ | $.825$ | $3.275$ | $>.123$ | $1000/123$ |
| $4.20$ | $.845$ | $3.355$ | $>.126$ | $1000/126$ |
| $4.30$ | $.865$ | $3.435$ | $>.129$ | $1000/129$ |

In all three rows the held lower bound is $>.232$ for $\lambda=.15$, $>.247$ for $.16$, $>.262$ for $.17$, and $>.278$ for $.18$. A bound on principal curvature alone does not establish the old global tube. If $|\kappa_i|<8$ is the only stated curvature control then its local focal bound suffices by itself only for $D_*<1/(.03\cdot8)$; $D_*=4.30$ requires a sharper curvature budget and the full all-pairs test. Under the R385 global regularity-germ assumption one can install four sufficiently small fixed markers in a subrectangle. Leave the two grip height endpoints outside the marker supports. The complete-image distance loses at most twice their uniform displacement, the diameter gains at most twice that displacement, and the tube persists at any strictly smaller radius. The distinct four fixed noncoplanar germs and the positive held bound give positive quotient over all Euclidean isometries. This is a sufficient window for any single actual closed body obeying the requirements; it does not assert matching of any candidate.
## A shorter inserted cylinder when the original circular negative sector is retained

For this refinement require that the actual solution retains the R383 oscillator waist interval with $H=.30$ through the stated $x=t^{2/3}$. Use the R383 localized uniqueness on the circular comparison sector, not an estimate of just the positions of sampled material points. In that sector $p=1+\lambda\le1.18$, $a=1/Z$, and the normal-angle halfwidth lost and axial height above the old waist are
$$
 d_p(x)=\int_0^x\frac{3H\sqrt{y(2/3-y^3)}}{2\sqrt{H^2+(1-p^2)V^2}}\,dy,\qquad
 z_p(x)=\int_0^x \frac32\,\frac{\sqrt{H^2+(1-p^2)V^2}}{Z^2}\,dy .
$$
The first formula is the physical circular characteristic calculation of R383 and [R388](R388-full-finite-triangular-negative-development.md). The second multiplies its meridional clock $s_x$ by the exact axial derivative $\sqrt{1-p^2a'^2}$ on the same surface of revolution about the arc center. On $0\le x\le.26$ the R383 positive solution satisfies $0<Z\le1$ and $V_x=(3/2)x(2/3-x^3)Z\le x$, so $0\le V\le x^2/2$. Consequently $\sqrt{H^2+(1-p^2)V^2}>.997H$, giving $d_p(x)<.820x^{3/2}$ and $z_p(x)>.4486x$ for $x>0$.

If $\alpha+1.64x^{3/2}<1.003<w$, an open interval of material angles remains circular on both the unshifted and the entire phase-shifted surface across the complete cylinder and both circular sectors up to $x$. In these sectors the physical azimuth is exactly the material angle divided by $p$ about $O$, so the same registration fixes these material points pointwise. A closed narrower interval with its two endpoints at the upper and lower $x$ levels gives a fixed grip of diameter at least $h+2z_p(x)>h+.8972x$. Mark in a separate subrectangle of the central cylinder. For any $0<\alpha<1.003$ the same middle-plane support argument for the nonincreasing kernel gives the lower bound $\min\{\lambda L(\alpha),h/2\}$ with
$$
 L(\alpha)=2(1.36)\sin(\alpha/2)\cos(.5)
 +\frac23(1.129)(.9)\sin\alpha\sin(1)-.06962 .
$$
Here are strict example windows retaining that initial negative sector. The final column uses only $B+h\le D_*$, so a direct stronger diameter certificate can also be used.

| $\lambda$ | $D_*$ | $\alpha$ | $x$ | $h$ | sufficient old $B$ |
|---|---|---|---|---|---|
| $.15$ | $4.16$ | $.900$ | $.145$ | $.704$ | $3.456$ |
| $.15$ | $4.30$ | $.920$ | $.125$ | $.750$ | $3.550$ |
| $.16$ | $4.30$ | $.860$ | $.180$ | $.701$ | $3.599$ |
| $.17$ | $4.30$ | $.805$ | $.240$ | $.648$ | $3.652$ |
| $.18$ | $4.30$ | $.760$ | $.255$ | $.635$ | $3.665$ |

Each row has $\lambda L(\alpha)>.05D_*$, $h/2>.05D_*$ and $h+.8972x>.2D_*$. The original old global normal tube must still exceed $.03D_*$. For $D_*=4.16$ this is $.1248$, so the local bound $|\kappa_i|<8$ leaves strictly positive room in the curvature part of the test.

The companion [exact rational checker](R390-mid-cylinder-support.py) certifies the displayed scalar inequalities.
