# R1502 — initial thickness and meridian turning exclude distinct rotational ends

## Statement and scope

Let F0 and F1 be embedded C² spheres of revolution, registered by the SAME proper-arclength meridian s and radius r(s)>0 between the two material poles. Their common metric is ds²+r(s)²dq²; constant alignments of the angular coordinate are allowed. Suppose F0 has actual diameter D0 and reach>=tau, with either D0<10tau, or D0=10tau and its principal-curvature supremum C0 satisfies C0*tau<1.

If their outward second fundamental forms have the same definiteness at every common material point where K>0, then the two images are congruent with the same radial registration. In particular they cannot be distinct endpoints of a strong spatial-C² continuous exact common-metric movie. Intermediate surfaces need not be rotational. NO bound on the final diameter is required.

This statement concerns a common meridian registration and strict initial geometric room. It does not exclude nonrotational endpoints, changing which material points are paired, or the simultaneous borderline D0=10tau,C0*tau=1.

## Turning and the finite bulb/neck count

Use independent rigid alignments, including reflections if needed, so the first material pole is below the second in each axial picture. For either right half-meridian write p=r', z'²=1-p², with p=+1 at the first pole and p=-1 at the last. On each open component of {z'!=0}, its sign sigma is constant. Call a component with p endpoints +1,-1 a bulb, and one with endpoints -1,+1 a neck. Components with equal endpoint p have zero net tangent turn.

Closing the half-meridian by the axis segment gives a simple positively oriented plane curve. The two corners contribute pi/2 each, so the half-meridian turns by pi. A bulb contributes sigma*pi; a neck contributes -sigma*pi. Each full-turn component has absolute turn pi and consumes at least pi/C length, so there are finitely many. The horizontal tangent set can include intervals and accumulation points. The tangent-angle derivative vanishes almost everywhere on that level set; bounded curvature makes the remaining angle integrals absolutely summable. Hence arbitrarily many zero-turn components do not alter the count.

The endpoint radial directions give number(bulbs)-number(necks)=1. Combining this with the signed turning sum gives
number(downward bulbs)=number(downward necks).

## Initial reach forbids every downward bulb

On the initial sphere the exterior meridional normal is z'e_r-r'e_z. At a downward vertical tangent it is -e_r. For every eta<tau its inward normal ball has center (r_v+eta)e_r+z_v e_z and radius eta. The bounded body contains that ball and its pi-rotated counterpart. Its diameter equals the boundary diameter, so letting eta increase to tau gives
D0>=2r_v+4tau,
or r_v<=D0/2-2tau.

Consider the first vertical tangent of a downward bulb. From its initial horizontal +e_r tangent to that point, radius increases by at least tau. This uses only the curvature bound, not monotonic turning: before the first vertical tangent r'>=0, the angle cannot leave +e_r faster than1/tau, and integrating cos(l/tau) on the first pi*tau/2 gives tau. Reversing arclength from the bulb's terminal -e_r tangent gives the same gain to its last vertical tangent. If C0*tau<1, both gains are at least1/C0>tau.

Thus BOTH horizontal endpoint radii of the bulb are strictly below2tau. Move backwards from the initial endpoint, or forwards from the terminal one. A first additional vertical tangent would require radius to decrease by at least tau, placing it at r<tau. Its parallel principal curvature has magnitude1/r>1/tau, contradicting reach>=tau. There are no vertical tangents outside this bulb.

Before the bulb the tangent stays in the right open half-circle, with zero net turn; after it the tangent stays in the left open half-circle, again with zero net turn. The downward bulb turns by -pi. The entire half-meridian would therefore turn by -pi, contradicting the preceding Jordan count. No downward bulb exists. The counting identity also removes every downward neck.

## Only the initial diameter is needed

Every bulb contains a point where r''<0, hence K=-r''/r>0. At such a point its signed parallel curvature determines sigma. Matching outward definiteness therefore forces the same sigma at the corresponding bulb of F1. Since every initial bulb points upwards, so does every final bulb. The final sphere's OWN turning count now excludes downward necks, regardless of its final diameter or reach.

Every other nonhorizontal component containing a K>0 point likewise has its sigma fixed by the outward shape-operator sign. A component containing no positive K has r''>=0, so p is nondecreasing. Since |p|<1 inside, it must be a neck from -1 to+1; both endpoints have already been shown to have only upward necks. Thus z' agrees on every open component and is zero on the common horizontal set. The heights differ only by an axial translation. The two registered surfaces are congruent.

For a proposed exact common-g movie, choose the exterior normal continuously along the embedded family. K at each fixed material point is constant. On K>0 the shape operator is definite and varies continuously, so its definiteness cannot change. This supplies the sign hypothesis even for nonrotational intermediate surfaces. Using exterior normals also makes the conclusion independent of ambient reflections used to align the ends.

## A different complete physical movie which pays geometry but fails the sign gate

The [whole proof/source/receipts](../scripts/r1502/rotational-turning-gate-and-complete-thick-axis-movie.json),13746 UTF8 bytes, Git8c269f100ef73fbb07fed9d93484d1ac303ac02c, defines a separate strong C² rotational movie with two genuine flat disks of radius3/40, an active proper-length.48 shoulder, and a.31 rounded transition to an open cylindrical waist. All functions, breakpoints, exact rational constants and real integrals are specified there. Its two endpoint meridian radii agree exactly.

The active tangent angle is (2t-1)*.7 sin²(pi*u/.48). The positive-K part of this active band changes the signed second fundamental form between the endpoints. R1428 and the theorem above exclude any exact common-g bridge between them, although the explicit varying-metric movie has its own complete geometric bounds.

Root independently executed ALL34000 directed74-bit boxes (1000 spatial panels,32 complete time cells and both endpoint runs) and reproduced:
- D0² upper42921761957746878032620 / 2^74 <1.53²;
- whole Q-support margin lower2818536913929059348217 / 2^74 >0 for Q=diag(1,1,3),tau=.155;
- analytic material witness lower6022906212251945505546 / 2^74 >.318.

The full principal-curvature bound is C<5.57, so C*tau<1. The support inequality is N.QX-tau*N.QN>0 on the whole surface and all times, including the disks. It stays positive on every |d|<=tau parallel immersion. Projection along the positive-definite Q-flow is a local diffeomorphism from each compact parallel sphere onto a sphere; the covering has one sheet. Each parallel is embedded. Increasing normal offset moves every intersection strictly outwards along its Q-flow orbit, so distinct offsets cannot meet. This proves the WHOLE bilateral normal tube, reach>=.155>.1D0.

The two disk centers' separation changes by at least2*.318, so their actual material displacement quotient is >.318>.2078D0, including ambient reflections. Their center separation is also an image invariant because they are the only maximal planar open disks; endpoint images are noncongruent. The entire active shoulder moves. This geometry is not a tiny marked relabeling.

The original41-time,2048-panel diagnostic completed with D0 approximately1.50282535, peak sampled curvature5.56822519 and minimum weighted support ratio.24019013. The midtime registered angular-metric defect is about.22208. These samples are distinct from the rigorous interval argument and do not pay common g. All original outcomes and the two executable full kernels are preserved. No Git pull occurred during either V8 computation. Subsequent construction must admit genuinely nonrotational end shapes or leave the stated registration/borderline class.
