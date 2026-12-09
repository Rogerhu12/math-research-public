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
