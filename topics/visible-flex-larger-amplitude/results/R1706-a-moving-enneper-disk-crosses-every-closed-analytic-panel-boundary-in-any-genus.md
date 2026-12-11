# R1706. Closed seams propagate a moving Enneper disk through a finite assembly in any genus

Cut a connected closed orientable material surface along finitely many disjoint embedded smooth closed curves. Suppose a family of immersions has a common metric and the following properties.

* On each piece the immersions are smooth up to the boundary in common smooth material coordinates. Positions and first jets match across the seams. Each **image patch**, locally on its own sheet and up to each boundary point, extends to a regular real analytic surface. The parametrizations and the seam curves themselves may be nonanalytic.
* On some open disk of one piece the immersions agree, up to independent Euclidean motions, with
$$
     kP(e^{i\sigma_t}w),\qquad
      P(w)=(\bar w-w^3/3,\Re w^2),\qquad k>0
$$
for one regular material coordinate $w$ and phases containing an interval of positive length.

**These properties are incompatible.** There is no lower bound on the length of the interval and no symmetry requirement on the metric, the external pieces or the poses. With seams analytic in each adjoining image, infinitely many distinct phases modulo $\pi/2$ suffice.

In particular a fixed finite number of regular polynomial spline rings with Fourier angles cannot close even one such moving hard cap exactly. The argument includes translation of its center. A sequence with increasing spatial complexity is a separate question.

The first-circle comparison is due to the [moving hard saddle argument](../../visible-flex-new-mechanism/results/R940-the-moving-hard-saddle-determines-the-second-form-on-the-free-side-of-its-first-circle-and-admits-a-new-spatial-transition.md) in the adjacent topic. There the whole quarter turn is used on a circular seam. The additional issues here are arbitrary subsequent exits, a short interval, two unrelated analytic structures on the sides of each seam and propagation over the entire surface. The registered radial waist of [R1495](R1495-two-enneper-caps-on-one-embedded-macroscopic-movie.md) is unnecessary.

## Recovering an actual plane coordinate on each known piece

Remove the independent poses once, absorbing a reference phase into $w$ so $\sigma_0=0$. Choose the reference normal on the disk giving
$$
 N=\frac{(-2\Re w,-2\Im w,1-|w|^2)}{1+|w|^2},
 \qquad w=-\frac{N_1+iN_2}{1+N_3}.
$$
Direct differentiation gives the common metric and second forms, with corresponding normal choices,
$$
          k^2(1+|w|^2)^2|dw|^2,\qquad
          II_t=2k\Re(e^{2i\sigma_t}dw^2).
$$

Use the reference analytic image sheet as local coordinates in the interior. Every other realization is analytic there, since a local isometry between regular analytic surfaces in exponential charts about corresponding points is its differential at the center. Thus the formula for $w$ from the normal gives $F_t=kP(e^{i\sigma_t}w)$ on the connected continuation where the denominator is positive, by analytic identity. The denominator cannot tend to zero even at a finite boundary point of this continuation. Otherwise $|w|\to\infty$ and $|F_0|\ge k(|w|^3/3-|w|)\to\infty$. Hence the formulas hold on the whole piece and up to its boundary. The coordinate is regular by the metric identity and need not be globally injective.

## Finding a test arc on every exit

On any whole smooth closed seam $u\mapsto w(u)$ the tangent is nonzero. It assumes every unoriented direction by extrema of linear projections. With $T$ the unit tangent,
$$
       II_t(T,T)=2k\Re\big(e^{2i\sigma_t}(dw(T))^2\big).
$$
The phases annulling this entry are given modulo $\pi/2$ by $\pi/4-\arg w_u$. This smooth map onto the phase circle has regular values in the given interval. Take a small open arc about a preimage of such a value, with nonzero derivative and values covered by the interval. At each point some time annuls the entry. For each fixed time the nonzero entries are dense on the arc. This works even on a nonseparating seam or a developed plane curve of turning number zero.

## Comparing independent geodesic extensions

Follow intrinsic unit geodesics transverse and orthogonal to the edge, with $s$ increasing from the known piece to the new one. On the known side continue the actual $P$ surfaces a little beyond zero using the analytic metric in the $w$ plane. On the new side use its true metric. Compare at the same $s$ and boundary parameter $u$. Each system is common to all phases on its side. Put
$$
 g=ds^2+H^2du^2,\quad E=\partial_s,\quad T=H^{-1}\partial_u,\qquad
 (l_t,m_t,n_t)=(II_t(E,E),II_t(E,T),II_t(T,T)).
$$
The traces of $H,H_s$ agree, the latter by geodesic curvature from the shared space curve and tangent plane. The traces of $m_t,n_t$ agree by tangential differentiation of the shared normal. The intrinsic Gaussian curvatures have one-sided smooth traces. On each side,
$$
 H_{ss}=-KH,\qquad (Hn_t)_s=(m_t)_u+H_s l_t,\qquad
 (H^2m_t)_s=H(l_t)_u,\qquad K=l_t n_t-m_t^2 .
$$
These Jacobi, Codazzi and Gauss equations allow arbitrary $u$ dependence of $H$. The jump $[K]=n_t[l_t]$ first vanishes on the arc by choosing a zero phase at every point. Density then gives $[l_t]=0$ for every time there.

Assume agreement of all transverse derivatives of $K$ and the second forms through order $j-1$ on the arc. Jacobi first gives agreement of $H$ through order $j+1$. Differentiating Codazzi $j-1$ times gives agreement of $m_t,n_t$ through order $j$, since lower traces may be differentiated along the arc. Gauss now leaves
$$
                  [\partial_s^j K]=n_t[\partial_s^j l_t].
$$
The same phase choice and density give the induction at order $j$.

For the analytic-seam version use arclength on the whole circle. All the one-sided jets are analytic in arclength because the curve, geodesics and sheets on each side are analytic. Each curvature difference above vanishes at infinitely many distinct points, since the phases modulo $\pi/2$ select disjoint nonempty zero sets of $n_t$. The curvature difference thus vanishes on the whole circle, and no $n_t$ vanishes identically, by the projection extrema. This supplies the same induction there.

Even with only smooth seams each individual normal geodesic lies on an analytically extendible image sheet. By analyticity along the ray, $l_t,m_t$ therefore agree on a short interval, as do the positions by
$$
   (F_t)_s=e,\qquad e_s=l_tN_t,\qquad f_s=m_tN_t,\qquad
        (N_t)_s=-l_t e-m_t f,
$$
where $e=dF_t(E),f=dF_t(T)$. The initial frames and positions agree. For any one time and the reference time there is an open strip of agreement by restricting to a smaller arc within regular analytic neighborhoods and a common short geodesic length for these two times. Uniformity in time is unnecessary. The reference normal recovers $w$ there, and the inside-piece argument applies separately for each time throughout the next piece.

The finite adjacency graph is connected. Thus every interior is minimal. The immersion is harmonic there and the conormal fluxes on the two sides of every seam cancel by the matching first jets. Integration against its own three coordinates on the closed surface gives zero Dirichlet energy, a contradiction.

## A full quarter turn permits vertices

Let the seam system instead be a finite embedded graph with smooth open edges and regular piecewise smooth faces. Take a spatial $C^2$ weld and assume for this extension that the phase is strictly monotone and continuous through a full quarter turn, with all one-sided spatial jets continuous in time in smooth material charts. On a particular outgoing edge there are two possibilities. If the direction map varies, use a regular subarc as before. If it is constant, all phases except a single residue class have nonvanishing $n_t$ there. At the exceptional phase, $n_t=0$ on the whole arc. The order-zero traces agree by the spatial weld. At higher orders the spatial density argument fails for that time. The geodesic coordinates for the comparison depend on the fixed one-sided metrics. At every induction order the exceptional phase first forces zero curvature difference, and all other times thus have equal transverse jets. Time continuity of the jets supplies the missing phase, including at an endpoint. The graph version follows by the same propagation through open edges and integration over faces. This extra time hypothesis is confined to the straight-edge step.

There is no estimate here of the residual under unrestricted refinement. Nonanalytic departures from the hard disk and infinite subdivisions remain outside the closed-seam proof.
