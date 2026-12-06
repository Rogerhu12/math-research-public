# A lateral displacement of the lower roll detects the phase motion by the inertia of the enclosed solid

Consider a closed completion of the circular opening in the plane \(z=0\). The static outer surface and the moving surface share an actual planar annular collar. As a set the whole moving part at phase \(\tau\) is obtained by applying the rotation \(U_{-\tau}\) about the vertical axis to its phase-zero image. A genuine axisymmetric inner handle undergoing the conjugated hard pose has exactly that set motion. Its material labels still undergo the specified conjugation. We retain the original circular opening and do not add any distant supporting point.

## A static body with nonzero first moment

Let \(A\) be the convex roll of upper opening radius \(b\). Take a second convex roll of opening \(b-d\), lowered by \(L\), and translate it laterally by \(e>0\) in the positive \(x\)-direction. Form the support-function smoothing of the two radius-\(r_s\) cores and restore their common ball of radius \(r_s\), as in the [two-roll construction](R940-a-single-static-lower-support-extension-of-the-wide-shell-retains-the-whole-opening-and-forces-a-far-terminal-surface-point.md). Denote the closed convex body by \(S\). Write \(v=-n_z\) in the lower hemisphere and \(\phi\) for the horizontal bearing of the outward normal. The two core supports differ by
\[
 h_A-h_B=(d-e\cos\phi)\sqrt{1-v^2}-Lv .
\]
At \(b=3.90,\ d=.37,\ L=.30,\ e=.15,\ \delta=.065\), every upper normal stays on the original branch because \(\min(d-e,L)>\delta\). Every lower normal with \(v\ge .90\) stays on the translated roll, since \(.52\sqrt{.19}-.27<0\). The smoothing's positive curvature-radius term preserves the radius-\(r_s\) rolling bound. At both vertical normals the original flat faces are retained on their respective branches. Removing the interior of the top disk gives the intended static shell with its original circular planar collar.

Let \(J(x,y,z)=(-x,y,z)\). In directions \(n_x\ge0\) the first roll has equal reflected supports and the translated second roll has the larger support on the positive side. The smoothing is monotone in both inputs, so \(h_S(n)\ge h_S(Jn)\). If \(p\in S,\ p_x<0\), then \(Jp\in S\): for \(n_x\ge0\), \(n\cdot Jp=(Jn)\cdot p\le h_S(Jn)\le h_S(n)\), and for \(n_x<0\), \(n\cdot Jp\le n\cdot p\). Hence the unnormalized \(x\) first moment of every horizontal slab of \(S\) is nonnegative. In its true bottom slab, from the lowest disk to the circle with \(v=.90\), each horizontal slice is an actual disk centered at \(x=e\) of radius at least \(b-d\). This slab has height at least \(r_o(1-.90)>.10\), since the meridian radius of curvature of the lower roll is at least \(r_o=1.035\) and its axial height derivative in normal angle is that radius times \(\sin\gamma\). Consequently the full static first moment satisfies
\[
 m_{s,x}> .10 e\pi(b-d)^2>.587,\qquad m_{s,y}=0 .
\]
The other static meridian radii, the physical opening, and its two spatial derivatives are prescribed by the same upper roll.

## Detecting a change of the unmarked surface

Orient the static and moving parts by the outward orientation of the completed solid. Close each part, for integration, with the planar disk at the common opening with opposite orientations. The corresponding signed integrals give first moments \(m_s,m_m\), volume \(V\) of the complete body, and integrals of \(|X|^2\). They can equally be defined by integrating divergence primitives on the oriented pieces, so no independent embeddedness assumption about the artificial closing disks is necessary. Use the sign for which the static closing gives \(S\); reversing both signs gives the same absolute invariant test.

The volume \(V>0\) is constant. The uncentered second moment \(\int |X|^2\,dX\) is also constant because each block is either stationary or rigidly rotated about the common vertical axis. The first moment is \(m_s+U_{-\tau}m_m\). It follows that the difference of the scalar centroidal moments of inertia at phases \(0,\pi\) has absolute value
\[
 \frac{4|m_{s,x}m_{m,x}|}{V}.
\]
The integral of squared distance from the centroid is invariant under every rigid motion including reflections. A nonzero value proves a positive quotient Hausdorff distance of the two compact boundary surfaces: zero infimum would give an actual congruence by compactness of the orthogonal group and boundedness of a minimizing sequence of translations. Congruence of embedded boundaries carries their bounded components to one another. The same simultaneous phasing that supplied the marked half-chord can be used for this test.

There is a practical way to ensure a nonzero moving first moment without making an assumption about an unknown bridging collar. Suppose a completed bridge retains the true axisymmetric horizontal handle with a straight section of radius \(c\), axial coordinate \(x_*>0\) at the beginning of its nose, and ordinary nonnegative nose volume \(V_n\). Compare two **static design choices** before freezing the reference metric. Extend the straight section by \(h>0\), translate its existing cap axially by \(h\), and leave the flange, the bridge, and all their material data fixed. On the new section one can use a smooth monotone change of the longitudinal parameter, equal to the identity near one end and to translation near the other. The enclosed-volume change is \(\pi c^2 h\) and the \(x\) first moment changes by
\[
 \pi c^2h(x_*+h/2)+hV_n .
\]
The opposite choice of orientation changes only its sign. At least one of the two completions therefore has \(|m_{m,x}|\) at least half this amount. This uses the entire cap and a finite straight segment. Any change to the handle selects a new metric on that static design; all phases of the chosen design then use precisely that metric. If full embedding, tube, diameter and marked-motion budgets have previously been obtained with strict margins, sufficiently small choices of \(e,h>0\) preserve them by the usual strict tubular-neighborhood stability in the \(C^2\) topology. The explicit bound \(>.587\) concerns the displayed shift \(e=.15\); for a smaller positive \(e\), use the displayed linear expression. No global opposite-side ball estimate or common-metric bridge has yet been established for the shifted specimen.
