# Fixed width for oscillating curvature data on the intersecting closed annuli

**Proved.** Take any finite number $N\ge1$ of the [transverse annuli](R940-closed-hyperbolic-transverse-annuli-with-independent-spatial-poses-on-the-two-turn-sphere.md), any $0<p_-<p_+<1$, and any factor $M>1$. There is a preparation with $0<\delta<p_-$ in which each of the $2N$ crossings may have **any** prescribed longitudinal principal curvature in $[\delta,p_+]$, independently. The orthogonal principal curvature there is $-\mu^2/p$ on the same fixed metric. One still has independent open sets of spatial poses at all crossings. The metrics of the full equatorial band, both whole ends and all closed transverse annuli stay fixed. Each annulus meets the band on two open sets with the same actual hyperbolic metric in both descriptions.

In one motion starting from the preparation, at each crossing a subset of the common overlap of area bounded below by a positive constant has larger absolute principal curvature increased by a factor greater than $M$ and smaller absolute principal curvature decreased by the reciprocal factor. The constant can depend on $N,p_-,p_+,M$. In the construction the frequencies can go to infinity with **fixed** $\mu>0$, positive widths, spatial pose neighborhoods and area lower bounds. The subsets can vary with frequency.

The two moving arms still give smooth embedded spheres with
$$
 D_0<9.982,\quad \inf\operatorname{reach}>1,\quad
 \delta_{\rm mat}>3.022,\quad\delta_{\rm E}>1.509
$$
at the same final pose for the two displacements. One can keep the area form, volume and integrated mean curvature fixed and retain the two-end projection inequalities for all marked labels. There are still $2(N+1)$ disks without a common metric. Increasing the frequency here produces exact changes of second form on the assigned pieces. It gives no estimate approaching zero for the metric error on those disks.

## 1. An existence interval independent of all derivatives of the initial curvatures

The background for the balance law approach includes Gui-Qiang Chen, Marshall Slemrod and Dehua Wang, [*Isometric Immersions and Compensated Compactness*](https://arxiv.org/abs/0805.2433) (2008 preprint, Sections 3–4), and Cleopatra Christoforou, [*Corrugated Versus Smooth Uniqueness and Stability of Negatively Curved Isometric Immersions*](https://arxiv.org/abs/2303.00359) (2023 preprint, Section 3). We give the argument needed for the oscillating smooth data here, including continuity for only weak initial convergence.

Use the [negative curvature equations](R940-more-than-22-units-of-one-negative-metric-including-the-moving-change-of-seam.md), Section 2, for the metric $dv^2+J(v)^2dx^2$, $J=\cosh(\mu v)$, $q=J'/J$. In the unit frame in the order $x,v$, write $a,b,c$ for the second form. Thus
$$
 a_v=b_x/J+q(c-a),\qquad b_v=c_x/J-2qb,\qquad ac-b^2=-\mu^2.       \tag{1}
$$
We can reverse the normal to make $a>0$. Work where $|b|<\mu$. With $i=+,-$ put
$$
 W_\pm=(b/\mu\pm1)/a,\quad
 \lambda_\pm=-\mu W_\mp/J,\quad
 F_\pm=-qW_\mp(1+\mu^2 W_\pm^2),\quad D_i=\partial_v+\lambda_i\partial_x.
$$
The equations are $D_iW_i=F_i$. Take smooth initial values in a compact rectangle in $W_+>0>W_-$. For any larger such rectangle containing the first in its interior the values cannot exit it on a sufficiently short fixed interval, by the supremum bound for the sources while in that rectangle.

In fact the smooth solution exists throughout any bounded interval where this estimate keeps it in the interior. Let $d=W_+-W_-$ and $F=F_+-F_-$. Then
$$
 D_i d=F+d\partial_x\lambda_i,\qquad
 D_i(d\,\partial_xW_i)
  =F\,\partial_x W_i+d\sum_j\partial_{W_j}F_i\,\partial_xW_j.        \tag{2}
$$
In particular the equation for the weighted derivatives is linear with bounded coefficients. Gronwall bounds these derivatives by a fixed multiple of their initial supremum. At each higher order differentiation gives linear equations for that order with bounded lower-order terms by induction. These derivative bounds can depend on the data. Local smooth existence and uniqueness by the characteristic iteration of the cited proof, followed by continuation, now give the assertion for either sign of $v$. The normal and position are recovered by integrating the frame. This also gives smooth dependence on smooth finite-dimensional data for each individual construction. Periodic returning data give a periodic immersion.

For the characteristic $x_i(v;\xi)$ starting from $\xi$ its Jacobian is
$$
 B_i(v;\xi)=\partial_\xi x_i(v;\xi)
    =\frac{d(x_i(v;\xi),v)}{d(\xi,0)}
        \exp\left(-\int_0^v \frac{F}{d}(x_i(u;\xi),u)\,du\right).   \tag{3}
$$
In a fixed rectangle it is bounded above and bounded away from zero **independently** of the initial derivatives.

For later use suppose initially $b=0$ and $\delta/2\le a\le L<1$. The absolute values of the two $W$'s are then in $[1/L,2/\delta]$. On $|v|\le 2$ their changes along their respective characteristics are $O_\delta(\mu^2)$, by taking $\mu$ small in the preceding argument. Their travel distances are $O_\delta(\mu)$. Independently of oscillation,
$$
 a=\frac{2}{d},\qquad
 |b|=\mu\frac{|W_++W_-|}{d}<\mu,\qquad
 -c=\frac{2\mu^2 W_+(-W_-)}{d}.                                   \tag{4}
$$
The last expression divided by $\mu^2$ is the harmonic mean of the two positive absolute values. Thus $a$ is bounded below, $-c$ is bounded above and below by positive multiples of $\mu^2$, and the operator norm of the shape is strictly below one with a uniform margin for sufficiently small $\mu$. In obtaining this last bound we can use $\max(a,-c)+|b|$. The estimates persist with a small slack for sufficiently small $b/\mu$ initially.

## 2. Weak initial convergence gives strong convergence of positions and frames

Fix $\mu$ and a solved interval as in Section 1. Use initial data on the line equal outside a fixed compact interval to the same constant $a>0$, $b=0$. It suffices also to have an open interval of such data through which a periodic problem is cut, with enough room there to contain the characteristic travel on both sides of the cut. Extend by the constants, then restrict back by finite propagation. Choose a fixed $x_0$ inside a region which remains spatially constant. There $b(x_0,v)=0$ throughout, by (1). We assume one fixed strict compact rectangle for all the solutions.

Suppose $a,b$ initially converge weak-* in $L^\infty$ on compact intervals to the initial data of a smooth solution with the same exterior and bounds. Assume the initial position and frame converge at one fixed point. Then the immersions converge in $C^1$ on compact sets to that smooth solution, and the three second form entries converge weak-* there. In particular this permits a fixed oscillation amplitude in the initial entries.

To prove this, the frame equations and compact bounds first give subsequential locally uniform convergence of the positions and frames, with Lipschitz limits. Pass to weak-* limits in (1) for the two linear equations, using their weak formulations including initial terms. The algebraic equation persists too. Indeed the frame equations pass to the limit by uniform convergence of the frame factors. For tangent unit vectors $T,E$ in our order and the unit normal, use
$$
                  d(E\cdot dT)=dE\mathbin{\cdot\wedge}dT .
$$
This identity for Lipschitz frames follows by local mollification. On the right only the normal components contribute by orthogonality, giving $J(b^2-ac)\,dx\wedge dv$. The left side is $d(-J' dx)=J''dx\wedge dv$. Thus $ac-b^2=-\mu^2$ for the weak limits. In particular $a$ is still positive and bounded away from zero.

We prove uniqueness against the specified smooth solution directly. Use the time variable $\tau=\int_0^v J(u)^{-1}du$ and write $j=J'(v(\tau))$. Set
$$
 y(x,\tau)=\int_{x_0}^x a(\xi,\tau)d\xi,\qquad
 P(x,\tau)=\int_{x_0}^x(c-a)(\xi,\tau)d\xi.
$$
Then $y_\tau=b+jP$ by the first equation and the constant region at $x_0$. These are weak identities with the stated initial trace for $y$ by integration of the same equation. In particular $y$ has a Lipschitz representative on compact sets. Its inverse in space $x=X(y,\tau)$ is locally Lipschitz. In the new coordinates put $p=1/a$, $m=b/a$ and write $P$ also for its pullback. We have
$$
 X_y=p,\qquad X_\tau=-m-jPp,\qquad
 P_y=m^2-\mu^2p^2-1,\qquad P(0,\tau)=0 .
$$
The first two identities yield a conservation law. The second equation of (1), tested with $\psi(y(x,\tau),\tau)$ and changed to $dy=a\,dx$, gives the other one,
$$
 p_\tau+\partial_y(m+jPp)=0,\qquad
 m_\tau+\partial_y(\mu^2 p+jPm)=-2jm .                              \tag{5}
$$
Lipschitz compactly supported tests are valid by approximation. The first trace in (5) follows by differentiating the initial inverse $X$ in space. The second comes from $b\,dx=m\,dy$ at the initial time.

Set $z_\pm=m\pm\mu p$. Thus
$$
 \partial_\tau z_\pm+\partial_y((jP\pm\mu)z_\pm)=-2jm,\qquad
 P_y=z_+z_- -1 .                                                    \tag{6}
$$
Use bars for the smooth solution in **its own** mass coordinates anchored at the same $x_0$. Both solutions have equal initial $z$ and agree outside a fixed bounded $y$ interval at all times since the exterior states are spatially constant and equal. On an interval containing the possible differences and zero, the difference $P-\bar P$ and its first spatial derivative are bounded in $L^2$ by $C\|z-\bar z\|_2$, by the primitive formula. Subtract (6), using velocities $jP\pm\mu$ on the left. The residual source on the right is
$$
 -2j(m-\bar m)-j\partial_y((P-\bar P)\bar z_\pm),
$$
of $L^2$ norm at most $C\|z-\bar z\|_2$. It vanishes outside the enlarged interval since there both $P-\bar P$ and $\bar z$ are spatially constant on each exterior side.

These velocities are measurable in time, uniformly Lipschitz in space with at most linear growth. For a scalar conservation equation $u_\tau+(Vu)_y=f$ with such velocity and zero initial trace, one has $\|u(\tau)\|_2\le C\int_0^\tau\|f(r)\|_2dr$ for $\tau>0$. Indeed the spatial flow $Y(\xi,\tau)$ is bi-Lipschitz with Jacobian between $\exp(\pm\int\operatorname{Lip}_y V)$. Test with a smooth compactly supported function of the inverse flow label and time. This is a locally Lipschitz test and the transformed equation is $\partial_\tau(u(Y,\tau)Y_\xi)=f(Y,\tau)Y_\xi$, including the initial term. Integration gives the estimate and the reversed version for negative time. Gronwall in (6) proves equality. Recover $X$ by integrating $p$ from its anchor, then $a,b,c$ by the inverse transformation. Uniqueness of the frame and position follows by their equations and the fixed initial placement, or by taking the relative rigid motion of the two Lipschitz frames, which has both derivatives zero. This proves convergence of the full sequence.

## 3. Realizing the prescribed crossings

Use the stationary preparation in Sections 2–3 of the [closed annulus construction](R940-closed-hyperbolic-transverse-annuli-with-independent-spatial-poses-on-the-two-turn-sphere.md), with its notation $x,v,d_0,\eta$ in each cell. All constants, cutoffs and widths will be fixed before the frequency. Choose $\delta$ sufficiently small for that construction, with
$$
                     0<\delta<\min(p_-,p_+/(4M)).
$$
Choose $\mu>0$ sufficiently small after $\delta$ as specified there and below. The constant equatorial initial data in each wall region are $a=\delta,b=0$ with outward normal. At the center prescribe the original position and frame for now. We will also allow independent small changes of those poses.

Choose a smooth even $2\pi$-periodic real function $\psi$ of mean zero, equal to one on an open neighborhood of zero and satisfying
$$
                   -\delta/(4p_+)\le\psi\le 1 .
$$
For example take a narrow even nonnegative bump with a plateau of height one, subtract its mean and divide by one minus that mean. Let $\chi$ be an even smooth cutoff between zero and one, equal to one on $|x|\le.002d_0$, supported in $|x|<.003d_0$. For the prescribed number $p_i\in[\delta,p_+]$ at crossing $i$, use on the equator
$$
               a(x,0)=\delta+(p_i-\delta)\chi(x)\psi(nx),
                   \qquad b(x,0)=0 .                               \tag{7}
$$
Here $n$ is a sufficiently large positive integer. The values are in $[3\delta/4,p_+]$. The Cauchy curve equations are (1) of the closed annulus construction. Integrate to both sides from the specified pose. With the original pose these are planar integrations, and the tangent angle changes from the preparation by $O(1/n)$, uniformly in $p_i$, by integrating the mean zero wave once. Thus the poses after the support of (7) differ by $O(1/n)$. The three curvature bumps on each circular interval $.004d_0<|x|<.011d_0$ restore the two exterior poses exactly, by Section 1 there. For perturbed poses use all six bumps on each side, including changes of $b$. In that case their amplitudes go to zero whenever $1/n$ and the pose changes go to zero. The corrections are smooth in the prescribed data for each $n$, by the same fixed local inverse for the end poses.

Choose $p_+<L<L_1<L_2<1$. For sufficiently large $n$ and small pose changes the corrected initial $a$ is in $[\delta/2,L]$ and $b/\mu$ is arbitrarily small. Choose $\mu$ so the travel bound in Section 1 is below $.0005d_0$ through $|v|\le2$. We may require there
$$
        a\ge \delta/3,\qquad a\le L_1,\qquad
        \mu^2/L_1\le -c\le 3\mu^2/\delta ,
$$
and a uniform strict shape bound below one by (4). The smallness of the pose perturbations here and below is determined after $\mu$ is fixed. Outside $|x|<.013d_0$ the solution remains the prepared one since both the initial positions and frames there and their domains of dependence are unchanged. By Section 2 the immersions converge in $C^1$ to the prepared wall solutions as $1/n$ and the pose changes tend to zero, uniformly for all the indicated curvature choices. Indeed the corrected data have the requisite weak convergence and can be extended constantly on the line. The initial placements converge. This reasoning applies to every sequence of the parameters in the indicated ranges.

Reflection at $x=0$ keeps $a,c$ even and $b$ odd locally, by the equations, uniqueness and the travel bound, because the initial symmetry holds on a full interval before the correction sites. In particular $b(0,v)=0$ and $c(0,v)=-\mu^2/a(0,v)$ exactly. The first jets converge uniformly also on this line. The signed curvature $c(0,v)$ on it converges weak-* to the prepared one. To see this, write it as the unit normal dotted with the derivative of the unit $v$ tangent along this actual geodesic. The normals and tangents converge uniformly and the derivatives are uniformly bounded, so integration by parts with the limiting normal proves the assertion. This trace argument does not require restricting a weak convergence statement in two variables to a line.

### Returning the closed curve

Use this line at the two crossings of every transverse ring with the signed parameter conventions of Section 2 of the closed annulus construction. In the geodesic Cauchy data with parameter $s$, prescribe the actual signed entry $c(0,v)$ through $|v|\le1.79$, with mixed entry zero. Interpolate the entries smoothly back to the prepared ones by $|v|=1.84$ with a fixed cutoff. These data converge weak-* to the original ones on each half profile. Integrating the initial curve and frame therefore gives uniform convergence, prior to closing. Indeed the frames are equi-Lipschitz and any uniform limit solves the linear frame equations by weak convergence of the coefficients. The endpoints thus have errors going to zero. Use the six smooth corrections on an unchanged circular subarc of each half as in Section 4 there to return the position and frame at the second crossing exactly. The corrections tend to zero in every fixed smooth norm. This yields true smooth periodic data, agreeing on the two crossing germs with the required actual curves and frames. Reserve an additional unmodified open circular interval for the cut of Section 2 above.

Reverse the normal temporarily in solving the transverse problem, so its first entry $a_s$ is positive (the subscript here denotes the chart). The prepared profile has $f\ge\mu^2/(2\delta)$ and a fixed strict upper bound below one. The latter follows from the rounded radius $1.004$, the smoothing and the arbitrarily small profile changes. In the newly assigned crossing portions we have $\mu^2/L_1\le a_s\le 3\mu^2/\delta$. Thus the transverse data have a strict common upper bound $L_3<1$ and lower bound $\mu^2/L_1$ for sufficiently small $\delta,\mu$ and corrections. We may take $L_3$ fixed below one before decreasing $\mu$ further, since the correction sites are on unchanged circular arcs. The mixed entries are arbitrarily small compared to the fixed $\mu$.

For clarity, choose $L_4$ strictly between $\max(L_2,L_3)$ and one. In this chart the absolute values of the two $W$'s start strictly between $1/L_4$ and $L_4/\mu^2$ with a uniform margin. This uses smallness of the corrections and $L_1<L_4$. Take a positive transverse width so small that they stay in this interval. This is possible by Section 1 independently of their derivatives. We may also fit their travel on both sides of the reserved constant interval. Equation (4) gives $a_s,-c_s<L_4$, $|b_s|<\mu$. The earlier choice of $\mu$ can require $L_4+\mu<1$. Consequently this is a whole annulus with a strict shape bound, including the transition along $1.79<|v|<1.84$ where no pointwise convergence of curvatures was assumed. The same weak convergence argument of Section 2 gives $C^1$ convergence to the prepared annulus. Return the normal to the outward choice.

On the overlapping walls use the exact change of charts (4) of the closed annulus construction. The wall solutions expressed in the second chart have first entry strictly negative through $|v|\le1.79$ on the central geodesic. We check that one fixed positive width works for all the overlaps. In the wall frame the bounds above give $c\le-\mu^2/L_1$, $a\ge\delta/3$, and both entries and $b$ are uniformly bounded. In a sufficiently thin fixed strip the change from the exchanged unit directions is uniformly small by the metric coordinate formulas alone. Hence the first entry after exchange is bounded away from zero, still negative, and the other diagonal entry is positive, bounded away from zero. By Gauss the absolute mixed entry is then strictly below $\mu$ with a uniform margin. This gives a fixed compact rectangle for the re-expressed solutions as well. The propagation speeds are bounded, so another fixed decrease of width gives exact agreement through $|v|\le1.75$ by uniqueness and the buffer to $1.79$. No modulus of continuity for the second form was used. In particular all the marked bands can now be chosen with positive widths independent of $n$.

## 4. Closing the sphere with the marked sets

Use the fixed material charts and the cutoffs of Section 4 of the closed annulus construction. Keep the wall changes through $|v|\le1.67$ and taper back to zero before $1.73$. Keep the moving annulus through $|x|\le\eta_1$, taper to the preceding surface by $2\eta_1<\eta$ inside the solved interval, and select $|x|\le\eta_1/4$ on it. In the low part the two solutions are identical. The changes stay in $|x|<.020d_0$. Use the original full low band and terminal caps.

The matching argument needs a curvature bound in the transition regions. On each of the finitely many fixed cutoffs the positions and first jets of the maps being combined converge uniformly to the same prepared values. Their second derivatives are bounded because the shapes are bounded and each uses a fixed smooth metric in the chart before cutting off. Derivatives of the cutoffs multiply only first jet and position differences in the second derivative formula. Thus in the common limiting tangent frame the resulting second form is a convex combination up to $o(1)$ of the input second forms. This also works for the successive cutoffs. It gives a uniform strict shape bound below one on the resulting surface. The convergence here is as $1/n$ and the pose changes tend to zero jointly.

These estimates suffice for reach. On uniformly short chords the uniform first jet convergence gives graph charts of small slope about the first foot. The strict shape bound there gives Hessian norm strictly below one by making the slope sufficiently small, so Taylor's inequality proves the strict normal-chord bound with room. On chords outside those charts compactness and strict reach of the prepared baseline apply. Embedding follows also by the same local graphs and compact separation. The diameter and two endpoint displacements have strict margins and persist by uniform convergence.

Use the integral corrections of Section 5 there in each free disk. Area and volume are continuous under this first jet convergence. Integrated mean curvature converges too by freezing the coefficients of second derivatives at the prepared first jet, then integrating by parts once in fixed charts, as in Section 7 of the [two-turn construction](R940-two-positive-turns-swap-through-a-thick-marked-sphere-with-both-whole-ends.md). The error from freezing is $o(1)$ by bounded second derivatives. All corrections are on unused fixed smooth patches of full variation rank, hence are small in two derivatives. Relative area registration then works as before, fixing open neighborhoods of the selected sets.

For the projection test, the entire equality-path argument of Section 6 of the closed annulus construction still applies. Specifically the prepared baseline, closed supports and selected sets have the same locations, and the widths and common open neighborhoods are fixed. Uniform first jet convergence before registration gives the same limit inequality and equality localization for any alleged violating sequence. Every resulting limiting path lies inside regions with a genuine common metric for the approximants, either avoiding the closed supports or inside the full moving annulus, with the constant path case covered by its common neighborhood. Transport and the actual strict shape bound exclude the violations. Registration preserves this test.

The joint limiting arguments prove the assertions for **all** sufficiently large $n$ and all spatial pose changes in a fixed sufficiently small neighborhood. Otherwise one can take a failing sequence with $n\to\infty$ and the pose neighborhoods shrinking to the original poses. Smooth prescribed time curves give smooth motions for each fixed $n$. At $p_i=\delta$ with unchanged spatial poses the preparation itself is recovered, including its integral values.

## 5. Positive area of the large change

Start with all $p_i=\delta$ and finish with all $p_i=p_+$, keeping the crossing spatial poses unchanged. Use the original two arm motions at the same time. Fix any one crossing. At the initial pose both absolute principal curvatures on the active wall are bounded by $2\delta$ by the constant solution and sufficiently small $\mu$. At the final pose, along characteristics starting where $\chi=1$ and $\psi(nx)=1$ the corresponding $W_\pm$ differ from $\pm1/p_+$ by $O_\delta(\mu^2)$. At a meeting of one of each kind, (4) gives $a>.9p_+$ after the earlier small choice of $\mu$. The larger absolute principal curvature is at least $a$, giving the desired strict ratio since $2M\delta<p_+/2$. The smaller absolute principal curvature has the inverse ratio by $K=-\mu^2$ on the very same material.

We verify an area lower bound for those meetings. On the chosen compact rectangle $\lambda_+\ge v_*>0$ and $\lambda_-\le-v_*$ for some fixed $v_*$, by the strict signs and the fixed positive $\mu$. Choose an open interval $I$ about zero in $|x|<\min(\eta_1/4,.002d_0)$ with $|I|<.02v_*$. From every two labels $\xi_+<\xi_-$ in $I$ the respective characteristics meet exactly once with $0<v<.01$, at a point in $I$ in the common overlap. Indeed their horizontal separation decreases at speed at least $2v_*$ until the meeting, and they both move inward. Let $A_n$ be the labels in $I$ belonging to an open plateau of the wave where $\psi(nx)=1$. A fixed positive fraction of $I$ belongs to $A_n$ for all large $n$, by periodicity. Thus the ordered pairs from $A_n$ have measure $|A_n|^2/2$ bounded below.

At a meeting the absolute Jacobian of $(x,v)\mapsto(\xi_+,\xi_-)$ is
$$
                       \frac{|\lambda_+-\lambda_-|}{B_+B_-}.
$$
It is bounded above independently of $n$ by (3). The area of the meeting set is therefore bounded below uniformly, also in the true metric since its density is $J\ge1$. All these labels are fixed by area registration. The argument applies to all $2N$ crossings at once. The common area bound can be small, but neither the assigned widths nor this bound shrink with the oscillation period.
