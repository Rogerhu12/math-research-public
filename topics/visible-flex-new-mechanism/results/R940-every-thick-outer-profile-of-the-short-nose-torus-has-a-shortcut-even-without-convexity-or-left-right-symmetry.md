# Every thick outer profile of the short-nose torus has a shortcut, even without convexity or left-right symmetry

**Proved.** Consider the [installed short-nose torus](R940-one-explicit-closed-initial-torus-carries-the-entire-short-nose-motion-at-its-own-fixed-metric.md). Leave its base loop and the prescribed $|x|\le X=3.30$ profile arc fixed. Replace the rest of the plane profile by **any** simple closed regular $C^2$ completion, retaining the sweep
$$
 Y(x,s)=(a(x),C(s)+u(x)n(s)),\qquad
 g=dx^2+(1+\kappa(s)u(x))^2ds^2
$$
in periodic arclength coordinates. Assume this is a closed embedded initial torus, with $(-u',a'n)$ its inward normal and reach at least $r=D_0/10$. No convexity or axial symmetry of the completing profile is assumed. Then the length $B$ of the complementary profile arc satisfies
$$
 B < 10.71 .
$$
On the other hand a terminal embedding retaining just the unfolded **top straight panel** at $\lambda=.02$, with reach at least $r$ and relative Gram error at most $10^{-6}$ for the initial metric, is impossible. The short-back calculation for one convex cap alone would not imply this statement.

## Radius and the first two crests

Use the top and bottom straight midlines with $C=(0,\pm H)$, $H=1.015$. In the top plane write $z=H+u$. At the right end of the prescribed profile arc,
$$
 a=A<1.510,\quad z=Z>3.616,\quad
 a'=c>.076,\quad u'=p>.997 .
$$
The left end is the reflection with traversal reversed. We use the loose bounds from the explicit functions in the construction. At any point the two opposite straight-midline inward ball centers of radius $r$ have vertical coordinates $\pm(z+ra')$. These balls are contained in the bounded body by reach (use radii tending up to $r$). Its diameter equals the diameter of its boundary by projecting onto lines. Hence
$$
 |z+ra'|\le 4r,\qquad |z|\le5r.
$$
At the right end $Z+rc\le4r$; at the bottom of the profile the normal curvature $.99$ is at most $1/r$. Thus
$$
 .921<r<1.011 .
$$
The top straight-midline profile curve has absolute curvature at most $1/r$ throughout, since it is a normal section of the cylinder.

Here and below, the elementary consequences of reach can be seen directly. In the open $r$-neighborhood the continuous nearest-point map together with signed normal distance gives a continuous injection into $M\times(-r,r)$. The image is open by invariance of domain and relatively closed by continuity, using the inverse formula $P+d\mathcal N(P)$ on the image. It contains the zero section, so it is the whole product. Thus $2r|\mathcal N(P)\cdot(Q-P)|\le |Q-P|^2$ by letting the offset tend to either endpoint. The curvature bound follows by Taylor expansion.

Travel along the unknown arc from the right end to its **first horizontal tangent**, and from the left end in reverse to its first horizontal tangent. They exist by the opposite signs of the vertical velocities at the two ends. Denote the resulting crests by $(a_R,z_R),(a_L,z_L)$ respectively. The two open climbs have strictly increasing height and are disjoint. We analyze the right climb; for the left use the reflected horizontal coordinate and reversed traversal (still with upward component of the inward normal equal to the new horizontal derivative).

Write the unit tangent on the climb as $(\cos\theta,\sin\theta)$, $0<\theta<\pi$. Wherever $\cos\theta\ge0$,
$$
 \cos\theta\le4-Z/r <.424,\qquad \cos\theta/\sin\theta<.47 .
$$
The first horizontal tangent must therefore point left. Since $|\theta'|\le1/r$, the net change in $\cos\theta$ implies
$$
 z_R\ge Z+r(1+c)>4.606 .
$$
To bound its horizontal position follow the center curve $(a-r\sin\theta,z+r\cos\theta)$. Its derivative is $(1-r\theta')$ times the unit tangent. Its height never decreases, and positive horizontal motion costs at most $.47$ times that height increase. The initial center is $(A-rp,Z+rc)$ and the final center has horizontal position $a_R$. Hence
$$
 a_R\le A-rp+.47(4r-Z-rc)<.78 .
$$
Indeed $A-rp<1.510-.921\cdot.997$ and $4r-Z-rc<(4-.076)1.011-3.616$. Similarly $a_L>-.78$ and $z_L>4.606$.

The ordering $a_L\le a_R$ requires an argument for overhanging profiles. Up to the lower crest height the two graphs in height preserve their left-right order by embeddedness. If the taller climb subsequently crossed the vertical line through the lower crest, its point there would be directly above that crest by at most $5r-4.606<.450$. The vertical line is normal at the lower crest, so a distinct point at this separation violates the signed ball inequality. This also covers ties by continuity. Thus the crest separation $d$ is less than $\sqrt{1.56^2+.450^2}<1.63$.

The total length of the two climbs is at most their total height rise plus their horizontal variations. On each, positive horizontal variation in its own reflected coordinates is at most $.47(4r-Z)$, since it can occur only below $4r$. The sum of the horizontal variations is therefore at most $2A-(a_R-a_L)+4\cdot.47(4r-Z)$. The combined length is less than
$$
 2(5\cdot1.011-3.616)+3.020+4\cdot.47(4\cdot1.011-3.616)<6.704 .
$$

## A real shortcut and its material class

The line segment between the crests lies within distance $d/2<r$ of the initial surface. Its nearest-point projection has length bounded above by
$$
 \int_0^d\frac{dv}{1-\min(v,d-v)/r}
 =-2r\log(1-d/(2r))<4 .
$$
Indeed differentiating the normal-coordinate inverse gives tangent derivative norm at most $1/(1-|d_{\rm normal}|/r)$ by the curvature bound. The displayed integral increases in $d$ and decreases in $r$; substitute $1.63$ and $.921$. If the crests coincide take the constant path.

Project this surface path to the arclength profile circle by forgetting $s$. Its length cannot increase by the literal metric. Of the two arcs between the crests on this circle the one passing back through the original front has length at least $2X=6.60$. Consequently the part of the completing profile between the crests has length less than $4$, even if the surface shortcut left the original normal section. Together with the climbs this proves $B<10.704$.

## The terminal test uses only a zero-order metric bound

Suppose such a terminal embedding exists. Let $\eta=10^{-6}$, $d_*=.10$, and choose the two top midline points $x=\pm(X-d_*)=\pm3.20$. Work in the cover unwrapping $x$ and take a shortest path for the **terminal induced metric** from the positive point to the negative one lifted in the increasing direction across the back. The prescribed net $x$ increment is
$$
 L=B+2d_*<10.91 .
$$
Use $L$ here solely for this increment. The path exists by completeness and local compactness of the lifted length metric, or by compactness of bounded coordinate ranges for curves of bounded length. In terminal arclength it is a $C^2$ geodesic: in smooth material charts the induced metric is $C^1$, the length minimizer parametrized at constant speed minimizes energy, and the weak Euler equation first gives absolutely continuous momenta, then continuous velocities and the classical equation. Its ambient curvature is at most $1/r$. We have not assumed that a geodesic of the initial metric stays a geodesic after approximation.

The terminal length $\ell$ is at most $\sqrt{1+\eta}\,L$ by the constant-$s$ competitor. Everywhere along this minimizer $dx/dl\le(1-\eta)^{-1/2}$ by the initial form and the error assumption. Thus the total nonnegative deficit satisfies
$$
 \int_0^\ell\left((1-\eta)^{-1/2}-dx/dl\right)\,dl
 \le (\sqrt{(1+\eta)/(1-\eta)}-1)L<.000011 .
$$
The first and last $.09$ of terminal arclength lie entirely in the actual top panel: they cannot leave through the $x$ edges, and until exit the metric is exactly $dx^2+ds^2$, so by Cauchy–Schwarz the transverse shift is at most
$$
 \sqrt{2\cdot .09\cdot .000011}<.00141<.005 .
$$
Here use $(ds/dl)^2\le2(1-dx/dl)$ on that panel and the same integral on any subinterval. The length exceeds $.18$ by the endpoint chord. On each of the two ends the material tangent is constant, and its angle from increasing $x$ is at most $\arccos(1-.000011/.09)<.016$. Since the terminal panel has tilt at most $\arcsin(.02)<.021$, both **oriented ambient tangents**, in forward traversal, make angle less than $\omega=.037$ with the positive horizontal axis.

Let $\Psi(l)$ be the angle the unit tangent makes with that axis. By the curvature bound $\Psi(l)\le\min(\pi,\omega+l/r,\omega+(\ell-l)/r)$. The two end intervals of length $r(\pi-\omega)$ are disjoint since the terminal chord is at least $6.40\sqrt{1-.02^2}>6.398$ and $2r(\pi-\omega)<6.28$. Integrating $1+\cos\Psi$ on both end intervals and using nonnegativity elsewhere gives
$$
 \ell-6.40\sqrt{1-.02^2}\ \ge\
 \ell-2a_{.02}(3.20)
 \ \ge\ 2r(\pi-\omega-\sin\omega).
$$
In particular $\ell>6.398+2\cdot .921(\pi-.074)>12.04$, contradicting $\ell<10.92$. The $1$ ppm tolerance was used literally and no derivatives of that error were required.

This excludes changing just the completing cross-section while retaining this sweep and the terminal panel. The argument uses its global $x$ clock, its straight top and bottom and its paired cross-sectional heights. A general complementary surface or a different correspondence does not automatically have these properties.
