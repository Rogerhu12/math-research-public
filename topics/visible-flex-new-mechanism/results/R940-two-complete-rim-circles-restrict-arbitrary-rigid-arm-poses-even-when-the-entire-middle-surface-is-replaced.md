# Two complete material rims bound the motion of two freely posed rigid arms

Take the initial closed Hu sphere with a round middle of length \(L=.71\), radius \(a=.276\), and both capped arms from the [spatial bridge construction](R940-a-spatially-bending-round-bridge-carries-two-macroscopic-rigid-arms-and-its-full-circle-registration-has-a-quantitative-obstruction.md). Suppose another closed embedded section and this initial one are within relative squared-metric error \(10^{-6}\) of the same material metric and that the new section has reach at least \(D_0/10\). Allow the whole middle to be replaced. If each of the two marked arms is carried rigidly with its material registration, the final half-distance between the two central cap marks is less than **1.716**. Its initial value lies between .92081946903 and .92201947. The two marks by themselves therefore have optimal rigid displacement below \(.30D_0\) for either rigid sign. This leaves open motions detected by a larger set of marks or accompanied by actual deformation of the arms.

To set the scale from below, use two actual material points of the initial body. On one bend take its outer edge at bend angle 1. On the opposite end take the outer meridional point of the cap rounding at angle .6. Against the same positive and negative horizontal coordinate axes used in the preceding construction, the sum of their horizontal magnitudes and the difference of their other planar coordinates give a distance greater than 2.669243434529. The circular bend of radius .553 incurs at most .001 of positive excess arclength, and the cap of turning radius .2704 incurs at most .0002. The proof source bounds the two coordinate contributions separately with those signs. Thus \(R=.2669<D_0/10\) can be used even if the new surface only pays its own required reach. For the initial polar pair the same excess-arclength comparison puts its half-distance between the stated endpoints.

Fix the left arm by one spatial rigid motion. Let \(Q\in SO(3)\) and \(c\in\mathbb R^3\) be the relative orientation and rim-center displacement of the other. A continuous rigid-arm motion starting from the given placement has proper relative orientations. In each rim take \(p_j=a(0,\cos(j\pi/6),\sin(j\pi/6))\). For the shorter angular separation \(\delta\in[0,\pi]\) between a right and a left rim mark, let
\[
 d_-=\sqrt{L^2+4a^2\sin^2(\delta/2)},\qquad
 d_+=\sqrt{L^2+a^2\delta^2}.
\]
The first is the actual initial spatial chord and the second the length of an actual path on the initial cylinder. The common metric compares the true intrinsic distances at both times by the factor \(\eta=\sqrt{(1+\epsilon)/(1-\epsilon)}<1.000001000002\). The reach chord–arc inequality yields
\[
 l\le |c+v|,\ |c-v|\le h,\qquad
 v=Qp_i-p_j,\quad
 l=2R\sin\min\!\left(\frac\pi2,\frac{d_-}{2R\eta}\right),\quad
 h=\eta d_+ .
\]
The second chord is the actual one between the two antipodal rim marks on the same respective arms. In particular \(|c|\le\eta L\) follows by averaging squares for a pair with \(\delta=0\). The bounds hold however the new short paths traverse the middle or its complement.

Write \(\phi=1.56\), \(A=.553\sin\phi+1.1904\cos\phi\), \(B=.553(1-\cos\phi)+1.1904\sin\phi\). The terminal half-distance of the two central cap marks is at most \(\frac12|c+W|+.0012\), where \(W=A(Qe_x+e_x)+B(Qe_y-e_y)\). The interval calculation covers the standard three Euler angles of \(SO(3)\). At a box center \(Q_*\), the errors in \(v\) and \(W\) are at most \(a\Omega\) and \(\sqrt{A^2+B^2}\Omega\), with \(\Omega\) the sum of the three angular half-widths. This follows by composing the three rotations and using the Euclidean displacement bound for a single rotation. Center vectors are first enclosed with interval Taylor trigonometry. Each enclosure is verified to have width at most \(10^{-6}\) per component before rounding to its midpoint, and another \(10^{-6}\) in Euclidean norm is allowed.

With \(\tilde l,\tilde h\) the resulting enlarged limits at the center and \(v_*\) its certified representative, a candidate translation has to satisfy both inequalities
\[
  \tilde l^2-|v_*|^2+2|c\cdot v_*|
  \ \le |c|^2 \le\
  \tilde h^2-|v_*|^2-2|c\cdot v_*|.
\]
Enclose \(c\) in Cartesian boxes starting at \([-1,1]^3\). Each box bounds the central squared norm and the absolute dot products, allowing simultaneous use of all these constraints. An upper bound for \(|c+W_*|\) tests the desired half-distance directly. The dot, sum-of-square and comparison expressions involve fewer than 50 binary64 operations on magnitudes below 100. Each comparison is expanded by \(10^{-9}\), larger than the cumulative roundoff at these magnitudes. Translation subdivisions are dyadic. A translation box left unresolved under its local subdivision limit triggers subdivision of the angular box. Only a complete translation cover can certify that angular box. Across eight angular sectors, the proof visited **25,696 angular boxes and 3,677,489 translation boxes**. All sectors finished with zero unresolved boxes. A separate computation imposing the original half-turn symmetry on the pair of arms gives a half-distance less than 1.70.

The initial half-distance plus \(.30D_0\) exceeds 1.72159. Motion in the opposite direction cannot produce the required marked displacement either. The old polar chord exceeds \(\pi R\eta\), so the same reach inequality gives a new half-distance at least \(R\). For two ordered marks the infimum of the maximum displacement over rigid alignments equals the absolute difference of the half-distances, by aligning the midpoints and the two chord directions. Proper and improper alignments can both do this. The result thus concerns precisely this polar witness.

[Reproducible interval source](../scripts/r940_enclose_every_relative_pose_of_two_complete_bent_arms_from_twenty_four_material_rim_feet.js) · [All angular and translation counts](../computations/20261212-all-relative-rigid-postures-of-the-Hu-arms-from-their-material-rims.json).
