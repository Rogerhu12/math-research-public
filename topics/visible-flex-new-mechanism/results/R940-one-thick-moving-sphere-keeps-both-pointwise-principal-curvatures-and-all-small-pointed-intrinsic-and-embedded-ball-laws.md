# A thick sphere keeps its material principal curvatures and the laws of all small pointed balls

One continuous \(C^2\) motion simultaneously has the following properties.

- The same two principal curvatures, the same surface area density and the same full tensor \(\mathrm {II}-\mathrm I/r\) are preserved at each individual material label.
- For every \(0<d\le .0009\), the area-weighted law of the pointed embedded intrinsic \(d\)-ball with all its inherited surface distances is exactly constant. The center can also carry its original principal values and its angular coordinate.
- On that same body \(D_0<2.691122\), reach is at least .270259 at every time, both signed material displacements exceed \(.33562807D_0\), and unmarked displacement exceeds \(.18245055D_0\).

Here \(r=.276\) and \(\mathrm{II}\) uses the convex-positive orientation. The principal values are fixed at each label. The statement about a neighborhood is an equality of distributions over centers. A given center can see a torsion pulse pass through its own ball.

The [earlier helical sphere](R940-a-thick-macroscopic-sphere-preserves-each-material-principal-curvature-and-its-area-element-throughout-a-spatial-motion.md) changed the Dirichlet energy of the Gauss curvature by more than 133. In this new physical movie that energy, and the Dirichlet energies of every smooth function of Gauss curvature, are exactly constant. A second explicit angular registration on the new movie gives a full squared-metric error bound of .548783. Obtaining one ppm remains open.

## Two moving pulses on the same actual space curve

Use the radius, curvature ramps, straight end and rounded cap from the helical sphere. On the positive half the middle length is \(l=.355\) and its total turn .045. It is followed by a bend of length \(b=.553(1.515)+.001\), total turn 1.515, and a straight outgoing leg of length .92. Both elbows and the middle have the same fixed material curvature \(\kappa(s)\) used there. Let \(S(x)=10x^3-15x^4+6x^5\) on \([0,1]\), extended constantly by 0 and 1 at the two ends. The accumulated material twist on the half is
\[
 \chi_t(s)=.024S\!\left(\frac{s-c_1(t)}{.039}\right)
        +1.15S\!\left(\frac{s-l-c_2(t)}{.028}\right),
 \quad c_1=.245(1-t)+.053t,\quad
 c_2=(b-.013-.028)(1-t)+.013t .
\]
The true Frenet-type frame satisfies \(T'=\kappa n,\ n'=-\kappa T+\chi_t' b_N,\ b_N'=-\chi_t'n\). The centerline is the integral of \(T\) in unit arclength and the surface point is \(C+r(\cos\theta\,n+\sin\theta\,b_N)\). At each end join the original rigid cap in its true terminal frame. Reflect across the waist as in the previous construction. The pulse derivatives vanish near the waist and on all seams. On each plateau the overlap of nonzero center curvature and nonzero torsion produces a nonplanar open subset of the actual axis.

The full absolute turn is \(3.12<\pi\) at all times. With maximum center curvature \(1/.553\), the [normal-disk separation](R940-a-thick-macroscopic-sphere-preserves-each-material-principal-curvature-and-its-area-element-throughout-a-spatial-motion.md) gives disjoint disks of radius \(r+.270259\), including the straight extensions which contain the signed normal offsets of the caps. The meridional radius .2704 pays the two signed cap offsets. Writing \(J=1-r\kappa\cos\theta\), the two forms use the same formulas as before with \(d\theta+\chi_t' ds\). Thus both principal values, \(dA=rJ\,ds\,d\theta\) and \(\mathrm{II}-\mathrm I/r\) agree at every fixed label throughout the motion. The two caps move by rigid motions. Integrating the full angular formula for the Dirichlet energy gives a term weighted by \(\chi_t'^2\) whose \(s\)-weight depends only on the plateau curvature. Both pulses are translated inside their own constant-curvature plateau, so those integrals stay fixed as well.

## Exact law at a positive radius

The original material coordinate is longitudinally Lipschitz in the true surface metric, with \(|ds|\le |dX|/J_{\min}\) and \(J_{\min}=1-.276/.553\). Equivalently one can extend the signed center coordinate constantly onto each cap, preserving the same Lipschitz bound. A minimizing path between two points of a \(d\)-ball centered at \(p\) never travels farther than \(3d\) from \(p\). Thus it suffices to compare a full strip with longitudinal distance \(h=3(.0009)/J_{\min}<.005391\) from the center. The spokes from \(p\) to the ball points are covered by the same strip.

Each pulse is separated from the edges of its constant-curvature plateau by at least .012, which exceeds \(2h\). On each plateau consider the interval of centers within \(h\) of the support of that pulse. Translation onto the corresponding interval at any other time preserves \(\theta\), length in \(s\), and area \(rJ\,ds\,d\theta\). In the whole strip needed by such a center the curvature and twist coefficients of the two framed-curve equations agree after this translation. Uniqueness for the frame and position ODE identifies the two embedded strips by a single Euclidean rigid motion. This also identifies the restricted material directions. All minimizing paths in either of the two surfaces are contained in the compared strips, giving exactly the inherited distances.

Centers near the plateau edges, and centers in other nonconstant or cap parts, use their identical twist-free strips at the same material coordinate. For the remaining plateau centers the complete \(h\)-windows lie in a homogeneous twist-free part, and the total length of this remaining set is independent of the pulse position. Equal lengths can therefore be matched at the same \(\theta\). These comparisons give the same area pushforward law, including the intrinsic and Euclidean data together and any of the fixed curvature values at the indicated center.

## How the actual endpoint bounds are enclosed

The calculation uses a Bishop frame to avoid large derivative estimates on the short torsion pulses. In this frame the bending rotation is about a unit transverse axis whose direction angle is \(\chi_t(s)\). On each of 3,300 longitudinal cells freeze the angle at the mean of its two true endpoint values and use the exact integrated turn on the cell in Rodrigues' formula. Variation of constants for orthogonal flows bounds the frame error by \(\sum_i\Delta_i(\int\kappa)\,\Delta_i\chi/2\). Since \(\chi\) is increasing this is at most \(h_{\rm cell}(.024+1.15)/(2\cdot.553)<.0003840\). The position enclosure adds the frame error times remaining length and the left-tangent integration error, bounded per cell by \(h_{\rm cell}^2/(2\cdot.553)\). All central operations use outward arithmetic. The interval implementation also includes the straight leg, the cap axial advance and the initial enclosing ball about \((0,.93,0)\).

The resulting polar half-distances are between .93072056 and .93334135 initially and between 1.83655719 and 1.83933108 at the end. Their difference and the comparison of the terminal full chord with the true initial diameter give the stated two macroscopic quantities. A separate numerical reconstruction checked 336 translated small patches per time at four different times. The largest discrepancy in a matched neighborhood chord was below \(7\cdot10^{-10}\). The ODE and distance comparison give the equality of laws.

## A registration that removes the narrow shear

Replace the angle of the moving section by \(\vartheta+\chi_0(s)-\chi_t(s)\). This is a genuine global material diffeomorphism, identical on the caps and near the waist. It keeps the two pole marks. The angular one-form becomes the fixed \(d\vartheta+\chi_0' ds\). Only the axial coefficient \(J_t^2=[1-r\kappa\cos(\vartheta+\chi_0-\chi_t)]^2\) changes. A single positive material tensor takes the midpoint of the largest and smallest \(J_t^2\) over time for its axial coefficient and uses that common angular one-form. With \(u=r\kappa\) and angular range \(A\) the axial stretch ratio is bounded above by
\[
 \frac{\sqrt{1-u^2+u^2\sin^2(A/2)}+u\sin(A/2)}
      {\sqrt{1-u^2+u^2\sin^2(A/2)}-u\sin(A/2)} .
\]
This follows by maximizing the ratio of the two displaced cosines over the base angle. The corresponding squared-length midpoint error is less than .548783 on the elbows and .000848 on the central moving block. Other regions have zero error in this registration. The pointwise principal-curvature statement above uses the original material frame. Both registrations describe the same physical spheres and have the same two physical end witnesses.

[Reconstruction and outward proof](../scripts/r940_transport_two_torsion_profiles_inside_constant_curvature_parts_of_the_closed_spatial_Hu_tube.js) · [Two full endpoint enclosures and the matched neighborhoods](../computations/20261212-two-travelling-torsion-profiles-with-pointwise-curvatures-and-all-local-ball-laws.json).
