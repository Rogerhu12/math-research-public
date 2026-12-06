# Seven radial metrics develop through a positive-curvature outlet

Each disk below has an analytic immersion of a complete polar disk through its first transverse change from negative to positive Gauss curvature. Its mean curvature depends on longitude. The metric is exact on the entire disk at every phase. Three of the seven disks below have an additional global injectivity proof. In the physical scaling selected for the fifth disk, both positive cuts have a certified open normal strip of radius greater than one and a strictly star-shaped inward-parallel rim. This is a piece of a prospective closed surface. The annulus joining it to the stationary lid still needs a common metric.

## The complete polar development

Write \(g=ds^2+P^2du^2\) in the orthonormal frame \(e_s,e_u=P^{-1}\partial_u\), with \(P(0)=0,\ P'(0)=c(0)=1\). For constants \(d,C>0\), set
\[
 w=(1-dP^2)^{-1/2},\quad (\log c)'=2(w-P')/P,\qquad P''=P(c^2-C^2w^4).
\]
Give the second form, in this frame, the coefficients
\[
 n=Cw^3-wc\cos2u,\qquad m=c\sin2u,\qquad k=Cw+(c/w)\cos2u.
\]
The determinant is \(C^2w^4-c^2=-P''/P=K\). The two Codazzi equations \(m_s=n_u/P-2P'm/P\), \(k_s=m_u/P+(P'/P)(n-k)\) follow by substitution and \(w'/w=(P'/P)(w^2-1)\). The mean is \([C(w^3+w)+c(1/w-w)\cos2u]/2\).

At the origin let \(t=P^2,\ Z=(P')^2=1+tv\), \(A=\sqrt{(1-dt)(1+tv)}\). The regular equations are
\[
 v(t)=\int_0^1 \{c(tz)^2-C^2/(1-dtz)^2\}\,dz,\qquad
 (\log c)_t=(d-v+dvt)/(A(1+A)).
\]
Substitution of the integral in the scalar ODE and Picard iteration on a sufficiently small complex disk about \(0\) give an analytic solution. Indeed the averaging operator is uniformly Lipschitz on values of \(c\) near one. The remaining square roots are analytic near one, and the integration for \(c\) supplies a factor of the disk radius. The resulting \(P\) is odd in \(s\), with cubic coefficient \((1-C^2)/6\). The quadratic coefficient of \(c\) is \((d-1+C^2)/2\). Passing from the polar orthoframe to its regular rotation at the origin removes the polar singularity of \(II\). The second harmonic in the trace and the rotated isotropic contribution carry factors \(w-1/w\) and \(w^3-w\), both \(O(P^2)\). The fourth harmonic carries the factor \(w+1/w-2=O(P^4)\). These are analytic even functions of \(P\) with the indicated orders. The metric is likewise smooth in Cartesian coordinates \(P(\cos u,\sin u)\). Thus the fundamental theorem of surfaces gives the single-valued analytic immersion on the simply connected disk. Alternatively integrate \(F_s=Ee_1,\ E_s=E[(m,-n,0)]_\times\), where the columns of \(E\) are the physical frame. The compatible angular equations are \(F_u=PEe_2,\ E_u=E[(Pk,-Pm,P')]_\times\). Normalize the polar frame at the pole by rotation about its upward normal through \(u\).

For every \(\tau\), \(R_z(-\tau)F(s,u+\tau)\) has this same \(g\). The two axial planes are mirror planes. The meridian inclinations satisfy \(\alpha_x'=Cw^3-wc,\ \alpha_y'=Cw^3+wc\), starting from zero. Their horizontal and vertical derivatives are respectively \((\cos\alpha_i,\sin\alpha_i)\). Quarter phase swaps the two actual marked antipodal chords of lengths \(2\rho_x,2\rho_y\), so every Euclidean rigid registration costs at least \(|\rho_x-\rho_y|\) in marked sup distance. For fixed \(s\), the maximum absolute principal curvature is \(\max(Cw^3+wc,Cw+c/w)\): the determinant is constant and the absolute trace attains its maximum at an axial longitude.

## Directed radial bounds

In each row the first and only zero of \(K\) on the indicated disk is enclosed. The radial interval solver tests a strictly positive derivative in each cell that contains a possible zero, the negative initial sign, and positivity beyond the crossing. On that circle \(c=Cw^2\), \(k=2Cw\cos^2u\). At either angular zero of \(k\), \(m=0\) and \(n=2Cw^3>0\), so the crossing has a genuine rank-one shape operator. The two axis meridians above are enclosed over the entire radial integration. \(B\) bounds the absolute principal curvature over the disk, \(DZ\) bounds the outlet meridian height difference below, and the last column is the material half-chord bound. The digits below have been rounded outwards.

| code | outer \(s\) | first zero \(s\) | outlet \(K>\) | \(B<\) | \(DZ>\) | rigid marked drift \(>\) |
|---|---:|---:|---:|---:|---:|---:|
| d080-c035 | 0.858 | 0.84986–0.84996 | 0.12076 | 4.48190 | 0.70041 | 0.19115 |
| d110-c035 | 0.754 | 0.75026–0.75037 | 0.07682 | 5.00471 | 0.56433 | 0.13856 |
| d055-c035 | 0.986 | 0.97683–0.97703 | 0.08212 | 3.73167 | 0.87626 | 0.26506 |
| d080-c040 | 0.842 | 0.82918–0.82939 | 0.15432 | 4.20928 | 0.66960 | 0.20172 |
| d025-c040 | 1.25 | 1.23187–1.23198 | 0.04777 | 2.41567 | 1.23607 | 0.49938 |
| d150-c035 | 0.666 | 0.66108–0.66119 | 0.14891 | 5.76082 | 0.45664 | 0.10201 |
| d055-c045 | 0.954 | 0.92495–0.92517 | 0.19491 | 3.51451 | 0.80640 | 0.29848 |

Two complete disks, d110-c035 and d150-c035, have injective horizontal projections. The physical moving frame at \(s,u\) lies within rotation angle \(\int_0^s\sqrt{m^2+n^2}\,ds\le\alpha_y(s)\) of its pole frame. The directed maxima of \(\alpha_y\) are below \(1.445\) and \(1.338\), respectively. In conformal polar coordinates \(d\log\xi=ds/P\), the derivative in a fixed material unit direction equals a positive scale times that direction rotated by the same moving frame relative to its pole frame. Integrating its strictly positive component in that direction along any material straight chord proves injectivity.

## Two embedded positive cuts of d025-c040

The third proven embedded disk is d025-c040. Retain its cuts at \(s=1.2402592404322312\) and \(s=1.25\). The exact decimals used by the spatial enclosure and scale factors are listed in the cap kernel. In the following bounds \(\rho=.3995,\ B=2.415662\) refer to the unscaled domain. At both cuts, \(P'>0,\ \sup1/P'<1.001,\ B\rho<1\). In the circumferential Cartesian material coordinates, a straight chord of length below \(1.4\) gives a surface path of length at most \(1.4014\). A minimizing intrinsic geodesic between the same points remains inside the cap. To see this, extend \(P\) monotonically and smoothly to a complete polar plane. Along a geodesic with positive radius \(s''=PP'(u')^2\), so a strict maximum above both ends is impossible. A constant-radius interval of positive speed is impossible there as well.

For a unit-speed minimizing curve \(X\) on the actual surface, \(|X''|\le B\). At either normal ball center \(a=X(0)\pm\rho N(0)\), put \(f=(|X-a|^2-\rho^2)/2\). Then
\[
 f''+B^2f\ \ge\ (1-B^2\rho^2)/2+(B|X-a|-1)^2/2.
\]
Zero initial value and slope and the positive sine kernel yield strict clearance for \(0<\ell\le\pi/B\). For \(\pi/B\le\ell\le1.4014\), integrating tangent components along the midpoint tangent gives \(|X(\ell)-X(0)|\ge2\sin(B\ell/2)/B>2\rho\). The last inequality follows from \(1.4014<(\pi+2\arccos(B\rho))/B\). For larger material separations the directed integer-net calculation bounds the actual chord below by .95239 and .94900, respectively, both above \(2\rho\). These arguments also give distinct images of distinct points. The strict two ordered point-to-ball inequalities imply uniqueness in the open normal strip by comparing squared distances to the two putative feet. They do not require a closed cap boundary.

For a material chord of actual length \(b<2\rho\) at any phase, the preceding proof gives \(\ell<\pi/B\). Its midpoint bound at \(B\) excludes \(\ell\ge\pi\rho\), because \(2\sin(B\pi\rho/2)/B>2\rho\). Applying the same tangent bound now with \(1/\rho\) gives \(\ell\le2\rho\arcsin(b/(2\rho))\). The common intrinsic metric controls all other phase chords between the same two material labels. Thus the closed-body short-chord necessary inequality is rigorous for every pair of points of these disks.

The physical placement is \(Y=\lambda\,\mathrm{diag}(1,1,-1)F+H e_z\), with normal \(N_Y=-\mathrm{diag}(1,1,-1)N\). For the smaller cut \(\lambda=2.5151701053012676\), for the larger \(\lambda=2.5198036025709607\), so \(\lambda\rho>1\) at both. At each cut, the horizontal projection \(C_h\) of \(C=Y-RN_Y\), for \(R=1\) and \(1.001\), satisfies
\[
 \det(C_h,\partial_u C_h)>1.5879,\quad
 C_h\cdot(\cos u,\sin u)>.7017,\quad |\partial_u C_h|>1.5133 .
\]
The second inequality ensures a winding of precisely one and the determinant gives a strictly increasing polar angle, hence an embedded strictly star-shaped projected rim. The original surface has an overhang; the conclusion concerns the actual boundary curve. The six ordered cross-tests against the separate stationary lid, its hard diameter, and its marked amplitude have separate certifications by the cap branch. Normal balls of opposite signs centered at distinct points on the upper piece require one additional comparison.

## Reproduction

- [Development, complete six-jets and angular derivatives](../scripts/r940_develop_a_radial_metric_disk_and_its_nonconstant_mean_curvature_second_harmonic_through_a_regular_positive_gaussian_curvature_circle.py) at 69cf34705cd2f3399f7b660b707c171267a4a16e; [seven inputs](../computations/r940-seven-new-finite-radial-metric-disks-through-their-first-positive-ring.json) at 0005d0f98921a0a88f944182faa74e6332c6f5b8. Run 47655265447, job 146100147063, artifact 15989847976, SHA-256 e63e4bd0b00362f8cd0e231a720e884543a6f0773030a4fd1f7eac87195fd8d6.
- [Directed radial and meridian solver](../scripts/r940_enclose_the_first_positive_curvature_exit_and_both_actual_principal_meridians_of_the_seven_variable_mean_disks.py) at 3bd5c4a12091b83892ea017dc84a0cf98e3d4e30. Run 47655433487, job 146100648260, artifact 15990450244, SHA-256 f090fccc9598412ae6279aa96528fa482682e30120eba62897bb32e21890ace1.
- [Whole-disk ordinary balls, change of phase and projected rims](../scripts/r940_certify_all_ordinary_self_balls_material_phase_chords_and_both_true_star_shaped_core_rims_on_the_selected_positive_exit_disk.py) at 1cc45d521427789af871bd9c0554bf66c3643408. Run 47656738777, job 146104806475, artifact 15990602575, SHA-256 e4d5cd3e2efad3f8db2b530237a674f920e8647bc9db81d963948fb57fffabb6. The two exact integer comparisons accepted 379969239 and 406067751 directed cell pairs. Spatial radial frames reuse the [cap branch enclosure](../scripts/r940_certify_the_entire_two_physical_positive_rim_disks_against_their_static_lids_from_an_enclosed_radial_rotation_transport.py).
