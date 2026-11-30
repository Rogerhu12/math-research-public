# A fixed rim pose obstruction and a persistent marked-chord change for the D2 waist

Throughout, the material metric is the original R395 metric. The two fixed rims in this statement are the actual developed annuli with spherical latitude \(v(\xi)=0.3\sin(2\xi)+0.0075\sin(6\xi)\). The upper annulus is reflected in height as in the actual closed producer. The lower annulus is its vertical reflection conjugated by a quarter turn about the \(z\) axis. Their rigid centers have heights \(+H,-H\). The statements involving the two rims require their prescribed point positions and first meridian derivatives. The returns between them can have any spatial shape.

## The inner meridian and the diameter

The constant-material-angle line \(u=0\) traverses the two inner return charts from upper material radius 1 to lower material radius 1. It is a geodesic of the fixed metric. Indeed, the metric there is \(E(v)dv^2+G(v)du^2\), with both entries depending only on \(v\). Its total length is \(L=2\int_0^1\sqrt{r'(v)^2+z'(v)^2}\,dv\). Here \(r=1-3y/4+y^6/5,\ y=v\sqrt{2-v^2}\), and \(z=H_0-(5/4)F(v)\), where \(F\) and its first derivative are the actual R395 functions at \(\delta=.045\). The nominal height \(H_0=(5/4)(1-\delta+2\delta^2/7)\) exceeds 1.19447. The shape of either return remains free.

If an exact \(C^2\) isometric embedding with these fixed rim data has maximum absolute principal curvature \(K\), then the unit spatial tangent of its meridian traverses the unit sphere with speed at most \(K\). For a fixed unit vector \(w\) let \(d_0,d_1\) be its spherical distances from the two oriented endpoint tangents. At arclength \(s\), its distance from \(w\) is at least \(\max(0,d_0-Ks,d_1-K(L-s))\). If \(KL\ge d_0+d_1\), integrating the resulting support inequality gives
\[
 w\cdot(P_1-P_0)\le L-\{d_0-\sin d_0+d_1-\sin d_1\}/K.
\]
For the initial exclusion it suffices to insert \(K_0=2.67\) as an upper bound. The test \(K_0L>2\pi\) pays the disjointness condition for both endpoint layers. Once \(K>K_0\) has been established, the same condition holds for the true \(K\).

Set \(w=(-7,0,-24)/25\), \(d=129/200\), \(Q=k\sqrt{1+d^2}\), \(\lambda=\sqrt{k^2-1}\), where \(k\) is the fixed spherical mean speed of the true cuff. At the two cardinal angles the ruling coefficient \(\beta\) vanishes, and the material radius-1 point lies .02 down its radial ruling. Write
\[
 a=(1+\lambda d)/Q,\quad b=(1-\lambda d)/Q,\quad
 c=(\lambda-d)/Q,\quad e=(\lambda+d)/Q .
\]
The oriented endpoint tangents are \((-a,0,c)\) and \((b,0,e)\). The centered sphere-derived curve has the symmetry \(\gamma(u-\pi/2)=R_{-\pi/2}J_z\gamma(u)\), where \(J_z\) reflects height. Its horizontal centering uses the antipodal half-turn, and its height is centered by half the height primitive over the first quarter. Thus
\[
 P_{1x}-P_{0x}=.02(a-b),\qquad P_{0z}-P_{1z}=2H+.02(c+e).
\]
All terms are intrinsic data or prescribed true boundary data.

The integer-directed consumer uses 4,096 radial panels on each of the two pieces of \(F\), and the original 4,096 angular panels for \(k,\lambda\). The resulting bounds are
\[
 3.02091517<L<3.02206461,\quad
 d_0-\sin d_0+d_1-\sin d_1>2.60108264.
\]
At \(H=H_0\), the projection \(w\cdot(P_1-P_0)>2.30227500\), and the upper bound at \(K_0=2.67\) misses this chord by more than .254398665. Holding \(K\le2.67\) while changing only the half-height therefore requires \(H-H_0<-.1324993049\). At the unshifted pose, every exact embedding with these endpoint data has
\[
 K>3.613670824.
\]
The upper inlet point at \(u=0,r=1.02\) and the lower inlet point at the opposite material azimuth have horizontal separation \(2\rho\) and vertical separation \(2H_0\) by the same symmetry. The certified inlet radius from aa234bb3 gives \(D\ge 2\sqrt{\rho^2+H_0^2}>2.96688398\). The focal bound for a closed embedded \(C^2\) surface then gives \(\operatorname{reach}/D<.093271905\). This is an exact fixed-rim restriction. It does not supply a numerical lower bound for the finite Gram error and does not exclude other placements. The active lowered-rim field uses \(H-H_0=-.20\) and has a separately evaluated position and metric defect.

## Two upper marks survive a change of lower pose

The two upper marks at \(r=1.01\) and azimuths \(0,2\pi/3\) have different curvature Hölder exponents. The bump value vanishes exactly at each mark center. For the opposite phases 0 and \(\pi/3\), a common world rotation drops out of the chord, leaving pairs of original co-moving angles \((0,2\pi/3)\) and \((5\pi/3,\pi/3)\). The lower pose does not enter either chord.

On each spherical angle panel, the second integer consumer bounds the true speed, tangent and integrated primitive of the position, along with \(\beta\) and the ruling travel \(v=(r^2-r_0^2)/(r_0+\sqrt{r_0^2+(1+\beta^2)(r^2-r_0^2)})\). It keeps every panel on every relevant lift on which the true polar angle \(a+\arctan(-v\beta/(r_0+v))\) can equal the requested one. Bounds for the actual point \(\gamma(a)+v(e-\beta T)\) use the entire retained panels. The arbitrary origin of the primitive cancels in each chord. At 49,152 panels the first chord is in \((1.72382498,1.72739965)\), the second is in \((1.71594590,1.71800908)\), and their signed difference exceeds .00581590837. For any complete embedded field preserving these marked neighborhoods and having no other germs with these exponents, its initial and final images therefore cannot be related by any Euclidean isometry, including a reflection. The same upper inlet retains the separate material lower bound \(\delta_{\rm mat}>.208422878\).

The executable files are 3f95_strong_waist_twofold_exact_steering.cjs and 3f95_strong_waist_twofold_marked_chord.cjs. Run the first with 4096 and the second with 49152. The second source was committed in 5ba3ed9a. Both proofs use the original 26-decimal outward integer arithmetic. The distinct two-grid steering experiment in 46532234466 and the 18-step discrete contact search in 46531789892 are numerical comparisons. The latter brought the original-height sampled peak to .15305750 and maximum absolute curvature to 4.04353 on field 6372038953fb0bcaf2f37429c391b31bd1262b486a95db95ceff74053b653562.
