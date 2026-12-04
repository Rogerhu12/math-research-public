# The principal curvatures of a positive polar cap bound the true normal-curvature mean at its rim

**Proved.** The exact right endpoint of the compatible widened spindle with frozen metric `62777038` satisfies $-.606<J_{\rm right}\le-.600$ in the outward second-form convention of its bridge. On the smaller spherical core of the $.24$ shoulder route the corresponding bounds are $-.6335<J_{\rm right}<-.6295$ for every allowed pose with $.94\le h\le1$. Both estimates use the actual full material circle and are independent of its spatial registration and angular origin. They require no discrete boundary quadrature. The two bridges have different material metrics.

## The polar inequality

Write the polar metric in meridian arclength as $ds^2+P(s)^2du^2$, with $u$ of period $2\pi$, $P(0)=0$, $v=P_s$, $v(0)=1$. Suppose $K=-v_s/P>0$ and $v\ge0$ from a regular pole to the rim considered. Choose the normal-curvature convention that makes the shape positive and write $\ell,n,m$ for its circumferential, radial and mixed entries. Assume both principal curvatures at every point of this disk lie in $[\sqrt K/M,M\sqrt K]$ for a common $M\ge1$. Set $C=(M+M^{-1})/2$ and $Z=P\langle\ell\rangle$, where the brackets are the normalized integral in the true material angle. Then
$$
 \sqrt{1-v^2}\ \le Z\le C\sqrt{1-v^2},\qquad
 \frac{1}{2\pi}\int_0^{2\pi}|N_u|\,du\le C^2\sqrt{1-v^2}.
 \tag{1}
$$

Indeed angular integration of Codazzi gives $Z_s=v\langle n\rangle$. Gauss gives $\ell n-m^2=K$. On any circle $\langle n\rangle\ge K\langle1/\ell\rangle\ge K/\langle\ell\rangle$. The principal curvatures have product $K$, so their sum is at most $2C\sqrt K$ pointwise. Arithmetic–geometric mean applied after taking the angular mean yields
$$
 0\le\langle\ell\rangle\langle n\rangle-K\le (C^2-1)K.
$$
The derivative of $Z^2+v^2$ is $2Pv(\langle\ell\rangle\langle n\rangle-K)$. At the pole $Z=0$ by regularity. Since $\int_0^s 2PvK\,ds=1-v(s)^2$, integration proves the first two bounds. This argument also works up to an equator with $v=0$ by continuity. It does not extend this inequality past a turn of $P$ by simply ignoring the change of sign of $v$. [Mean Codazzi and its energy identity](R938-the-mean-latitude-shape-excludes-the-short-broad-pulse-before-any-spatial-fit.md)

For a unit vector $e$ and a positive shape operator $S$ with eigenvalues $k_1,k_2$, put $\ell=e\cdot Se$. Cayley–Hamilton gives $|Se|^2=(k_1+k_2)\ell-k_1k_2$. The inequality $[(k_1+k_2)\ell-2k_1k_2]^2\ge0$ therefore shows
$$
 \frac{|Se|}{\ell}\le\frac{k_1+k_2}{2\sqrt{k_1k_2}}\le C.
$$
Apply this to the unit angular tangent. Since $|N_u|=P|Se|$, integration gives the last bound of (1). The interval width for $Z$ is quadratic in $M-1$.

## The two actual right endpoints

For a registered spindle on the spherical core of radius $S_0$, its two positive $dN$ eigenvalues at material height coordinate $z$ are
$$
 \frac{b}{S_0 h d},\qquad \frac{h d}{S_0 b},\qquad
 b^2=1-h^2z^2,\quad d^2=1-z^2 .
$$
At angular radius $\alpha<\pi/2$ put $a_*=\sin\alpha$. Throughout the cap $|z|\le a_*$ and one can use
$$
 M^2=1+\frac{h^{-2}-1}{1-a_*^2},\qquad
 a_*\le Z\le a_*\,\frac{M+1/M}{2}.
 \tag{2}
$$
Here $v=\cos\alpha$. The bridge convention $N\cdot X_{uu}/P^2$ with outward $N$ is the negative of the positive $dN$ convention; reversing the radial traversal leaves the circumferential value unchanged. A spatial rigid motion and a constant material angle shift preserve the corresponding signed mean when the normal is consistently chosen. [Explicit true spindle and its principal curvatures](R938-three-genuinely-different-spatial-polar-caps-on-one-round-metric-and-their-complete-receiving-traces.md)

For the small core, in the notation $q(r^2)=a+br^2$ and $r^2\le c$, one has $a_*^2=4abc/(a+bc)^2$. With $a=.46,b=.77,c=.075$ and $.94\le h\le1$, direct squaring gives $.6295<a_*<.6300$ and $M<1.11$; these bounds also cover $10^{-12}$ changes of the three decimal parameters. Formula (2) gives the asserted outward signed interval since $.63(1.11+1/1.11)/2<.6335$. For a given $h$ the exact expression (2) is tighter. This applies whenever the rest of the metric joins that true positive core, including when its outer lapse is replaced. [Pole-to-core registration](R938-an-exact-noncircular-spherical-core-and-its-normal-tube-inside-the-long-registered-polar-metric.md)

For the widened donor $S_0=.35,h=.94,a_*=.60$, so $M<1.10$. The true core ends at $P_0=.21$. Its average Gauss-map speed is at most $.60[(1.10+1/1.10)/2]^2$. The prescribed taper has arclength $\delta=2^{-38}$, $0<P_s\le1$, and terminates at $P_1\le P_0+\delta$. Its verified pointwise bounds in the moving orthonormal frame are $|\ell_1-\ell_0|<.00005$, $|m_1-m_0|<.00002$, and the positive core shape norm is below $3.68$. Since $|N_u|=P\sqrt{m^2+\ell^2}$, the increase of the average Gauss-map speed in this taper is at most
$$
 3.68\,\delta+(.21+\delta)\sqrt{.00005^2+.00002^2}.
$$
The normal is constant along every generator of the flat continuation. Every registered material rim on that continuation traverses the same Gauss-map curve once with an orientation-preserving circle change of variable, so the integrated absolute speed stays unchanged. Also $Z_s=P_s\langle n\rangle\ge0$ on the taper and the flat portion, since $P_s>0$ and the shape is positive semidefinite. Thus $Z$ stays at least $.60$ and never exceeds the preceding length bound, which is strictly below $.606$. This includes the actual $P=.5455024611671766$ rim for every single rigid pose. [Verified taper and true flat rulings](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md) · [Previous two-end estimate on this frozen bridge](R938-every-positive-curvature-annulus-of-the-frozen-compatible-spindle-must-bend-towards-its-interior.md)

Using the previously certified $B<4.09841879$, $\mathrm{TV}(P)<.297237529$, left $J<-.98283827$ and the improved right $J\le-.600$, the two-ended Codazzi estimate yields $J(t)<-.1823$ throughout that particular bridge. This is a necessary condition on an exact thick completion. The measured finite right means $-.60222088$ and $-.60219631$ fall inside the analytic window. Compatibility of these endpoint means leaves the full angular Gauss–Codazzi equations, one registered closed position and its complete normal tube to be established. [Independent physical endpoint readings](R938-every-positive-curvature-annulus-of-the-frozen-compatible-spindle-must-bend-towards-its-interior.md)
