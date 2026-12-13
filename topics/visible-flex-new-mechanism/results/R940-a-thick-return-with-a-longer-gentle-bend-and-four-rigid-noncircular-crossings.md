# A thick return with a longer gentle bend and four rigid noncircular crossings

**Proved.** For the [longer plateau trip](./R940-a-longer-plateau-at-much-lower-curvature-with-a-new-inclination-law.md) there is a continuous family of smooth embedded closed tori with
$$
 D_0<2.699,\qquad \operatorname{reach}>.270,\qquad
 \delta_{\rm mat}>.824,\quad\delta_{\rm E}>0.
$$
The last two inequalities hold together at the last pose. A whole open negative-curvature waist and four whole open meridional annuli carry one exact metric. Up to choice of collars the remaining domain consists of four disks. The bend is reduced to below $2.242$ on the unmodified high plateau, the negative straight length at each crossing is $.028$ and the positive one $.012$. This body changes the two previously obstructed inputs simultaneously. The conclusions on the common metric are restricted to the stated annuli.

## Edges in the development

Use the notation of the [flat spine development](./R940-a-flat-spine-ribbon-of-prescribed-width-with-bounded-surface-and-edge-curvature.md) and the [earlier asymmetric boundary](./R940-an-asymmetric-return-with-four-broad-flat-crossings-on-a-tapered-ribbon.md). Here $R=.272$, $\alpha=.83$, and the developed center frame satisfies $E_b=-gQ$, $Q_b=gE$ for arclength $b$, $g=(\alpha-\gamma')/V$ with the prime in the original angular coordinate. Now $g$ can have either sign. Use $b$ measured from the nearer axis for specifying widths. One half quadrant has length above $.9$. Keep $z=.012$ on the positive side. On the negative side start with $z=-.028$, end at $z=-.003$, and prescribe
$$
       z_b=m(1+gz),\qquad m=c\,p_1 .
$$
Here $p_1$ is the smoothing by an even unit mollifier of radius below $10^{-7}$ of the triangular probability density with base $[.018,.684]$ and peak at $.408$. The estimates below imply $-.58<g<1.61$, so $1+gz>.953$ and $1+gz<1.017$. The same monotonicity proof as for the earlier taper gives a unique smooth normalization
$$
 .025/1.017<c<.025/.953,\qquad |m|<.080 .
$$
Let $\beta=\arctan m$. Then $-.29<\beta'<.207$ in arclength, and $\beta'>.184$ on the rising portion more than $10^{-7}$ from its ends. With $Z$ the unsmoothed cumulative probability,
$$
     d=-z\le\min(.028,\ .028-.025(.937)Z(b)+.00001).
$$
Here $.953/1.017>.937$ and the last additive term covers smoothing.

## Enclosing the surface and its two boundary curves

Run [the edge verifier](../scripts/r940_two_edges_of_the_lower_curvature_trip.js) in binary64 with Node. Unlike a check just at the center of the ribbon, this allows a boundary point and its ruling origin to lie on opposite sides of a ramp switch. We give details of the continuous cover.

Group the 4608 rectangles of the preceding shot in 96 successive groups of 48 each. Keep the union enclosed by the extreme times and smallest and largest trial centers expanded by $.002501$. The centers are generated with precisely the previous trial formula. Use 1280 intervals of $s$ per quadrant. For each box use the endpoint bounds on $F$ and $B$ to bound $d$ in the inclination law (distinct from the width). Multiply its interval by $[t_0,t_1]$ to bound the inclination in $[p,q]$. For $h=-p'$ in this quadrant multiply $t(B+C_0)/(wJ)$ by the clamped trapezoid $\max(0,\min(1,z/r_1,(1-z)/r_2))$ from that law, using both endpoints. One angular cell cannot contain both corners of its plateau. Include the first and last ramp slopes whenever the corresponding closed intervals meet, with the test widened by $10^{-9}$. This gives $l\le h\le H$, $-m_2\le h'\le m_1$.

Bound $k$ between $u,v$ by the endpoints and its single minimum, and $V$ between $f,F_1$ by monotonicity in $k,h$. Set
$$
 a_1=l/v,\quad a_2=H/u,\quad
 P_+=\max(0,\kappa(q))/\sin p,\quad P_-=\max(0,-\kappa(p))/\sin p.
$$
Since $k'=-(\kappa/\sin p)h$ and $\gamma'=R(Rhk'-(1+Rk)h')/V^2$, valid bounds $-G_-\le g\le G_+$ are
$$
 G_+=\frac{\alpha+R((1+Rv)m_1+RH^2 P_+)/f^2}{f},
 \qquad G_-=\max\left(0,\frac{R((1+Rv)m_2+RH^2 P_-)/f^2-\alpha}{f}\right).
$$
Let $a=h/k$, $X=k+h^2/k$, $J_0=\alpha(1+a^2)+a'$. Use
$$
 \begin{split}
 Y&=\max(u+H^2/u,v+H^2/v)\ge X,\\
 J_+&=\alpha(1+a_2^2)+(m_1+a_2 H P_+)/u\ge J_0,\\
 J_-&=\max(0,-\alpha(1+a_1^2)+(m_2+a_2 H P_-)/u)\ge -J_0 .
 \end{split}
$$
The along-center component of the unit ruling is $C=a/(V\sqrt{1+a^2})\ge0$. Bound it by monotonicity in $a,V$ and then $S=\sqrt{1-C^2}$. The computation gives
$$
   G_+<1.58,\quad G_-<.56,\quad Y<3.457,\quad S>.647,\quad C<.763 .
$$

Continue a ray to a signed length $\ell$ in the development, in first-quadrant orientation. As in the earlier taper, up to $|\ell|=.052$ or the required boundary (also allowing all scalings of that boundary toward the center), the foot displacement in arclength satisfies
$$
   x_f\le 1.11|\ell| C,\qquad |z-S\ell|\le .92\ell^2 .
$$
Indeed the differential inequality uses $1.62$ for $|g|$ and $.953$ for the metric scale. The factor $(\exp(1.62|\ell|/.953)-1)/(1.62|\ell|)$ is below $1.11$. Integrating the resulting angle error gives the second inequality. For the positive edge $.022$ suffices, for the negative $.052$ suffices. The intersections are transverse and unique since the normal speed is at least $.647-1.62(.058)$ and the width changes by less than $.080(1.017)/.953$ per unit length. The center foot moves forward on the positive side and backward on the negative side. In fact its differential equation has numerator the scalar product of the fixed ruling with the center tangent at that foot. A zero of the numerator gives a constant solution for that foot, so uniqueness keeps the sign until exit. On the axial plateaus $C=0$ fixes the foot. The increasing correspondence of labels follows by continuation of the scaled edges from the zero section, using the positive determinant below. The same argument works locally on reflected quadrants.

Lower-bound distance in arclength to either axis by summing $f$ times the mesh width over complete cells toward that axis. Subtract $x_f$ to lower-bound the distance of the foot and insert it in the cumulative probability estimate for $d$. Starting with the two ray lengths above, repeat the bounds $|\ell|\le d/(S-.92|\ell|)$ and $x_f\le1.11|\ell|C$ five times, using $.012$ for $d$ on the positive side. With $L$ the resulting bound for $|\ell|$, the quantity $1-LJ_\pm/\sqrt{1+a_1^2}$ exceeds $.599$ for each relevant sign. Here and below use $J_+$ on the negative side and $J_-$ on the positive side. Thus the determinant is positive and the principal norm is at most
$$
               \chi=\frac{Y}{1+RY-LJ_\pm/\sqrt{1+a_1^2}}
$$
by monotonicity and the rank-one formula of the development.

Use all possible foot cells within angular change $x_f/1.15$, including an extra cell. For bounds $-G_-\le g_f\le G_+$ **at the foot**, use the following bounds on the magnitude of geodesic curvature.
 
* The positive edge has bound $\max(G_+,G_-/(1-.012G_-))$.
* On the other side use $\max(G_-+.207,G_++ .29)/(1-dG_+)$. When the computed $G_+>1$, replace $G_++ .29$ by $G_+-.184$. In those cells the left endpoint in switch coordinate lies in $[-.004,.223]$ by the test. Thus the whole cell has $.022<s<.295$. Throughout this initial segment $V<1.29$, since $p$ ranges from at least $U_0$ to at most $1.302$ by the switch formula, $k<.82$ and $h<1.28$. The arclength lies strictly within the rising pulse, with margin above $.001$. The improved estimate follows from $\beta'>.184$ and the formula $|\beta'-g_f|/((1+g_f z)\sqrt{1+m^2})$.

Combine each of these bounds in Euclidean norm with
$$
    \chi\min(1,S+C(1.62 x_f+\epsilon))^2,\qquad
    \epsilon=0\text{ on the positive edge},\quad \epsilon=.080\text{ on the negative edge}.
$$
This bounds the normal curvature by the angle change of the parallel and the boundary tangent relative to the ruling. The script uses upper endpoints for $S,C$ here.

The resulting bounds on $\chi$ are $1.812$ on the negative side and $1.782$ on the positive side. The full curvature bounds are respectively $1.802$ and $1.759$. For clarity about rounding, use the same center numbers as in the shot test and the same sine and cosine estimates. The angle cell data and time endpoints cost less than $10^{-12}$ including clamping. For $k,\kappa$ one can use $10^{-10}$ by $\sin p>.0769$ and $k<2.243$, $|\kappa|<2.18$. For $P_\pm$ this gives error below $3\cdot10^{-9}$. For $a_i,V$ use $10^{-9}$ and for $G_\pm,J_\pm,Y,C,S$ use $2\cdot10^{-7}$ by the displayed formulas ($a_2<2.3$, $u>.557$, $P_\pm<29$). Square roots have checked residual below $10^{-13}$ at arguments with root above $.2$. In computing $S$ the lower bound $.64$ is available from the computed $C$ and the error allowance. The complete-cell distance sums cost below $10^{-8}$ in length, since there are at most 1280 additions with summands scaled by $P/1280$. In the length updates the denominators exceed $.59$, the old length derivative of the fraction at fixed width is below $.08$, and the change of width per unit change of foot bound is at most $.08$. Thus errors of $10^{-7}$ suffice in the ray lengths and foot bounds through the five repetitions. The extra cell covers the resulting uncertainty in the integer foot range. The wider ramp test covers corner ambiguity, and the branch for $G_+>1$ need only have the checked location whenever selected. For the final curvature expressions allow $10^{-4}$, using $J_\pm<110$, $1-LJ_\pm/\sqrt{1+a_1^2}>.599$, $d\le.028$ and $|g_f|\le1.61$. These allowances are included in the stated strict bounds.

## Smoothing, restoration and return

The one-sided ramp tests also accommodate smoothings of sufficiently small support. Indeed for any sequence of vanishing smoothing lengths take a convergent subsequence of times, ruling origins and feet, also fixing their cells along the subsequence. Position and first inclination derivatives converge uniformly, and limiting second derivatives are in the closed intervals of slopes used above, including either corner cell at a switch. The edge normalizations converge by the integral equation and uniqueness, using bounded convergence. Thus the relaxed bounds $1.836$ hold, including the pulse estimates on the actual smooth curves.

Make the plateaus common at the axes by resetting $k$ to $.6$ on a narrower open interval as in the preceding shot. Keep both the rapid changes and the restoring intervals inside center arclength $.015$ from each axis, possible since the shorter plateau has angular length above $.0267$. Restore the frames to the original trip before angular distance $.02$. On the rapid parts $h=0$ and the principal and edge curvatures are bounded by
$$
   \frac{\sqrt{.83^2+k^2}}{1+.272k-.028(.83)}<1.54
   \qquad (.557\le k\le2.243)
$$
by differentiation and the two endpoints. The corrections are arbitrarily small in the required fixed norms and the foot correspondence fixes the intervening untouched plateau labels. The change in partial spine lengths tends uniformly to zero, so the strict bounds persist, including the location of the pulse. Hence the preceding set reach and diameter criterion applies.

Take the distance surface at $.272$ from this core. Its reach is at least $\min(.272,.543-.272)=.271$. Apply the regularization and collar registration in the [full ribbon proof](./R940-four-noncircular-crossings-on-the-boundary-of-a-thickened-flat-ribbon.md) and the earlier asymmetric construction. Here the variable negative half width is everywhere at least $.003$ and constant near each axis, so the section labels can again be chosen identical there. The flat waist has metric $dv^2+(1+.83v)^2ds^2$. Its shape norm on the central seam before adjustment is $X<3.457$ and stays below $3.46$ after adjustment since $h=0$ on the rapid intervals. On the narrower waist use $f''=(.02+.01v)f$ with $f(0)=1$, $f'(0)=.83$ and metric $dv^2+f^2ds^2$. Changing the transverse shape entry by $-.02/k$ costs less than $.037$. The same strictly hyperbolic local solution and logarithmic cutoff insert the new waist with strict room below $1/.271$ there. Thus after smoothing we have reach above $.270$ and initial diameter below $2.155+.544=2.699$. On each constant core the whole intersection remains rigid, so the full transverse annuli and the new waist agree on one smooth metric.

Use identical constructions at equally oriented copies and reverse through the circle with the material quarter turn and inverse spatial rotation. The support and mark estimates in the preceding proof give the displacement on the two rigid sections. A small smooth volume-changing bump in the interior of a free disk at the end again ensures strict image discrepancy at that very time, preserving the strict margins. This completes the stated partial isometry. The two-mark inequalities on the full new data and the interior metrics of the four disks are still to be addressed.