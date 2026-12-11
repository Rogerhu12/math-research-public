# R1945 Sixteen circular saddle strips in the thick counterturn and two free variations

There is a modification of the smooth family of R1929 retaining its entire motion interval, both witnesses, the same initial bound $D_0<9.98$, reach at least $.999$ and the common metric on the hard network. It has the following additional properties.

* On an interval about the upright configuration each of the eight intervening faces contains two circular saddle strips, with a smaller open patch of **each** congruent throughout that interval. In each face one of the patches is also congruent to an exposed saddle patch near both ends of the full motion. These patches can carry the same labels. In the upright portion the sixteen strips contribute more than $\pi$ to total negative Gaussian curvature in absolute value.
* On the upright interval both area and the integral of the sum of principal curvatures can be held exactly constant. This escapes the coupled first variations of R1937. The entire closed surface there can be given one common area form, keeping the full first fundamental form on the prescribed network and the sixteen patches.

The two scalar constraints are imposed locally in time. The construction does not give isometry on the remaining open parts of the eight faces. In particular it does not show congruence of all the larger balls used in R1933.

## A new cut inside each sector

Use the R1925 core, the same $m,\delta$ and the R1929 motion parameter $k$. Work first near zero. On one upper quadrant, strictly above all low corners and strictly below the top, take coordinates in which the core is given by $0\le x\le X(z)$ and $0\le y\le Y(z)$. Here $X,Y$ are the two upper straight widths. Both slopes are negative. This description holds uniformly on closed subintervals of the upright straight range for all sufficiently small $|k|$. At zero the high plane is strictly clear there because the short width is strictly smaller than its waist value. Use the world axes in this argument, with no change at $k=0$.

With $w=1.004/.67$, set
$$
 z_L=w+.15,\quad P=(1+X_z^2)^{-1/2},\quad
 s=(z-z_L)/P,\quad 0\le s\le B=3.60 .
$$
Then $X=X_L-t_xs,\ Y=Y_L-t_ys$. At zero write $t=t_x=t_y$ and use
$$
 A_0=5.09/2-\pi/4,\qquad
 t=(A_0-.42)/(6.14-\pi/2-.42),\quad P=\sqrt{1-t^2}.
$$
We have $.322<t<.324$, $.946<P<.948$, $X_L=Y_L>1.70$, and $z_L+PB$ is below the upright top by more than .36. Replace the rectangle by its intersection with
$$
 x+y\le X+Y-W(s)
$$
and do nothing outside the displayed interval. The two endpoints have $W=0$. The cut is identical in each quadrant with the appropriate signs. Apply the R1925 rotation $J$ for the lower half.

The extra edge on the x wall is parametrized by $(X,Y-W,z)$. In the Euclidean coordinates $(s,y)$ of this plane its slope is $-v$, where $v=t_y+W'$. Take $v$ first constant at $U=t_y+p$, then decreasing along a circular arc of radius $R=2.01$, then constant at $F=t_y-h$. Here $p,h>0$ are two independent controls. More explicitly put $a=\arctan U$, $f=\arctan F$. On the circular part write $v=\tan\alpha$ and $ds=-R\cos\alpha\,d\alpha$ as $\alpha$ goes from $a$ to $f$. With its length in s equal to $b_c=R(\sin a-\sin f)$, the first and last straight spans in s are
$$
 b_1=\frac{Bh-R[\cos f-\cos a-F(\sin a-\sin f)]}{p+h},\qquad
 b_2=B-b_1-b_c .
$$
These are precisely the conditions $\int_0^B v\,ds=Bt_y$, $W(0)=W(B)=0$. Thus $W$ is concave and positive in the open interval.

Near zero take controls near
$$
 p_*=\tan(.93)-t,\qquad h_*=t+\tan(.12).
$$
To return to the original body, use also every positive pair $\lambda(p,h)$ on the segment to zero. At zero control simply omit the cut. We record uniform margins for this operation.

At the upright reference controls $1.015<p_*<1.021$, $.442<h_*<.446$. For the scaled controls the subtracted term in the numerator of $b_1$ is
$$
 R\int_F^U\frac{v-F}{(1+v^2)^{3/2}}\,dv
 \le 2.17\lambda^2 .
$$
The same estimate applies to the numerator of $b_2$ with $Bp$ and integrand numerator $U-v$. This suffices for $b_2$ throughout, and for $b_1$ up to $\lambda=.70$. For larger $\lambda$ the first integral including R is less than 1.04 by enlarging its endpoints to $-.121,1.342$ and taking the lower endpoint for F. This is less than $3.60(.442)(.70)$. Both spans therefore have positive uniform lower bounds. The restriction $W\le\lambda h_*(B-s)$ gives
$$
 X-W=Y-W\ge Y_L-.446 B>.09
$$
at zero. All these margins persist in an open neighborhood of the unscaled controls and for sufficiently small $|k|$, including the whole taper. At the zero end this follows by dividing the two numerators and the common denominator by $\lambda$ before taking limits. Thus all original arms and plates keep positive widths independent of the cut.

There is one refinement in the central time interval. Keep the new x edge $(X,Y-W,z)$ and prescribe the y edge independently. Interchange x and y in the preceding construction with $P_y=(1+Y_z^2)^{-1/2}$, the same two controls, the same height endpoints and span $BP/P_y$ in its own plane. Call the resulting width $\widehat W(z)$. Use a continuous cutoff $\eta(k)$ equal to one near zero and taper it to zero **before** beginning the taper of the two controls to zero. Use the line between
$
 (X,Y-W,z),\qquad (X-W_y,Y,z),\qquad
 W_y=(1-\eta)W+\eta\widehat W
$
as the cut in each slice, retaining the origin side. This agrees with the first cut at zero and when $\eta=0$. With $\eta=1$ both new edges have exact circular portions.

## Thickness at the new edges

At zero define $G(v)=\sqrt{2P^2+(t+v)^2}$. The diagonal sheet has unit normal $(P,P,t+v)/G(v)$ and one zero principal curvature. Its other outward curvature is $2Pv'/G(v)^3$. On the arc the magnitude is
$$
 \frac{2P}{R\,Q(\alpha)^{3/2}},\qquad
 Q(\alpha)=1+P^2\cos^2\alpha+2t\cos\alpha\sin\alpha .
$$
Throughout $[-.12,.93]$ the minimum is at an endpoint and exceeds 1.60. In fact the only interior stationary point is a maximum, as is seen by doubling the angle. Hence the magnitude is strictly below $1/2$. The same strict bound holds on the two edge curves since their curvatures at zero are either zero or $1/R$. On the y wall the edge agrees with the x edge up to reflection at zero. When using $W_y=W$ it is the affine image under the change of the two linear widths. More explicitly its coordinates are $(X-W,Y,z)$ with second derivative $(-v',0,0)$ in s. These bounds persist with a uniform margin by continuity, including the one-sided values at the circle ends. The possible angles of all scaled cuts stay in a compact enlargement of the same interval.

For $\eta\ne0$ the controls stay in a compact neighborhood of the reference pair. The modified y edge still has curvature uniformly below $1/2$. To verify the face bound also when the two arc endpoints occur at slightly different heights, use the parametrization
$
 (X-\tau W_y,Y-(1-\tau)W,z),\qquad 0\le\tau\le1 .
$
Near the two ends in z both widths are proportional to the same distance from the end, so the face is planar there. Elsewhere the widths have uniform positive lower bounds and converge with their first derivatives to the common upright profile along any sequence $k\to0$ with convergent controls. In the second form the mixed coefficient tends to zero since the limiting mixed derivative is in the direction of the ruling. The ruling coefficient vanishes. The remaining coefficient, on any limiting branch, lies between the two permissible limiting upright values. Indeed the second derivatives at an unmatched join use either the circular value or zero in each width, with weights $\tau$ and $1-\tau$ and equal limiting x and y normal components. The same one-sided convex-combination argument applies to the curvature of the y edge under the cutoff. This proves the claimed strict margins for sufficiently small $|k|$.

Here is the normal cone check at these nonconvex bends. On the face the second-order estimate of R1925 follows from the curvature bound, including tangent joins by integrating the bounded second derivatives. On an edge shared by a plane and the new face, a sequence testing an outward cone combination with both coefficients positive in the limit must have limiting unit displacement along the common tangent. Indeed any other direction either fails the tangent inequalities or has strictly negative first-order pairing. For displacements tangent to both, the plane contributes zero as an upper bound. The face term to second order is bounded by half its outward normal dotted with the curvature vector of the edge, times the squared length. This follows by expanding the face as a graph over its tangent plane and differentiating the edge in that graph. At a circle end the same bound uses the larger one-sided projection. More explicitly, along any sequence tending to the join the bound is the maximum of the two limiting quadratic forms on the limiting tangent, by integrating along the projected segment. The edge curvature vector lies in the incident plane. Thus after normalizing the combination, the weighted numerator is bounded by the norm of the combination times the edge curvature bound. The coefficients are bounded since the two incident normals are uniformly independent. When one coefficient tends to zero the individual plane and face bounds suffice. At $s=0,B$ all corners are locally intersections of planes since the new cut first departs into the old rectangle and then returns to it along straight lines. The new plane extended beyond either end is redundant there.

This proves the local exterior radius-two inequality including every new cone. The old estimates away from the cut remain valid. Horizontal coordinate contraction is still allowed, all horizontal normal signs are unchanged, and the vertical axis is still filled. The global two-foot argument and unit parallel-body construction of R1925 therefore give the whole embedded $C^{1,1}$ sphere with reach at least one. The taper keeps Hausdorff continuity even when the extra edge vanishes.

## The transported saddle regions

In the x wall write $e_s=(-t_x,0,P)$, $n_x=(P,0,t_x)$. The circular edge has centre $C_0$ in that wall and expression $C_0-R(\sin\alpha\, e_s+\cos\alpha\, e_y)$. The fan of outward normals begins at $n_x$ and turns toward the circle centre. Adding these unit normals gives
$$
 C_0-(R-\sin\theta)(\sin\alpha\,e_s+\cos\alpha\,e_y)
       +\cos\theta\, n_x .
$$
The available angle at zero is
$$
 \psi(v)=\operatorname{atan2}(P\sqrt{1+v^2},1+tv)
 =\arctan\frac{P}{\cos\alpha+t\sin\alpha}>.72 .
$$
The last inequality uses $P/\sqrt{1+t^2}>\tan(.72)$. Interior fan points have unique feet by the core reach. Their metric and curvature are exactly
$$
 d\theta^2+(R-\sin\theta)^2d\alpha^2,\qquad
 K_G=-\frac{\sin\theta}{R-\sin\theta}.
$$
At zero there are sixteen such strips, two per sector. For example the compact intervals $-.10\le\alpha\le .91$ and $.01\le\theta\le .71$ give total negative curvature in absolute value
$$
 16(1.01)(\cos(.01)-\cos(.71))>\pi .
$$

With controls sufficiently close to the reference pair and $|k|$ sufficiently small the same compact intervals are exposed on **both** edges, since each is a circle of radius R in a supporting plane. The opposite generator changes continuously and the aperture has strict slack. Each rectangle $ .02<\theta<.70,\ .02<\alpha<.77$ is congruent to an interior rectangle of R1933, changing the sign and origin of the angle coordinate if needed. The latter patches persist for $|k|$ sufficiently close to $.67$ by the strict exposure checks on compact subrectangles there, since $R=2.01$ is constant there. No taper is used near those end phases except that the added cut is absent.

## Two independent scalar controls

We verify rank at the upright phase. Use the core quantities of R1937, with changes per sector denoted by $\Delta$. All integrals below use $0\le s\le B$. For the uncut corner the old edge has length factor $\sqrt{1+t^2}$, with exterior angle $E=\arccos(t^2)$. Removing a width W from each side and adding the ruled face gives
$$
 \Delta A_K=\int W(G(v)-2)\,ds .
$$
The two new edges have length factor $\sqrt{1+v^2}$. The face curvature and edge angles give
$$
 \Delta H_K=
 \int\left[2\sqrt{1+v^2}\psi(v)-E\sqrt{1+t^2}
            +\frac{2P Wv'}{G(v)^2}\right]ds .
$$
Integrating the last term by parts, using $W'=v-t$, gives
$$
\begin{split}
 \Delta H_K&=\int[\Psi(v)-\Psi(t)-\Psi'(t)(v-t)]ds,\\
 \Psi(v)&=2\sqrt{1+v^2}\psi(v)
 -\sqrt2(v-t)\arctan\frac{v+t}{\sqrt2 P},\\
 \Psi''(v)&=\frac{2(\psi(v)-\sin\psi(v)\cos\psi(v))}{(1+v^2)^{3/2}}>0.
\end{split}
$$
For the last identity $\psi'=P(v-t)/(\sqrt{1+v^2}G^2)$. Thus every nontrivial cut increases the integrated mean curvature of the unit parallel body. Its change in area is $\Delta A_K+\Delta H_K$.

Put $\lambda_0=p+h$ and $u=p/\lambda_0$. Both integrals are real analytic along the connected open set of admissible controls containing the reference pair and its positive scalings. Near $\lambda_0=0$ with u interior, the apparent singularity in $b_1$ is removable in these variables, since the subtracted integral is $O(\lambda_0^2)$. The straight spans are $B(1-u)+O(\lambda_0)$ and $Bu+O(\lambda_0)$. The arc span is $O(\lambda_0)$ and the leading W is a triangle of height $B\lambda_0u(1-u)$. Consequently
$$
\begin{split}
 \Delta A_K&=(G(t)-2)B^2\lambda_0u(1-u)/2+O(\lambda_0^2),\\
 \Delta H_K&=\Psi''(t) B\lambda_0^2u(1-u)/2+O(\lambda_0^3).
\end{split}
$$
These expansions differentiate term by term. On the arc use $\alpha$ as integration variable on an affinely rescaled fixed interval. The leading Jacobian is a nonzero constant times $\lambda_0^2 u(1-u)(1-2u)$, and $G(t)=\sqrt{2+2t^2}<2$. Thus the Jacobian is not identically zero. By analyticity it has full rank somewhere arbitrarily close to the reference pair. Fix such a pair within all the preceding margins. The full-surface pair $(\mathcal A,\mathcal H)$ has the same rank, by the unit parallel formulas of R1937 and eightfold symmetry.

## Passing the controls through smoothing

Use the R1929 defining-function construction with a radial ambient mollifier and the same prescribed smooth network, shrinking the reserved widths if necessary. The new corners keep uniform clearance from those charts. On a smaller open portion of each of the sixteen rectangles use its own smooth signed distance with cutoff, exactly as for the network. One can instead use the ambient radial smoothing alone on all of them. To preserve the exact metrics displayed above choose the former, using the same rule on slightly larger congruent terminal subrectangles of R1933. All new cutoffs are supported on smooth, uniformly separated, enlarged charts with the corresponding ideal signed distance. In particular in these charts the distance replacement is just the unmollified function. Turn off a rectangle cutoff continuously while the rectangle still has its uniform enlargement, before starting the corresponding geometric taper. Choose mirror and J invariant choices, replicated sector by sector. The estimates on the zero sets and ordered tangent balls of R1929 apply unchanged.

We justify that the full-rank pair still works on smooth surfaces. Only the two control derivatives near the chosen pair are involved. In a fixed tube about the positive level $\operatorname{dist}(x,K)=1$, this distance is continuously differentiable in either control, with derivative
$$
 -n\cdot V(\pi(x)).
$$
Here $\pi(x)$ is the unique core foot, n the direction from that foot to x and V a velocity transporting the solid. For clarity, use the coordinates $u_1=X-x,\ u_2=Y-y$ in each affected rectangle. On rays of fixed $u_1/(u_1+u_2)$ the removed triangle ends at
$$
 u_1+u_2=\left(\frac{u_1}{(u_1+u_2)W_y}
                 +\frac{u_2}{(u_1+u_2)W}\right)^{-1}.
$$
Transport this radial value by its exact increment, cutting the shift off smoothly to zero in a fixed small excess over it. The axis margins make this possible uniformly and the map is increasing on each ray for nearby controls. At the two end heights the velocities tend uniformly to zero since both widths are linear in the distance to the end with strictly positive coefficients. Elsewhere the tangent arc joins give continuous control derivatives by equality of values and slopes. The construction thus transports the compact solid with continuous velocities, extended by zero elsewhere on the solid. Testing a distance minimum on the transported old minimizer and on the reverse image of the new one proves the derivative formula by the unique foot. Continuity holds also in k.

The two derivatives of the defining functions converge uniformly to these derivatives in smaller tubes. For the mollification this follows by continuity. For exact distances near the new rectangles it follows by equality to the unmollified function, including cutoff transitions since the cutoff derivative multiplies an error tending to zero. At the moving hard network the core distance on the reserved neighborhoods and its replacements are independent of the two controls. Hence on the resulting smooth boundaries the control normal velocities converge uniformly in tubular coordinates.

For a normal velocity u the smooth first variations of $\mathcal A,\mathcal H$ are the integrals of u times the curvature sum and twice the Gaussian curvature, respectively. The measures in both variations converge weakly, uniformly along convergent parameter sequences. Indeed integrate a continuous ambient test composed with nearest projection in three fixed outer layers of thickness below $.5$. These integrals converge since the feet converge and the bounding levels have measure zero. In normal coordinates they give the integrals of the test against the coefficients of
$$
 1+s(\kappa_1+\kappa_2)+s^2\kappa_1\kappa_2
$$
by inverting the three layer moments. One may use the layers from depth zero to each of three distinct positive depths. The ideal boundary has the same formula almost everywhere by its $C^{1,1}$ normal coordinates. All measures have bounded variation by uniform reach and bounded area. This proves convergence of both control derivatives, by the velocity convergence. The limiting derivatives are those of the ideal pair, also by integrating the converging derivatives on control segments. In particular at zero the nonzero determinant persists for each sufficiently close fixed smoothing.

Now solve for $(p,h)$ as continuous functions of k near zero, keeping both quantities equal to their smooth values at zero. The parameter version of the implicit function theorem uses only continuity in k and continuous control derivatives. Extend to the full motion by first holding the controls at their two local end values, tapering $\eta$ to zero and finally scaling the controls to zero as above. Take the whole intervention inside the verified small neighborhood of zero. Outside it the geometric motion agrees with R1929. The initial diameter and the two displacement witnesses are unchanged.

## Labels and the area form

Carry labels by the R1929 small-step construction on the network and, on the central interval, on smaller congruent saddle charts inside the exposed rectangles. Work first in a representative sector and replicate. The meridian and belt charts agree over their overlaps. The two interior saddle charts are disjoint closed disks after rounding their boundaries within the larger charts, and avoid the network. On a terminal neighborhood prescribe the corresponding R1933 rectangle to the labels of one of those disks, using the sign of the angle coordinate to preserve surface orientation. The terminal area chart can be enlarged slightly to accommodate the rounded disk. These choices can be joined across each unused time interval. Indeed after transport by the network maps the remaining task is the motion of an interior parametrized disk of a connected sector, away from its boundary. Two such oriented disks with slightly larger charts are isotopic there. Shrink them in their charts, move their centres along a path, identify the small parametrizations by linear interpolation to their derivatives and a path of positive frames, and expand at the other end. The time-dependent velocity extends with cutoff, giving ambient diffeomorphisms of the sector supported off the network. Only one disk in each sector needs this terminal prescription.

On the central interval the eight sectors have equal areas by symmetry. In material coordinates the differences of area forms from the central reference vanish near the reserved network and both interior disks in each sector. The remainder of each sector is connected, and the integral of each difference is zero there. Apply the relative Moser construction independently in each remainder. In detail one may partition the difference into finitely many compactly supported pieces in coordinate rectangles and transfer their integrals along a tree of overlaps by fixed unit-integral bumps. This leaves zero-integral pieces, with compactly supported primitives obtained by integrating first in one coordinate after subtracting its marginal times a fixed bump, then integrating the marginal in the other coordinate. This gives primitives continuous in k. Contract the negative primitive with the inverse of the linear interpolation of the two positive area forms and flow for unit interpolation time. The resulting corrections fix the reserved charts and equalize the area forms. Absorb their end values into the preceding disk-transport construction on the unused intervals. This pays one scalar metric condition over the whole sphere on the central interval. The other metric conditions and their extension to all times remain open.
