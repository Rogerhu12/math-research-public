# Changing the entire normal section while controlling its opposite inflection

**Proved.** At an inflection of the signed Frenet spine from [the periodic-jet construction](R940-an-explicit-closed-inflected-asymptotic-line-supports-a-continuum-of-periodic-transverse-curvatures-and-one-common-higher-metric-jet.md), a noncircular normal section can cancel the twist terms which forced the earlier constant circular section to fail its focal bound. The calculation concerns one specified station on each closed initial section. The rest of the complete surface has its own curvature and ball tests.

In the signed frame $T'=k e,\ e'=-kT+\tau N,\ N'=-\tau e$, set
$$F(s,\theta)=\Gamma(s)+x(\theta)e(s)+y(\theta)N(s),\qquad (x',y')=\sigma(\theta)(\cos\theta,\sin\theta),\quad (x(0),y(0))=(0,0).$$
For positive even $\pi$-periodic $\sigma$, this gives a strictly convex closed section, tangent to $e$ at the spine. At $\theta=\pi$ one has $x=0$, $y=Y=\int_0^\pi\sigma\sin\theta\,d\theta$, and tangent $-e$. At a spine inflection, $F_s=T-Y\tau e$ at the opposite station. The components in direction $N$ of $F_{ss},F_{s\theta},F_{\theta\theta}$ are $-Y\tau^2,-\sigma_\pi\tau,-\sigma_\pi$. Expressing the opposite-signed form in the actual orthonormal plane $(T,e)$ gives
$$
\begin{pmatrix}
 \tau^2Y(Y/\sigma_\pi-1)&\tau(Y/\sigma_\pi-1)\\
 \tau(Y/\sigma_\pi-1)&1/\sigma_\pi
\end{pmatrix}.
$$
For every integer $m\ge1$ the profile
$$\sigma(\theta)=a[1+z\cos^{2m}\theta],\qquad z=(2m+1)/(2m-1)$$
has $Y=a[2+2z/(2m+1)]=a(1+z)=\sigma_\pi$. The only nonzero curvature at this station is $1/Y$, for every value of $\tau$. The formula uses sections perpendicular to $T$ with the same initial profile at neighboring $s$.

For complete physical trial families one can add $q(s)\cos 2\theta+j(s)\sin 2\theta$ to this tangent-angle speed while keeping it positive. Both terms have zero mean and zero first harmonics. Every section closes exactly, and all retain the same length $L$. With transverse material coordinate $u=2\pi L^{-1}\int_0^\theta\sigma(s,x)\,dx$, the entire induced coefficient $g_{uu}=(L/(2\pi))^2$ is constant. The other two coefficients still have to agree across time. Plane tilt can be varied in the initial geometry by replacing $e$ with $E=(e+\lambda T)/\sqrt{1+\lambda^2}$ and keeping $N$. On the spine, $m=\tau$ and $n=0$. Removing the $T$ component of the section tangent gives $l=(1+\lambda^2)/\sigma(0)-2\lambda\tau$. This supplies the registered contact-curvature condition even though the opposite-station cancellation just proved pertains to $\lambda=0$.

A second independent degree of freedom changes the spine. Let $c=\cos2t$ and use
$$\Gamma_{b,d,h}=[5+c+d(1+c)^2]e_r+b\sin(2t)[1+h(1+c)]e_z.$$
At $t=\pi/2$ the second derivative vanishes, $\Gamma'\times\Gamma'''=48b(1-2h)e_r$ and $\Gamma^{(4)}\cdot e_r=96d-36$. The torsion limit at a simple inflection is $\det(\Gamma',\Gamma''',\Gamma^{(4)})/(2|\Gamma'\times\Gamma'''|^2)$, by the Taylor expansion of the numerator and denominator of torsion about that station. Here it equals $(d-3/8)/(b(1-2h))$. Thus changing $d,h$ changes the true focal input and the shape of the complete spine while retaining both reflected inflections. Nonvanishing of the desingularized cross product and of the torsion away from these inflections are additional conditions for a particular parameter choice.
