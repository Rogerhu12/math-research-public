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

## Numerical evidence on the saved stable physical cap

Run 48746717326 evaluated the saved cap from artifact 16498534617 and computed $L_*=2.2563297991715188$ using the endpoint-regular common integral. The order-16 and order-32 profile calculations agree at printed precision. A directional derivative is $-0.20806383717468224$, with absolute centered difference discrepancy below $2.91\cdot10^{-11}$ at step $10^{-5}$.

For any positive common length the two length inequalities imply
\[
 \epsilon\ge \frac{|L_p^2-L_q^2|}{L_p^2+L_q^2}.
\]
For the retained profile the further bound is $\epsilon\ge\max_i|(L_i/L_*)^2-1|$. The measured values before any new correction are

| Clock | Long-axis length | Short-axis length | Short-axis outward variation | Free common length bound | Retained profile bound |
| --- | --- | --- | --- | --- | --- |
| 0 | 2.2849629339 | 2.2486268046 | 0.4678502561 | 0.0160287090 | 0.0255413140 |
| 1/2 | 2.2853125345 | 2.2484770186 | 0.4677793467 | 0.0162482551 | 0.0258551547 |
| 1 | 2.2856661038 | 2.2483223935 | 0.4677030000 | 0.0164716682 | 0.0261726071 |

The table uses numerical quadrature without directed remainders. Its last columns evaluate rigorous formulas on numerical estimates of lengths. They are not interval-certified bounds for this particular saved input.

The four-target correction then actually changed the physical support at all 17 dyadic sixteenths. It retained the same area, total mean curvature and common profile, and imposed both physical meridian lengths equal to $L_*$. With the physical gradient $J$ of the four integrals at the initial cap, the two-root subspace was replaced by the four columns of
\[
 B_4=\Lambda J^T(J\Lambda J^T)^{-1},\qquad
 \Lambda_{ii}=(1+(\nu_i/5)^4)^{-1}
\]
where $\nu_i$ is the angular frequency of each support coefficient. The same columns were used at all times.

The largest absolute residual was $2.221\cdot10^{-13}$ on the order-32 radial and order-96 angular rule, and below $2.225\cdot10^{-13}$ on the independent order-16 and order-64 rule. The minimum sampled singular value of the four-dimensional implicit matrix was 0.7525783170861634. This gives new real physical arrays to use in the full registered metric equations. Neither the old focal bounds nor an intervening-time root certificate is assigned to these new arrays.

The [executed source](https://github.com/Rogerhu12/math-research-public/blob/7d3b88fc2cc7cdd79dad300439681d75ae597d35/topics/visible-flex-new-mechanism/scripts/r940_price_both_actual_mirror_lengths_against_the_same_common_profile_and_build_physical_corrections.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7d3b88fc2cc7cdd79dad300439681d75ae597d35/topics/visible-flex-new-mechanism/computations/20261211-two-actual-axes-and-the-common-profile-length.json) produce artifact 16502170053 with archive SHA-256

`eb3275ecf6b3bd0355ec8ad9ffe61755bbab67bb36c4d687224d2b4bd7afd4dd`.

The file `actual-mirror-profile.npz` has SHA-256 `9f1e2c5844eaa87e01a8698030dc6cf008087c8a535fc8d4f5a7abe7b8bbc045`. It contains both the true earlier physical arrays and the newly corrected ones, together with all four correction fields, all 17 root vectors, the complete earlier coefficient vector and both sets of temporal abscissas.
