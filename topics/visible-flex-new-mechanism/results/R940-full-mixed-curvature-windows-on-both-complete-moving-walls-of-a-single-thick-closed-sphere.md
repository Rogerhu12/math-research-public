# Full mixed-curvature windows on both moving walls of one thick closed sphere

**Proved.** The [rounded U with one nonrigid bridge](R940-one-live-middle-bridge-and-all-hard-chords-on-a-rounded-U-with-an-active-low-curvature-tail.md) admits a different exact common band. Both its inner and its outer longitudinal passages now have constant **negative** Gaussian curvature all along the active intervals. The band contains every longitude in those intervals on a positive transverse width, fixed throughout the family. We also keep the complete rigid caps and the nonrigid central annulus in the common metric. The closed family has
$$
 D_0<9.98,\qquad \inf\operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.023,\qquad \delta_{\rm E}>1.08,
$$
constant material area form, volume and total signed mean curvature. As in the linked result we can prescribe any positive loss for the comparison between all hard-label chords and the initial closed intrinsic distance. Four open disks still have metric error.

Here is the new freedom. Use $x$ for the material arclength label on each of the four passages (inner and outer on each arm) and $v$ for signed transverse distance from the central geodesic of the passage. In the notation of the linked result take the **entire** intervals
$$
  I_o=[P,M_o-P],\qquad I_i=[P,M_i-P].
$$
The common first form and the actual second form at $v=0$, with normal chosen toward the local center of curvature, are
$$
    dv^2+\cosh^2(\sqrt\eta\,v)\,dx^2,\qquad
    \begin{pmatrix}p&b\\ b&(b^2-\eta)/p\end{pmatrix},
                       \qquad \eta=.037 .                           \tag{1}
$$
Here $p=p(x,q)$ is the original longitudinal curvature of the smoothed planar parallel at the chosen arm clocks $q$, independent of every additional control. At every fixed $x,q$ the second entry $b$ can sweep
$$
      |b|\le(1-\delta)\sqrt{(1-p)(p+\eta)}                           \tag{2}
$$
for arbitrarily prescribed $0<\delta<1$. The open range at $\delta=0$ is the full strict window allowed by (1) and the unit curvature bound. More strongly, select **any finite set of distinct material points** on these four central geodesics in the given intervals. One family realizes all the choices (2) independently at those points and retains the individual sweep at every other point. The width may depend on this finite selection and on $\delta$. All parameters are continuous and can be varied along a smooth motion. The macroscopic displacement comparison uses the two arm clocks at zero and one, with the additional controls zero at both endpoints.

For example, with $\delta=.001$ the asymptotic directions at a point, as unoriented lines measured from the transverse direction in the common material tangent plane, cover at least
$$
 \begin{array}{c|c}
  \text{location at the chosen clock}& \text{angles covered}\\ \hline
  \text{both entire active intervals}&[-21^\circ,21^\circ]\\
  \text{outer interval}&[-64^\circ,64^\circ]\\
  \text{either interval at a low bend with }p\le .042&[-84^\circ,84^\circ].
 \end{array}
$$
This is a change of physical second forms with unchanged metric. In particular it removes the fixed vertical rulings of the earlier flat walls.

## 1. Slightly longer intervals of positive curvature

Use $B=2.09$, $b_{\rm sec}=1.05$, $P=1.21$, $L=2.55$, $F=1.82$, $k=.04$ and the circular-arc section of the linked result. Here $b_{\rm sec}$ denotes the limiting horizontal section radius to distinguish it from the mixed curvature in (1). Keep the nominal labels $M_o=10.7919$, $M_i=6.7557$. In each straight length $P$ replace the part of length $d$ closest to the moving bend by a fixed low arc of the same length and curvature $k$, where $d>0$ will be very small. This increases total turn by $2kd$ independent of the clocks. Use smoothing lengths $o(d)$ and the same central curvature bump with integral $o(d)$ compensated in the common high region. In particular the true section half width differs from $b_{\rm sec}$ by $o(d)$.

The new parallels have positive curvature throughout the intervals $I_o,I_i$, and extend into low arcs on both sides of each interval. More precisely there are fixed windows of labels lying on the new constant low arcs for every clock, before and after each $I$. Indeed the first such arc starts at $P-d+o(d)$ and ends at $P\pm b_{\rm sec}kd+o(d)$, with sign according to the parallel. The far straight has length $P-d+o(d)$ and the total parallel length changes by $\pm2b_{\rm sec}kd+o(d)$. Thus windows at distance between $.3d$ and $.7d$ outward from each $I$ work, since $2b_{\rm sec}k=.084$. Choose a slightly enlarged interval $J$ with endpoints inside these windows. Throughout $J$ one has
$$
             .038<p<.9625,\qquad p<.32\ \text{on the outer side}.
$$
This follows by the parallel formula $\kappa/(1\pm b_*\kappa)$ with smoothed axial curvature between $k$ and $1/B+o(1)$ there and current half width $b_*$. The small compensating changes occur strictly inside the high arc.

The preceding rounded construction applies with all its strict margins. The same exact wall coordinates on $J$ are now
$$
                         F(x,v)=C_0(x)+vD_0
$$
for a fixed small vertical neighborhood, where $C_0$ is the planar parallel at the given clocks and $D_0$ is a constant vertical unit vector. In formulas for frames only, $D_0$ denotes this vector. The changes in the two leads converge to zero in position and first jets of the material side charts. Indeed the section, tangent angles, lengths and angle integrals converge and the metric is as displayed in the last section of the linked proof. The rigid end charts vary by changes tending to zero. Thus the same limiting hard-label comparison applies, with the chosen loss divided in advance between this step and the next insertions. This includes labels converging together at either end of $J$. All wall, bridge and cap supports below are disjoint from the small interior control bumps used to restore the three integral conditions.

## 2. Prescribed mixed curvature and exact recovery of the far frame

Work on one $J$ and write $T_0=C_0'$, $T_0'=pN_0$. The smooth planar frame $T_0,D_0,N_0$ has fixed orientation on this interval. Aim to integrate
$$
 C'=T,\qquad T'=aN,\qquad D'=bN,\qquad N'=-aT-bD                      \tag{3}
$$
from the original position and frame at the first endpoint. These are the geodesic data of (1), with $a=p$ on $I$. We will restore the exact original position and frame before the last endpoint.

Take a smooth partition of the controls in $x$, supported in the interior of $J$, equal in sum to one throughout $I$, with nonnegative summands $\chi_j$ of sum at most one elsewhere. Put one summand equal to one near each of the finitely selected labels and zero near the other selected ones, keeping an extra summand for the rest. Leave room on the final common low arc after these supports. For controls $(u_j,w_j)$ in independent closed unit disks put
$$
 A(x,q)=(1-\delta)\sqrt{(1-p)(p+\eta)},\qquad
 b_n=A\sum_j\chi_j(x)\,[u_j\cos(nx)+w_j\sin(nx)] .
$$
Use $a=p$ and $b=b_n$ for now. At each selected label the corresponding independent unit disk supplies (2) exactly. At each other label in $I$, taking all the control pairs equal gives the stated pointwise range. The sum of squares of $u_j,w_j$ is bounded by one for each pair separately.

Uniformly in all controls and clocks the primitives of $b_n$ from the first endpoint are $O(1/n)$ by integration by parts. Solutions of (3) stay within $O(1/n)$ of the original positions and frames. Indeed the equations with $b_n$ as forcing have bounded first derivatives of the frames, and integrating the forcing times a frame vector by parts gives $O(1/n)$ uniformly on every initial segment. Apply the integral inequality for the remaining bounded coefficients. In particular the incoming rigid pose at the unused final low arc differs by $O(1/n)$ from the desired one.

On that arc use three smooth changes of $a$ and three of $b$ with fixed narrow supports around three distinct interior points, staying clear of the final endpoint. The derivative of the endpoint pose has full rank. A point change in $a$ gives an infinitesimal rotation about the line through that point parallel to $D_0$, and a change in $b$ gives one about its tangent. These assertions follow by propagating the changed frame through the subsequent unchanged body equations. The first triple generates two in-plane translations and the vertical rotation since the three points are noncollinear. The three planar tangents are neither concurrent nor all parallel on a genuine circle. Their line coordinates generate both in-plane rotations and the remaining translation. Narrow smooth bumps retain this rank by continuity. The reference low arc is fixed up to a rigid placement, so the inverse is uniform for fixed $d$. The ordinary implicit function theorem restores the pose exactly by six smooth corrections of size $O(1/n)$. In particular we have $a=p$ and $b=b_n$ exactly on all of $I$. Near both endpoints of $J$ the new data and the integrated positions and frames agree with the old ones.

Throughout $J$ the second form in (1) with $a$ replacing $p$ has operator norm strictly below one, with a common margin. For $a=p$ the determinants of $I_2-S$ and $I_2+S$, multiplied by $p$, are respectively
$$
            (1-p)(p+\eta)-b^2,\qquad (1+p)(p-\eta)+b^2 .
$$
Both are positive and the first diagonal tests are strict. The small closing changes stay inside this margin. These identities also prove optimality of the open bound (2) for the specified $p,\eta$. The two null lines have slope $dx/dv=(-b\pm\sqrt\eta)/p$. At $\delta=.001$, $A>\sqrt\eta$ throughout $.038\le p\le .9625$ by concavity of $(1-p)(p+\eta)$ and the two endpoints. Hence the two swept intervals overlap. The maximum absolute slope $(A+\sqrt\eta)/p$ decreases with $p$ by squaring the first summand. Substitution of $.9625,.32,.042$ gives the three indicated angle bounds.

## 3. A common metric and static end transitions

Once $n$ and all supports are fixed, solve the Cauchy problem for the metric of (1). In $x,v$ put $J_1=\cosh(\sqrt\eta\,v)$ and denote the second form entries by $a,b,e$. The equations are
$$
 \begin{aligned}
 e&=(b^2-\eta J_1^2)/a,\\
 a_v&=b_x+(J_1'/J_1)a+J_1J_1'e,\\
 b_v&=e_x-(J_1'/J_1)b .
 \end{aligned}
$$
The two principal speeds up to a common sign are $(b\pm\sqrt\eta J_1)/a$. They are uniformly separated, $a$ starts positive and the data are smooth with uniform bounds in every fixed order for this $n$. Extend through the ends by the constant low data. The [two-characteristic construction](R940-actual-nonlinear-control-of-continuous-pose-paths-on-the-moving-negative-belt.md) used in the [scaled wall argument](R940-macroscopic-exact-walls-up-to-the-roof-of-the-U-by-uniform-hyperbolic-scaling.md) gives a smooth solution for both signs of $v$ on a common positive width. Equivalently one may integrate the two smooth characteristic fields for short time with their lower-order transport terms. Gauss and Codazzi give the immersion $Y$ on the rectangle by integrating its compatible frame equations from (3). Thus
$$
                         Y(x,0)=C(x),\qquad Y_v(x,0)=D(x).
$$
The width can be decreased to keep the strict curvature margin throughout.

By finite propagation, on shorter fixed endpoint windows the solution agrees with the explicit surface
$$
 C_0(x)-\frac{J_1(v)-1}{p}N_0(x)
       +D_0\int_0^v\sqrt{1-(J_1'(u)/p)^2}\,du                       \tag{4}
$$
where $p$ is the constant curvature of the low parallel there. In fact its $x$ derivative is $J_1T_0$, and its $v$ derivative has norm one and is orthogonal to $T_0$. Its prescribed data agree. This surface and the old wall on the same window are jointly rigid through all the clocks and controls. We will taper between them **within those windows**. The induced metric there is therefore common even when its Gaussian curvature leaves the constant value $-\eta$.

## 4. Insertion with a sharp first-jet estimate

The following part permits large mixed curvatures all the way to the strict algebraic bound. The width from the Cauchy theorem could be much smaller than the position correction, so cutting off the entire displacement on that width would lose the curvature estimate.

Let
$$
              U=C-C_0,\qquad V=D-D_0,\qquad R=(1-p)^{-1/2}.
$$
Extend the differences by zero at both ends. From (3) we have uniformly
$$
       \|U\|_{C^2}+\|V\|_{C^0}=O(1/n),\qquad
       V'(x)=b_n(x)N_0(x)+O(1/n).                                    \tag{5}
$$
The second derivative estimate uses $T'=aN$, with $a-p$ small even where $b_n$ is large. Insert on the old vertical chart the first-jet extension
$$
    F_1= F+\xi(v)\big[U(x)+L(x,v)\big],\qquad
    L(x,v)=\frac{1}{2R(x)}\int_{x-R(x)v}^{x+R(x)v} V(s)\,ds.           \tag{6}
$$
Take $0\le\xi\le1$ equal to one near zero and supported on a small fixed vertical interval. Choose this interval before increasing $n$, so the integral does not spread a displacement onto the smaller endpoint windows used in (4). Here and below $R$ is evaluated at the chosen clocks. Formula (6) has $F_1(x,0)=C$, $(F_1)_v(x,0)=D$. The extension is $O(1/n)$ in $C^1$ by the two endpoint values of the integral, including when derivatives hit $R$.

We prove the curvature bound uniformly as $n$ tends to infinity. Write $l$ for the outer half width of the support of $\xi$. For fixed smoothing and controls the function $R(x)$ and its first two derivatives are uniformly bounded independently of $n$. At a given point write $V'_\pm=V'(x\pm Rv)$. The three vector second derivatives of $L$ are
$$
 L_{xx}=\frac{V'_+-V'_-}{2R},\qquad
 L_{xv}=\frac{V'_++V'_-}{2},\qquad
 L_{vv}=\frac{R(V'_+-V'_-)}2                                        \tag{7}
$$
up to errors $O(l)+O(1/n)$. Indeed the endpoint derivatives in $x$ are $1\pm R'v$. The extra terms either carry $v V'_\pm$ or involve only $V$ and its integral. In (7) replace $V'_\pm$ by $\beta_\pm N_0(x)$ with $|\beta_\pm|\le A(x,q)$, incurring the same size error. This follows by (5) and the smoothness of the amplitude envelope and the reference normal. No derivative of the rapidly changing phase is required.

In the nearly orthonormal old chart the second form of $F+L$ is therefore, up to those errors,
$$
  B(\beta_+,\beta_-)=
  \begin{pmatrix}
   p+(\beta_+-\beta_-)/(2R)&(\beta_++\beta_-)/2\\
   (\beta_++\beta_-)/2&R(\beta_+-\beta_-)/2
  \end{pmatrix}.
$$
This matrix has operator norm strictly below one for **every** pair in the indicated square. It suffices by convexity to check the four corners. Equal signs give diagonal $p,0$ and mixed entry $\pm A$. Opposite signs give diagonal $p\pm A/R,\ \pm RA$ and zero mixed entry. All four pass as soon as $A<\sqrt{1-p}$. This follows from (2) since $p+\eta\le .9995$. The margin is uniform. The cutoff in (6) takes a convex combination with the old second form, up to errors tending to zero with $1/n$ for fixed $l$, by the first-derivative bound and (5). Take $l$ sufficiently small, then $n$ sufficiently large. The metric also tends uniformly to the old one on this chart, so both principal curvatures stay strictly inside the unit bound. This argument gives a local extension rule for rapidly varying mixed entries of either sign.

Finally take a smooth longitudinal cutoff $\chi(x)$ equal to one on the working region, falling to zero only in the rigid end windows of (4) where $F_1=F$. Within the genuine strip from Section 3 use
$$
                      F_1+\chi(x)\zeta(v)(Y-F_1).                   \tag{8}
$$
Take an even cutoff $0\le\zeta\le1$, identically one near zero and supported in a sufficiently short interval, with $|v\zeta'|+|v^2\zeta''|$ arbitrarily small by a smooth cutoff in $\log|v|$. For fixed $n$ and data the two immersions agree to first order at $v=0$. The difference and its first derivatives are $O(v^2)$ and $O(|v|)$ there uniformly over the parameter set. Consequently (8) preserves the curvature margin by convex interpolation of the two second forms at the common first jet, up to arbitrarily small errors. Derivatives of $\chi$ cost terms tending to zero with the outer width of (8). The change is arbitrarily small in $C^1$. The inner interval where $\zeta=1$ is a fixed open strip, possibly very thin. On it the metric is the exact common metric of (1) throughout the active intervals. At the ends the rigid interpolation in (4) gives the required common transitions to the unaffected vertical walls. This establishes exactness on a connected positive-width passage on each arm and both sides.

## 5. The whole closed family

Apply these changes in the four disjoint wall charts. The strict local curvature bounds just proved are uniform after fixing $\delta$, the smoothed reference and the finite set. Together with arbitrarily small first-jet changes they give the same global normal estimate as in the [live bridge insertion](R940-two-live-transverse-metric-bridges-across-a-closed-four-clock-sphere-with-a-true-moving-wall-on-each-side.md). In detail, nearby pairs on common small graphs are joined by a shortest arc of length $s$ with initial normal displacement at most $\lambda s^2/2$ and chord at least $s(1-O(s^2))$, with $\lambda<1$ uniform. Local graph sizes can be fixed by closeness in $C^1$ to the reference. Off this neighborhood the reference is embedded and has strict normal inequalities at a slightly smaller radius still above one. Compactness preserves them. This also gives injectivity and the strict diameter bounds. The terminal witnesses and their rigid neighborhoods are unchanged.

To see the integral corrections explicitly, retain a narrow equatorial strip inside the common region of (8) on all four walls. Continue it around the low ends of the caps and over the central bridge connections on the original fixed metric. The complete caps and central annulus can also be retained. The true wall width can be decreased uniformly after the four insertions. The complement again consists of four disks. Each new strip has the same area form through all parameters, including the static transitions. On each complementary disk use the three independent interior normal bumps from the rounded construction. Correct the area on that disk and the changes of volume and signed mean integrals accumulated on that side of the marked equator, relative to their initial values. For the latter two one may divide the world integrals along the equator and middle material meridian and assign the change of each part to the corresponding disk. Their sums give the two closed constraints. In using the old bumps the first-variation densities are $1,2H,K$ for the three functionals up to conventional factors and order. The original independent vectors persist uniformly and are untouched by the chart changes.

The area and volume changes tend to zero by first-jet convergence. Changes of mean integral tend to zero by the uniform curvature bound and shrinking support, taking $l$ small and then $n$ large before choosing (8). The implicit function theorem gives arbitrarily small smooth corrections with the prescribed integral values. Use compactly supported area registration on the four disks separately as in the rounded construction. Their areas are fixed and their collars already carry a common metric. This reparametrization has no effect on the fixed labels or their distances. In particular the signs and values in (1) remain material data.

For a chosen loss in the hard-label inequality, start with the rounded construction with a strictly smaller loss as described in Section 1. The new designated labels belong to the old hard pieces. Before the final interior area registration the initial metrics are as close as desired in relative norm to the old initial metric by (5)–(8) and the small interior corrections. At all clocks the differences in endpoint displacements, for two labels, are bounded by an arbitrarily small multiple of the old initial distance. Integrate the differential of the change along an old initial minimizing path, using the uniformly bounded chart comparisons for the fixed compact reference family. This proves the stated inequality. It holds also after area registration since the hard labels are fixed by that operation.

The freely chosen phases here enter genuine smooth families after fixing all the small widths and the finite frequency. They change the two wall germs even for a fixed arm clock. The missing step for a closed isometry remains the joint extension over the four intervening disks.
