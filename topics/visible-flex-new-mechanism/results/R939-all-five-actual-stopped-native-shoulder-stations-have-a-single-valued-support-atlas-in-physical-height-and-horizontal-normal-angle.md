# A common directed atlas for all five lower shoulder stations

The fixed size-bounded initial spindle uses one native negative shoulder with five different stopping clocks. The base donor and the four released arms ask for live sections of that same two-parameter surface. A certificate for those live sections can be shared by the five clocks, including the exact denominators at normal angles 0 and π/2 used by the two physical mirror radii.

Let \(T=X_s,\ U=X_u,\ m=U\times T\), and \(b=(m_x^2+m_y^2)^{1/2}\). The unit horizontal normal and its positive unit tangent are \(n=(m_x,m_y)/b\) and \(e=(-n_y,n_x)\). Write \(\phi=\arg(m_x+im_y)\), \(p=-m_z/b\) and \(J=z_s\phi_u-z_u\phi_s\). For \(i=s,u\),
\[
 \phi_i=(m_xm_{y,i}-m_ym_{x,i})/b^2,\qquad
 p_i=-m_{z,i}/b+m_z(m_xm_{x,i}+m_ym_{y,i})/b^3 .
\]
Only the true Cartesian two-jet is required. The six physical support quantities at \((z,\phi)\) are
\[
 \left(
 X_h\cdot n,\quad p,\quad (p_s\phi_u-p_u\phi_s)/J,\quad
 X_h\cdot e,\quad (z_sp_u-z_up_s)/J,\quad
 e\cdot(z_sU_h-z_uT_h)/J\right).
\]
Every native radial-angular cell whose height can meet the station window is enclosed using its original tensor Bernstein coefficients. A directed upper bound on the height and two directed normal-ray tests select every possibly incident physical chamber. Each such chamber receives the hull of **all** intersecting source evaluations, including the two sides of a chart seam. The nonsingularity tests use the original material coordinates. The native shoulder starts with a degree-one lower height section. Its terminal native material circle lies wholly above the last required station. The strict bound \(z_s>0\) on the entire height preimage gives exactly one crossing on every material longitude. At any such height the normal angle is a circle map with derivative \(J/z_s>0\). Its degree is the degree of the lower section, hence every normal direction has exactly one actual preimage.

Run 47585707678, job 145880092694, enclosed the full real interval from \(479182992571017/9007199254740992\) to \(13561239135688407/72057594037927936\). These are the lower constant-height interface and the largest of the five physical stop heights. Across 163,840 relevant radial subcells and 1,794,096 physical chamber incidences it established
\[
 z_s>0.99562340,\qquad J>0.09995776,\qquad
 h+h_{\phi\phi}>0.36802116 .
\]
The terminal native circle has height above 0.49533910. Every one of the 276,480 target chambers has interval enclosures for all six support entries. Scientific time was 11.534475110 seconds. Artifact 15959923462 contains 4,032,824 bytes with SHA-256 `e438163a6e9b4b6c1de56611b1fbbdcb6fba746978c43060503baa4a134b850e`. [Verifier](../scripts/r939_enclose_the_live_supports_of_the_original_negative_shoulder_in_physical_height_and_normal_angle_for_all_five_actual_donor_clocks.py)

For applying the atlas, let \(H(z,\phi)\) denote its physical donor. For a nonzero two-vector \(v\), put \(\mathcal H(z,v)=|v|H(z,\arg v)\). Writing \(v^\perp=(-v_y,v_x)\), its gradient in \(v\) is \((H v+ H_\phi v^\perp)/|v|\). Its second differential in two vectors \(a,b\) is
\[
 \mathcal H_{vv}(a,b)=(H+H_{\phi\phi})\,\det(v,a)\det(v,b)/|v|^3 .
\]
The mixed gradient \(\nabla_v\mathcal H_z\) is obtained by replacing \(H,H_\phi\) by \(H_z,H_{z\phi}\). For each true clock \(Z(z)\), apply this homogeneous function to \(v=(A(z)\cos\phi/H(Z,0),B(z)\sin\phi/H(Z,\pi/2))\). Both denominators participate in both physical height derivatives. At fixed normal direction the second height derivative contains
\[
 \mathcal H_v\!\cdot v''+\mathcal H_{vv}(v',v')
 +2 Z'\nabla_v\mathcal H_z\!\cdot v'
 +|v|\big(H_{zz}(Z')^2+H_zZ''\big).
\]
The physical six-tuples of the live and frozen supports are then blended using their actual stop and fade functions. This is input for the signed focal and inner-offset checks on the resulting surface.

On the separate interval \(6722973508176269/18014398509481984\le z\le3/5\), all five donor clocks have finished their transitions. Run 47585426384, job 145879213183, included the four actual released angular controls, base and additive support, bounded Cartesian field, radial gauge, and ordered tests for each of the 186 nonzero focal coefficients. On 179 radial bands and 1,536 angular sectors the resulting support had \(h+h_{\phi\phi}>0.38875009\) throughout. None of these boxes met a compact focal correction. The two signed focal tests and inner-offset flow passed on 64,108 boxes; 210,836 remain open. Scientific time was 91.151194352 seconds. Artifact 15960585567 contains 26,598 bytes with SHA-256 `ffd3f6657580031641352481030a6f0d28d4a95e757b201792f11bedfab4eddf`. [Verifier](../scripts/r939_enclose_the_four_actual_stopped_shoulder_supports_and_all_four_normal_quadratic_corrections_on_the_lower_part_of_the_bounded_initial_spindle.py)
