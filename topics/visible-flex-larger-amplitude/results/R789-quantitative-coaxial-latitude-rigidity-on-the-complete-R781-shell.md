# R789. Quantitative rigidity of a complete coaxial family, including both rolls and both caps

Let \(F_0\) be the closed three-lobe R781 sphere, \(g_0=F_0^*g_{\mathrm{Eucl}}\), \(D=\operatorname{diam} F_0\). Suppose a strongly continuous \(C^2\) path \(F_t\) of \(C^2\) closed embeddings starts at this \(F_0\) and fixes the centered radius-\(.18\) disk of the right physical cap pointwise. Suppose throughout the path
\[
 \left\|g_0^{-1/2}(F_t^*g_{\mathrm{Eucl}}-g_0)g_0^{-1/2}\right\|_{\rm op}
 \le10^{-6},\qquad \operatorname{reach}(F_t)\ge .03D .
\]
If at each phase the image of **each material latitude** is a circle perpendicular to one common rotational axis, with its center on that axis, then
\[
 d_H(F_t(S^2),F_0(S^2))<.166<.2D \qquad \text{for every }t .
\]
The estimate includes the two closed planar-material caps, both full softened rolls and the whole central cylinder. The radius, axial height and angular labeling of each individual material circle may depend on the phase and latitude. The angular labeling may depend nonlinearly on the original angle and may be only \(C^2\). No angular analytic continuation is used.

## Initial arclength and material angle

Use the single initial meridian arclength coordinate \(\sigma\), starting at the left pole and ending at the right pole, and the material polar angle \(\theta\) modulo \(2\pi\). Write the initial radial and axial coordinates as \(r_0(\sigma),y_0(\sigma)\). On the interior the initial metric is \(d\sigma^2+r_0^2d\theta^2\). The central meridian occupies length one, with \(y_0'=\cos q_0>0,\ |r_0'|=|\sin q_0|\le\sin .60<.565\); its curvature magnitude is at most \(.60/(.94\cdot .073)<8.75\). Each roll has arclength \(L=.09\pi/2+.001\), unit speed, \(y_0'\ge0\), and meridian curvature at most \(1/.09\). Each cap meridian is a radius \(a=.45-d_b\le .36\), of unit speed with \(y_0'=0,\ |r_0'|=1\). The true \(C^2\) joins of [R781](R781-circular-three-lobe-thick-shell-and-free-spatial-rings.md) imply the global bound \(|r_0''|\le11.12\), with one-sided derivatives at the poles. The total material length is \(1+2(L+a)\), and \(0\le r_0\le .45\). The axial distance between the two initial terminal planes is at least \(\cos .60+2(.09)>1\), so \(D>1\).

At any positive radius at most \(.18\) on the right cap, the entire initial circle remains fixed by the grip hypothesis. Its plane and center determine the rotational axis for that phase, so the same original world axis can be used throughout. A fixed positive-radius material circle also fixes its axial height. Take the coordinate along this axis in the original positive \(Y\) direction. All initial meridian axial derivatives are then nonnegative.

## The circle length and the true current meridian speed

Away from the poles write each current surface as
\[
 F_t(\sigma,\theta)=
 (r(\sigma)\cos E(\sigma,\theta),\ y(\sigma),\ r(\sigma)\sin E(\sigma,\theta)).
\]
A local real lift suffices for \(E\); \(r,y,E\) here may depend on \(t\). A material latitude is embedded and maps onto its circle, so its angular degree has absolute value one and its length is \(2\pi r\). Put \(\varepsilon=10^{-6}\). Integrate the pointwise angular speed bounds over the whole circle to get
\[
 \sqrt{1-\varepsilon}\,r_0\le r\le\sqrt{1+\varepsilon}\,r_0,\qquad
 |r-r_0|<2.26\,10^{-7}.
\]
The same inequalities hold at the polar limits. In the two orthonormalized material coordinates the mixed Gram entry satisfies \(|r^2 E_\sigma E_\theta|\le\varepsilon r_0\), and \(r|E_\theta|\ge \sqrt{1-\varepsilon}\,r_0\). Therefore \(|rE_\sigma|\le\varepsilon/\sqrt{1-\varepsilon}\), even near a small nonzero circle.

Let \(l\) denote arclength on the *current* generating curve in a fixed half-plane through the axis, oriented by increasing \(\sigma\). Its speed \(v=dl/d\sigma=\sqrt{r'^2+y'^2}\) omits the material angular drift. Since \(v^2=|F_\sigma|^2-r^2E_\sigma^2\),
\[
 1-\varepsilon-\frac{\varepsilon^2}{1-\varepsilon}\le v^2\le 1+\varepsilon,
 \qquad |v-1|< 1.1\,10^{-6}=:\eta .
\]
The direction \(p=dr/dl,\ u=dy/dl\) thus satisfies \(p^2+u^2=1\). The original direction \(p_0=r_0',\ u_0=y_0'\) also has unit length.

## Reach controls the derivative that the metric does not directly compare

For a compact \(C^2\) embedded surface of reach at least \(\rho\), its signed tangent open balls of radius below \(\rho\) are empty of other surface points. Applying the chord inequality from those balls to a curve through a surface point and passing to its second-order limit gives every absolute normal curvature at most \(1/\rho\). The current curve with **world azimuth fixed** lies in a plane through the axis. Its acceleration with respect to \(l\) lies in that plane orthogonal to the meridian tangent, hence normal to the surface since the second tangent is azimuthal. Therefore the curvature magnitude of the actual generating curve is bounded by \(1/(.03D)<33.34\). In particular \(|dp/dl|\le33.34\). This argument uses the physical orbit property, with no constraint on the material coordinates of that plane curve.

Set \(h=.00014\). At any \(\sigma\) use either a forward or a backward interval of material length \(h\) contained in the total meridian. Let the linearly oriented radial secant there be \(\Delta r/h\) (with increasing \(\sigma\)); \(\Delta l\le(1+\eta)h\) and \(|\Delta l/h-1|\le\eta\). Integrating \(p(l)\) and comparing to its value at the chosen endpoint gives
\[
 \left|\frac{\Delta r}{h}-p\right|\le \eta+\frac{33.34}{2}(1+\eta)^2h.
\]
The initial estimate is \(|\Delta r_0/h-p_0|\le 11.12h/2\). Their secants differ by at most \(2(2.26\,10^{-7})/h\), using the uniform position bound at both ends. Consequently
\[
 |p-p_0|\le \eta+\tfrac12[33.34(1+\eta)^2+11.12]h
                +\frac{4.52\,10^{-7}}h <.0064=:d .
\]
These estimates use one interval at a time and apply across all material seams. The polar values follow by continuity.

## Axial variation with sign changes allowed on the outermost rolls and caps

On the central unit interval, \(|p_0|<.565,\ |p|<.572\); the axial velocity cannot vanish at any phase. Its sign is positive by continuous dependence on \(t\) from the initial shell. On \([-.572,.572]\) the derivative magnitude of \(p\mapsto\sqrt{1-p^2}\) is less than \(.70\). Thus on the whole central cylinder
\[
 |y'-y_0'|=|v u-u_0|<.70d+\eta<.0046.
\]

On each roll, for any material point with \(|p_0|<1-d\), one has \(|p|<1\) throughout the path. The sign of \(u\) therefore stays positive there. For any numbers \(a,b\ge0\), \(|\sqrt a-\sqrt b|\le\sqrt{|a-b|}\). This bounds \(|u-u_0|\) by \(\sqrt{2d}\). At every remaining roll point, \(|p_0|\ge1-d\) and \(|p|>1-2d\). Here \(u_0\le\sqrt{2d}\), \(|u|\le\sqrt{4d}\), with both signs possible. The resulting bound for both full rolls, including the joins, is
\[
 |y'-y_0'|<\eta+\sqrt{2d}+\sqrt{4d}<.275 .
\]
On the two complete flat initial caps \(u_0=0,\ |p_0|=1\), so \(|p|>1-d\) and \(|y'-y_0'|<(1+\eta)\sqrt{2d}<.114\).

Integrate from the right cap center whose world height is fixed by the grip. Every \(\sigma\) is reached using at most one full central interval, two rolls of total length \(2L<.285\), and two cap radii of total length \(2a\le.72\). Hence
\[
 \sup_\sigma |y(\sigma)-y_0(\sigma)|
 < .0046+.285(.275)+.72(.114)<.1651 .
\]
At any material latitude, choose the original and current points with identical **world azimuth**. Both complete circles are covered, and the resulting Euclidean distance in either direction is bounded by \(\sqrt{(.1651)^2+(2.26\,10^{-7})^2}<.166\). At a pole the corresponding endpoint comparison has precisely the same axial bound. We obtain the claimed whole-image Hausdorff estimate; it already uses the fixed grip frame and requires no further alignment.

The obstruction applies to accurate thick paths inside this latitude-preserving class. Even an axisymmetric image can carry a material parametrization that breaks its original latitude circles; that possibility lies outside the theorem. The genuinely three-dimensional moving spatial rings and released material coordinates of the ongoing full solves retain their own metric, embedding and thickness questions. This estimate does not transfer an exclusion to those candidates. 

## Exact metric when the circles may have different centers and axes

Assume now the metric is exactly \(g_0\). At a fixed phase suppose only that each material latitude is some embedded Euclidean circle. Give every such circle its own center and its own plane, with no rotational symmetry hypothesis on the collection. Its material angular speed is the positive constant \(r_0(\sigma)\). Since the embedding goes once around the full circle, its radius equals \(r_0\). The material angle is its signed uniform angular parameter, with a freely chosen starting point on each individual circle. Relative to a continuously oriented frame on any regular family of circles, the degree is either (+1) or (-1) and is locally constant in both latitude and phase by continuity of the embedded angular map. In the frame built below the increasing material angle fixes the orientation directly.

There is a regular frame on the entire open meridian. In terms of actual material values write \(C=(F(\sigma,0)+F(\sigma,\pi))/2\), \(U=(F(\sigma,0)-C)/r_0\), \(V=(F(\sigma,\pi/2)-C)/r_0\). Uniform arclength makes \(U,V\) perpendicular unit vectors and
\[
 F(\sigma,\theta)=C(\sigma)+r_0(\sigma)\,n,\qquad
 n=U\cos\theta+V\sin\theta,\quad T=-U\sin\theta+V\cos\theta.
\]
These three defining labels build in the actual angular registration at each \(\sigma\), in either orientation, and avoid differentiating a chosen inverse parameterization. With \(B=U\times V\), write \(U'=\omega V+aB,\ V'=-\omega U+bB\). Then the exact mixed coefficient is
\[
 0=F_\sigma\cdot F_\theta
   =r_0(C'\cdot T+r_0\omega)\qquad\text{for every }\theta .
\]
The constant and the two first harmonics vanish independently. Thus \(\omega=0,\ C'=cB\). The exact longitudinal coefficient now gives
\[
 1=(r_0')^2+[c+r_0(a\cos\theta+b\sin\theta)]^2 .
\]
The square of this continuous real function of \(\theta\) is constant on the circle, so the function itself is constant, including the zero case. It follows that \(a=b=0\). Hence \(U,V,B\) are independent of \(\sigma\) on the open meridian, the center curve is on one fixed line, and **all the circles are coaxial with one material angular registration**. The limiting poles follow by continuity.

There is also an exact pointwise classification. On the joined open rolls and central cylinder \(y_0'>0\), so \(c^2=(y_0')^2\) makes \(c=\pm y_0'\) with a single sign on that connected interval. On both cap interiors \(y_0'=0\) gives \(c=0\). Integrating determines \(C\) up to one translation and the overall axial sign. With the constant frame this describes precisely a rigid image of \(F_0\), allowing reflection. This single-phase conclusion needs no reach estimate. If the embeddings form a continuous path from \(F_0\) with the right pad fixed, the fixed circle determines \(C,U,V\) there, and the axial choice cannot change across phases since \(y_0'>0\) in the center. Thus \(F_t=F_0\) pointwise for the entire path. A nontrivial exact path in this material which has the fixed grip must therefore send at least one material latitude to a noncircular space curve at some phase. The finite-error estimate above retains its common-axis hypothesis.


## Quantitative stability for circles in freely tilted planes

The common axis in the first theorem can also be dropped at the requested positive tolerance. Under the same path, grip, metric and reach hypotheses, suppose only that at every phase the image of **each entire original material latitude** is a Euclidean circle in some plane. Then
\[
              d_H(F_t(S^2),F_0(S^2))<.21<.2D
              \quad(0\le t\le\pi/2).
\]
We prove this for arbitrarily tilted and off-center circles. The radial size can change, the material angular parameter can have either consistently chosen orientation, and no center or plane is prescribed away from the fixed disk. The stronger numerical bound in the first theorem still applies to the coaxial subclass.

Write \(\epsilon=10^{-6}\). On the open meridian fix \(\sigma\) and \(t\). In this section a prime always denotes a material \(\sigma\) derivative. Let \(C,r,B\) be the center, positive radius and a continuously oriented plane normal. They are \(C^2\) in \(\sigma\) locally since three fixed distinct material labels give noncollinear points of each embedded circle. Circumcenters and unit normals of noncollinear triples depend smoothly on those points. The ordered triples define the orientation up to one global sign, chosen so \(B=B_0=e_Y\) initially. Time continuity of the strongly \(C^2\) family supplies continuous dependence throughout. The grip gives \(C=C_0,B=B_0\) on the right disk up to radius \(.18\).

Write \(F=C+rn\); \(n\) is the actual radial unit vector in the current circle plane. Put \(T=B\times n\). At fixed \(\sigma\), the angular map is a smooth degree \(+1\) or \(-1\) covering precisely once with nonzero speed, since the surface is an embedding with a positive definite induced tensor. This degree is constant in the oriented frame along the connected regular family. The circumference estimate already proved gives
\[
  \sqrt{1-\epsilon}\,r_0\le r\le\sqrt{1+\epsilon}\,r_0,\qquad
                    |r-r_0|<2.26\,10^{-7}.                            \tag{1}
\]
Set \(c=C'\cdot B,\ A=C'-cB\). Remove the component of \(F_\sigma\) along \(T\). Relative to the orthonormal pair \((n,B)\) the remaining vector has components
\[
 W(n)=u+Vn,\qquad u=(r',c),\qquad Vn=(A\cdot n,-r B'\cdot n).           \tag{2}
\]
Indeed \(n\cdot n'=0\), \(B\cdot n'=-B'\cdot n\). This formula permits arbitrary material angular slip. If \(G\) denotes the current Gram matrix in the original orthonormal basis \((\partial_\sigma,r_0^{-1}\partial_\theta)\), the squared length of the orthogonal remainder equals \(G_{11}-G_{12}^2/G_{22}\). The reciprocal of this Schur complement is \((G^{-1})_{11}\); the eigenvalue bounds for \(G\) therefore imply
\[
           1-\epsilon\le |W(n)|^2\le 1+\epsilon
                      \quad\text{on the whole unit circle}.              \tag{3}
\]

### The filled ellipse and the plane-speed estimate

For fixed regular \(\sigma\), follow \(\theta\mapsto W(n(\theta))\) throughout time. This planar loop has winding number zero around the origin initially, when \(W=(r_0',y_0')\) is constant of length one. Equation (3) preserves its winding number. When \(V\) has rank two its image is a simple ellipse traversed once, so the origin is outside the filled ellipse. The nearest point in that compact convex ellipse to the origin is on its boundary. Consequently the entire filled ellipse has distance at least \(\sqrt{1-\epsilon}\) from the origin. If \(V\) has smaller rank, the image of the circumference already covers the full segment or point, and (3) gives the identical bound. The upper bound on the whole filled ellipse follows by convexity of the upper disk. In particular \(1-\epsilon\le |u|^2\le1+\epsilon\). Averaging \(|u+Vn|^2\) and \(|u-Vn|^2\) for any unit \(n\) gives
\[
       \|V\|\le\sqrt{2\epsilon}<.001415,\qquad
       |A|<.001415,\quad r|B'|<.001415,\qquad
       |r'^2+c^2-1|\le\epsilon .                                         \tag{4}
\]
The path-continuity argument matters here. A full ellipse enclosing the origin could satisfy (3) at a single phase without (4).

### Estimating the transverse radial derivative using the physical normal

Let angle brackets denote average in the original material \(\theta\), with \(\sigma,t\) fixed. If \(\phi\) is the current oriented polar angle within its own plane, then \(r|\phi_\theta|=|F_\theta|\). Equation (1) and the angular Gram bound yield
\[
  \sqrt{(1-\epsilon)/(1+\epsilon)}
      \le |d\theta/d\phi|\le\sqrt{(1+\epsilon)/(1-\epsilon)} .
\]
Thus \(|\langle n\rangle|<1.01\,10^{-6}\), since the uniform \(\phi\)-average of \(n\) is zero. Define the physical unit transverse tangent \(M=(W_1n+W_2B)/|W|\) and unit normal \(N=M\times T\). At fixed material labels \(N\) is one of the two continuous unit normals of the same surface. Its projection \(p=N\cdot B=(r'+A\cdot n)/|W|\). Using (3), (4) and the preceding angular average,
\[
     |\bar p-r'|<10^{-6},\qquad \bar p=\langle p\rangle .                 \tag{5}
\]
For detail, replace \(p=W_1/|W|\) by \(W_1\) at cost at most \(||W|-1|<.51\,10^{-6}\); averaging \(W_1\) differs from \(r'\) by at most \(.001415(1.01\,10^{-6})\).

Consider the connected meridian from the fixed right radius-\(.18\) ring to the radius-\(.002\) ring on the left disk, including both rolls and the entire central strip. On this interval \(r_0\ge.002\), hence \(r>.0019997\) by (1). By (4), \(|B'|<.709\). Reach bounds the operator norm of the shape operator by \(1/(.03D)\), as follows from the signed tangent-ball argument above. Thus along each **fixed material** \(\theta\),
\[
 |\partial_\sigma N|\le |F_\sigma|/(.03D)<33.34,\qquad
                          |\partial_\sigma\bar p|<34.1 .
\]
Every point of this interval is the endpoint of a full one-sided interval of length \(h=.00014\) inside it. Compare the signed forward-in-\(\sigma\) secants of \(r,r_0\) on that subinterval and use (5) at the endpoint and under the integral. All physical seams are included. The result is
\[
 |r'-r_0'|< 2\,10^{-6}+(34.1+11.12)h/2+4.52\,10^{-7}/h<.0065 .
                                                                         \tag{6}
\]
Here the last term uses the amplitude estimate at both endpoints; no derivative of the metric residual is taken.

### Integrating axis drift and height through all charts

Use \(d=.0066\). On the central interval \(|r_0'|<.565\) and (4),(6) ensure that \(c\) stays positive from \(c(0)=y_0'>0\) at initial time. The identity
\[
 |c-y_0'|\le [\epsilon+d(2|r_0'|+d)]/(c+y_0')
\]
then gives \(<.0048\). On each roll where \(|r_0'|<1-d-\epsilon\), the same continuity ensures \(c>0\), and the square-root inequality gives \(|c-y_0'|<.116\) by (4),(6). On all remaining roll points \(|r'|>1-2d-\epsilon\), hence \(|c|<.163,\ y_0'<.116\). On the caps (4),(6) and \(|r_0'|=1\) imply \(|c|<.116\). Integrating from the fixed radius-\(.18\) ring to any point of this interval, in either integration orientation, gives
\[
       \int |c-y_0'|\,d\sigma<.0048+.285(.28)+.72(.116)<.1682.            \tag{7}
\]
To integrate the plane drift use \(r_0>.395\) in the center from \(Z_0<.055\) in R781, \(r_0\ge.359\) on the rolls, and the exact initial radius coordinate on each disk. By (1),(4),
\[
 |B-B_0|\le .001415\int \!d\sigma/r
 \le {.001415\over\sqrt{1-\epsilon}}
       [\log 2+1/.395+.285/.359+\log180]<.0131.                          \tag{8}
\]
The two logarithms include respectively the right planar material radius from \(.18\) to at most \(.36\), and the entire left radial interval down to \(.002\). The path length is at most \(2.005\). From \(C'=A+cB\) and \(|c|\le\sqrt{1+\epsilon}\),
\[
 |C-C_0|<.1682+2.005[.001415+.0131\sqrt{1+\epsilon}]<.198 .
\]
For a fixed latitude rotate the original plane to the current plane by its shorter normal rotation. The operator distance of this rotation from the identity is exactly \(|B-B_0|\). Every point in each circle can be matched in either direction using that rotation, independently of the angular material registration. Equations (1),(8) give whole-circle Hausdorff distance \(<.198+.45(.0131)+2.26\,10^{-7}<.205\) on the truncated interval. The right inner disk remains fixed pointwise. Each point of either remaining left radius-\(.002\) material disk is joined to its boundary ring by a fixed angular material radial segment, of initial length at most \(.002\) and current length at most \(.002\sqrt{1+\epsilon}\); the limiting pole is included. The boundary comparison gives directed distances in both directions \(<.21\) on the complete images.

Finally the two opposite transverse points of the two initial central end rings have squared distance at least \(.90^2+\cos^2(.60)>1.22^2\), so \(.21<.2D\). This rules out the required held displacement throughout the class of paths that preserve every material circle as a circle, even if all their planes tilt independently. It leaves open noncircular material rings, noncircular images of those original latitudes, or loss of the fixed physical pad.
