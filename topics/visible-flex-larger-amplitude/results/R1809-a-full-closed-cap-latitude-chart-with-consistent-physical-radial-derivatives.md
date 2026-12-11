# R1809 A full closed-cap latitude chart with consistent physical radial derivatives

The physical input consists of the exact R1777 four-turn belt, the two radius-6/5 negative-curvature disks of R1799, and the low registered placement of R1805 and R1811. The disk parameters are kappa=1/36 and a(t)=1/8+(2/9-1/8)t, with b(t)=-kappa/a(t). The upper disk has the fixed world axes and the lower disk is its quarter-turn reflection. Both real annuli, both full disks and the entire belt are included in the geometric checks.

This note records the complete paid native return #98. Its material radial derivative passes an independent position-difference check. Its zero control already violates the geometric conditions, and both optimization stages remain far from a solution. No accepted embedded family, common metric or reach certificate is claimed.

## 1. A closed latitude and its actual derivatives

Let V(y,q) be a periodic vector field. Choose its geometric median c(y), using the normalized circular average, so that

\[
 T=\frac{V-c}{|V-c|},\qquad \langle T\rangle=0.
\]

Assume |V-c| is bounded below and the symmetric matrix

\[
 A=\frac{I-T\otimes T}{|V-c|},\qquad M=\langle A\rangle
\]

is positive definite. The implicit function theorem gives the derivatives of the same median used in the positions. In particular,

\[
 c_y=M^{-1}\langle A V_y\rangle,\qquad
 T_y=A(V_y-c_y).
\]

Writing r=|V-c| and z=V_y-c_y gives

\[
 r_y=T\cdot z,\qquad
 A_y=-\frac{T_y\otimes T+T\otimes T_y}{r}
       -A\frac{r_y}{r},
\]
\[
 c_{yy}=M^{-1}\langle A V_{yy}+A_y z\rangle,\qquad
 T_{yy}=A(V_{yy}-c_{yy})+A_yz.
\]

Let Q be the periodic primitive of T with zero average. Let H(y)>0, R(y) in SO(3), and C(y) be actual position data. Set

\[
 P=H Q,\qquad X=R P+C,\qquad
 [\omega]_\times=R^\mathsf T R_y.
\]

All three physical metric entries are obtained from

\[
 X_q=RH T,\qquad
 X_y=R(P_y+\omega\times P)+C_y.
\]

The actual second derivatives are

\[
\begin{split}
 X_{yy}&=R\bigl(P_{yy}+2\omega\times P_y+
       \omega_y\times P+\omega\times(\omega\times P)\bigr)+C_{yy},\\
 X_{yq}&=R\bigl(H_yT+HT_y+\omega\times HT\bigr),\\
 X_{qq}&=RH T_q .
\end{split}
\]

Thus the curvature and the three Gram entries belong to one reconstructed surface. Direct rotations R=exp([Omega]_cross) are differentiated through the right Jacobian of SO(3). Both position and velocity use this same rotation.

The finite implementation subtracts the residual average of T before taking its Fourier primitive. Its Fourier derivative is the same zero-average trigonometric field. The median residual in the completed words is below 1.5e-16.

## 2. Complete finite input and the changed zero surface

The radial coordinate has length L=5.2. The code starts from the zero-control world-slope shoulder in Global's R1823 source, which retains the true two-ended jets. Its full source inputs are embedded in the native launcher.

The implementation samples and reparametrizes each latitude by arclength, fits one fixed quintic radial spline, reconstructs a median-normalized tangent latitude, and adds direct position and rotation fields. At the two ports it uses a fifth-degree smooth gate against the actual physical shoulder. The resulting finite chart has the exact hard position and first two radial jets at both ports.

The conversion to the spline and normalized primitive changes the interior zero surface. The native measurements below show that this conversion already loses positive support and the rolling-ball conditions. The R1823 input geometry itself has a separate embedding proof. That proof does not transfer through the implemented interior conversion.

The functional basis is increased from four radial Bernstein terms and angular order two to six radial terms and angular order three. The radial factors vanish to order three at both ports. Three temporal coefficient values at t=0,1/2,1 define a continuous quadratic temporal interpolation. Five phases are fitted, including the initial phase. Each returned word is checked on nine phases, a finer shifted angular grid and additional near-port radial samples.

The initial metric is a design variable in this exploratory fit. An eventual successful input would still need to be frozen and tested by further refinement against that same initial metric.

## 3. The full physical objectives

Each sampled upper annulus is accompanied by its complete reflected lower annulus and all prescribed hard pieces. The outward normal on the upper annulus is

\[
 n=\frac{X_q\times X_y}{|X_q\times X_y|}.
\]

The lower outward normal is its reflected vector. The fixed hard normals use the same outward convention.

The three Gram differences are whitened by their current temporal average, with the derivative of that average included. Additional terms use actual principal curvatures, the support X dot n, immersion area, the initial enclosing radius, and pairs of opposite-side rolling centres. The rolling radius is .997. For every selected ordered pair the code measures

\[
 4(.997)^2-
 \left|(P_i-.997n_i)-(P_j+.997n_j)\right|^2.
\]

Nearest opposing centres and directed local mesh neighbours are included. The violation is divided by the squared surface chord with a small positive floor. This retains sensitivity to local curvature near the diagonal. These are finite sampled diagnostics.

The positive-support objective uses X dot n at least 1 as a numerical margin. R1831 gives the relevant geometric construction for every radius strictly below 1. Its support and curvature criterion would apply after the required uniform inequalities were proved.

## 4. Independent radial derivative return

The check evaluates positions of the same finite reconstruction at y-h, y, and y+h. It compares their central difference with the implemented X_y. Eight radial locations include both narrow end regions and the full interior. The middle physical phase is used.

| Finite word | h=2e-4 | h=6e-5 | h=2e-5 |
|---|---:|---:|---:|
| Zero control | 3.2367432e-4 | 2.9130542e-5 | 3.2369468e-6 |
| Final fitted control | 2.9559010e-5 | 2.6612703e-6 | 2.9569588e-7 |

The decrease has the expected second-order scale. It is evidence for the physical derivative implementation over this range. It is not a certificate of arbitrary-precision convergence.

The independent comparison of the canonical rim source with the vectorized full hard geometry returned 4.884981308350689e-15. Boundary relative Gram errors on the final checks are at most about 1.1e-15.

## 5. Full returned geometry

The three reported errors below are the maxima of |E_t-E_0|/E_0, |F_t-F_0|/sqrt(E_0 G_0), and |G_t-G_0|/G_0 over the physical validation samples.

| Word | Radial row | Mixed row | Angular row | Largest absolute principal curvature |
|---|---:|---:|---:|---:|
| Initial zero control | 1078.140742 | 65.206177 | 4.259030 | 2433.126895 |
| First fitted word | 15938.909067 | 202.088557 | 13.321956 | 353018.378501 |
| Second fitted word | 5019.069240 | 108.086382 | 16.350004 | 146523.476387 |

The zero control has sampled minimum support about -5.01155, initial maximum radius 5.16667, and minimum area factor .12477. The final finer validation has minimum support about -9.29406, initial maximum radius 4.98708, and minimum area factor .0068343. Opposite-side rolling centres approach much closer than their required distance 1.994.

These facts prevent acceptance of either fitted word. The complete controls and histories are retained. The budget contains two optimization stages, with maximum iteration counts 26 and 42, and their independent validations. Repeating either optimization from its original start would duplicate paid work.

## 6. A correction that preserves the actual zero geometry

There is a direct way to retain a supplied registered C2 reference shoulder. Let X_base be its true latitude-arclength reparametrization. Suppose a smooth reconstruction X_rec(z) has control differences vanishing with the first two radial jets at the ports. Define

\[
 X(z)=X_{\rm base}+X_{\rm rec}(z)-X_{\rm rec}(0).
\]

At zero control the physical surface is exactly X_base. Every control retains the registered hard two-jets. In particular, a normalized primitive can serve as a homogeneous perturbation without replacing the known reference surface.

For the present explicit input, the arclength reparametrization fixes the port labels and their two radial jets. The outer angular speed and its first two normalized radial derivatives are independent of q at the flat belt port. The disk port has the same property because its metric is radial. The reparametrization therefore preserves the physical joins.

This identity is a proposed correction to the finite chart. It was not used in #98. No optimization of the corrected chart is included in this return.

## 7. Native record and durable inputs

The scientific workflow is the existing native spatial branch. Its source performs an actual partial clone, git pull --rebase, and the three governing README comparisons before any mathematics.

- Trigger commit 447f6ab30508978a1f54721137fec8d67ed673be.
- Native run 48726476198 and job 149785088292.
- Actual read 2026-12-11T06:12:30Z at 722a447bb6c99eb9b40b8d76e76ca7da05c1c9cd.
- All three README blobs agree with the registered baseline.
- Workflow blob 395c0d305e292eb2ba3145966079a83747df8372.
- Launcher blob 085f46deb1a06a0387ac0ce7603c027fd005f3ed.
- Main Python blob 725ba6a5fd7ec5aa139d4b9f3f3cecf776001b1b, 19044 UTF-8 bytes.
- Artifact 16492348095, spatial-whole-latitude-caps-98, 67703 bytes.
- Archive SHA256 de0078962cfd1d62af82c6e4a93f1e0ee8979536cc9e7b130e0797cdb33dfab6.
- Launcher SHA256 ce0c7b27cc47797001e295230baa7f7e0841e36ea6b65fbfd4f56979861e5435.
- Native stdout SHA256 d0bfcc7396f478a3c21e8afadc8217af659b1c89790312c5f36bc6808df4d6d5.

The artifact contains all five Python sources, the launcher, the full stdout, the two completed coefficient arrays, the latest saved array and both optimization histories. The main source is also preserved as scripts/r1809/whole_latitude_cap.py. The upstream sources retain their canonical identities and are not duplicated in this topic.

The next geometric and metric work remains on the complete closed surface.
