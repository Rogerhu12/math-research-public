# R1905 A reversing belt with a genuine counterturn before the straight and full two-sided bounds on both polar crosses

## What is constructed

Use the geometry and material strip coordinates of R1885, now with
\[
 d=5.09,\quad Q=.67,\quad w=1.004/Q,\quad -Q\le k\le Q,\quad L=6.14 .
\]
There is a continuous spatially smooth motion of the complete belt and eight meridian strips, four crossing at each pole in a positive flat neighborhood. All these pieces together have a single exact material first form. The initial diameter of this assembled part is below 9.98. The opposite interior and exterior normal balls on all ordered pairs of these pieces satisfy (1) of R1889 for any fixed radius below one, for example .999. The displacement of the material measured modulo all rigid motions exceeds two on a final interval. The varying-radius argument of R1885 allows image changes at the same time, even if further patches are added.

The corrected profiles change the period, inclination range and end geometry of the old belt and introduce a turn of the opposite sign before the approach to the straight. The new geometry passes the finite cross-pair tests described below in the ideal circular limit. Neither these finite tests nor the continuum normal-ball proof supplies the eight remaining faces. Their common metric, contribution to the initial diameter and effect on the normal tube remain open.

## Full joining equations

Use all notation in (1) of R1885, in particular \(q=|k|\) and the genuine R1777 smooth turns with \(0\le e\le .0001\). The changed quantities are
\[
 m=.006+.414(1-(q/Q)^2),\qquad
 \delta=.72\sin^2(\pi q/Q).
\]
Use the same two positive turns on the long branch. Thus the final horizontal length is m, the intermediate straight has length \(b_l=L-a-m\), and the pole height and intermediate inclination satisfy
\[
 H=C+\sqrt{b_l^2-(A-m)^2},\qquad
 \cos T_l=(m-A)/b_l .
\]
The pole itself is at height \(H+1\).

On the short side start at the true short mouth in direction a. First turn clockwise from a to
\[
 v=\min(T,a)-\delta .
\]
Then turn counterclockwise from v to T, proceed straight for length b, continue counterclockwise to \(\pi\), and go horizontally for M to the pole. All nonzero bend magnitudes before smoothing are one. For \(0<q<Q\) both of the first two turns are present. Set
\[
 X=O-2\sin v,\quad V=Z+2\cos v,\quad G=L-\pi-a+2v .
\]
The first turn is about the exterior centre \((O,Z)\), and the second about the interior centre \((X,V)\). Exact joining amounts to
\[
 b=(G-X)/(1+\cos T),\qquad M=X+b\cos T,\qquad V+b\sin T=H . \tag{1}
\]
This follows by translating the interior centre on the straight to \((M,H)\) and summing all lengths. At \(q=0\) the two profiles agree, since the long solution also solves (1) with \(M=m\). The symmetry exchange through zero therefore works as before.

On either smooth portion write \(v'=1\) or 0 for the derivative in T. On \(b>0,\ 0<v\le T<\pi\),
\[
 \begin{split}
 b'&=2v'\frac{1+\cos v}{1+\cos T}+b\tan(T/2),\\
 M'&=2v'\frac{\cos T-\cos v}{1+\cos T}-b\tan(T/2),\\
 (V+b\sin T)'&=b+2v'(1+\cos v)\{\tan(T/2)-\tan(v/2)\}.
 \end{split}
\]
In particular the height increases strictly on the positive branch and M decreases. Also \(G-X\) is nondecreasing. The two one-sided formulas for values agree at the switch, so a bracket with positive b at its lower end is sufficient for unique continuous joining.

## Bounds covering all phases

The outward integer certificate below covers 261 closed parameter intervals with the full independent excess e. Here is a subset of its union bounds:
\[
\begin{array}{c|c@{\qquad}c|c}
 B &>.3153 & a_0 &>1.6988\\
 A &(1.7594,3.0831)&C &(1.4985,1.6705)\\
 O &(2.5593,3.7597)& Z &(1.4964,2.0342)\\
 C-q &>.8629 &Z-q &>1.3589\\
 H &(3.8111,5.4291)& b_l &(3.8263,4.1493)\\
 T &(.4823,1.9036)&v &(.4821,1.5894)\\
 b &(.0104,4.1865)&M &(.3880,1.6630).
\end{array}
\]
For \(q=Q\) one has \(3.8121<H<3.8124,\ 1.6434<M<1.6438\) and \(.5214<T<.5251\). All angular brackets start with b positive and negative height residual, and end with positive height residual and positive M. The certificate uses the arithmetic of R1885 and a rational interval hull of the two endpoints of each sine range, adding the internal maximum when necessary. The minimum defining v is evaluated outwards. The trials in ordinary precision supply only candidate angles. All the sign tests are on their integer enclosures.

These bounds imply positive plate margins, a genuine open belt extension and a positive height at every upper mouth. The quadrant and embedding arguments of R1885 apply. All radii remain positive before the final horizontal segment, since \(O>2\) on the initial negative bend, \(X>0\) on the next positive bend and \(M>0\) at the last turn. As there, the heights increase up to the horizontal portions.

## Preserving exact positions during smoothing

Use the angle convolution of R1885 with a short initial straight and constant angle extensions. Allow the same arbitrarily small variation of the last positive bend radius. The endpoint controls are the straight inclination and the final horizontal length. On the long branch the original proof applies. For the short branch an extra point is needed because the derivatives at \(T=a\) can differ.

Denote the final horizontal length control by W. At zero regularization the radius at the end is
\[
 X+(G-W)\cos T-W
\]
and the height is \(1+V+(G-W)\sin T\). The radius derivative in W is \(-(1+\cos T)\). Eliminate W locally to make that radius zero. The remaining derivative of height in T is the strictly positive last expression after (1), on **both** sides. These strict inequalities persist uniformly in sufficiently small neighborhoods when the regularization is small. Indeed on either side the angle before convolution is affine in arclength on finitely many intervals, with bounded derivatives in the controls on the pieces. The intervals have continuously moving endpoints with bounded one-sided derivatives. Differentiation through the moving cuts gives no jump term since the angle is continuous. The indicator functions in these derivatives change by \(O(\eta)\) in \(L^1\) under convolution of support of size \(\eta\), including when an interval shrinks to zero. The added initial straight and the change of final radius also have vanishing \(L^1\) effect on these one-sided derivatives. The position equations therefore converge with their one-sided derivatives. Monotone elimination and the intermediate value theorem now solve the two equations continuously, including across the switch. The first two turns can be absent when required at \(q=0,Q\). At zero the same positive-bend solution continues on both axes, since \(T_l>\pi/2=a\).

A sufficiently small uniform extrusion on each vertical plane gives the actual metric \(ds^2+du^2\) in the strip arclength and signed transverse distance. The flat overlaps, affirmative width argument, J copies and the preservation of the true material coordinates at both ends are as in R1885.

At the initial phase the counterturn parameter is zero. The five squared-diameter comparisons of R1885 for unit inward centres apply because \(T<\pi/2,\ 0<O-2h<M\). Their largest diameter bound is below 7.97366. Adding two and choosing small regularizations and widths gives the stated strict bound. The belt labels \(X=0,2d,\ Y=w\) give the half-change of distance \(2Qw=2.008\). On a final interval one may use the strictly varying radius on the interior of a positive bend. Its fixed positive area carrying a constant varying curvature invariant rules out congruence with the initial compact image except at finitely many times, by R1885.

## The full normal comparisons on this new assembly

Use the outward normals and limiting unit centres of R1889. We give the changes to that proof, including the additional positive turn after the clockwise bend. In the following let \(U=P-n,\ V_o=P+n\), reserving V for (1). Use
\[
 Y_0=O-2h,\quad C_s=Z-2q,\quad p=B+2qw,\quad k_*=2qcS .
\]
In the short section put \(V_0=(O,Z)\) and \(T_\alpha=(\cos\alpha,\sin\alpha),\ n_\alpha=(\sin\alpha,-\cos\alpha)\). The interior centres along that arm consist successively of
\[
 V_0-2n_\alpha\ (v\le\alpha\le a),\qquad
 V_0-2n_v+uT_T\ (0\le u\le b),\qquad
 (y,H)\ (0\le y\le M).
\]
Stationary intervals at these centres are included.

### Branch pairs

For a single arm it suffices to compare the first negative bend with the later nonnegative-curvature portion, since the latter has monotone inclination of range at most \(\pi\). The first exterior centre \(V_0\) is separated from all the interior centres by projection on \(n_v\) after the first bend, since \(n_v\cdot T_T=\sin(v-T)\le0\). In the opposite order, the exterior centre on a later bend or straight minus a first interior centre is
\[
 2(n_\gamma+n_\alpha-n_v)+uT_T .
\]
Here \(u=0\) for the first positive bend, otherwise \(\gamma\ge T\). The norm of the parenthesis is at least one by the identity of R1889 with v in place of the original straight angle. Its projection on \(T_T\) when \(u>0\) is
\(\sin(\gamma-T)+\sin(\alpha-T)+\sin(T-v)\ge0\),
because \(0\le T-v<\pi/2\). The final horizontal exterior centres clear every interior centre vertically.

For perpendicular branches the added arc has exterior radius
\(O-2\sin v+2\sin\gamma,\ v\le\gamma\le T\).
It is at least O if \(T\le\pi/2\). Otherwise its minimum is at one of the endpoints, and the certificate gives \(O-2\sin v+2\sin T>2\). On the following straight with \(T<\pi/2\) that radius increases further. The projection argument in R1889 for straights with \(T\ge\pi/2\) and the subsequent turns still uses the terminal interior centre \((M,H)\) and normals with nonnegative vertical component. The first long bend has exterior radius greater than two, using \(A+2h>2\) and \(A+2(H-C)/b_l>2\).

For lower against upper branches, the two vertical tests are
\(2(Z-q)>2.71,\ 2hw>2.22\).
For the low part of the long first bend the largest possible short interior radius is now bounded by \(\max(Y_0,M,O-2\sin v)\). Its gap from \(A+2h\) is at least two. For the first two terms use \(2(qw+h)\ge2\) and \(A+2h-M>2.88\). For the last term, if \(T\le\pi/2\) it is already at most M. Otherwise the gap is \(2(qw+\sin v)\). Since \(\pi/2-\delta\le v\le a\), one has \(\sin v\ge\min(h,\cos\delta)\). For \(q\ge .17\) use \(\cos(.72)>.751\). For \(0\le q\le.17\) use
\(1-\cos\delta\le\delta^2/2\le127q^4\le qw\).
This completes the branch comparisons, including reflection to opposite signs.

### Belt against exterior branch centres

The belt supports (3) in R1889 and the ideal centre error below .0004 hold by the same R1861 formulas, now with \(B>.3153\). The belt-belt support argument and the comparison with long exterior centres apply unchanged, since \(H-C>2.27\) and the transverse gap for a belt interior centre above C is now greater than .31.

For an exterior centre of the short branch one still has height at least Z. Up to inclination a on the first positive turn its projection on \(n_a\), relative to the short mouth interior centre, is at least two. This follows by integration from v through angles no larger than a. For inclinations from a to T when \(T\ge a\), this relative vector is \(2(n_a-n_v+n_\gamma)\), with both projections on \(n_a,T_a\) nonnegative. The same comparison with \(T_a\) holds on the following straight since \(T-a<\pi/2\). Its radial coordinate remains at least \(Y_0\): for \(T\ge\pi/2\) the certificate gives \(M+2\sin T-Y_0>.51\). For \(T\le a\) the projection on \(n_a\) is nondecreasing on the straight. On the last positive bend it is enough to continue this argument up to the vertical tangent, because thereafter the height is at least H. Thus, as in R1889, all belt interior centres with \(z\le C_s\) are separated: those with \(y\le Y_0\) by the same-branch comparison, and the others by these two projection bounds and the high supporting plane. For \(z>C_s\) the transverse comparison uses
\(p^2+(2-k_*)^2>6.12\), so the .001 allowances in R1889 suffice.

### Interior branch centres against the exterior belt

For the long branch the two checks in the corresponding section of R1889 are now
\[
 3a_0-(q/h)H-m>1.63,\qquad
 a_0-qw+.32q^2 c+2h-2>.298 .
\]
For the second, the normal component in the short direction if \(n_x<n_y/2\) has lower bound h when h is at most the component at the other endpoint, and otherwise the bound
\(4/(3\sqrt2\sqrt{1+1/(9c^2h^2)})\).
For clarity this latter bound need not exceed h at small q. Uniformly the component is above .74, since \(q\le.67\). To use a uniform bound in that case, if \(q\le.60\) write
\(a_0-qw+2(.74)>1.6988-.60(1.499)+1.48>2.27\).
If \(q\ge.60\), \(h\le.80\) and the second component bound exceeds .82, so the displayed test with h applies. The actual .0004 profile margin is smaller than either surplus.

For the short branch all turns with \(n_x\ge n_y\) satisfy the support bound directly since \(y_U\le\max(Y_0,M,O-2\sin v)<2a_0\). Here use \(Y_0<1.76,\ O<3.76,\ v>.4821,\ v<1.59\). On the high panel the axial comparison is with \(V_0-uT_a,\ u\ge0\), and projection on \(n_\alpha\) on the initial bend or \(n_v\) afterwards suffices.

For all turns use the projection to the plane perpendicular to the ruling in R1889, which costs at most .0002 relative to comparison with the entire high-end exterior line
\[
 (p,O,Z)+t(q,-q,h),\qquad t\in\mathbb R .
\]
Indeed the transverse profile residual at the evaluated turn point and at the high end is at most .0001 each. After discarding it and the nonnegative diagonal excess, the minimum projection distance occurs at the high endpoint angle, since \(y_U<2a_0\) and the axial transverse component is nonpositive.

On the first turn the squared distance to that line minus four is
\[
 p^2-c^2(qp-2\sin(a-\alpha))^2 .
\]
Its lower bound over \(v\le\alpha\le a\) exceeds 3.08 in the certificate (guard). On the interior straight the corresponding expression is
\[
 p^2-c^2 J^2+
 u[4\sin(T-v)+2c^2J\cos(a-T)]+u^2[1-c^2\cos^2(a-T)],
 \qquad J=qp-2\sin(a-v).
\]
This follows by subtracting the squared component along the ruling. Its lower bound over all \(u\ge0\) exceeds 3.08 (gap), by discarding the linear term when nonnegative and otherwise completing the square. Finally on the horizontal plateau projection on the diagonal gives distance at least \((p+O-M)/\sqrt2\), with \(p+O-M-2\sqrt2>.39\). All these estimates leave room for the actual profile errors. This finishes the ordered comparisons.

Decreasing the rolling radius below one makes all separated-pair bounds strict. Positive widths and spatial smoothing follow by compactness and the local straight-extrusion argument of R1889. The conclusion concerns all ordered normals of the assembled pieces, including the crossing planes. It does not assert positive reach for a cut set with arbitrary edge cones.

## Trial schedules and reproduction

The exploratory search used unsmoothed circular belt turns, with the enlargement term .0001 also set to zero. It scanned maximum inclinations .63 to .77 by .02, periods 4.69 to 5.81 by .04, final common lengths \(897/150\) to \(1055/150\) by \(1/150\), and endpoint long flats .006 or .03. A preliminary shape and size screen retained 301 tuples. Each was combined with middle long flat .42 or .59, counterturn amplitude .15, .40 or .72 and sine exponent 2 or 4. All 3,612 resulting trial schedules returned the first 15 sampled inclinations. The separate tangent-switch diagnostic on the old R1885 input returned a trial gap .01119659 at lengths 1.715 and 1.20 with trial radius .991. The analytic obstruction for the old input in R1901 uses different labels.

Eight leading distinct shape tuples received a finer 35-phase check with 243 arclength points, 135 longitudinal belt positions and 40 transverse belt positions. For the chosen tuple the join discrepancy was below \(3.3\cdot10^{-13}\). With trial radius .999 the R1897 crossing and endpoint-angle tests gave no negative slacks below \(-10^{-8}\) among 6,744 scored adjacent-axis pairs and 47,188 scored belt pairs. The raw chord-based minimum normalized slacks were above .000109 and .00375, respectively, with the additional angle comparison still above .000125 on the belt. The normalization divides by the cube of the larger chord capped at one. These finite diagnostics concern the candidate selection. The interval verification above uses the full R1777 smoothing uncertainty. In particular its normal-ball conclusion does not rely on sampled absence of collisions.

* Search run 48768718044, job 149927043665, artifact 16514727113. The 78,445-byte ZIP has SHA256 565530e4961e7d3be868c91881e3737909e56dd668b4b098a2ed5905fa25299f. The double_turn.json SHA256 is f5114c1442b9901e8162d7f7394a79d8f436c6a638f17b7ca29d8a4371bc95cf.
* Interval run 48769793610, job 149930677591, artifact 16515801088. The 145,659-byte ZIP has SHA256 8549876caedf92f565c2b6687fb87bb27f74accc6ae131513ba6dedcd075d52f. The bridge_certificate.json SHA256 is 8b6e7c69512a1a87f2a60b00922d37f510bb315784608e16bbc535ef4019297e.

Recover both sources by scripts/r1839/restore_workflow_sources.py with notes/r1905-search.json or notes/r1905-certificate.json. The search uses NumPy 2.2.6 and SciPy 1.15.3. The integer proof uses only the Python standard library.
