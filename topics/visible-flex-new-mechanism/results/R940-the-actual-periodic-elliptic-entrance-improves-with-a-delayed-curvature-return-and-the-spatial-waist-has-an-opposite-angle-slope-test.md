# A delayed curvature return and an opposite-angle test on a separate spatial waist

The fifth complete rotating reference preserves the full original elliptic-waist metric entrance, the entire Euclidean polar component, and both angular-interval Codazzi tests. Its own closed rotating realization has directed diameter below $8.437194$, reach at least $.95$, and isotropic inner-offset support above $2.49515$. On the noncircular entrance the first positive-curvature focal threshold occurred later than for the fourth reference. Both computations still terminate inside the nonflat annulus.

## The complete reference and the noncircular development

The meridian length, first three radius controls, last six affine controls, the exact perimeter and the polar disk are the same as in the [fourth reference](R940-a-fourth-complete-rotating-reference-absorbs-the-full-elliptic-angular-flux-at-both-ends-of-its-nonflat-annulus.md). We constrained the fifth profile to have nonpositive Gaussian curvature through the free coordinate $\xi=.025$. The quintic Bernstein bounds include every subcell. The other thirteen tested requests, which prescribed a longer return, were infeasible in this finite convex program. The successful fit changed the radius by at most $.046707$ at the program's objective samples. After restoring its dependent endpoint values, exact rational Bernstein inequalities pass for all waist and polar intervals. The pole height of the closed rotating reference is enclosed in $[3.5692440,3.6472426]$.

The nonround calculation restores the same elliptic shoulder position and its actual frame. It evolves both angular Codazzi fields and the whole Darboux frame. At resolutions $128,256,512$, the stop $0.938\max|\kappa_i|=1.025$ occurred at $\xi=.07217967,.07168352,.06543986$. The corresponding fourth-reference values were approximately $.0316$. At 512 angles the worst components were $k=.0390675$, $m=.0049073$, $n=1.092728$ and $K=.0426661$. The maximum saved angular position residual at the stop was $3.85\times10^{-6}$. The finite continuation supplies an entrance diagnostic. There is no enclosure of the nonlinear solution across this positive-curvature region and no full nonround cap deduced from the stop.

* Native run $48275479176$, job $148203998402$, source revision `baedee7d9969c6f9b65c97fd93e047edb070fb88`, request `20576992ace54c24de5708718ed3670b9ef2a8dd`.
* Artifact $16269865602$, $679171$ bytes, SHA-256 `1213890681122f4b6b44febe8b9c9ecfcd17837ed8203191127d9c783cb39741`. The member `complete-new-reference-selected-with-its-true-periodic-entrance.npz` contains the selected profile. The artifact also contains both independent full angular frame histories.

## A local constraint on the alternative spatial waist

On the [centrally symmetric spatial geodesic](R940-a-spatial-closed-geodesic-with-a-central-half-period-can-sew-two-caps-and-preserve-the-quarter-material-motion.md), write $s$ for actual initial arclength and $v$ for the inward unit meridian. Choose the frame for which $k(s,0)=\kappa(s)>0$ and $m(s,0)=\tau(s)$. At the geodesic the meridional derivative of the warping radius vanishes. For a classical development with differentiable boundary traces, Codazzi therefore gives
$$
\partial_v k(s,0)=\partial_s\tau(s).
$$
The antipodal relation implies $\kappa(s+P/2)=\kappa(s)$ and $\tau(s+P/2)=-\tau(s)$. The smaller of the two inward derivatives is exactly $-|\partial_s\tau(s)|$. This conclusion uses actual arclength on the spatial waist. The derivative computed by the selection LP uses the underlying planar arclength and is a design quantity. The curvature, torsion and step limits are recomputed on the lifted curve by the forward calculation.

The new seven-mode waist with the initial derivative guard $.20$ reached meridian depth $1.755$ on the actual 256-angle evolution. Its circumference radius there was approximately $3.65428$, with derivative $.22546$. The common curvature interval imposed by the actual angular shape operators subsequently became empty. This is a numerical result for this particular development. Its world surface has not reached a pole. This separate waist has no cylindrical belt and has its own future global geometry and closure conditions.

* Native run $48275178992$, job $148202961175$, source `a2c5efc77fe1714cfef3da220ce98b0aa192096b`, request `3e64b06f284ecf33cf4456dcb760274cfc66dbb9`. Artifact $16269301396$, $973514$ bytes, SHA-256 `f0f29f5fa1b9b2734a2353eec8cb6c022506577de7cf44a4f2c7aa9d98271787`.

The live common-metric test remains on a whole noncircular surface. Changing the reference, retaining a positive-curvature entrance over more grid points, or matching its polar region leaves that test outstanding.
