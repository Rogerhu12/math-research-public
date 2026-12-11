# R1861 Two long deforming saddle disks on a thick closed four-turn body, with exact area and volume bounds

## Result

Increase the panel period of R1777 to \(d=6.80\), keeping \(w=1.04\), \(w_*=1.043\) and the original rounded turns. The resulting closed spatially \(C^2\) family of spheres has

\[
 9.900504\le D_0\le9.902505,\quad
 \inf_t\operatorname{reach}(F_t)>.995,\quad
 \delta_{\rm mat}>2.04,\quad \delta_{\rm E}>.49.
\]

The last two bounds hold at the same final time. Each pole contains a moving true saddle with material semiaxes \(2.30,.08\), an open continuation and a fixed metric, including the centre. The long axis rotates through a quarter turn. Together the two ellipses and the full moving belt have fixed material area between 57.732105 and 57.732107 and a common first form.

The two complementary annuli have a quantitative obstruction. Their initial and final areas differ by more than 27.42. For **any** registration of these annuli the two metrics cannot both lie within relative spectral error .10354 of one fixed metric. The result gives a thick geometric assembly and an explicit amount of area that a successful new closure must change. It does not give the required common metric.

## The actual centre body

Use R1777 with the changed d. In particular let \(k=\sin\gamma,\ h=\cos\gamma,\ c=1/\sqrt{1+k^2},\ s=kc\), with \(\gamma\) going from \(-\arcsin(.7)\) to \(\pi/2\). Put

\[
 q=|k|,\quad \beta=\arccos(h/\sqrt2),\quad
 S=\beta+.0001,\quad m_0=M-\sin\beta\in[0,.0001].
\]

M is the actual smoothed profile endpoint. All the belt extension, injectivity and support arguments of R1777 hold, since increasing d increases the horizontal clearances. The first form on \(X\bmod4d, |Y|\le w\) remains \(dX^2+dY^2\). Use the original \(J(x,y,z)=(-y,x,-z)\).

The following polytope approximates the **interior unit-ball centres**. Define

\[
 a_0=d/2-c S,\quad E=q c S+w_*,\quad
 A=a_0+q E,\qquad B=a_0-q E,\qquad C=hE,\qquad V=E/c.
\]

For \(k\ge0\), take the convex hull P of the rectangles

\[
 [-A,A]\times[-B,B]\times\{C\},\quad
 [-B,B]\times[-A,A]\times\{-C\}.
\]

For negative k interchange x and y. At \(h=0\) use the same convex hull in the plane. These constants A and B denote the two rectangle semiaxes in this note.

In the first turn, the exact inward centre in the orthonormal frame of R1777 has coordinates

\[
 \big(\sqrt2 a_0+hc m_0+
       [a_{\rm turn}(u)-\cos\varphi(u)+\cos\beta],\
       v,\ m(u)-\sin\varphi(u)\big)
\]

along \(p,R_{\rm rule},D_{\rm turn}\), with \(v=ku+Y/c\). Its distance from
\(\sqrt2 a_0 p+vR_{\rm rule}\)
is below .0004 by R1777, since the first-coordinate excess is at most .0003 and the last magnitude is at most .0001. The whole interval \([-V,V]\) is reached by v on the enlarged turn. The endpoints of these four ideal segments are precisely the eight rectangle vertices, by \(R_{\rm rule}=\sqrt2s\,q_{\rm frame}+ch\,e_z\) and the quarter turns with alternating signs. Each flat-panel centre is a convex combination of turn-end centres. Consequently the convex hull of all actual belt centres is within Hausdorff distance .0004 of P.

## Large protected polar rectangles

Use the smooth positive height

\[
 L=h\left(\sqrt{s^2+10^{-8}}\,S+w_*\right)+m_0.
\]

Every belt centre has height of magnitude at most L. Indeed in a turn its height is
\(ch v-\sqrt2s(m(u)-\sin\varphi(u))\);
the bound follows from \(|v|\le V\), and interpolation covers the panels.

Add a horizontal rectangle of semiaxes \(2.435,.122\) at height L. Orient its long axis along x for \(k\ge.08\), along y for \(k\le-.08\), and rotate smoothly between these poses in the remaining interval. Also add its J image below. Let K be the convex hull of the two rectangles and the belt centres.

We verify the support conditions before taking a parallel body. In the upper long and short horizontal directions the panel half spaces allow coordinates of magnitude at most

\[
 a_0+qE,\qquad a_0-qE-.00016
\]

respectively. More precisely these are sufficient limits. For \(k>0\) the inequalities are
\(h|x|-kL\le h a_0+\sqrt2 c m_0\)
and \(h|y|+kL\le h a_0+\sqrt2 c m_0\).
Use \(0\le L-C-m_0\le.00016h\) and \(\sqrt2 c\ge q\). The same bounds with swapped axes apply for \(k<0\). The endpoints \(h=0\) satisfy the original inequalities directly.

The rational enclosures below give \(A>2.614\), \(B>.131\) throughout. During the axis change \(q\le.08\), one even has \(B>2.49\), since \(B=d/2-S/c-qw_*\), \(\beta<.79\) there and \(1/c<1.004\). The latter trigonometric inequality follows from \(2\beta=\pi/2+\arcsin(q^2)\). The entire rotating rectangle lies in the disk of radius 2.44. It therefore satisfies both panel inequalities even during the change.

The sum of the absolute horizontal coordinates of each added centre is at most \(2a_0\). Its projection on the diagonal p of every turn is thus at most \(\sqrt2a_0\), below or equal to the supporting endpoint coordinate of that turn. The two neighboring panel inequalities now imply all intermediate supports by the proof of (5) in R1777. The lower rectangle is handled by J.

Both new rectangles lie over the corresponding rectangles of P, with height error at most .00026. In particular

\[
   d_{\rm H}(K,P)<.0004.
\]

The body \(K+\overline B_1\) retains the exact enlarged belt, and its boundary is horizontal at heights \(\pm(1+L)\) over the interiors of the two added rectangles. These open patches are separate from the belt, as can also be seen by the belt centre formulas. In a turn the inward centre has diagonal component at least \(\sqrt2 a_0\), larger than 2.44. A panel centre lies on its panel support plane. For \(h>0\) each new rectangle satisfies the corresponding horizontal limits strictly. At \(h=0\) the upper belt plates have horizontal radius at least \(3.4-1.043=2.357\) in the **short** coordinate of the upper rectangle. The low plates are separated vertically. The bottom is its J image.

## Smoothing, active disks and the whole tube

The origin belongs to K by J symmetry. Apply the common distance smoothing of R1781 to \(K+\overline B_1\), protecting the belt through \(|Y|=1.04\) and the closed rectangles of semiaxes \(2.43,.120\). All these patches have open extensions in the smooth regions just proved. More explicitly the distance to K is smooth near each protected patch by its exterior supporting normal coordinates. A smooth space-time cutoff keeps it exact there and interpolates to convolution elsewhere. As in R1781, on the transition support convergence through the two spatial derivatives makes all differentiated cutoff errors arbitrarily small. The smoothed unit level can be chosen within .00001 in radial distance of the original level, with principal curvature magnitudes below 1.001 and outward support \(F\cdot n>.999\). The support follows also by \(C^1\) convergence and the original unit interior ball about the origin.

In upper rotating coordinates insert the exact saddle

\[
 \begin{split}
 &\kappa=4\cdot10^{-8},\quad a=(1+t)10^{-5},\quad b=-\kappa/a,\\
 &I_d(v)=\int_0^v\sqrt{1-(\kappa+d^2)u^2}\,du,\\
 &F=(I_a(x),I_b(y),1+L+(ax^2+by^2)/2),\\
 &x^2/(2.30)^2+y^2/(.08)^2\le1 .
 \end{split}
\]

Use its actual J image below. The exact open extension has the Cartesian metric
\(dx^2+dy^2-\kappa(x\,dx+y\,dy)^2\).
Its Gaussian curvature is \(-\kappa/[1-\kappa(x^2+y^2)]^2\), and its centre principal curvatures change with t. The ellipse is a fixed material domain.

To make the physical transition, express the added height f as a graph over \(u=I_a(x)\), \(v=I_b(y)\) in the rotating rectangle. Multiply f by the product of two cutoff factors, each one on the inner interval and zero beyond the outer interval, with the respective pairs of half lengths
\((2.31,2.43)\) and \((.081,.120)\).
Use the decreasing quintic \(1-10s^3+15s^4-6s^5\) on each normalized transition. This is spatially \(C^2\) and leaves an open neighborhood of the exact ellipse unchanged.

Here are direct derivative allowances. Throughout the rectangle \(|x|<2.431,\ |y|<.121\) and both horizontal derivatives of the one-dimensional I maps exceed .99999. Consequently

\[
 |f|<.000060,\quad |f_u|<.00005,\quad
 |f_v|<.00049,\quad \|D^2 f\|<.0041 .
\]

For the Hessian use the diagonal entries \(a/I_a'(x)^4\) and \(b/I_b'(y)^4\). The quintic has derivative magnitude at most 1.875 and second derivative magnitude below 6. The product cutoff has component derivative bounds 16 and 49 and Hessian norm below 4800 by the row sums, including the product of the two first derivatives off diagonal. The final height g satisfies

\[
 |g_u|<.00101,\quad |g_v|<.0035,\quad
 \|D^2g\|<.35.
\]

Thus the whole changed patch has principal curvature magnitudes below .35. Its outward support is greater than .997 by the lower bound

\[
 \frac{1-.000060-2.43(.00101)-.120(.0035)}
 {\sqrt{1+.00101^2+.0035^2}}.
\]

Multiplying g by any scalar from zero to one preserves these estimates. The surface remains a radial embedding. Indeed the radial projection stays a local diffeomorphism of the parameter sphere and its degree stays one.

The resulting closed sphere has a full normal product through .996. For each signed offset \(\sigma\) of magnitude at most .996 the factors of the normal differential are positive by the curvature bounds. The new support \(F\cdot n+\sigma\) stays positive, so the radial projection again has degree one and is a diffeomorphism. On each fixed ray the radius increases strictly with \(\sigma\), since differentiating and taking the scalar product with n gives radial derivative \(1/(n\cdot e_{\rm ray})\). This excludes all distinct-parameter normal collisions. Every nearest point to the closed surface lies on a normal, proving the asserted reach.

As in R1781 one obtains a single material sphere by extending the velocities of the prescribed directional maps of the enlarged belt and both saddle ellipses to the direction sphere. Use cutoffs on their disjoint open extensions and integrate the resulting field. The radial parametrization composed with that flow preserves the required material data everywhere on those pieces. The registered annuli are included in this statement of geometric existence.

## Whole-body enclosures

Write \(\Omega_t\) for the resulting solid. The support function comparison for convex bodies and the .0004 bound give the corresponding parallel-body inclusions for the unsmoothed body. The smoothing and height graph change displace its boundary by less than .00007. The same signed inclusions with a .00007 loss follow by following the boundary homotopy, since points outside the traversed boundary keep their inside or outside status. Thus with \(e=.0005\),

\[
 P+\overline B_{1-e}\ \subset\ \Omega_t\ \subset\
 P+\overline B_{1+e}.                                       \tag{1}
\]

This yields the actual diameter estimate from the two candidate vertex distances

\[
 D(P)=\max\{2\sqrt{A^2+B^2},\sqrt{2(A+B)^2+4C^2}\}.
\]

These are the diagonals in a single rectangle and the maximum distance across the two rectangles. The bound \(D(P)+2\pm.001\) applies to the actual surface. It avoids replacing P by a ball about the origin.

For an outer offset p of P the volume polynomial is

\[
 W(p)=V_P+S_Pp+M_Pp^2+\tfrac{4\pi}3p^3 ,
\]
\[
 \begin{split}
 V_P&=8C(a_0^2-q^2 E^2/3),\\
 S_P&=8AB+16a_0 E,\\
 M_P&=4[A\alpha+B(\pi-\alpha)+2\beta V],\qquad
 \alpha=\arccos q.
 \end{split}
\]

For \(C>0\), horizontal sections at \(z=C u\) have half lengths \(a_0\pm q E u\), giving the volume by integration. The four side trapezoids have parallel bases \(2A,2B\) at distance \(2E\) in each face. For the quadratic coefficient take half the sum of edge length times exterior angle. Four edges of length \(2A\) have angle \(\alpha\), four of length \(2B\) have angle \(\pi-\alpha\), and the remaining four of length \(2V\) have angle \(\arccos(-q^2)=2\beta\). These parallel-volume formulas follow by splitting the outer layer into face prisms, edge sectors and spherical vertex sectors. At \(C=0\) they follow by continuity of the compact convex bodies and their offsets.

Let \(W_\Omega(p)\) mean the volume at signed offset p, using erosion for negative p. For \(|p|\le .9\), monotonicity under dilation and erosion in (1) gives

\[
 W(1+p-e)\le W_\Omega(p)\le W(1+p+e).
\]

Eroding a convex parallel body by a smaller ball simply subtracts the radii, by the supporting half spaces. The normal product and Gauss-Bonnet give the exact identity

\[
 W_\Omega(p)=\operatorname{Vol}(\Omega)+\mathcal A p+
           \mathcal M p^2+\tfrac{4\pi}3p^3 .
\]

Here \(\mathcal M\) integrates the half sum of principal curvatures with positive sign on a convex sphere. Taking the odd difference and the second difference at \(p=0,\pm.9\) bounds the true area and total mean curvature, including both transition regions. This also bounds any other closed spherical filling within (1) that has reach greater than .9.

The proof of (1) and the two body formulas use distinct thickness allowances. The radial support controls the entire actual normal tube. The inclusions alone allow the following integral bounds once that tube is known.

| phase | diameter | area | volume | integrated mean curvature |
|---|---|---|---|---|
| initial | [9.900504,9.902505] | [203.750049,203.987881] | [210.489094,210.692964] | [53.870735,54.386682] |
| \(k=0\) | [9.682511,9.684512] | [189.587418,189.809505] | [198.854292,199.043992] | [51.734053,52.215011] |
| final | [10.889126,10.891127] | [176.119477,176.326591] | [127.779477,127.955701] | [52.320402,52.768088] |
| all times | [9.669171,10.992118] | [165.220389,206.127252] | [123.204589,221.156649] | [26.586558,78.875820] |

In particular the initial area test \(428\pi(D_0/10)^2/3\) has threshold at least 439.326096. The two actual initial and terminal diameters differ by more than .9866, proving the stated image discrepancy under every Euclidean registration. The R1777 material witness still gives a displacement greater than \( .277+1.7w>2.04\), since d cancels from the two radii difference.

## A free-area obstruction independent of registration

The hard area is

\[
 A_{\rm hard}=27.2(2.08)+
 2\int_{\rm ellipse}\sqrt{1-\kappa(x^2+y^2)}\,dx\,dy.
\]

The integrand lies between \(\sqrt{1-\kappa(2.30)^2}\) and one. Let \(A_i,A_f\) be the two total endpoint areas. If a single metric on the free annuli gives relative spectral errors at most \(\eta<1\) at each endpoint, the corresponding area density ratios lie in \([1-\eta,1+\eta]\). Hence

\[
 \eta\ge\frac{A_i-A_f}{A_i+A_f-2A_{\rm hard}}>.10354 .
\]

This rules out all registrations within the stated thin parallel shells with the prescribed hard data and required reach. A change of free *shape* outside those shells is essential. In particular exact metric control of the belt and two open polar neighborhoods, together with a verified global tube, leaves a substantial unsolved condition.

## Native rational record

The native certificate covers \([0,1]\) in q by 256 closed equal intervals and also evaluates the three individual phases shown above. It uses outward rational rounding at denominator \(10^{13}\), integer square root, and bisection for inverse cosine with the degree 20 and 22 alternating cosine bounds on \([0,1.6]\). The displayed bounds are rounded outwards to six decimal places.

The immutable trigger is cae1c2f321dfde05e7418f122c1fdb5c884cf08e, run 48751036140, job 149866559060. It read main d58b89d66421a9cd2fcc4838a51937b2974ab166 at 2026-12-11T09:07:13Z with all three governing README blobs unchanged. Artifact 16503625857, spatial-hull-certificate-109, has 33,531 bytes and ZIP SHA256 cbe9cb7c4c981f978d3bf96fc01c3af97fef4c86b52346c63e5635602e00a7c6. The standard-output SHA256 is 8551896dfdcc8f40255e9d187fb6d682e3b603dd973fa999fe4fa445314f0d19.

The 4,151-byte source hull_certificate.py has Git blob 1f5c4ded51fe9f760e8cb11979e888e85b709085 and is recoverable using notes/r1861-native-sources.json and scripts/r1813/restore_cpp_workflow_sources.py. The calculation verifies the intervals and numerical comparisons. The smoothing, support and global tube arguments above are analytic.
