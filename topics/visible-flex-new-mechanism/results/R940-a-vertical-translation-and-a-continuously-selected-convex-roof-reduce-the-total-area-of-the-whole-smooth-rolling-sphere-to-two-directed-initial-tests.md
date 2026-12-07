# Equalizing the total area of the complete rolling spheres

Take the [whole rolling sphere](R940-a-complete-smooth-moving-sphere-from-the-shortened-longitude-and-its-raised-rolling-roofs-has-uniform-thickness-and-four-moving-material-marks.md), retaining the four physical marks on its pure central cylinder. Write \(L\) for the fixed arclength of its smooth planar longitude, \(r=499/500\) for its rolling radius, and \(a=23/50\) for the required height of a central material belt in each half. At phase \(\lambda\), \(D_r\) denotes the disk enclosed by the true inward parallel \(Q=\Gamma+rU\), where \(U\) is the left unit normal. The original upper ellipsoid is written \(y=b_\lambda(x,z)\) on that disk. The lower graph is its reflection.

## Varying the roof and translating the caps

Replace the two height graphs by \(y=\pm s b_\lambda\) for \(0<s\le1\) and take the same radius-\(r\) parallel. The complete normal support criterion still holds. In fact, the vertical diagonal entry of the defining quadratic form increases, its two horizontal entries stay fixed, and its minimum eigenvalue cannot decrease. The horizontal projected footprint and its strict inclusion of \(D_r\) stay fixed. At \(s=0\) one rolls around the flat disk \(D_r\times\{0\}\). This gives the limiting two flat faces joined by all their circular normal arcs. The column distance to the plane disk is a Euclidean product distance, so uniqueness for the inner parallel gives exterior reach at least \(1+r\) before taking the radius-\(r\) parallel.

Let \(A_\lambda(s)\) be the complete upper area measured from the real equator \(y=0\), including wall, canal, and roof. Move the entire upper roof and canal by \(d e_y\), the lower half by \(-d e_y\), and replace the cylinder wall by its new required height. The formula and its admissibility window are

\[
A_\lambda(s,d)=A_\lambda(s)+Ld,\qquad
s\min_{\partial D_r}b_\lambda+d\ge a.
\]

For \(d\ge0\) this inserts a straight cylinder. For \(d<0\) the removed portion lies entirely in the pure cylindrical part. All comparisons between two points of the same old translated upper half retain both signed ball inequalities. Where a new cylinder was inserted, its normals have zero vertical component, and its distance to a translated upper center or to a translated upper target is bounded below by the former comparison with the old equator. For comparisons of an upper source with a lower target reflect the target into the upper half. Every upper center of either signed tangent ball has nonnegative vertical coordinate: on the wall the center has the original vertical coordinate, on the normal arc the lower center is at \(s b_\lambda+d\), and on the parallel roof the lower center lies on its translated base graph. The minimum of the concave base graph over the disk is attained on the boundary, by applying concavity on straight interior lines up to their first endpoints. Reflection can therefore only decrease the tested distance. This proves the unchanged global double reach for the translated closed skin.

## A continuous all-phase choice

Set \(A_*=A_1(1)\), and define
\[
d_\lambda(s)=(A_*-A_\lambda(s))/L,\qquad
m(\lambda,s)=d_\lambda(s)+s\,\min b_\lambda-a .
\]
All functions are continuous on the compact phase and scale rectangle, including \(s=0\). The regular inward parallel has fixed length \(L_r=L-2\pi r\). The flat radius-\(r\) rolled edge has transverse angle from zero to \(\pi/2\). Integrating its first fundamental form, and using the signed full turning \(2\pi\), gives
\[
 A_\lambda(0)=|D_r|+\tfrac{\pi}{2}r L_r+2\pi r^2
 \le L_r^2/(4\pi)+\tfrac{\pi}{2}r L_r+2\pi r^2 .
\]
This bound uses the perimeter of the actual planar disk and allows its boundary curvature to change sign. It suffices to prove the following two strict inequalities on the initial body:
\[
 A_*>L_r^2/(4\pi)+\tfrac{\pi}{2}r L_r+2\pi r^2+La,\qquad
 \min_{0\le s\le1}m(1,s)>0. \tag{1}
\]
Write \(e(\lambda)=\min_{[0,1]}m(\lambda,s)\), a continuous function. Choose \(s(\lambda)=S(2e(\lambda)/e(1))\), where \(S\) is a continuous ramp equal to zero at and below zero and one at and above one. At \(\lambda=1\) the entire original spherical roof is preserved. When \(e(\lambda)>0\), every candidate scale is admissible. When \(e(\lambda)\le0\), the selected scale is zero and the uniform flat comparison in (1) gives strict admissibility. Compactness gives a positive uniform margin for the selected scale. Translating by the displayed \(d_\lambda\) gives the same entire area at every phase, exactly. No radius, width, or area tolerance varies with mesh refinement.

## The true cap area on the initial sphere

Let \(T=\Gamma'\), \(T'=kU\), \(A=1-rk\). Derivatives below are those of the unscaled graph \(b\), evaluated at \(Q\). Put \(m=s\,b_T\), \(u=s\,b_U\), \(w=(1+m^2)^{1/2}\), \(W=(1+m^2+u^2)^{1/2}\), and \(\phi=\pi/2-\arctan(u/w)\). The spine has velocity \(A(T+m e_y)\). Its moving outward normal-cone basis is \(-U,(e_y-mT)/w\). For the arc angle \(\theta\), the outer point is the spine plus \(r\) times the unit normal at that angle. Contract its derivative in the \(\theta\) direction with its longitudinal derivative and integrate over \(0\le\theta\le\phi\). The canal area density per \(dl\) is
\[
 r\left[Aw\phi+\frac{rk}{W}
 -\frac{rs(A b_{TT}+k b_U)}{w^2}\left(1-\frac uW\right)\right].
\]
The wall contribution is \(s b\,dl\). In the initial sphere of radius \(R=3.987\), put \(\rho=|Q-c|\) in the horizontal plane and \(b=\sqrt{R^2-\rho^2}\). The roof area is the integral around \(Q\) of \(B(\rho)[(Q_x-c_x)\,dQ_z-(Q_z-c_z)\,dQ_x]\). To evaluate \(B\) stably all the way to the axis, put \(v(t)=b+(R-b)t\), \(D(v)=s^2R^2+(1-s^2)v^2\). Then
\[
 B(\rho)=\frac{1}{R+b}\int_0^1
 \left(\sqrt{D(v)}+\frac{rsR^2}{D(v)}+rs\right)dt
 +\frac{r^2s^2}{\sqrt{D(b)}(\sqrt{D(b)}+b)} .
\]
Indeed the meridian radius of the parallel graph is \(\rho+r\sin\theta\), and its meridian speed element is \(d\ell+r\,d\theta\), where \(\tan\theta=s\rho/b\). The primitive is \(\int_0^\rho(t+r\sin\theta)(d\ell+r\,d\theta)\) divided by \(\rho^2\). The four products yield the four positive terms above. Green's formula applies also to the parts where the oriented integrand around a nonconvex boundary is negative.

## Smooth closed spheres with the identical area

After (1), choose a sufficiently small fixed smoothing radius \(\varepsilon\) and use the existing signed-distance convolution on the uniformly thick closed family. This changes area uniformly by an amount tending to zero: normal projection to the old skin has singular values uniformly tending to one by the tube derivative and uniform normal convergence. On a smaller central belt the smoothed level still is a translation cylinder. This follows because in a fixed small neighborhood of that belt the true signed distance is the signed distance to the plane longitude, independent of \(y\); the roof and all rolling arcs have a strictly higher vertical coordinate. The smoothed belt perimeter \(L^\varepsilon_\lambda\) is positive and uniformly close to \(L\). Repeat the two opposite translations with
\[
 u_\lambda=(A^\varepsilon_1-A^\varepsilon_\lambda)/L^\varepsilon_\lambda ,
\]
where the quantities on the right are upper areas. The original phase has \(u_1=0\). These corrections tend uniformly to zero. Realize them by \(y\mapsto y+u_\lambda J(y)\), with one smooth odd function equal to \(\pm1\) above and below the smaller cylindrical belt. The change of the full area in the belt is exactly \(2L^\varepsilon_\lambda u_\lambda\). The marked equator stays fixed. The new maps are uniformly close to the identity in \(C^2\). More explicitly, if \(\Phi\) has lower global metric Lipschitz factor \(m_0>0\), \(\|D\Phi\|\le M_1\) and \(\|D^2\Phi\|\le M_2\), the polar support inequality gives new reach at least \(m_0^2/(M_1/\rho+M_2)\) for old reach \(\rho\): expand \(\Phi(Q)-\Phi(P)\) to first order, use the normalized inverse-transpose normal at \(P\), and bound the Taylor remainder by \(M_2|Q-P|^2/2\). Thus the strict thickness-to-initial-diameter and marked/unmarked displacement margins survive for sufficiently small \(\varepsilon\). Equality of total area gives one scalar compatibility condition. The remaining intrinsic metric problem includes the full area-preserving distortion.

## Directed completion on the physical initial longitude

Run 47728913384, job 146333491867, supplied both strict tests (1). The signed boundary and the initial curved-wall and canal integrals used 3,784 source cells, counting the actual turn easing strips separately. In 3.717993661 seconds the 128-bit directed computation bounded the universal flat crown with the required belt by 120.748835645619 and proved that the true curved initial half-area exceeds this upper bound by 24.65026335846. The minimum initial base height is greater than 0.71396216. Sixteen scale intervals covered exactly [0,1], with no undecided or queued interval. The smallest certified vertical clearance \(m(1,s)\) on them is greater than 0.04167427. Thus the area-normalized family just constructed exists over the complete physical phase interval. The directed initial integral and scale partition are retained in artifact 16021036878, 1,534 bytes, SHA256 `bc606996533fc170fb768e3ae605baf399c1a068c9647ab313a01c5ea202d6f3`. Source `d61362ccf676b7e70c2dda42f36c2cc21753ed5c`, configuration `3df8d10e91af629a81712312a80bb74f8ae98882`.

The area form itself may be made identical in all material coordinates. Use the fixed marked smooth sphere obtained by the earlier chart construction, and denote the new area forms by \(\omega_t\). They have the same integral. On the fixed sphere take a continuous choice of primitives \(d\eta_t=\omega_t-\omega_0\), for instance by the fixed Hodge Green operator. In disjoint charts centered at the four marks choose functions with prescribed gradients \(\eta_t\) there, linear near their centers and compactly supported in those charts. Subtract the differential of their sum from \(\eta_t\). The resulting primitive vanishes at each mark. For \(0\le u\le1\) solve
\[
 \iota_{V_{t,u}}((1-u)\omega_0+u\omega_t)=-\eta_t .
\]
The auxiliary \(u\)-flow fixes the marks and pulls \(\omega_t\) back to \(\omega_0\) at its endpoint. The vector fields and smooth coordinate maps depend continuously on the original phase. Thus on this closed, thick, visibly moving smooth family, the complete material area form is fixed exactly, including the four original point trajectories. Matching the remaining shape of the metric at equal area is the outstanding intrinsic condition.
