# R1134. An axially descending mount contracts every pair on the two complete nonrigid endcaps and has whole metric error below .29

R1132's pair of opposite bends restored all the marked radial lengths and the physical area. Its *prescribed* parallel cap shift nevertheless violated an original oblique material path by more than .17. Here the two endcaps follow a different actual spatial trajectory. The first-order excursions of two opposite waves cancel in the terminal sideways translation. Their second-order axial contraction remains. We prove nonexpansion of the original Euclidean chord for **every pair of points on the union of both complete cap surfaces**, including pairs on one curved lip and pairs with different marks on opposite lips. The two faces are genuinely pre-bent and change their bending. The fixed open grip, positive Euclidean quotient, whole-image stroke, signed normal product and physical area hold throughout the same finite family. Two choices of complete material registration on its images are calculated separately. In the unaltered central registration the two angular metric entries are pointwise exact. A partial radial clock instead gives a whole relative three-row error below .29, with a nonzero witnessed remaining error. The new initial metric is frozen once throughout; the narrower material geometry is not a consequence of R1132's isometry equations.

## 1. Explicit C² reference with a narrow transverse span and a long open grip

Use the rectangle \([-1,1]\times[-.020,.020]\) in the \(x,y\) plane. Convolve its support function in normal angle with a fixed nonnegative, even, smooth probability kernel of width \(<.0005\), symmetric about both coordinate axes in the resulting support. The raw curvature-radius measure is nonnegative, so the convolved distribution \(h+h''\) is nonnegative. Add .026 to the support to construct the strictly convex horizontal core section \(C_c\). The resulting period of its boundary is \(4.08+2\pi(.026)\): integration of support is preserved under angular convolution. The core side is this contour for \(-3.13\le z\le3.13\). On its upper lip let its inward horizontal offset at arclength \(b\) be \(d(b)=\int_0^b\sin\vartheta\), its height \(3.13+\int_0^b\cos\vartheta\), where \(\vartheta(b)=(\pi/2)P_0(b/.010)\), \(0\le b\le.010\). Use a smooth symmetric step \(P_0\), strictly increasing on its open transition and flat at its ends. Finish by the planar disk inside that last curve. Reflect at \(z=0\) for the lower side. All horizontal radius functions of the core lips exceed \(.026-.010\), so no inner parallel caustic occurs. The core is a convex body: its upper horizontal support at each fixed normal is the core side support minus \(d\), a concave function of height since its derivative is \(-\tan\vartheta\) and \(\vartheta\) increases. Reflection gives the same concavity for the lower half; the two caps are the extreme supporting planes. The arclength frames match through second order at both the vertical and horizontal ends, since \(\vartheta'=0\) there. This also gives smoothness through the higher orders needed on the short support choices, using the flat endpoint step.

Take its outer parallel by \(r_b=.24\). The closed exterior boundary has a full signed normal product for \(|\ell|<.24\): for \(.24+\ell>0\) the foot on the closed convex core of a point of that parallel is its unique nearest point, and the core has a unique unit normal at every boundary point. The eigenvalues of the exterior normal coordinate differential are positive on these positive distances by convexity. On the central straight wall the true exterior section \(C(s)\) has padding .266, arclength period \(L=4.08+2\pi(.266)\), unit tangent \(T\), outward normal \(n\), \(n'=\kappa T,\ 0<\kappa\le1/.266\). Half-widths are \(<1.267,\ <.287\). More sharply,
\[
             |Y_0(s)|=|C_y(s)|\le .021+.266|n_y(s)|,\qquad
                       |T_y|=\sqrt{1-n_y^2}.                           \tag{1}
\]
For example the support convolution is a Minkowski average of rotated copies of the rectangle: on each copy every \(y\)-coordinate has magnitude at most \(.020+.0005\). Its boundary support point has this bound too. The bound on \(x\) is similar. The minimum horizontal support after adding .266 exceeds .285. The actual caps here and below include their entire curved lips from the proximal circles \(|z|=3.13\), not merely the two plane disks.

Define the whole rising angular clock on \(-3.06\le z\le3.06\). On each half of length 3.06 put \(w=1\) except for initial and final ramps of length .010, on which it rises and falls by opposite copies of the same fixed smooth symmetric step. Choose one with \(|P_0'|\le1.16\), for instance the integral of a symmetric smooth positive plateau density with this sup. At both ends all derivatives of \(w\) match zero. On the two halves use the same \(w\); outside set it to zero. Its mass on each half is exactly 3.05. Set
\[
 \theta'=\pi w/3.05,\quad \theta(-3.06)=0 .
\]
Then \(\theta(z+3.06)=\theta(z)+\pi\) on the two half intervals, \(\theta(-z)=2\pi-\theta(z)\); extend it by constants. Modify the exterior side to \(C(s)+e(z)n(s)+z e_3\) where \(e=\eta(1-\cos2\theta)^3\). Fix one positive \(\eta\) before all phases small enough for \(\|e\|_\infty<10^{-9},\ |e'|,|e''|<10^{-8}\). These conditions refer to a fixed, explicitly smooth function of \(z\); for example divide \(10^{-10}\) by one plus the sum of its three actual sup norms before multiplying. The original radial graph is nonconstant and has genuine open negative as well as positive Gaussian curvature. Indeed \(e_z\) vanishes at its extrema and \(e_{zz}\) takes both signs on a rising and falling lobe; there \(K=-\kappa\, e_{zz}/[(1+\kappa e)(1+e_z^2)^2]\). Extending by zero is smooth. In the main material arclength \(v\), \(dv/dz=\sqrt{1+e_z^2}\), the original angular and radial metric is exactly \(H(s,v)^2ds^2+dv^2,\ H=1+\kappa e\). The lip and cap metrics retain their own actual entries.

We also pre-bend *both* distal caps. Use separate mirrored orthonormal \((x,y,q)\) coordinates at each cap, with \(q=0\) its original extreme flat face and \(q>0\) inward. Fix smooth \(g\) with \(g=0\) for \(x\le.58,\ 0\le g'\le 2\), and \(g'>0\) on one interval in \((.68,.91)\), constant beyond .96. Scale it so \(g\le1\). Write
\[
 \gamma_\alpha(x)=\int_0^x(\cos(\alpha g(l)),\sin(\alpha g(l)))\,dl,
 \quad N_\alpha=(-\sin(\alpha g),\cos(\alpha g)),\quad
 B_\alpha(x,y,q)=\gamma_\alpha(x)+qN_\alpha(x)+y e_y .                \tag{2}
\]
The planar pair in (2) is in the \((x,q)\)-plane. On both complete lips and disks use \(B_{\alpha_0}\) at zero, \(B_{\alpha_t}\) at phase \(t\), where \(\alpha_0=\sigma>0,\ \alpha_t=\sigma(1+t^2)\). Use a fixed smooth spatial extension on \(3.095<|z|<3.12\), equal to this displacement at its distal end and zero at its proximal end. The upper cap motion includes in addition the translation defined in §2. For a single sufficiently small fixed \(\sigma\), the initial spatial changes are arbitrarily small in \(C^2\), and the relative changes of the caps and fixed transitions after accounting for their rigid poses are \(O(\sigma t^2)\) in \(C^2\), with all required constants finite. We specify the finite strict margins below. The entire face \(q=0\) has its original induced flat metric for every \(\alpha\); its marked shape is already bent at zero and changes for positive \(t\). The trace changes on actual rim arcs as the nonzero interval of \(g'\) crosses the planar disk boundary. In particular two rigidly attached complete disks are not being silently prescribed. No isometry claim is made for the small *curved* distorted lip collar.

The core radius is bounded by \(\sqrt{(3.14)^2+(\sqrt{1+.020^2}+.026+.0006)^2}<3.306\), using the core support bounds and .010 lip length. Adding .24, the small original shoulder and the two chosen small cap displacements gives \(D_0<7.12\). Each flat face contains \(\{|x|<.99,\ |y|<.018\}\): the original support error is \(<.0006\) and the remaining net core padding exceeds .016. In particular \(x\in(-.98,.56),\ |y|<.012\) in the lower face is a real open grip, fixed pointwise by (2) at every phase. Its diameter exceeds 1.54, hence exceeds \(.20D_0\). Both \(F_0\) and the target metric are the full fields after the choices of \(\eta,\sigma\), including their true curved-lip entries. All subsequent phases use that single target.

## 2. A finite stroke with sufficient early and terminal axial contraction

Set \(a=.275t^2,\ b=.39t,\ \phi=a(1-\cos\theta)+b\sin\theta\),
\(U=(0,\sin\phi,\cos\phi),\ E=(0,\cos\phi,-\sin\phi),\ k=\phi'\).
On the complete central body use
\[
 \Gamma'=m U,\quad m=1-10^{-8}t^2 w(z),\quad
          {\cal B}(X,Y,z)=\Gamma(z)+X e_x+YE(z),                      \tag{3}
\]
starting with \(\Gamma=ze_3\) on the lower straight end. Both exterior end axes have \(\phi=0\). The upper position at the end is translated by \(T e_y-B e_3\), where
\(T=\int m\sin\phi\,dz,\ B=\int(1-m\cos\phi)\,dz\) on the active interval. Put \(R=\sqrt{a^2+b^2}\). The finite bounds \(|\phi|\le a+R<.753,\ |k|\le(\pi/3.05)R<.493,\ |k'|<100\) hold throughout (for the last bound use the fixed .010 ramps).

Here is a calculation uniform all the way through phase zero. For any function of \(\theta\), its integral with measure \(w\,dz\) is \(6.10\) times its uniform angular mean. The integral with measure \((1-w)dz\) on this interval has total mass .020. Define \(J_0(R)\) by the uniform mean of \(\cos(R\sin\theta)\). By shifting the angle in \(a+b\sin\theta-a\cos\theta\), the two uniform means of the sine and cosine of \(\phi\) are respectively \(\sin a\,J_0(R)\) and \(\cos a\,J_0(R)\). The elementary Taylor inequalities integrated over the circle, or the convergent alternating cosine series, give
\[
             1-R^2/4\le J_0(R)\le1-R^2/4+R^4/64 .
\]
The residual measure \((1-w)dz\) is mirror-symmetric. Pairing \(\theta\) with \(2\pi-\theta\) bounds its average sine between zero and \(2a\), since its pair average is \(\sin(a(1-\cos\theta))\cos(b\sin\theta)\). Its average \(1-\cos\phi\) is nonnegative. The multiplier \(m\) changes each displacement bound by at most \(6.12\cdot10^{-8}t^2\). In particular,
\[
 \begin{split}
       & 1.55t^2<T<1.69t^2,\\
       & B\ge .227t^2+.322t^4,\qquad B<.60 ,\qquad (0<t\le1).        \tag{4}
 \end{split}
\]
For the first lower bound use \(6.10(\sin(.275)/.275)(.275)[1-(.275^2+.39^2)/4]>1.56\) before the tiny multiplier cost. For the upper use \(6.10a+.020(2a)\). For \(B\), \(1-\cos a\,J_0(R)\ge .246 b^2+.700a^2\): indeed \(R^2<.228\), \(J_0\le1-.2464R^2,\ \cos a\le1-.496a^2\), and the product term is at most \(.2464(.496)(.228)a^2\). The uniform mean multiplied by 6.10 gives the stated strict coefficients. The upper bound uses \(1-\cos a\,J_0\le a^2/2+R^2/4\) and the residual contribution at most \(.020(1-\cos(.753))\). This profile has a genuine negative swing. Its axis need not be monotone in \(y\), whereas \(\cos\phi>.729\) keeps the relevant vertical charts strictly monotone.

The entire original sphere has \(|y|<.288\), including (2), which preserves \(y\). At the proximal upper cap the positive horizontal support is \(>.285\). Thus at the terminal phase its translated mark is more than \(1.55+.285-.288>1.54\) away from the *entire* initial image in its \(y\) coordinate. This yields the required held inequality with the actual previous grip.

## 3. All prescribed cap-point inequalities in one metric

First take two arbitrary marked points of one complete cap. In the reference coordinates of (2), all its points have \(0\le q<.27\). In the initial *physical* plane the curve \(\gamma_{\alpha_0}\) is a convex graph over \(x\), since \(\cos(\alpha_0g)>0\) and the slope \(\tan(\alpha_0g)\) is nondecreasing. The portion of the short normal slab containing the cap is on the epigraph side of this curve. For instance an inward \(qN_{\alpha_0}\) raises height by \(q\cos(\alpha_0g)\) and changes graph height by at most \(q\|\tan(\alpha_0g)\|_\infty|\sin(\alpha_0g)|\). The straight chord of any two such physical cap points remains in the epigraph by convexity. It is wholly in a single initial normal chart with \(0\le q<.35\): at every fixed physical horizontal coordinate within a bounded interval containing the cap, height increases with \(q\) along the family of normally offset graphs at rate \(1/\cos(\alpha_0g)\), and the offset graph at \(q=.35\) is strictly above every physical cap height. The horizontal coordinate of the parallel curve strictly increases with its material parameter since \(1-q\alpha_0g'>0\). One may extend the same graph outside the cap interval with its actual affine tails. The independent \(y\) direction gives the same conclusion for every three-dimensional chord.

On this chart the Euclidean singular factors of \(B_{\alpha_t}B_{\alpha_0}^{-1}\) in its actual two normal frames are
\[
     (1-q\alpha_t g')/(1-q\alpha_0 g'),\quad 1,\quad 1 .
\]
They are positive and at most one. Applying this map to the whole original straight chord proves nonexpansion of the Euclidean distance of the two points, even when the chord travels through the enclosed solid instead of along the cap. A final common rigid motion does not affect the inequality. The proof applies to the two caps separately. The complete faces themselves are exactly isometric even intrinsically.

For any pair with one point on each cap, its actual original signed \(y\)-separation has magnitude \(<.576\) and its signed upper-minus-lower vertical separation exceeds \(6.258\), since the proximal ideal circles lie at \(\pm3.13\) and the two original pre-bends may be taken \(<.001\). Ignoring only the *changes* of the two small pre-bends, addition of \(T e_y-B e_3\) changes its squared distance by at most
\[
                T^2+1.152T -(12.516-B)B .
\]
Throughout the entire phase this is \(<-.74t^2\). Indeed use (4) to bound the positive terms by \(2.857t^4+1.947t^2\), the subtracted terms below by \(11.916(.227t^2+.322t^4)\). The two true nonrigid cap changes are \(O(\sigma t^2)\), uniformly on *every* such point; the original chords and all translations have a uniform finite diameter bound. Fix \(\sigma\) so the induced change of squared distances is \(<.01t^2\). This pays the full claim including arbitrarily small positive phases. Chords within or across the union of the prescribed caps are consequently no longer than their original Euclidean chords. They obey every necessary upper bound supplied by the original length of any connecting material path, irrespective of where that path travels. This is stronger than testing a finite collection of neighboring meridians and includes the oblique right-side pair that excluded R1132. It is a necessary boundary feasibility property, not already an isometric filling of the shoulders.

## 4. The whole actual area, the whole volume and the signed tube

The number \(10^{-8}\) in (3) leaves a small strict area reserve even if all prescribed cap changes are included. Let \(p=e_z,\ H=1+\kappa e,\ Y=Y_0+e n_y,\ A_z=m-kY\) (this subscript denotes the axial factor, not differentiation). In the raw \((s,z)\) its central side metric is exactly
\[
          H^2 ds^2+(A_z^2+p^2)dz^2 .                                \tag{5}
\]
Indeed the material \(s\) tangent is \(H T_h\) in the moving plane, and the axial tangent is \(A_z U+p n_h\). We have \(A_z>.857\). The initial angular measure \(Hds\) is symmetric under \(Y\mapsto-Y\) in every active section. At \(m=1\), averaging the axial speeds for opposite \(Y\) at that same \(z\) exceeds the unbent speed by at most \(p^2(kY)^2/[2(1-(kY)^2)]\) by the twice-integrated inequality (5) of R1132. Here \(|p|<10^{-8},\ |k|\le .493t,\ |Y|<.288\). The surplus in the entire body area is \(<10^{-15}t^2\). Lowering \(m\) by \(10^{-8}t^2 w\) removes between \(.999999\) and \(1\) times \(10^{-8}t^2\int w(L+2\pi e)\,dz\), by differentiating the real speed. The true distal cap changes and their transition cost \(O(\sigma t^2)\) in area; retain it below \(10^{-10}t^2\). Thus the area deficit relative to the one true zero-phase sphere lies between \(3.48\cdot10^{-7}t^2\) and \(3.54\cdot10^{-7}t^2\).

Restore this amount on the straight upper side in its actual translated frame at \(3.065<z<3.090\), before the physical transition of (2). Give the section the parallel offset \(d\,b_0(z)n\), with \(b_0=1\) on the middle .015, quintic ramps of length .005 at its ends and zero outside. Its integral is .020; \(\int b_0'^2<572,\ |b_0'|\le375,\ |b_0''|<231200\). The exact area gain is \(\int[(L+2\pi d b_0)\sqrt{1+d^2b_0'^2}-L]dz\). Its derivative is at least \(2\pi(.020)\), so choosing the unique positive root gives \(d(t)<2.82\cdot10^{-6}t^2\). This root starts at zero and is strongly \(C^2\)-continuous as a parameter of the resulting spatial map. Both physical derivatives of the new profile are small on their real scales: \(|d b_0'|<.00106,\ |d b_0''|<.653\). The original target on this strip is the unexpanded cylinder. The entire actual closed area now agrees with its initial value for all phases.

For the Euclidean quotient, in the pre-bulge field the axis change reduces volume by \(10^{-8}t^2\int w|\Omega(z)|\,dz\), since the \(Y\)-linear contribution vanishes on each entire centered filled section. This loss is \(<9.0\cdot10^{-8}t^2\), as \(|\Omega(z)|\le4(1.267)(.288)\). Formula (3) is injective on the enclosing strip: at fixed \(X,Y\) physical vertical position increases with \(z\) at rate \((m-kY)\cos\phi>0\); at fixed physical height the horizontal \(y\)-derivative in \(Y\) is \(1/\cos\phi>0\). Elsewhere it is a rigid motion. The physical cap-volume change at the two ends is \(<10^{-10}t^2\) after fixing \(\sigma\), e.g. by the actual \(C^1\) boundary volume formula, or by their Cartesian extension. The added parallel profile increases volume by at least \(L(.020)d\). Its area increment \(Q\) is at most
\[
       [\,2\pi(.020)+286(L+2\pi d)d\,]d<.131d.
\]
Hence it adds at least \(L(.020)(3.48\cdot10^{-7})t^2/.131>3.0\cdot10^{-7}t^2\) to the volume. The net positive difference is strict at terminal time. It proves positive Hausdorff distance after taking the infimum over all orthogonal motions and translations: arbitrarily close congruences would have a subsequence converging to a congruence of the compact boundaries and thus would preserve the volume. In particular the simultaneous choice of geometric area and noncongruence does not depend on a marker's displacement.

We prove all-pairs normal clearance at all phases. On the complete auxiliary two-ended side, extend by straight cylinders at \(|z|>3.13\), without caps. In the active central strip use moving horizontal units \(n_h,T_h\), \(D=(A_z^2+p^2)^{1/2},\ N=(A_z n_h-pU)/D\). Differentiating (3) gives the second-form entries in unit directions \(T_h,(A_zU+p n_h)/D\):
\[
 -A_z/[(1/\kappa+e)D],\quad k p T_y/D^2,\quad
    [k n_y(A_z^2+2p^2)+A_z e_{zz}+(Y k'-m')p]/D^3 .               \tag{6}
\]
Here \(|k'|<100\) even inside the short clock ramps, and \(|m'|<1.2\cdot 10^{-6}\). Using the actual profile bounds in §1, the respective absolute upper bounds are \(3.76,\ 10^{-8},\ .58\). On the seat of the area correction, \(\phi=k=0\); there the angular and radial principal curvatures are bounded by \(3.76\) and .653. The same simple bound applies to unmodified straight collars. In particular the entire auxiliary side has regular signed parallels at \(|\ell|\le.223\).

For \(q=F+\ell N\) on such a parallel solve \(f(v)=(q-\Gamma(v))\cdot U(v)=0\). At its material height \(z\), \(|f(z)|<.00028\) using the largest actual axial slope, on the small area correction. On \(|v-z|\le.1\), \(|(q-\Gamma(v))\cdot E(v)|<.288+.223+.00028+.1<.612\), and
\(f'(v)=k(v)(q-\Gamma(v))\cdot E(v)-m(v)<-.697\).
There is a root \(Z\) with \(|Z-z|<.00041\). The chart \((Z,X',Y')\mapsto\Gamma(Z)+X'e_x+Y'E(Z)\) on \(|Y'|<.62\) is globally injective by the fixed-height calculation above. Its result \(Z\) is thus a single coordinate. The curve support is \(>.285\) in every moving horizontal direction, and \(A_z/D>.99999\) everywhere, including the area seat. Therefore
\[
                  N\cdot(q-\Gamma(Z))>.285(.99999)-.223-.00041>.061.
\]
Projection to \(Z\) and the polar angle in its cross-plane is a proper local diffeomorphism of the offset: its lost radial direction has nonzero normal dot, and \(|Z-z|<.00041\) establishes properness. It is a covering, of degree one on either infinite straight end because the strictly convex section has minimum curvature radius .266 and its plane parallel encloses the center. Consequently each offset is one radial graph. At fixed projected coordinates its radial derivative with respect to \(\ell\) satisfies \((N\cdot\widehat R)\partial_\ell r=1\). Thus the whole signed product, including different offsets, is one-to-one.

For the bare complete capped shape use the two fixed physical planes at the axis stations \(Z=\pm3.092\), expressed in their own parallel end poses. The active clock ends at 3.060; the right area seat ends at 3.090 with its two-jets zero and signed axial excursion \(<.00024\). On both cuts the full signed cross-products for \(|\ell|\le.223\) therefore come from the unchanged straight cylinders. Equivalently the component of a point of the auxiliary chart along fixed vertical height increases with \(Z\) for fixed \(X',Y'\), since its derivative is \((m-kY')\cos\phi>0\). The remaining cap horizontal tube starts from the unchanged straight collar and stays beyond the cut: its core lip has outward absolute height \(\ge3.13\) and the extra normal coefficient \(.24+\ell>0\) has nonnegative outward vertical component. Thus the already established auxiliary product and the actual parallel-of-convex-core product on each end coincide on whole open cross-annuli and split the physical domain by the two planes. This checks pairs across the attachments, rather than adding separate lower bounds for independent pieces. The fixed small initial pre-bends and their full phase changes in (2) are uniform \(C^2\) perturbations of these bare closed embeddings. The signed product through .223 is a compact embedded nonsingular product uniformly over time. Finite local inverse estimates and strict separation of pairs away from the diagonal preserve it through .222 after choosing the stated single \(\sigma>0\). Material diffeomorphisms in the next section leave these signed products invariant. This proves reach \(\ge.222>.03D_0\) for the entire physical family.

## 5. The full metric on its actual spatial registration

Before any coordinate change, (5) pays the angular and mixed entries exactly throughout both wave legs and their intermediate shoulder, including the nonzero \(e\) of the original. It does not pay the radial speed. To reduce the full relative operator, use the following different material field on the same images. In the true reference arclength \(v\), put
\[
        u=v-\lambda Y_0(s)\phi(z(v)),\qquad \lambda=.20 ,
\]
and evaluate the actual physical map at its inverse \(v(s,u)\). It is the identity on end collars, is periodic in the original arclength label, and \(h=\partial_v u=1-\lambda Y_0 k z_v>.971\). The original metric target is still evaluated at \(u\). Write \(A^2=e_v^2+(m-kY)^2 z_v^2,\ r=A/h,\ b_s=\lambda T_y\phi\) (the subscript here labels the material angular component). Its actual three rows are
\[
         g_{uu}=r^2,\qquad g_{su}=r^2 b_s,\qquad
                         g_{ss}=H(s,v)^2+r^2 b_s^2 .                  \tag{7}
\]
The \(Y_0\) used in the clock is the reference contour's exact height; the \(Y=Y_0+e n_y\) inside the physical derivative in (5) is allowed to differ. With \(\xi=kY_0\), (1), the speed bounds and \(|e_v|<10^{-8}\) imply
\[
 \left|r-\frac{1-\xi}{1-.20\xi}\right|<10^{-6},\qquad
             \left|H(s,v)/H(s,u)-1\right|<10^{-8}
\]
on the active bands. Near a clock endpoint \(e\) and \(\phi\) are smoothly zero, so the inverse really is confined between the same two ends; it does not carry a mark across a cap interface.

For clarity the estimates below are absolute errors in the original orthonormal frame. In each group, bound the signed \(\xi\) by \(.493(.021+.266|n_y|)\), \(b_s\) by \(.20(.753)\sqrt{1-n_y^2}\), and evaluate the two extrema of the increasing fractional ratio in \(-\xi\). Each last digit is rounded outwards:
\[
\begin{array}{c|ccc}
 |n_y|&|r^2-1|& |g_{su}|/H(s,u)&
            |g_{ss}/H(s,u)^2-1|\\ \hline
 [0,.60]   &.148&.174&.027\\
 [.60,.82] &.196&.146&.018\\
 [.82,1]   &.235&.108&.010
\end{array}
\]
For instance in the middle group the largest \(|\xi|\) is \(<.118\), giving \(r\le(1+.118)/(1+.20(.118))+10^{-6}\), and \(|b_s|\le .12048\). For diagonal absolute upper bounds \(A_1,A_2\) and off-diagonal upper bound \(B_1\), the operator norm is at most \((A_1+A_2)/2+\sqrt{(A_1-A_2)^2/4+B_1^2}\), by domination with the matrix of these three nonnegative bounds. All three cases give \(<.282\). On the tiny area seat the angular length ratio is \(1+d b_0\kappa\) and the radial squared speed is \(1+(d b_0')^2\), so all entries are within .0001. On the actual cap transition the metric error relative to its own initial metric is \(O(\sigma t^2)\). On each face (2) pays the entire intrinsic metric. These estimates allow the actual uniform closed-field relative operator error \(<.29\). The two exact angular rows of the alternative raw field are not being transferred into (7).

There is still a definite finite defect. At terminal time choose \(\theta=\pi+\arctan(.275/.39)\), on a full-speed plateau, giving \(k=-(\pi/3.05)\sqrt{.275^2+.39^2}<-.49\). At the \(+y\) support mark \(Y_0>.285\). Equation (7) gives \(r^2>1.22\). At a station of maximum \(\phi=.275+\sqrt{.275^2+.39^2}>.752\), the \(+x\) support has \(T_y=1,\ Y_0=0\); there \(k=0,\ r\) differs from unity by less than \(10^{-6}\) and the relative mixed magnitude exceeds .15. Thus the endpoint contraction has removed the actual R1132 boundary obstruction on its prescribed cap union, and the new position has smaller true errors, but neither (7) nor the raw field reaches \(10^{-6}\). These bounds are for fixed nonzero \(\eta,\sigma\) and a true continuum of times, not a refinement certificate for an unspecified parameter sequence. The unsolved part is the two-dimensional full spatial shoulder metric with the actual nonrigid cap and transition data.
