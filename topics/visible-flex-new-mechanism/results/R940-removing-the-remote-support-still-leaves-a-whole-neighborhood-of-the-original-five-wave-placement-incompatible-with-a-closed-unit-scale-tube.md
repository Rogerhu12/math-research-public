# The centered shell and horizontal handle exclude both normal orientations of a neighborhood of the original middle placement

Remove the off-axis lower ball completely. Retain the centered deeper roll at \(b=3.90,\ d=.37,\ L=.30\), the full horizontal handle at axis height 3.04 and axial offset .32, and the reversed five-wave \(R_0=3.34,\ q=.01\ldots .16\) middle annulus. The upper roll includes its original full equator with radius at least \(3.90+1.035=4.935\). Thus any closed completion has \(D_0\ge9.87\) and needs rolling radius at least \(r=.987\).

For a closed embedded surface, opposite-side open rolling balls are disjoint. Its orientation on each connected component of these prescribed open pieces has a globally consistent sign. The static shell cannot have outward-pointing interior balls at its equator: the two opposite equatorial normals would give \(D_0\ge2(4.935+2r_*)\), where \(r_*=D_0/10\), incompatible with \(r_*<1.0117\) from the middle's focal radius. In fact the physical handle's interior ball at the axial tip \(x=3.87\) must point towards negative \(x\). Otherwise \(D_0\ge3.87+2r_*+4.935\), again incompatible with this same upper bound on \(r_*\). Following the true continuous meridian normal then puts the inner centers of its flange at axial coordinate \(.32-r\). This argument uses no off-axis support. [Closed-body rolling and focal comparison](R940-interior-rolling-balls-exclude-the-distant-lower-support-point-from-every-thick-closed-completion.md).

## One true material point tests both choices for the middle

Use \(q=.01,\ u=9\pi/5\) in the actual Weierstrass formula. Put \(t=(1-q)/(11+q)=33/367\). With material latitude speed \(R\), the horizontal position and horizontal unit normal are parallel to \(e=(\cos u,\sin u)\), and
\[
 X=(-A(1-t/11)e,-c_z),\qquad N=(-n_h e,-n_z),\qquad
 A=R/(1+t),\quad n_h=2\sqrt t/(1+t),\quad n_z=(1-t)/(1+t).
\]
Here \(R/R_0=[(1-q)^{-1}(11/(11+q))^{11}]^{1/12}\) and \(c_z=R\sqrt{(1-q)(11+q)}/30\). The elementary bounds
\[
 3.34<R<3.341,\quad 3.06<A<3.07,\quad
 .549<n_h<.552,\quad .834<n_z<.837,\quad .366<c_z<.369
\]
follow by integer powers or squaring positive endpoints. For the radius bound one may also integrate \(d\log R/dq=q/[(1-q)(11+q)]\) over \([0,.01]\). The saved horizontal flange has true rim radius \(2.13<a<2.175\).

* If the middle's exterior normal is \(-N\), its exterior center is \(V=X-rN\). Its horizontal magnitude is below 2.51 and its height is in \((.454,.461)\). The closest point of the complete inner flange center-circle has squared distance \((V_x+.667)^2+(\sqrt{V_y^2+(3.04-V_z)^2}-a)^2\). Using \(.80<\cos(9\pi/5)<.81\), \(.58<-\sin(9\pi/5)<.59\), the two absolute summands before squaring are less than 1.37 and .86 respectively. The center distance is less than **1.63**.
* If the exterior normal is \(+N\), its exterior center is \(V=X+rN\). Its horizontal magnitude lies in \((3.54,3.62)\) and its height in \((-1.20,-1.18)\). The equatorial inward centers of the shell have horizontal radius between \(4.935-r\) and \(5.016-r\) and heights in \([-1.116,-.954]\). These bounds compare the original roll of radius 1.035 with its regularized semicircle; its meridian discrepancy is below .081. The centered lower replacement leaves this equator unchanged. The distance to that actual circle is less than **.57**.

For any physical rotation \(Q\) and translation \(d_0\), these witness-center distances increase by at most \(|d_0|+4.35\|Q-I\|_{\rm op}\); both unplaced centers have norm below 4.35. Hence the **whole pose neighborhood**
\[
 |d_0|+4.35\|Q-I\|_{\rm op}<.33
\]
is excluded for either orientation, since \(1.63+.33<2r=1.974\). The Cayley pose used in the earlier directed three-piece certificate is inside this neighborhood. Its three Cayley parameters satisfy \(|a_1|,|a_2|<.001,\ |a_3|<.020\), so \(\|Q-I\|_{\rm op}<.041\), and \(|d_0|<.003\). The exclusion concerns this real geometry and its indicated pose neighborhood. A different radius, harmonic, flange, or sufficiently distant rigid placement changes the test.

## Actual hard-geometry changes

Run **47609049356**, job **145954254525**, used the complete paid middle and centered shell fields from 47604353583. It tested twenty actual horizontal hardware configurations at both middle orientations. Moving the flange by \(\Delta x\) shortened or lengthened the straight cylinder by \(-\Delta x\), preserving the axial position of the far tip. A quintic monotone change of the longitudinal coordinate on the straight portion fixed both end derivatives. The other parameter independently changed the axis height. The comparison included the true inner-ball convex-hull diameter lower bounds and six opposed sphere-center gaps per design.

At the original pose the held minimum opposed-center gaps were **−.36863956555** and **−1.82909870310**. The original hard marked half-chord was 3.18896779 at this read. At \(H=3.32\), offset .48 and cylinder change −.16, the better orientation improved the held minimum to −.10569975. Its necessary initial interior-hull diameter already exceeded 10.13313905. These finite results support changing the actual middle rather than trusting its earlier eight surface-to-center tests. The first exclusion above is a separate analytic statement.

Source **994e701ac150441a456ea722bd734b4168d0d46d** / **6729746e4a3d66d8508c5955d2318f287bf84523**, trigger **7f038dd00e7c335410eee7eb74c217b0c071f44e**. Artifact **15970028923**, 2,897,844 bytes, SHA-256 **92da11c1a0bae72c98977f08f02b857540e3858471291cc8002af622ebb7c546**, contains the four complete independently checked source fields and all forty preliminary records. [Earlier all-eight directed open-piece certificate](R940-deepening-and-narrowing-the-lower-roll-gives-the-first-three-piece-placements-with-positive-sampled-gaps-in-all-eight-orders.md).

## A simultaneous change of the real shell, flange, and order of the middle piece

A further calculation varied the outer opening, handle height, true axial flange offset with compensating straight length, minimal radius, angular order, and spatial pose. The sixty-one saved hard configurations used openings 3.45, 3.60, 3.72, 3.82 and 3.90. Nine minimal inputs had orders 3, 4, 5 or 6. The material functions were evaluated from the corresponding Weierstrass expressions. Both normal orientations were tested. The finite search included opposite-side spheres, the eight surface-to-center conditions and initial diameter lower bounds from interior spheres. Each retained placement was independently checked on a new material grid.

Among 26 retained placements the largest held minimum gap was **−.1378802844** at opening 3.72, axis height 3.30, flange offset .62, middle order 6, waist 3.36 and outer cut .10. Its hard marked half-chord was 3.082584, and its necessary initial interior-ball hull diameter was at least 9.978001. Every retained placement failed. The rigid searches sampled a bounded range of tilts; this numerical result rules out the tested poses only. The order-two surface with a strong natural tilt and a general rotation is a separate physical input.

Run **47609540558**, job **145955807946**, trigger **31d2b2d9ad48b7fa9cd4e6e33b5b28c77599cb12**. Source **b31024807d8e33ff880fb18a85250611adf10a1b**. Artifact **15970668310**, 8,782,936 bytes, SHA-256 **2753067dea2fde66a5b3e760910ae1b947cbfd019002b06a6d3a680e0f8ec8a5**, contains all sixty-one hard windows and the independently checked physical fields.

## A fully tilted order-two input with an independently proved normal strip

Run **47610097474**, job **145957566944**, restored the preceding sixty-one physical hardware windows and their true curves. It tested 112 new combinations using the tilted reversed order-two minimal patch, both orientations, and proper rotations sampled over all of SO(3). The spatial offsets also varied in all three directions. The objective included the necessary diameter of the hull of mandatory inside balls as well as opposite-center and surface-to-center distances. The order-two patch at waist radius 2 and cuts .01 to .20 has its own [radius-1.1 normal strip](R940-near-pair-normal-ball-certificates-on-one-sided-radial-minimal-annuli-only-use-curvature-up-to-the-actual-outer-cut.md).

All 22 held placements still failed. The best held minimum was **−.3013715604** with opening 3.45, axis height 3.30, flange offset .62, minimal waist 2, cut .10, and radius .9892822719. The saved pose was tilted by a full spatial rotation, with translation approximately (−1.82801,−1.40351,3.15974). The initial mandatory hull diameter was at least 10.192502, while the hard marked half-chord at that read was 3.006957. Neither this finite list nor its rejected intermediate placements excludes all rotations or changed hardware. The calculation is closed; its sampled poses are not reused as feasible bridge inputs.

Source **8c7c727aaa112d02bb8ee0ce360aff76cdbabbe3**, blob **dbeead5c885029fcbffcd75a3049f71c63a4bf1e**, trigger **1e63db1396ba490c1f63d46486f47549bf141653**. Artifact **15970264445**, 12,918,505 bytes, SHA-256 **edda7c34fd5dca659f0e8e00c89bc3d040df3a57307d4ded6c517d7f8904c6a2**, contains the held physical fields, original source arrays, all tested signed-center values, and the separate hard-window table.
