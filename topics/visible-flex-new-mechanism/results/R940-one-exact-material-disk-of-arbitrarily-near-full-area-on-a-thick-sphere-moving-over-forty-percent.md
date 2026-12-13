# One exact material disk of arbitrarily near full area on a thick sphere moving over forty percent

**Proved.** For every $\eta>0$ a continuous motion of smooth embedded spheres has
$$
     D_0<9.906,\qquad \mathrm{reach}>1,\qquad
               \delta_{\rm mat}>.408 D_0,\qquad \delta_{\rm E}>0 .
$$
Both changes occur at the last pose. There is one smoothly bounded closed material disk of area greater than $(1-\eta)$ times the total area with **exactly one metric throughout the motion**. The complement is a single open disk. The entire sphere has a fixed material area form, fixed enclosed volume and fixed integrated mean curvature. Eight marks on the exact disk witness the material change. Every cross-end pair of those marks has intrinsic distance in any pose greater than its Euclidean distance in any other pose by more than $.20$.

There is a strong limitation. On an initial unit-height circular cylinder in the same sphere, the last motion must have
$$
       \int_{\mathrm{free}}\big(\|dF_1\|_{g_0}-1\big)\,dA_0 > 400 ,           \tag{1}
$$
where $g_0$ is the first induced metric, the norm is operator norm, and the integral is confined to the free part of that cylinder. This bound uses only the initial surface and the prescribed final exact disk, so the final free registration and free image may be arbitrary. The disk area statement therefore gives no uniform small error on the whole surface. It identifies a cost of connecting large rigid pieces by a long winding ribbon.

## 1. The meridional budget

Use axial coordinate $y$ and transverse radius $\rho$. Start with a rotational reference. In the upper half proceed from the pole toward the equator as follows.

* Start with the planar end at $y=4.48$, out to $\rho=1.85$. Round through a quarter turn of radius $1.01$ centered at $(\rho,y)=(1.85,3.47)$. Continue on $\rho=2.86$ down to $y=2.73$.
* Follow the concave quarter circle of radius $1.02$ centered at $(3.88,2.73)$ to $(3.88,1.71)$. Then follow the convex quarter circle of radius $1.01$ centered at $(3.88,.70)$ to $(4.89,.70)$.
* Descend vertically to the equator, then use the reflected lower half.

In particular one can use a **narrower end than middle** and carry all marks on a narrow end cylinder. This is a variation of the [flared shell](R940-a-flared-twisted-shell-passes-every-cross-end-chord-test-on-the-twelve-moving-marks.md) with concentric end coordinates and a longer return per unit change of radius.

Every parallel level at signed distance $|\lambda|\le 1.005$ obtained by adding $\lambda$ times the unit outward normal is embedded, and all are disjoint. On the arcs this changes the convex radii to $1.01+\lambda$ and the concave radius to $1.02-\lambda$. On the cylinders it increases $\rho$ by $\lambda$. Each resulting profile has strictly decreasing height except on the two end faces, with isolated horizontal tangencies allowed at the returns. At fixed interior height its radius strictly increases with $\lambda$. To see this write the oriented meridian tangent as $(\sin\beta,-\cos\beta)$ and the normal as $(\cos\beta,\sin\beta)$. Differentiation at fixed height gives derivative $1/\cos\beta\ge1$ away from the horizontal contacts. The radius is continuous through the contacts, which at that height occur only at isolated $\lambda$ because the contact heights are $\pm(1.71+\lambda)$. The planar disks lie at the heights $\pm(4.48+\lambda)$, where any level further outward has radius strictly above $1.85$. The normal segments of the closed $C^{1,1}$ surface are therefore injective in this range, giving reach at least $1.005$ by nearest projection.

Central symmetry gives the diameter as
$$
       2\big(1.01+\sqrt{3.88^2+.70^2}\big)<9.90528 .
$$
Indeed the maximum radius from the origin on the end cap is at most $1.01+\sqrt{1.85^2+3.47^2}$. On the concave quarter the largest norm occurs at an endpoint, by minimizing $3.88\cos u+2.73\sin u$ on $[0,\pi/2]$. The radial maximum on the convex return quarter is attained in the direction of its center.

Use four end labels at each of $y=\pm3.46$ separated by right angles. Rotate the upper group by $q$ and the lower group by $-q$, $0\le q\le\pi/2$. At the two extreme poses each group has zero transverse mean and isotropic transverse covariance. The two cross covariances between first and last transverse coordinates sum to zero because the two quarter turns are opposite. The mixed transverse and axial moments are also zero. Therefore after any orthogonal motion and translation the mean squared displacement is at least $2(2.86)^2$. Indeed the only nonzero centered cross moment is the axial entry and it is at most fully matched. The maximum change is at least $\sqrt2(2.86)>4.0446$.

The shortest surface path between any upper and lower labels has length at least
$$
               2\big(3.46+2.03(\pi/2-1)\big)>9.237 .
$$
This is the difference of meridian arclength coordinates, a $1$-Lipschitz function in the surface metric, including by continuity and radial distance near the poles. Every such spatial chord at every pose is at most $2\sqrt{3.46^2+2.86^2}<8.979$.

## 2. Smooth rigid ends with a genuine change of image

First make a fixed sufficiently small rotational smoothing. For instance near the surface convolve signed distance with a smooth radial mollifier and use its zero level. Here is the regularity argument. The normal coordinates established above give signed distance there with continuous gradient equal to the unit normal at the foot, by distance differentiation off the surface and the tangent plane estimate on it. At each level in this tube the bounding normal balls give two Taylor bounds as in Section 5 of the flared shell proof. More explicitly, at a point with signed distance $s$ take the centers at signed normal parameters $\pm1.005$ on that fiber. Signed distance is $1$-Lipschitz, so the functions given by $1.005$ minus distance to the positive center, and distance to the negative center minus $1.005$, bound it below and above with equality to first order. On chords of length at most $d$ the two quadratic errors have denominator at least $2(1.005-|s|-d)$. Integrating and using convergence of gradients gives the two normal ball inequalities with radius greater than $1.002$ on sufficiently short chords of the smoothed level. On longer chords use uniform convergence of points and normals. This gives the required strict tube. The new surfaces converge in $C^1$ under local graph identifications. They admit global identifications tending to the identity in $C^1$ by flowing on a smooth field transverse to the original surface. Indeed such a field is obtained by smoothing its continuous normal in the tube, and the small times to the new levels tend to zero in $C^1$ by implicit differentiation. Thus intrinsic lengths change by factors tending uniformly to one.

The central cylinder persists through $|y|\le .65$ with some fixed radius $R$ arbitrarily close to $4.89$, since on a slightly larger cylinder the original signed distance depends only on transverse radius. Likewise use the actual smoothed end radii for the two groups of marks, with $y$ unchanged, taking the smoothing scale very small compared with $.01$.

On each planar face add the same small nonnegative smooth outward bump about a point at transverse radius one, circularly symmetric in the plane about that point. Take both centers at the same angle initially. Rotate the two whole ends with their marks and bumps as prescribed above. This has a fixed material description separately on each end. The central cylinder as an image stays fixed for now. The solid volume and the integral of squared distance from the origin over the solid are constant. The transverse first moments of the two bumps add initially and cancel at the last pose, while the axial first moment is constant. Consequently the integral of squared distance from the **solid centroid** is different at the two poses. The boundary images are noncongruent since a congruence would carry the bounded component to the bounded component. This also gives a strictly positive minimum Hausdorff discrepancy after rigid motions, by compactness after bounding translations.

Below we will add some further fixed small perturbations in the central cylinder in opposite transverse pairs with equal signs. They have zero combined transverse first moment, so the same noncongruence proof applies. All these perturbations can be chosen arbitrarily small in $C^2$. The strict reach margin is stable under them. In detail the local two-point normal inequalities follow in small tangent graphs by Taylor's formula, since the maximal absolute normal curvature stays strictly below one. On larger separations use the uniform strict margin before perturbation and compactness. All stability statements apply uniformly over the compact parameter interval.

## 3. An exact developed ribbon

Fix $0<\epsilon<.01$, to be chosen small depending on $\eta$. Keep the regions $|y|\ge 1/2+\epsilon$ rigid with their respective end rotations. On $|y|\le1/2$ use a circular cylinder of radius
$$
             R_q= R\frac{2\pi N}{2\pi N+2q},
$$
where $N$ is a sufficiently large fixed positive integer chosen after $\epsilon$. With $n(\phi)=(\cos\phi,\sin\phi)$ the following chart has metric $dx^2+dy^2$ independent of $q$
$$
       X_q(x,y)=\big(R_q n(x/R_q-q),y\big).
$$
Use it on the single ribbon
$$
 |x-2\pi N R(y+1/2)|\le (1-\epsilon)\pi R,\qquad |y|\le1/2 .                 \tag{2}
$$
At each height its length is smaller than $2\pi R_q$ for $N$ large. Its middle line starts at angle $-q$ and finishes at angle $q$ modulo $2\pi$. In the lower frame at $x=0$ and in the upper frame at $x=2\pi N R$ the respective developed maps are simply
$$
          (u,y)\longmapsto (R_q n(u/R_q),y) ,
$$
where $u$ is displacement from the indicated $x$. In particular on any bounded local window the change in either frame is $O(1/N)$ in every fixed derivative. This identity makes it possible to attach the ends without changing the exact metric on the ribbon.

## 4. Closing both ends by small developable patches

In the upper gap $1/2\le y\le 1/2+\epsilon$ work in the upper end frame. The lower gap works in its own frame with the sign of $y$ reversed. We need a flat connector with one side on the radius $R_q$ cylinder and the other on the radius $R$ cylinder. Give a short diagonal in the Euclidean $(u,y)$ chart unit speed, with $du/ds=dy/ds=1/\sqrt2$. Take it from $u=0$ at $y=1/2$ to $u=\epsilon$ at $y=1/2+\epsilon$. Extend it a little past the ends. We prescribe the respective cylinder maps on neighborhoods of the ends.

Here are details of the small endpoint control used on this diagonal. In positively oriented Euclidean coordinates $(s,z)$ along and across the diagonal, integrate the orthonormal frame with
$$
      c'=T,\qquad T'=a N,\qquad D'=b N,\qquad
                     N'=-aT-bD ,
$$
starting on the radius $R_q$ cylinder. On a constant-radius cylinder $a$ is nonzero, with $|a|$ half the inverse radius. The two controls $a,b$ can match the final position and frame of the radius $R$ cylinder exactly. To prove this, first interpolate the two sets of coefficients, keeping their respective germs at the ends. At $R_q=R$, variations supported on any open subinterval in the middle span the six final pose coordinates. Indeed the instantaneous axes in the space frame are the lines through $c$ with directions $T,D$ up to signs. This follows by varying the frame equations on a short interval and moving the entire remaining arc by the resulting infinitesimal rigid motion, or differentiating the pose product. A linear functional on the rotation and translation parts annihilating all these axes would give
$$
                       A+B\times c=\lambda N
$$
for constant vectors $A,B$. Differentiating and taking the dot product with $T$ gives $\lambda a=0$. Hence $A+B\times c=0$ on an open arc not contained in a line, forcing $A=B=0$. Choose six smooth variations supported on the interval giving a basis and use the ordinary inverse function theorem. This gives changes $O(1/N)$ in every fixed spatial norm, for fixed $\epsilon$, depending smoothly on $R_q$. In particular $a$ stays nonzero. The matches at the ends hold on full short subarcs by the frame equations.

For a two-dimensional realization set $\nu=b/a$. In parameters $(s,t)$ give the material and world maps respectively by
$$
                 (s-t\nu(s),t),\qquad c(s)+t(D(s)-\nu(s)T(s)).
$$
Their derivatives in $s$ are $(1-t\nu',0)$ and $(1-t\nu')T$. The $t$ derivatives are $(-\nu,1)$ and $D-\nu T$. This proves exact isometry on a common thin neighborhood in the original Euclidean coordinates, since $1-t\nu'$ stays positive. On a cylinder the straight lines used here are its generators, so this recovers the prescribed cylinders near both ends. In the gap keep a narrow strip about the diagonal, including a short open part of each joining edge. Its width may be fixed after $\epsilon$, small enough to stay in the common domains. In the ribbon the edge near its own middle line has an open continuation on the cylinder. Only an arbitrarily small overlap is needed at each attachment for fixed $N$.

To obtain a full smooth surface interpolate the background radius between $R_q$ and $R$ with a cutoff in the interior of each gap. Insert the developable maps on the narrow strips in these collars. In the respective local $(u,y)$ coordinates simply interpolate their differences from the background cylinder charts with a smooth cutoff equal to one on the retained strips, supported inside the wider strips. Use background radius constant near the two joining edges, where the differences vanish. All changes from the unperturbed cylindrical surface are $O(1/N)$ in any fixed spatial norm for fixed $\epsilon$. These estimates are on the physical surface charts. They do not involve differentiating the rapidly varying boundary of (2). The changes are therefore embedded and retain the strict reach for large $N$.

## 5. Exact disk, three integrals and the global area form

Reserve three tiny patches in the upper gap away from the moving connectors. This can be done on a region of fixed size after choosing $\epsilon$, since the connectors lie near angles $[0,\pi/2]$. Use for example a small interval about $3\pi/4$, and also its opposite interval for the balancing copies. On the limiting cylinder introduce small normal graphs in opposite pairs so that the first three centers have principal curvature pairs
$$
        (1/R,0),\qquad (1/R+\mu,0),\qquad (1/R,\mu)
$$
in the convention of the outward normal derivative, with fixed small $\mu>0$. These are obtained by graph bumps of value and gradient zero with suitable diagonal Hessian at the centers. Keep all these bumps independent of $q$ in space and use the same perturbations on the nearby interpolated cylinders. The limiting perturbations have the first moment cancellation specified in Section 2.

The limiting shapes have common volume, area and integrated sum of principal curvatures since their only changes of image are rotations of two separate end pieces. Correct the three discrepancies at finite $N$ with three small normal graph amplitudes in the first three patches as in the [three-integral correction](R940-an-axial-strip-and-two-rigid-caps-on-one-C2-travelling-twist-with-fixed-volume-area-form-and-total-mean-curvature.md). Indeed the derivative columns for nonnegative profiles of integral one near the centers are arbitrarily close to $(1,k_1+k_2,2k_1k_2)$ for the corresponding pairs. Their limiting determinant in absolute value is $2\mu^2/R>0$. Choose fixed profiles of sufficiently small support. The corrections depend continuously on the pose and tend uniformly to zero in every fixed spatial norm, by finite-dimensional inversion on the compact family. This gives all three limiting values exactly. The physical surface changes from the limit tend to zero in $C^2$, hence the fixed positive discrepancy of the two limiting images persists for sufficiently large $N$.

The retained end disks are connected by the single strip consisting of the lower connector, (2) and the upper connector. The charts agree on open collars. This is an embedded disk after trimming its corners smoothly, and its full metric is unchanged on an open neighborhood in the material. Its complement is one disk. In trimming, keep all marks, and keep the middle line of (2), including each junction. The discarded area in trimming can be arbitrarily small for fixed $N$. Before trimming, the two gaps have total area $O(\epsilon)$ as measured at the first pose, and the omitted part of the central cylinder has area $2\pi R\epsilon$. The $O(\epsilon)$ bound is uniform as $\epsilon$ gets small by taking uniformly small graph perturbations and then $N$ sufficiently large. Thus the area target holds for suitable fixed choices.

A registration extending these charts to the rest of the sphere exists continuously in spatial smooth norms. For instance on a small pose interval identify nearby physical levels by normal graphs from the starting surface. The prescribed maps on a slightly larger disk, in that identification, are near the identity. Extend on the reference sphere by cutting off their small tangent displacements in exponential coordinates and concatenate on finitely many intervals. The resulting material area forms agree near the retained disk and have the same integral. Apply the [relative area registration](R940-a-single-material-area-form-and-total-curvature-through-a-twisting-sphere-with-a-whole-exact-strip.md) on the connected open complement. In detail the differences from the initial form have compact support there and zero integral, hence admit continuously chosen compactly supported primitives by the coordinate-square construction in that proof. The flow using the linear interpolation of the positive forms fixes a neighborhood of the exact disk. This gives one area form on the whole motion without changing images.

Finally choose the smoothing, the end and spare perturbations sufficiently small and $N$ sufficiently large in this order. In physical charts all the shapes are as near the original rotational reference in $C^1$ as desired, uniformly in pose, with the marks near their prescribed locations in the respective end frames. The meridian length and chord estimates, the marked lower bound and the diameter estimates in Section 1 have the margins required for the stated strict assertions. The argument for the full-area disk does not use a limit as a candidate motion. Each choice uses a fixed positive-width disk and a fixed finite winding number.

## 6. A cost paid by the complement

Use the initial cylinder $|y|\le1/2$ with radius $R$ and fix any of its generators at angle $\phi$. The middle line of the retained ribbon crosses this generator at successive heights spaced $1/N$. On the final cylinder the two endpoints of each such interval now have angular difference, modulo $2\pi$,
$$
                   2\pi R/R_{\pi/2}-2\pi=\pi/N .
$$
Their spatial chord is at least $2R_{\pi/2}\sin(\pi/(2N))>15/N$ for large $N$. This uses only retained endpoints. Any continuation must therefore have integrated stretch in the direction of the original generator at least $15/N$ on the interval. Subtracting its initial length charges more than $14/N$ to the free part, because the exact part has stretch one. The operator norm dominates this stretch. On pieces outside the tested intervals the operator norm minus one is bounded below by $-1$ even without an area constraint. There are at least $N-1$ complete intervals on each generator, with total unused length at most $1/N$. Integrating in $\phi$ with factor $R$ gives a lower bound
$$
                        2\pi R\left(14-\frac{15}{N}\right)>400 .
$$
This proves (1). In particular if a different registration or filling kept the same initial surface and prescribed final exact disk, relative metric error $e$ at the two poses would require $\sqrt{(1+e)/(1-e)}>15$ from even one interval. The winding connector cannot be turned into a uniform approximation by making its free disk thinner.
