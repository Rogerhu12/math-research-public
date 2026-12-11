# R1961 A circular ridge gives a large negative ball at the matched upright phase

We replace the single diagonal sheet of R1953 by **two** faces meeting along an interior curved edge in every opening. With this change one can retain the conclusions of R1953, including sixteen common open saddle charts on the three windows. Their sizes can change. In addition the smooth upright surface now has a genuine intrinsic ball of radius .16 with
$$
 |B(.16)|>1.00179\,\pi(.16)^2 .
$$
There are eight such regions related by symmetry. The global upright upper bound driving R1957 is thus avoided. No bilipschitz or isometry conclusion for the rest of the faces follows from this lower bound.

## Core of the new upright sphere

Start with the uncut upright frusta of R1937, with common flat m. Put
$$
 b=6.14-\pi/2-m,\quad t=(A_0-m)/b,\quad P=\sqrt{1-t^2},
 \quad B=Pb,\quad t_0=\sqrt2 t/P,\quad j=.309,\quad G=\sqrt2/(1-j).
$$
Use height $z$ from the top of the upright waist, so $0\le z\le B$, and write $X=A_0-tz/P$. In each upper quadrant in positive coordinates use
$$
 n=(x+y)/\sqrt2,\qquad u=(x-y)/\sqrt2.
$$
Intersect the old square with
$$
 n+j|u|\le S(z)=\sqrt2 X-g(z),\qquad W=G g .
$$
In this section $g$ is the inset of the ridge, not a surface metric. The cut runs from $(X,X-W)$ through $(X-g/\sqrt2,X-g/\sqrt2)$ to $(X-W,X)$.

Use a decreasing slope $p=-S'=t_0+g'$ and set $g(0)=g(B)=0$. Take p first constant $U=\tan a$, then $p=\tan\alpha$ on a circle of radius $R=2.16$ with $dz=-R\cos\alpha\,d\alpha$, then constant $F=\tan f$. Here $a=.931$ and $a>\arctan t_0>f$. The straight spans are
$$
 l=\frac{(t_0-F)B-R(\cos f-\cos a)+RF(\sin a-\sin f)}{U-F},
 \qquad l_2=B-l-R(\sin a-\sin f).
$$
Both are positive below, so g is nonnegative and concave. The half-width m and final angle f will be adjusted.

## Radius at every new face and cone

For the half cut with positive u put
$$
 d=\sqrt{1+j^2+p^2},\quad v=t+PG(p-t_0),\quad
 \psi=\arccos\frac{P(1+j)/\sqrt2+tp}{d},\qquad
 \beta=\arctan(j\cos\alpha)
$$
where $\alpha=\arctan p$ also on the straights. The outward face normal in $(n,u,z)$ is $(1,j,p)/d$. The two dihedral angles at the x edge and at the central ridge are $\psi$ and $2\beta$. One face curvature is zero and the other on the circle is
$$
 -\frac{1+j^2}{R(1+j^2\cos^2\alpha)^{3/2}} .
$$
Its magnitude is strictly below $1/2$ by the certificate at $a$, which is the worst angle. On the ridge the curvature vector of the edge has norm $1/R<1/2$.

At the x edge one needs only the projection of the edge curvature vector onto incident unit cone directions. The edge lies in the x supporting plane, and the angle $\psi$ is acute because p is positive. Hence the maximum positive projection is bounded by the projection onto the new face normal, or zero. In fact the edge curvature vector is orthogonal to the supporting-plane normal and the other cone generator makes the largest angle with that normal. The new-face projection is bounded by its normal curvature estimate. This does not require the space curve at the side to have curvature at most $1/2$.

The tangent-sequence proof of the R1945 local two-foot inequality applies to both types of edges. For positive limiting coefficients of the two adjacent generators the displacement must limit to the edge tangent. The relevant sum of projections is then the pairing of the edge curvature vector with the normal combination. At an arc end use the two one-sided forms, one of which vanishes. At the two end heights of the entire cut the vertices and straight portions are locally planar intersections. The cutting planes extended past the bottom allow the adjacent waist since both initial slopes are positive. The clearance from both axes is positive. Horizontal contraction and the vertical-axis condition of R1925 still hold, since $j<1$. This gives exterior reach two for the full core and reach one for its unit parallel sphere.

## Both integral constraints

As in R1945 write increments per upper quadrant. The omitted x and y strips each have area element $W\,dz/P$. The pair of new faces has combined area element $\sqrt2 Wd\,dz$. With $E=\arccos(t^2)$,
$$
\begin{split}
 \Delta A_K &= \int_0^B W(\sqrt2 d-2/P)\,dz,\\
 \Delta H_K &=\int_0^B\left[
 \frac{2\psi\sqrt{1+v^2}-E\sqrt{1+t^2}}P+
 \frac{2\beta}{\cos\alpha}+
 \frac{\sqrt2 W(1+j^2)p'}{d^2}\right]dz .
\end{split}
$$
The terms in the second line are the two new side edges minus the old corner, the new ridge, and the two faces. In particular the ridge curvature of the space curve does not replace its dihedral integral. The new face term in increasing angular integration from f to a is $-\sqrt2 W(1+j^2)/(\cos^2\alpha\,d^2)$.

The following box uses both complete terminal quantities in R1949. Write
$$
 \binom m f=\binom{.3011946267}{.2739905740}
 +\begin{pmatrix}
 .0000762601&.0000871903\\
 .0000173645&-.0001604438
 \end{pmatrix}\binom{\zeta_1}{\zeta_2},
 \qquad |\zeta_i|\le1 .
$$
For the upright pair $(\mathcal A,\mathcal H)$ the centre values are in
$$
 [204.930526,204.931281],\qquad[114.204575,114.205199].
$$
The enclosed derivatives throughout the box are
$$
\begin{array}{c|cc}
 &\partial_{\zeta_1}&\partial_{\zeta_2}\\ \hline
 \mathcal A &[.002951,.003050]&[-.000254,.000253]\\
 \mathcal H &[-.000035,.000035]&[.001814,.002185]
\end{array}
$$
Using unrounded bounds the strict outward face signs for the differences from the terminal values have margins $.002241$ and $.001412$. This is the same rectangular degree test as R1953. The full-box checks include $l>.4388,\ l_2>2.420$, minimum $X-W>.016$, $j\cos a>.184$, and
$$
 R(1+j^2\cos^2 a)^{3/2}-2(1+j^2)>.080 .
$$
The minimum width occurs at an endpoint or where $v=0$ by differentiation. Thus these are genuine complete-surface tests.

## A high-curvature disk and the side charts

In the vertical plane of the ridge the circle centre is fixed. Its unit radial direction towards this centre at inclination $\alpha$ is $U_\alpha=\cos\alpha\, e_n+\sin\alpha\, e_z$. At normal angle $\gamma$ from the centre direction the unit parallel points are
$$
 C-(R-\cos\gamma) U_\alpha+\sin\gamma\,e_u,\qquad
 |\gamma|<\beta .
$$
Consequently the first form and Gaussian curvature are
$$
 d\gamma^2+(R-\cos\gamma)^2d\alpha^2,\qquad
 K_G=-\frac{\cos\gamma}{R-\cos\gamma}.
$$
The ball at $(\alpha,\gamma)=(.52,0)$ of radius .16 stays inside
$.37<\alpha<.67,\ |\gamma|<.17$ by the two coordinate costs and $R-1=1.16$. This compact chart has angular clearance from the ends and ridge sides. Keep this region exactly in smoothing, using its local signed distance as in R1945. On this ball $K_G<-.84$. The short-geodesic and Jacobi comparison of R1933 gives the area ratio at least $1+.84(.16)^2/12>1.00179$.

The unmodified ridge here has a different radius from the terminal circular patch. To keep actual common metrics on sixteen open sets one can use the two **side** edges instead. The following small change is made before smoothing and before solving the final degree equations. In the x wall the Euclidean longitudinal coordinate is $s=z/P$ and the y slope in s is $-v$. Its radius on a curved part with variable ridge radius $R(\alpha)$ is
$$
 R_{\rm side}=\frac{R(\alpha)}{PG}
       \left(\frac{1+v^2}{1+p^2}\right)^{3/2}.
$$
At $\alpha=\pi/4$ the choice making $R_{\rm side}=2.01$ is
$$
 \widehat R(\alpha)=2.01\,PG
       \left(\frac{1+p^2}{1+v^2}\right)^{3/2}>2.16 .
$$
Indeed $.341<t<.343$, $.939<P<.941$ and $1.25<v<1.30$ there. In an arbitrarily small angular interval about $\pi/4$ interpolate the radius smoothly upwards to this formula, agreeing exactly on a smaller interval. Use the same procedure on the two sides as given by the single symmetric cut. Retain $dz=-R(\alpha)\cos\alpha\,d\alpha$ on the arc and solve for the two straight spans by the total height and integral of p as before. Changes to the spans and g tend uniformly to zero with the interval width. The face and ridge curvature bounds improve there. The scalar integrals change uniformly by arbitrarily little as well, by the displayed formulas, including the bounded angular face integral. Thus the strict degree margins survive. The high-curvature ball on the unchanged portion of the ridge has only moved rigidly.

Each new side subarc is now a circle of exact radius 2.01 in a supporting plane. The angle on the normal fan has a uniform positive range starting at the plane normal. For example $\psi>.4$ on sufficiently small intervals about $\pi/4$ by its formula. The same calculation as in R1945 gives $d\theta^2+(2.01-\sin\theta)^2d\omega^2$ on a nonempty rectangle, where $\omega$ is the angle of the side circle. Its interval has positive length since $dv/dp=PG>0$. Each side thus has a patch congruent to an interior patch of the terminal R1949 angular sheet. Choose disjoint terminal copies in the same opening, using smaller rectangles as needed.

## Connecting this modification to the full motion

Use the upper straight chamber of R1953, beginning at world height $w+10q$ and ending at $H-q$, for small positive q. Take the fixed chosen m and $\delta=q$ there. The R1953 continuity checks on the underlying core hold unchanged for the slightly enlarged compact range $.300\le m\le.421$ since the same strict limits at zero hold, in particular the limiting excess of the straight angle over $\pi/2$ is less than .4. With the two true affine widths $X(z),Y(z)$, translate the centre of the transverse cut and use
$$
 n+j|u-(X-Y)/\sqrt2|\le (X+Y)/\sqrt2-g(z).
$$
Reset z to zero at the start of the chamber. Use its true height B and $t_0=-(X_z+Y_z)/\sqrt2$, so $g'=p-t_0$. The two faces are still cylindrical graphs since the transverse translation is affine. Their face bounds persist by the strict curvature margin, the central edge has an affine shear tending to zero and both side dihedrals remain acute. The normal cone proof therefore applies. At each of the two chamber ends the extending straight planes are redundant locally since g is zero there and its straight continuation is negative.

To remove the cut, first taper the small radius correction to zero. Then contract the two slope increments $U-t_0,t_0-F$ by a common factor $\lambda$ from 1 to zero. At the upright box we have
$$
 B>4,\quad 1.34<U<1.35,\quad .280<F<.283,\quad
 .513<t_0<.517,\quad t_0-F>.230 .
$$
The straight-span argument of R1953 gives integral subtractions at most $2.16(1.07)^2\lambda^2/2$. This suffices for the second span throughout and the first up to $.70$. Above $.70$ the first subtraction is at most
$$
 2.16\left(\sqrt{1+.28^2}-\frac{1+.28(1.35)}{\sqrt{1+1.35^2}}\right)
 <.48<4(.230)(.70).
$$
The nested clamping argument of R1953 applied to $p/\sqrt{1+p^2}$ bounds the insets by the unscaled ones. The curvature bound is uniform as the slope range shrinks. All the margins persist for small $|k|$. Once the cut is absent return m to the old law and follow R1929 through the remaining motion.

Apply the R1929 smoothing with the uniform tube estimates. At the upright phase retain the exact local distance on slightly enlarged compact high-curvature and side charts described above. These choices are continuous over the box. In particular the side patches can follow their varying angles. In nearby phases their charts are regular positive normal images of smooth edge interiors with angles bounded away from the incident faces, so local distances are again available. Use symmetric choices. Since the two integral maps converge uniformly on the full box by the parallel-volume argument of R1953, the face signs persist with the target supplied by the actual smoothed terminal surface. Thus the continuous smoothed system still has a common zero.

At this chosen zero keep the exact side subcharts rigid on a small upright interval. For detail, the smooth surfaces near zero are normal graphs with graph functions tending to zero in $C^2$ over the central smooth surface. Set the graph function to zero on smaller charts and taper this change off inside their enlargements. This is an arbitrarily small spatial $C^2$ correction vanishing at zero. One may keep the indicated ridge ball in the same way. The charts avoid all network collars. At the terminal ends the congruent charts persist by R1949 with the same constant angular radius. The pair of normal variations of R1953 is available in all three windows, supported away from the selected charts. At the middle, for instance, use two distinct fan angles on the side subarc outside the reserved angular rectangle. The curvature sum and twice the product again give independent variation vectors. These corrections vanish at the matched times and keep their common scalar values on smaller time intervals. The strict reach and initial diameter allowances, both motion witnesses, and the area registration on the complement of the prescribed charts follow exactly as in R1953. Only these three windows have the common whole-surface area form.

## Returned calculations

* The exploration in run 48786324781, job 149987528493, tested 13440 tuples for each of five radii 2.01, 2.08, 2.16, 2.25, 2.36. The respective counts passing the screen were 333, 695, 965, 1150 and 1144. The screen included a radius-.1602 ball requirement. Up to two starts per transverse slope j were refined at each radius with a limit of 120 evaluations. A radius-2.16 fit at $(m,a,f,j)$ approximately $(.301168,.931255,.273972,.308554)$ gave the provisional pair $(204.93092,114.20490)$. Artifact 16523411650 contains `ridge.npz` with SHA256 `0c6c2d0afde78fd686dbf1a1b2a26507a32af9fc0a210fad73170e303d3c9d8e` and `ridge.json` with SHA256 `a10bb1a2111122d3a79229541d67a8ed22ccfbb1dddbb92034ddcd14666141a4`.
* Run 48786953218, job 149989674523, verified the box with the exact decimal $a,j$ in this note. It used the R1953 integer endpoint input and interval method at scale $10^{16}$ on the two integrals above. The centre uses the derivative-oscillation midpoint test and the matrix bounds integrate first-order intervals on whole cells after rescaling $\alpha=f+(a-f)x$. All signs passed on the first 384-cell level. This verifies the unmodified constant-radius formulas. The subsequent radius and smoothing corrections use uniform stability of the strict signs. Artifact 16523407236 contains `ridge_cert.json` with SHA256 `0fc8357096527182c680021a71218b4418657a5ce94e78b52ec3dc21fa19f191`.

The [shared manifest](../notes/r1961-129.json) restores all three Python sources with the R1839 loader. The ridge exploration source is identical in both runs.
