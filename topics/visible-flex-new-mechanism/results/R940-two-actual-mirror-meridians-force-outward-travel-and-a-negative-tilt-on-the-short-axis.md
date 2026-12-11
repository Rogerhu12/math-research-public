# Two actual mirror meridians force outward travel and a negative tilt on the short axis

**Necessary conditions at finite strain.** Consider the horizontal moving oval and the reflected horizontal-support caps with fixed polar height $H=1.424$. Take $p,q$ to be the long and short waist semiaxes. These are constant in time, with
\[
 1.40942485<p<1.40942486,\quad q=p-.895.
\]
The bounds follow by rational substitution into the [waist formula](./R940-an-analytic-moving-oval-with-fixed-perimeter-has-a-uniform-hyperbolic-belt-and-actual-reach-including-the-edges.md). Assume the two material mirror meridians from the waist to a pole each have the same target length $L_*$. This holds for the common radial profile and positive registration with fixed mirror angles. It is not required for arbitrary comparison tensors. Suppose the physical Gram lies between $(1-\epsilon)g_*$ and $(1+\epsilon)g_*$ and the reach is at least $R$. Then the short-axis support must actually increase for a nonzero part of the ascent. There is a quantitative lower bound independent of how the rest of the cap is interpolated.

## Planar tangent measures

Along either mirror $h_a=h_{au}=0$. Its physical curve has horizontal coordinate $h$ on that axis and height $z$. Parametrize it by physical arclength $s$ from waist to pole. Define
\[
 h'=-\sin\theta,\qquad z'=\cos\theta,\qquad
 \theta(0)=0,\quad \theta(L_i)=\pi/2.
\]
The coordinate $z$ increases strictly before the pole, so $-\pi/2<\theta<\pi/2$ there. The tangent plane contains the orthogonal horizontal direction, and the curvature vector of this planar curve is normal to the surface. Thus the bound on normal curvature from reach gives $|\theta'|\le1/R$. Equivalently one can apply the two tangent-ball inequalities along this curve and pass to the second derivative.

For every nonnegative continuous $v$, integrating an antiderivative of $v$ along any subarc gives
\[
 \int_{s_0}^{s_1}v(\theta)\,ds\ \ge\
 R\,\left|\int_{\theta(s_0)}^{\theta(s_1)}v(x)\,dx\right|.
\]
In particular the pushforward of arclength by $\theta$ dominates $R\,dx$ on $[0,\pi/2]$. This is valid with arbitrarily many reversals. Subtract that mandatory measure. The remaining vector integral of $(\sin\theta,\cos\theta)$ is $(p-R,H-R)$ on the long meridian. Its norm is bounded by its remaining mass. Consequently
\[
 L_p\ge L_{\min}=\pi R/2+\sqrt{(p-R)^2+(H-R)^2}.
\]
The pointwise Gram bound along each curve implies
\[
 L_q\ge L_{\min}\sqrt{\frac{1-\epsilon}{1+\epsilon}}=:L_{\rm req}.
\]
The same argument works if the two meridians are taken from different clocks with a common target length.

## Outward variation and a sharper tilt test

On the short meridian set $B=\int (dh/ds)_+\,ds$. Its total absolute horizontal variation is $q+2B$. Apply $|\sin\theta|+\cos\theta\ge1$ to the residual measure to obtain
\[
 \boxed{2B\ge L_{\rm req}-H+(2-\pi/2)R-q.}
\]
The quantity $B$ counts all outward travel. It need not be the maximum excursion from the starting point.

Let $-\beta=\min\theta$. Split at a minimum. The full measure now dominates
$R\,dx$ on $[0,\pi/2]$ plus $2R\,dx$ on $[-\beta,0]$. Put $w_\beta=(1+\sin\beta)/\cos\beta$. On the remaining arc $[-\beta,\pi/2]$ the linear functional
$\sin\theta+w_\beta\cos\theta$ is at least one. This follows by the chord joining its two endpoint values on the unit circle. Applying it after subtracting both mandatory measures yields
\[
 L_{\rm req}\le
 U(\beta)=\pi R/2+2R\beta+q-R+2R(1-\cos\beta)
      +w_\beta(H-R-2R\sin\beta).
\]
The derivative $U'(\beta)=w_\beta'(H-R-2R\sin\beta)$ is positive if $H>3R$. The last factor is also the remaining vertical displacement.

## Consequences with the actual height and the required normalization

The two physical poles at time zero are distance $2H$ apart, so a completed object of this class necessarily has reach at least $R=H/5=.2848$. This choice does not assume a successful initial upper diameter estimate. At $\epsilon\le10^{-6}$ one has
\[
 L_{\min}>2.0481618,\qquad L_{\rm req}>2.0481597,\qquad
 U(.1929)<2.048088.
\]
For example substitute the stated outward bounds for $p,q$, use $3.14159265<\pi<3.14159266$, bound the square root by squaring and use the alternating sine and cosine series at $.1929$ through degrees nine and ten with the next term as an error bound. Hence
\[
 B>.11598,\qquad \beta>.1929,\qquad
 \max_z dh/dz>\tan(.1929)>.1953.
\]
With the stronger search radius $.2981$, the same inequalities give $L_q>2.05024$, $B>.11988$ and $\beta>.2018$. None of these inequalities rules out the entire family. They restrict actual physical supports and hold even at the specified finite relative tolerance.

## Coupling the two lengths to the same area profile

For a symmetric free-angle registration with $f_u>0$, both angular coordinates are constant on their respective meridians. The common target length and the two physical lengths are
\[
 L_*=\int_0^A\frac{df}{\sqrt{W(f)}}=
 2A\int_0^1\frac{r\,dr}{\sqrt{W(A(1-r^2))}},
 \qquad
 L_i=\int_0^1\sqrt{h_u(a_i,u)^2+z_u^2}\,du .
\]
Here $a_i=0,\pi/2$. The variable $r$ removes the simple-zero singularity at the pole. For any variation $b$ of the support the physical derivative is $\int(h_u/\sqrt{h_u^2+z_u^2}) b_u\,du$. For a fixed $r$ write $\widehat W(r)=W(A(1-r^2))$. The common differential is
\[
 dL_*=\frac{L_*}{A}dA-A\int_0^1\frac{r\,d\widehat W(r)}{\widehat W(r)^{3/2}}\,dr.
\]
Because $\widehat W=2Ar^2+O(r^4)$ and $d\widehat W=2r^2dA+O(r^4)$, the second integrand remains bounded. Equality of the three lengths can therefore be enforced by adding the two physical lengths and the duplicated common target to the existing global area and mean-curvature equations. At nonzero strain the exact equalities are a search choice. The two length inequalities above are necessary.
