# A small circular port confines one entire side of an embedded sphere

Let $S\subset\mathbb R^3$ be an embedded sphere of positive reach $r$. Suppose $S$ contains the actual Euclidean circle $C$ of radius $a$ and center $c$, with $a<r$. At least one of the two components of $S\setminus C$, including its closure, lies in $\overline B(c,a)$. No curvature condition on either side of the circle or on its normal along the circle is needed.

Let $D$ be the ordinary planar filling disk. For every $x\in D$,
$$
\operatorname{dist}(x,S)\le \operatorname{dist}(x,C)=a-|x-c|<r .
$$
The nearest-point projection $\pi_S$ is consequently single-valued and continuous on $D$ and fixes the circle. The triangle inequality gives $|\pi_S(x)-c|\le a$. If each side contained a point outside the closed ball, the map $\pi_S|_D$ would contract $C$ in the sphere minus those two points. A Jordan circle separating the two punctures represents a generator of the fundamental group of that open cylinder, a contradiction. The existence of the filling and the confinement both concern physical positions, irrespective of a material parametrization. This proof also works at $a=r$ if the stronger condition $\operatorname{dist}(x,S)<r$ is independently known everywhere on the disk.

More generally, take a planar Jordan domain $U$ with boundary on $S$ and inradius strictly less than its reach. The same proof puts one entire side of $S\setminus\partial U$ in
$$
 \bigcup_{x\in\overline U}\overline B\big(x,\operatorname{dist}(x,\partial U)\big).
$$
This union projects orthogonally into $\overline U$ and has height at most the inradius on either side of the plane. The normal-core opening bound with additional prescribed lower-shell and upper-height hypotheses has a different scope and a stronger factor in that geometry. [Related normal-core result](R940-the-connected-normal-core-forces-a-horizontal-opening-of-at-least-two-rolling-radii-between-a-closed-lower-lid-and-a-genuine-upper-lobe.md).

For the two-ended circular annulus construction suppose the outer port has radius $R$ and the inner port has radius $a<R/5$. Its closed surface has $D_0\ge 2R$ at the initial phase. If $\mathrm{reach}\ge D_0/10$ at a phase with both port radii preserved, then $r\ge R/5>a$. The outer side contains the outer circle and cannot fit in a ball of radius $a$. The entire inner cap must therefore lie in the radius-$a$ ball about its current port center. In particular a rigid tilt by angle $\alpha$ about that center moves each point of the cap by at most $2a|\sin(\alpha/2)|$. A separate translation of the inner center and any material motion of the annulus must still be estimated. This rules out using an arbitrarily long attached rigid cap to amplify a small tilt in the large radius-ratio construction. It does not cover the compact central model with $R/a<2.30$ unless its actual added tails make the ratio exceed five.

## A finite-amplitude material bound from the two circles and a common meridian length

Consider the full annular movie obtained by the compensating outer rotation $F_\phi(\ell,\theta)=R_{-\phi}F(\ell,\theta+\phi)$. The fixed outer circle is $B_\theta=Re_\theta$, and the rigid inner circle is $A_\theta=b+aQe_\theta$, with $Q$ orthogonal, $e_\theta=(\cos\theta,\sin\theta,0)$ in the outer plane. Normalize the center of the outer circle to zero. Every material meridian joining the corresponding circles has the same length $L=R-a+E$. The triangle inequality gives $E\ge0$: project the endpoint difference on any horizontal unit vector $v$, maximize over $\theta$, and use $\|(RI-aQ_h)^Tv\|\ge R-a$. Here $Q_h$ is the horizontal two-by-two block of $Q$. Applying this to the horizontal part $b_h$ of the inner center gives the sharper bound
$$
 |b_h|+\|(RI-aQ_h)^Tv\|\le L,\qquad v=b_h/|b_h|\quad (b_h\ne0).
$$
In particular $|b_h|\le E$, even when the inner port is too large for the confinement result. An independent bound follows by averaging the squares of the chords at $\theta,\theta+\pi$ and then maximizing over $\theta$:
$$
 |b|^2+\|R\,I_{3\times 2}-a\,Q I_{3\times2}\|_{\rm op}^2\le L^2 .
$$

Suppose $a<\mathrm{reach}(S)$ and $E<R-a$. The outer circle forces the entire inner cap into its radius-$a$ ball as above. Its motion after the compensating rotation is at most $2|b_h|+2a\le2(E+a)$. For a material point $X$ at meridian fraction $s=\ell/L$ measured from the inner port, the squared-distance identity gives
$$
\begin{aligned}
 |X-[(1-s)A_\theta+s B_\theta]|^2
 &=(1-s)|X-A_\theta|^2+s|X-B_\theta|^2-s(1-s)|B_\theta-A_\theta|^2\\
 &\le s(1-s)(L^2-|B_\theta-A_\theta|^2)\\
 &\le4s(1-s)(R-a)E .
\end{aligned}
$$
The last inequality uses the horizontal chord bound $|B_\theta-A_\theta|\ge R-a-|b_h|\ge R-a-E$. Apply the bound at the two compared phases. The outer focus is stationary after compensation, and the change in the inner focus is at most $2(a+E)$. Every material point on the annulus therefore moves by at most $(1-s)2(a+E)+4\sqrt{s(1-s)(R-a)E}$. Maximization over $s$, including the bound for the inner cap and the stationary outer cap, yields
$$
 \delta_{\rm mat}\le a+E+\sqrt{(a+E)^2+4(R-a)E}.
$$
This is an upper bound before minimizing over additional rigid motions and applies for every phase angle. For $a< R/5$ the required reach enforces the confinement hypothesis since $D_0\ge2R$. If the displayed right side is below $0.6R$, such a movie cannot attain the requested material amplitude at this metric, regardless of the annular solution amplitude. For example, as $a/R\to0$ the strict limiting exclusion is $E/R<0.36/5.2$. For a particular annulus its actual $a/R$ must be used. The geometric restriction is on the prescribed meridian length, both end circles, and this material phase construction. It leaves freedom to choose another metric with a larger meridian excess or a different global assembly.

## An inner port of arbitrary radius and a bound independent of the attached caps

Retain the same compensated angular movie and let $D$ denote its initial diameter. Put $P=R-a$ and $L=P+E$ as above. For $0\le E\le P$ set $x=a/R$ and $e=E/R$. Every phase satisfies
$$
 \frac{\delta_{\rm mat}}{D}\ \le\
 \frac e2+\sqrt{\frac{2(1-x)e+e^2}{x}}+\sqrt{(1-x)e}.
$$
This estimate applies also when $a$ exceeds the reach and when the attached rigid pieces occupy most of the diameter.

Orient the two physical frames so $Q\in SO(3)$, completing the prescribed two columns by their cross product. If $\gamma$ is its rotation angle, the minimum of $v\cdot Qv$ over horizontal unit vectors is $\cos\gamma$: choose one perpendicular to its rotation axis, and apply Rodrigues' formula to all the others. The two-circle chord estimate above yields
$$
 4aR\sin^2(\gamma/2)+|b|^2\le L^2-P^2.
$$
In particular the angle $\alpha$ between the two port normals satisfies $\sin(\alpha/2)\le S=\sqrt{L^2-P^2}/(2\sqrt{aR})$; also $|b_h|\le E$. At phase $\phi$ the rigid inner cap moves about its center by the rotation $U=R_e(-\phi)Q R_e(\phi)Q^{-1}$, where $e$ in this rotation formula denotes the unit outer axis. It also translates the center by $\Delta b=R_e(-\phi)b-b$. If $\delta\in[0,\pi]$ is the angle of $U$, its unit quaternion has absolute scalar part $|1-2\sin^2(\phi/2)\sin^2(\alpha/2)|$. Thus $\sin(\delta/4)\le\sin(\alpha/2)$. Use the rigid comparison consisting of the half rotation of the shorter angle about $b$ and translation by $\Delta b/2$. For *both* rigid caps every initial point is within $D$ of $b$ by convexity of distance, since $b$ is the center of a circle on the initial surface. The discrepancy of this comparison at each cap point, including both ends of each meridian, is at most $E+2DS$. For the outer cap use its fixed pose. For the inner cap compare the half rotation to the full rotation.

Each point of the material annulus lies at the same meridian fraction $s$ at both phases. At either phase the distance to its corresponding linear interpolation of the two endpoints is at most $2\sqrt{s(1-s)PE}$ by the preceding squared-chord identity. The chosen comparison is affine, so the two interpolated positions, after comparison, are at distance at most $E+2DS$. The bound on the full annulus is consequently $E+2DS+2\sqrt{PE}$. Divide by $D\ge2R$ to obtain the assertion. For example, $a/R=20/37$ and $E/R\le1/50$ give a bound below $0.293$ by direct squaring.

There is also a universal upper bound for a sufficiently narrow **graph-type intrinsic** port when the actual closed nonround embedding has the required reach. Suppose the annular metric is
$$
 g=(1+w(r)^2)dr^2+r^2d\theta^2,\quad a\le r\le R,\qquad w(a)=w(R)=0 .
$$
Write $s(r)=w(r)/\sqrt{1+w(r)^2}$. Its curvature obeys $(s^2)'=2rK_g$, using the meridian arclength form of $g$. For an exact $C^2$ realization of this smooth metric with reach at least $\rho$, the Gauss equation gives $|K_g|\le\rho^{-2}$. This implication can be read distributionally at $C^2$ regularity, or by mollification in a smooth local chart for the distributional Gauss equation, since first and second derivatives of the immersion converge uniformly. Integration from either flat boundary now gives
$$
 s(r)^2\le(2R/\rho^2)\min(r-a,R-r).
$$
If $P\le\rho^2/R$, this tent has height at most one. The arclength integral is finite even when the upper tent equals one at its single midpoint, and
$$
 L=\int_a^R\frac{dr}{\sqrt{1-s(r)^2}}
 \le \frac{2\rho^2}{R}\big(1-\sqrt{1-RP/\rho^2}\big)\le 2P .
$$
For the task radius $\rho\ge D/10\ge R/5$, any such compensated movie with $a/R\ge24/25$ has $e\le1-x\le1/25$. Its material displacement is bounded above by
$$
 \frac1{50}+\sqrt{\frac{3}{600}}+\frac1{25}<0.131
$$
times $D$. This rules out this entire narrow intrinsic graph-annulus range at all solution amplitudes, without assuming an embedded rotational reference has the required curvature bound. It uses the intrinsic curvature of the specified smooth *exact* metric and supplies no curvature estimate for a merely $C^0$-close metric. Compact central radius ratios near 1.85 remain outside this particular exclusion; their two actual end radii and full meridian arclength, including both connectors, enter the general test above.
