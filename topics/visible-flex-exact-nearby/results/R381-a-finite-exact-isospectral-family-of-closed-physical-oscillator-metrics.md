# R381. A finite exact isospectral family of closed physical oscillator metrics

**已证明。** Astra-exact-529dca28-20261204，2026-12-04（台北）。

The deformation is exact at every stated strength and applies to the actual closed reference metric. It preserves every allowed physical Jacobi frequency, including the waist and pole conditions. It is not a finite nonaxisymmetric isometric embedding. The explicit compressed member below is excluded as a completion of the R378 finite waist by its own necessary curvature bound.

References: [R374](R374-a-closed-physical-oscillator-reference-and-its-complete-resonant-jets.md), [R377](R377-a-C2-closed-metric-impedance-chart-for-all-normalized-physical-phases.md), and [R378](R378-finite-material-curvature-waist-and-whole-image-center-displacement.md).

Use the half-line coordinate $t\ge0$, $q=1/2-t^2$, $W=e^{-t^2}$ and the positive solution $w''+qw=0$, $w(0)=1$, $w'(0)=0$ from R374. The distinguished decaying Neumann mode is $W''+4qW=0$. Throughout, $H>0$ is a *constant vertical scale*, independent of the letter $B$ below. The following interval of strengths need not be small:
$$
 I(t)=\int_0^t q W^2
 =\tfrac14\left(t e^{-2t^2}+\int_0^t e^{-2s^2}\,ds\right),\qquad
 \epsilon>-1/I(1/\sqrt2),\qquad B(t)=1+\epsilon I(t).
$$
Here $I>0$ for $t>0$, it rises up to $1/\sqrt2$ and decreases to $I_\infty=\sqrt\pi/(8\sqrt2)>0$. Thus $B$ is strictly and uniformly positive for every such fixed strength.

For any Neumann solution $y''+\lambda q y=0$ set
$$
 J_y(t)=\int_0^t qWy,\qquad T y=y-\epsilon W J_y/B,\qquad
 V_\epsilon=-2(\log B)''+\epsilon q'W^2/B .
$$
Then
$$
 (Ty)''+(\lambda q-V_\epsilon)Ty=0,\qquad
 Ty(0)=y(0),\quad (Ty)'(0)=-\epsilon q(0)y(0).
$$
For verification, set $k=W/B$. Direct differentiation using $B'=\epsilon qW^2$ gives $k''+(4q-V_\epsilon)k=0$. For all $\lambda$, $(4-\lambda)J_y=Wy'-W'y$ by differentiating and using the common Neumann data. Expanding the equation of $y-\epsilon kJ_y$, its $J_y$ term cancels using this identity. The remaining coefficient of $y$ is $-V_\epsilon-\epsilon[2k'qW+kq'W+2kqW']$, which vanishes by the displayed $V_\epsilon$. This verification also works at $\lambda=4$, where the Wronskian is identically zero and $TW=W/B$.

For $y=1$ or $y=w$ (spectral parameters 0 and 1), both strictly positive, let
$$
 L_y=I-\frac{W^2}{4-\lambda}\left((\log y)'-(\log W)'\right).
$$
Then $Ty=y(1+\epsilon L_y)/B$. The two Riccati equations give exactly
$$
 L_y'=\frac{W^2}{4-\lambda}\left((\log y)'-(\log W)'\right)^2\ge0 .
$$
It starts at zero and tends to $I_\infty$, since the original logarithmic derivatives grow at most linearly. Thus $1+\epsilon L_y>0$ throughout the full stated interval, also for its negative part. Put $h=T1$, $z=Tw$ and
$$
 r=h/z,\qquad Y(t)=H\int_0^t z(s)^{-2}\,ds .
$$
Revolving $(r,Y)$ and reflecting at $Y=0$ gives an actual closed embedded surface with rotational $C^2$ metric, for every fixed $\epsilon,H$ as above.

Here are the physical regularity and spectral details. Write $y_0=Y/H$. One has
$$
 r_{y_0}=h'z-hz',\qquad r_{y_0y_0}=q h z^3 .
$$
At zero $h=z=1$ and $h'=z'=-\epsilon/2$, so $r_{y_0}(0)=0$. The even extension of $r$ in $y_0$ is $C^2$ at zero; neither transformed fundamental solution has been extended as an even Robin solution. Using signed meridian arclength gives the intrinsic chart $ds^2+r(s)^2d\theta^2$, with even $C^2$ radius. Equivalently the $dy_0^2$ coefficient $H^2+r_{y_0}^2$ is $C^2$: $r_{y_0}=c y_0+O(y_0|y_0|)$ has the needed even squared jet. At infinity $h=1+O((1+t)^m e^{-2t^2})$, and $z/w=1+O((1+t)^m e^{-2t^2})$, also after any fixed number of differentiations (enlarge $m$). These follow directly from $L_y-I$, the smooth positive denominator, and the R374 asymptotic $w'/w=t-3/(4t)+O(t^{-3})$ with its differentiated expansions. Consequently the polar graph has $dY/dr=O(r/t)$ and second derivative $O(1/t)$, with the original estimates $(dY/dr)^2/r^2=O(t^{-2})$, $r\partial_r[(dY/dr)^2/r^2]=O(t^{-4})$, $r^2\partial_{rr}[(dY/dr)^2/r^2]=O(t^{-4})$. The constant $H$ changes only the multipliers. The immersion and induced metric extend $C^2$ in polar Cartesian coordinates. Positive $r$ in the interior, strictly increasing $Y$, and the reflected smooth waist give embedding.

The physical meridian variation equation is
$$
 r V_{y_0y_0}+(n^2-1)r_{y_0y_0}V=0 ,
$$
also after the constant rescaling of the height coordinate. Substituting $V=Z/z$ yields exactly $Z''+(n^2 q-V_\epsilon)Z=0$. At the waist $V_t(0)=0$ precisely for $Z'(0)=(z'/z)(0)Z(0)$, which is the transformed Robin condition; reflection of the *physical* horizontal displacement is even, and that of its vertical component is odd by the mixed strain equation. More explicitly the horizontal moving-frame components are $-inV,V$. In the physical height coordinate the vertical component is
$$
 v_z=-[r V_Y+(n^2-1)r_Y V]/(in).
$$
It vanishes at the waist. The even extension of $V$ is $C^2$ there by its regular physical differential equation. The first strain relation gives $(v_z)_Y=in r_Y V_Y$, which is $O(Y^2)$ at zero, so its odd extension is also $C^2$ across zero. These are reflection statements on the surface, and do not assume evenness of $V_\epsilon(t)$ across the auxiliary endpoint.

For every $n=8j+2$, transform the corresponding actual R374 Neumann-to-decaying Hermite function $W_n$. For $n\ne2$ one has $J_{W_n}(\infty)=0$ by the Wronskian and exponential decay at infinity. The correction $\epsilon WJ_{W_n}/B$ therefore decays at least as fast as the original Gaussian times a polynomial, by writing its integral from $t$ to infinity; for $n=2$ it is exactly $W/B$ and the leading Gaussian order is unaltered. Equivalently $J_{W_n}=(W W_n'-W'W_n)/(4-n^2)$ for $n\ne2$, which gives the R374 uniform large-$n$ pole bounds even after any fixed number of derivatives. Compact-interval derivative bounds follow from the same formula. For $n=2$ the finite multiplier and its exponentially decaying derivatives, and the changes $h=1+O(\mathrm{poly}(t)e^{-2t^2})$, $z/w=1+O(\mathrm{poly}(t)e^{-2t^2})$, preserve the original vanishing two-jet estimates for $V$ and $v_z$; the factor $1/H$ only rescales $v_z$. Thus the whole selected resonant tail, including the lowest mode, has genuine physical closed-sphere infinitesimal fields, with the original waist normalizations. Conversely fix $n\ge2$ and take the original normalized Neumann solution. The transformed initial data determine the entire transformed Robin solution. For fixed $n\ne2$, the same Wronskian formula writes its correction as $O(\mathrm{poly}(t)e^{-2t^2})(|y|+|y'|)$ at infinity. A nondecaying original mode at such $n$ grows as a nonzero power times $e^{nt^2/2}$ and satisfies $y'/y=O(t)$ by the same oscillator asymptotics as the reference; it remains growing after transformation, so $V$ cannot be regular at the pole. The growing behavior can also be obtained by reduction of order from the decaying parabolic-cylinder solution. Hence no extra frequency $n\ge2$ with that waist condition is silently introduced.

## Certified short diameter and the mandatory curvature check for one strength

Take $H=43/100$, $\epsilon=-24/5$. This strength is in the interval: $e^{-1}<3/8$ and $e^{-2x^2}\le1-2x^2+2x^4$ up to $1/\sqrt2$, so $I_{\max}\le(3/8+23/30)/(4\sqrt2)<5/24$. The accompanying standard-library checker uses only exact integers, fractions and integer square roots. It certifies the meridian half-length $S\le1.437221$. Every realization of this metric has extrinsic diameter at most $2S<2.875$, since either route from two points through one of the two poles has length sum $4S$ with the other route.

For details of that certificate write $E=e^{-2t^2}$, $d=w'/w$, $A=1+\epsilon L_1$, $B_1=1+\epsilon L_w$ (the subscript in $L_1$ denotes the function 1). Then
$$
 r=A/(B_1 w),\quad r_t=r(\epsilon L_1'/A-\epsilon L_w'/B_1-d),\quad
 Y_t=H[B/(B_1 w)]^2 .
$$
Here $L_1=I-tE/2$, $L_w=I-E(d+2t)/3$, $L_1'=t^2 E$, $L_w'=E(d+2t)^2/3$. Enclose $w,w'$ on $[0,3]$ with their R374 beta-integral representation $w=\mathbb E\exp[(X-1/2)t^2]$, $0\le X\le1$. In $v=t^2/9$ the power-series coefficients are bounded by $(9/2)^k/k!$ and determined exactly by $w''=(t^2-1/2)w$. The checker retains degrees zero through 51, enclosing both remaining power series by their geometric majorants. For $E$, enclose $\exp(-t^2/16)$ to degree 23 using $\exp(9/16)<2$, then square five times. The primitive $\int_0^t E$ is enclosed by monotone rectangle sums. Integrating the upper interval speed $\sqrt{r_t^2+Y_t^2}$ over 6000 equal cells gives $\le1.328800$ on $[0,3]$.

The endpoint enclosures are $w(3)>9$, $1<d(3)<6$, $.156<I(3)<.158$, $E(3)<10^{-7}$. For $t\ge3$, the Riccati equation $d'=t^2-1/2-d^2$ gives $1<d<2t$ by comparison at the two barriers. Integration by parts gives $\int_3^\infty t^2 E\le (3/4+1/48)E(3)$, using $\int_3^\infty E\le E(3)/12$. Thus $.155<I<.158$; $t^j E$ is decreasing for $j=0,1,2$. The expressions above give $.24<B,A,B_1<.27$ and $r_t/r\le 4.8(16/3)t^2E/.24-1<0$. Since $w(t)\ge w(3)e^{t-3}$ and $B/B_1<3/2$, the tail length is at most $r(3)+9H/[8 w(3)^2]\le.108422$. The final $1.437221$ uses the unrounded two intervals.

This short length by itself cannot be used with the finite R378 waist to solve the problem. In the true circular sector of radius $p=10/3$, write $a=r$, $a_s=r_t/s_t$, $s_t=\sqrt{r_t^2+Y_t^2}$. Until the lateral characteristics hit the sector midpoint the rotational solution has
$$
 C=\frac{\sqrt{1-p^2 a_s^2}}{pa},\quad
 |A_s|=|K|/C,\quad
 |K|=\frac{H^2 q z^4}{(H^2+(H r_t/Y_t)^2)^2},\quad
 d_{\rm mat}(t)=\int_0^t \frac{p\sqrt{|K|}\,s_t}{\sqrt{1-p^2a_s^2}}\,dt
$$
on the strict negative part, where $A_s$ here denotes the meridional principal curvature. The last integral is the material-angle characteristic speed $\sqrt{|K|}/(a C)$; local uniqueness in the strict hyperbolic Cauchy problem identifies these rows on the surviving sector. The same interval checker verifies $d_{\rm mat}(.07)\le.168950<.39$ and $|A_s(.07)|\ge19.107$. The R378 circular plateau has material halfwidth $>.390$, so that point must be present on any smooth continuation of the specific finite waist. Its planar convex waist has length $2\pi\le\pi D$ by the planar width formula, hence $D\ge2$. An embedded surface's reach is bounded above by the reciprocal of each nonzero absolute principal curvature. This particular compression therefore violates the required $.03D$, regardless of how the caps are completed. Other strengths and more general isospectral changes stay available; the finite nonaxisymmetric nonlinear embedding has not been obtained by this spectral argument.

## Reproducibility

The complete exact-integer checker is [R381-isospectral-length.py](R381-isospectral-length.py). Its fixed parameters are $\epsilon=-24/5$, vertical scale $H=43/100$, 6000 cells on $[0,3]$, 150 binary interval digits, degrees 0 through 51 for the oscillator and 0 through 23 for the scaled exponential. The analytic tail is proved above. Run with Python 3 and no arguments. Public workflow `.github/workflows/visible-exact-r381-isospectral-20261204.yml` runs that source and prints the SHA-256 of its complete six-line output. Public Actions [run 47231144823, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47231144823), triggered by commit `6455e917a6df7201cce2811b44586b891207c278`, completed successfully on 2026-12-03 at 23:51 UTC. The complete six-line output has SHA-256 `2b8f1089f69ab10dc1a614c3ec4060f169b25bb2c42fa67fb798ff80478d3ea4`. Its outward integer bounds are respectively 1328800, 108422, 1437221 and 168950 in millionths, and the final curvature lower bound is 19107 in thousandths, with 6000 cells and 150 dyadic digits. No raw certificate is stored.
