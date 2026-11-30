# R1098. A full-slot vector covariance rules out the four marked boundary traces of R1097 even at the positive Gram tolerance

Use the *same initial metric* and marked closed sphere as in R1097. One of its two \(y\)-normal side slots alone cannot be brought through the terminal phase to relative metric error \(10^{-6}\) while retaining all four of the actual boundary curves in (1) below. The interior of that slot is completely free in \(\mathbb R^3\). This assertion does not assume the separated form of the R1097 comparison or any constraint on its two interior diagonals besides the stated relative metric tolerance. We also describe why a rigid neighboring corner prevents a particular attempted release of the lateral traces in the **exact** class.

## The actual rectangle and its physical boundary data

Choose, for instance, the positive \(y\)-side. Use \(x\in[-L,L]\), \(L=2.20\), from one saturated wing to the other, with \(W=2L=4.40\) denoting the material width. This whole range lies in the single-active \(+y\) meridian region of the fixed rounded body. Let \(u\in[0,M]\) increase from the *upper* to the *lower* rim in the physical arclength of the initial transverse meridian. If \(t(u)\) is its unsheared \(y\) coordinate and \(z(u)\) its actual auxiliary height, its physical initial profile is \(t(u)b_1+z(u)n_1\), with the notation of R1097. In particular \(t(0)=t(M)=4.75,\ z(0)=0,\ z(M)=-D,\ D=3.52\). The horizontal rectilinear plateau ends at precisely that support at both rims. The original convex meridian contributes an unsheared seed length at most \(2(.003)+.02=.026\) by monotonicity of the horizontal coordinate on its two half quadrants and monotonicity of its vertical coordinate throughout. Its exterior parallel adds \(1.75\pi\) to the total turn. The radial coordinate has physical stretches \(e=\sqrt{1+.28^2}\) and 1 in those original \(t,z\) directions. Therefore
\[
               D\le M\le e(1.75\pi+.026)<5.739 .
\]
The angular tangent is \(A'_1(x)\) with length \(\sqrt{1+p(x)^2}\), and the radial tangent has unit length. Their initial displacements satisfy (1) at \(\lambda=1\).

Let \(F(u,x)\) be any physical immersion of the rectangle. At the terminal phase the two R1097 disk maps and two R1097 lateral fields give, on real marked labels,
\[
 F(M,x)-F(0,x)=-D n_\lambda,\qquad
 F(u,L)-F(u,-L)=V_\lambda=
          A_\lambda(L)-A_\lambda(-L),\qquad \lambda=2.2.                 \tag{1}
\]
These relations use the entire two pairs of traces, rather than a pair of corner endpoints. Even their separate rigid translations do not matter to the following calculation if the two differences are unchanged. No normal, reach, curvature, embedding or injectivity assumption is required for the estimate. It applies also to \(C^1\) candidate maps on the slot.

Write \(\langle\cdot\rangle\) for the normalized *uniform material* average over the full \(M\times W\) rectangle, or only the \(x\) variable for functions of \(x\). This is not angular arclength measure. Put \(\bar a_\lambda=V_\lambda/W\), \(\bar u=-D n_\lambda/M\), and \(R=\sqrt{1+p^2}\). The fundamental theorem of calculus in the two coordinate directions gives \(\langle F_u\rangle=\bar u,\ \langle F_x\rangle=\bar a_\lambda\). Because both displacements are actually fixed on the two opposite edges, these statements can also be made one variable at a time. Most importantly the initial true mixed mean is
\[
        \langle g_{*,ux}\rangle=-(D/M)\, n_1\cdot\bar a_1 .
\]
This follows from the actual separated initial profile, including its nonconstant radial projection \(t(u)\); \(\int t_u du=0\). It does not treat every material line as a geodesic.

If the full relative Gram error is \(\eta\), at each point
\[
 \big|F_u\cdot F_x-g_{*,ux}\big|\le\eta R,\quad
 |F_u|^2\le 1+\eta,\quad |F_x|^2\le(1+\eta)R^2 .
\]
The first inequality is the bilinear bound in the original norm on its two nonorthogonal coordinate vectors. Now center both vector fields and use ordinary Cauchy–Schwarz on the **same two-dimensional integral**. This gives the necessary inequality
\[
 \begin{split}
 D\, |n_\lambda\cdot\bar a_\lambda-n_1\cdot\bar a_1|
 &\le M\eta\sqrt{\langle R^2\rangle}\\
 &\quad+\sqrt{(1+\eta)M^2-D^2}\,
     \sqrt{(1+\eta)\langle R^2\rangle-|\bar a_\lambda|^2}.              \tag{2}
 \end{split}
\]
A negative radicand would already be a separate contradiction. Centering just one direction loses the factor \(\sqrt{M^2-D^2}\) and misses the present obstruction.

## Strict bounds for the stated positive tolerance

At \(\lambda=2.2\) put \(\mu=\langle p\rangle=.133/2.20\). The unsmoothed unit ramp for \(p\) on the positive side begins at 1.26, ends at 2.19, and equals \(k=.28\) thereafter. Its derivative is convolved with an even probability bump of radius .01. Consequently the resulting \(p\) on this whole side equals convolution of the ramp with that bump. Jensen's inequality gives
\[
 S=\langle p^2\rangle\le k^2(.93/3+.01)/2.20<.011405 .
\]
In detail the ramp squared integrates to \(k^2(.93/3+.01)\) up to \(L\). Averaging its translated integral through \(L\) gives the same value, since every endpoint shift lies on the constant terminal plateau, and the bump's first moment is zero. At zero all these translated primitives vanish. Evenness of \(p\) then gives the claimed uniform two-sided average. The same ramp and symmetry give \(\mu\) exactly.

In particular \(\bar a_\lambda=(s_\lambda,0,\lambda\mu)\) with
\[
 s_\lambda=\langle\sqrt{1-3.84p^2}\rangle
 \ge1-{3.84 S\over 1+\sqrt{1-3.84k^2}}>.97613 .
\]
Also \(\bar a_1=(1,0,\mu)\). Put \(f_k=\sqrt{1-3.84k^2},\,h_k=\sqrt{1+(1-2.2^{-2})k^2},\,d=\sqrt{1+2k^2}\). Since \(.836<f_k<.837,\ 1.030<h_k<1.031,\ d<1.076\), the left side of (2) strictly exceeds
\[
 {3.52\over1.076}
 [\,2.2(.28)(1.030)(.97613)-.837(1.031)(2.2)\mu-.28+\mu\,]
 >.930 .                                                               \tag{3}
\]
The sign is obtained from subtracting the terminal dot from the initial dot. Using the exact formula for \(n_\lambda\) is important here; the final backward displacement is along the *tilted* common normal.

For \(0\le\eta\le10^{-6}\), the right side of (2) is at most
\[
 (5.739)10^{-6}\sqrt{1.011405}
 +\sqrt{(1+10^{-6})(5.739)^2-3.52^2}\,
   \sqrt{(1+10^{-6})1.011405-(.97613)^2-2.2^2\mu^2}
 <.920 .                                                               \tag{4}
\]
The decimal constants in (3),(4) are conservative one-sided inequalities. They can be checked by rational arithmetic and squaring the positive factors. Hence there is a strictly positive contradiction already for the full metric tolerance, even allowing spatial shapes with arbitrary curvature, and even without identifying any material curve with a shortest geodesic. Coupling these four hard traces merely to a larger neural, Fourier or three-coordinate ansatz on the interior cannot change (2).

## What a release of the side traces actually permits

For arbitrary lateral curves but the same two full disks, replace \(\bar a_\lambda\) in (2) by the **actual**
\[
        b={1\over MW}\int_0^M[F(u,L)-F(u,-L)]\,du .
\]
No separation of variables for \(F\) is used by this variant; the same computation proves it. It is necessary to change this mean enough for the actual \(b\) to be feasible. A common translation of both lateral curves at any \(u\), or equal opposite-end-preserving perturbations with zero *relative* average, cannot help. This is a mathematical condition on the true displacement field, not on separate per-edge fitting scores.

A short saturated straight collar placed between an old hard corner and the flexible slot is insufficient for an *exact* change of these edge curves if the rest remains a rigid R1097 corner. In that straight collar the whole reference is a generalized cylinder \(a s+\gamma(u)\), with \(a=A_1'(k)\) in the angular direction. Use Euclidean material coordinates \(x=|a|s+\hat a\cdot\gamma(u),\ v=\int|\gamma'-(\hat a\cdot\gamma')\hat a|du\). The transverse spatial curve after axial projection is nonstraight at every interior meridian with positive original convex-section curvature. Here this property holds in the strictly rounded quadrants and at the outwardmost point. Indeed the seed level \(((t-4.75)/.003)^6+((z+1.76)/.01)^2=1\) on the single-active side has strictly positive planar curvature throughout its interior arc (at the outwardmost point its vertical quadratic coefficient is positive). The exterior parallel preserves positivity; the material affine map from the \(t,z\) meridian plane and then projection normal to \(a\) is nonsingular, since \(a,b_1,n_1\) are independent. At the horizontal top/bottom seam one can take a limit from the interior.

Thus fixing the rigid pose on an open angular collar, or through the adjacent rounded corner with its two-jets at the single-active boundary, forces that pose along each true straight generator into the saturated flank. The elementary \(C^2\) proof is the R1095 terminal Legendre argument: the height Hessian in these developed coordinates has determinant zero and nonzero \(vv\) entry for three independent constant heights on a short true bend. Its Legendre transform in \(v\) has second \(x\) derivative zero, and its incoming value/slope on each \(p=h_v\) level propagate the actual position/frame up to the real end of that generator. The incoming boundary graph transverse to the generator may depend on \(v\); its value and true \(h_x\) specify the same affine Legendre height there. Repeating through the interior reaches the whole straight flank up to its edge \(x_{\rm material}=\pm L\). Consequently removing an Eulerian cutoff or permitting a few angular spline coefficients only on that intervening initially flat material, while retaining the same rigid corner field, cannot alter the needed trace in an exact isometry. This last propagation statement is exact. It gives no uniform approximate-continuation theorem at tolerance \(10^{-6}\). The integral obstruction (3),(4), in contrast, applies at the stated positive tolerance whenever the *actual four differences* (1) are retained.

The original sphere, two diagonal identities, two true end disks, macro support and normal tube of R1097 remain valid for its exhibited comparison. A next fixed-metric physical correction retaining the disks must let the lateral transfer pass into the positive-curvature corner, change the corner geometry of a new reference outright, or otherwise supply different actual boundary data satisfying (2). This proof does not exclude completions with only the two disks prescribed.
