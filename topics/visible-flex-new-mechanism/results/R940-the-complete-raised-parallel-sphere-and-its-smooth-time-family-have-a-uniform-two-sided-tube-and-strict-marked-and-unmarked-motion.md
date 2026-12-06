# A complete smooth family has the required rolling radius and both endpoint displacements

For the original Enneper hard disk of radius \(q=.865766\), the actual raised radial-floor core, reflected inner quarter and eccentric stationary cap, put
\[
 R=.4999,\qquad r=.4997,\qquad S=R+r=.9996 .
\]
For every phase from \(0\) to \(\pi/2\), let \(K_\tau\) be the complete joined core, and let \(\Sigma_\tau=\partial(K_\tau+\overline B_R)\). For both choices \(c=.05,.15\) of fixed stationary eccentricity, \(\Sigma_\tau\) is a closed embedded \(C^{1,1}\) sphere with ordinary two-sided reach at least \(r\), uniformly over the continuum of phases. The two hard caps and the intermediate true parallel surface and its two outward normal fans are all included. One common spatial convolution and a uniform smoothing of the material maps also give a genuinely smooth family with explicit losses as stated below. At \(c=.15\) the original parallel bodies satisfy
\[
 D_0<4.9963,\quad \delta_{\rm mat}\ge1.499101533512>.3D_0,\quad
 D_1>5.06461,\quad \delta_E>.034155,\quad r>.1D_0 .
\]
At \(c=.05\) the corresponding bounds are \(D_0<4.993657\), \(D_1>5.00801188\), \(\delta_E>.00717744\), with the same marked lower bound and \(r\). [Directional eccentricity and the actual diameter witnesses](R940-a-larger-directional-lower-lid-keeps-the-initial-diameter-budget-and-increases-the-certified-unmarked-endpoint-distance.md)

## Outward balls include the entire core

The upper core is a ball with its boundary divided into the upper graph, the raised radial lower graph, the vertical wall and their two dihedral joining edges. Its bottom joining disk is internal to the assembled solid. The lower core consists of the convex inward parallel stationary solid with an added rotational bulge; over the central disk it reaches the same joining height \(g\). For \(\rho>p_0=a-g-R\) the reflected lower graph lies below the original floor, and the raised upper floor lies above it. They share just the internal joining disk. Its boundary has the common vertical tangent and radial normal. Thus the joined core boundary is a topological sphere with two exterior dihedral circles.

The ordinary upper graph normals have an empty radius-\(S\) ball against both whole solids, using the exact opposite half-radius ball inequality and the connected-ball-section argument for the top graph. The upper floor and wall normals have the same property by the planar outer rolling circle and the monotone radial corridor. Both complete upper edge fans clear the lower core by the directed all-angle bounds for their horizontal radius and height. The inner-quarter, outer stationary rolls, side wall and stationary horizontal flats clear the whole joined core by the convex supports and the two-quarter distance inequalities. On each dihedral edge the ordinary face normals are the endpoints of the minor spherical arc of exposed normals. Their full test against the upper solid reduces to checking the four ordered edge/edge domains. [Upper graph and its complete solid](R940-all-opposite-half-radius-balls-on-the-complete-Enneper-hard-disk-are-separated-by-399-exact-simplex-coefficients.md) [Raised floor and curtain](R940-the-entire-raised-core-is-vertically-ordered-and-its-floor-and-curtain-have-global-exterior-ball-certificates.md) [Two upper fans against the lower solid](R940-all-exterior-normal-directions-of-the-raised-lower-fan-clear-the-entire-lower-core.md) [Lower stationary normals against the joined core](R940-all-lower-core-normal-balls-clear-the-whole-core-and-the-complete-initial-parallel-body-keeps-the-strict-diameter-budget.md)

The compact first-cut proof and the directed closures of these four ordered domains are in the [all-edge certificate](R940-four-ordered-pairs-of-edge-curves-test-all-remaining-outward-fan-balls-of-the-raised-upper-core.md). Therefore every possible unit outward proximal normal \(n\) of \(K_\tau\) at \(p\) satisfies
\[
 2S\,n\cdot(q-p)\ \le\ |q-p|^2,\qquad q\in K_\tau.                  \tag{1}
\]
For a nearest point on a smooth face, the outward normal is its ordinary normal. At either dihedral edge, the tangent cone is the intersection of the two inward tangential half-spaces. The necessary normal obtained from distance minimization is in their polar cone, exactly the arc already checked. No untested inward or tangential branch is needed to establish (1) for the solid.

All upper/upper distances, angles and cone maxima are invariant when the whole raised upper core rotates through the common spatial angle. All lower/lower tests concern one stationary body. For upper-to-lower directions the estimates use radius and height around the true \(z\)-axis and the rotational corridor bounding the lower core. For lower-to-upper directions the source bounds \(\rho_B\ge \ell+w+r\sin\gamma\) when applicable, the complete support half-space for the stationary convex body, and the same radial corridor bound the targets at every material azimuth. The joining disk and the reflected inner neck have an open rotational neighborhood on both sides since \(p_0<.1547<.55\), the projected upper domain contains the centered disk of radius .1547, and the new radial floor raise begins only at .55. Consequently (1) holds throughout the phase interval. Increasing \(c\) from .05 to .15 changes the stationary outer extent while preserving the support lower bound \(\ell\), all aperture and quarter data and these whole-circle inequalities.

## Unique nearest points to the solid and to its physical boundary

Fix any phase. Write \(d(x)=\operatorname{dist}(x,K)\) and \(K_R=K+\overline B_R\). Let \(0<s=d(x)<S\), let \(p\) be a nearest point, and put \(n=(x-p)/s\). For every \(q\in K\), (1) yields
\[
 |x-q|^2-s^2 \ \ge\ (1-s/S)|q-p|^2.
\]
Thus \(p\) is the unique foot. Conversely, for any tested unit outward \(n\), every \(p+s n\) with \(0<s<S\) has that same unique foot and exact distance \(s\). In particular \(\Sigma=\partial K_R=\{d=R\}\).

For completeness, if \(x=p+s n,\ y=q+t m\), \(s,t\le b<S\), adding the two inequalities (1) gives
\[
 (x-y)\cdot(p-q)\ \ge\ [1-(s+t)/(2S)]|p-q|^2.
\]
Hence projection to \(K\) is Lipschitz on every such collar. On \(0<a\le d\le b<S\) the distance is differentiable with the locally Lipschitz unit gradient \((x-p)/d\). Its regular level at \(R\) is \(C^{1,1}\).

Now if \(\operatorname{dist}(x,\Sigma)<\min(R,S-R)\), the Lipschitz inequality for \(d\) ensures \(0<d(x)<S\). Writing \(x=p+s n\), the point \(y=p+Rn\) is on \(\Sigma\) and realizes distance \(|s-R|\). Every competing nearest point would also realize equality in the unit Lipschitz inequality along its segment from \(x\). Differentiability at \(x\), with \(\nabla d(x)=n\), forces that segment to have the same direction and length, hence the same endpoint. This gives both signs of the ordinary tube and proves \(\operatorname{reach}(\Sigma)\ge\min(R,S-R)=r\).

The parameter space of unit outward core normals consists of the ordinary faces with one closed cylinder \(S^1\times[0,1]\) inserted in each of the two dihedral circles. The normal endpoints agree with the neighboring face normals, and all other native seams have a single matched normal. Inserting these tubes into a sphere preserves its topology. The continuous map \((p,n)\mapsto p+Rn\) is onto \(\Sigma\). Unique projection to \(K\) and \(R>0\) make it one-to-one; compactness makes it a homeomorphism.

The hard upper disk retains the actual phase clock \(u\mapsto u+\tau\) before its spatial rotation by \(-\tau\). The lower lid stays stationary. On the rotational joining neck the same angular clock cancels the upper spatial rotation. The endpoint calculations use the original material marks on the upper disk and true points on the closed endpoint images.

## Material charts and the smooth family

Choose a compatible differentiable structure on the sphere, retaining the native smooth material chart on the hard disk and ordinary angular coordinates on the circular neck. The upper rim is a regular circle. A two-sided material collar agreeing with the hard polar coordinates to first order can also be obtained directly: on the fan side express the native hard radial derivative at the rim as a positive transverse multiple of the outgoing fan derivative plus an angular tangent, and use these two smooth periodic coefficients as the transverse and angular first changes of variables on the fan. The common physical tangent plane and transverse regularity give a regular \(C^1\) joint parametrization. All other matched face/fan collars admit the same parametrization procedure. On the upper material surface take the rotation \(u\mapsto u+\tau\) on the complete hard disk and a small surrounding collar. Taper this angular reparametrization smoothly to the identity in the material collar by \(u\mapsto u+\chi(s)\tau\). In a disjoint neighborhood of the joining neck take its genuine circular angular rotation, again tapering away from that neighborhood. These maps are diffeomorphisms in the compatible material charts, depend continuously on the phase, and preserve both prescribed angular clocks. Then spatially rotate the whole upper image through \(-\tau\) and keep the lower part fixed. The material map is identically stationary on a full common neck neighborhood. This yields a compact \(C^1\)-continuous family on the same material sphere, with the prescribed hard trajectories and the previously established \(C^{1,1}\) embedded images.

For a second explicitly defined family, use the same positive spatial kernel of radius \(\epsilon=10^{-6}\) on each signed distance, and the fixed-domain smoothing and projection of the material parametrizations in the [uniform signed-distance theorem](R940-one-positive-convolution-of-the-signed-distance-preserves-the-whole-time-two-sided-normal-tube-and-the-marked-endpoint-margins.md). The just-completed four ordered domains supply its whole-reach premise. The signed distance near the required level equals \(\operatorname{dist}(x,K_\tau)-R\), which is uniformly continuous in phase because the cores are. For \(c=.15\) the resulting family on a fixed material sphere is \(C^\infty\) spatially, continuous in the \(C^2\) topology, and obeys
\[
 \operatorname{reach}(\widetilde\Sigma_\tau)\ge.499697
  > .1(4.996302),\qquad \widetilde D_0<4.996302,
\]
\[
 \widetilde\delta_{\rm mat}>1.4990975335>.3(4.996302),\qquad
 \widetilde\delta_E>.034153.
\]
All bounds apply to every material position and the full phase interval where indicated, including both normal signs. The proof gives a different smooth family from any particular finite five-seam spline repair.

The original parallel body has curvature jumps at the face-to-fan seams. The new smoothed family resolves spatial regularity and retains the geometric margins. There is still no common metric on the full moving body known to attain the one-ppm threshold or to refine at fixed metric, material domain and time range to machine precision. The original variable-height flat curtain and the first unmodified fan already failed necessary conditions for an exactly isometric phase. Thus this is a completion of the geometric conditions of the problem, not a solution of its isometry conditions.