# Two thin waves and a flat strip enlarge the rotation hull of the four-mirror motion

**Proved.** In the [four-mirror motion with two prescribed collisions](R940-a-planar-meridian-forces-pole-degrees-at-least-seven-and-six-and-the-same-waist-can-reach-seven-and-ten.md) the horizontal component $|\omega_x|$ of the angular infinitesimal rotation is below $.85$ on the positive ring, for sufficiently small construction parameters. Thus the [six-coordinate convex hull restriction](R940-the-six-simultaneous-angular-and-translational-coordinates-of-an-infinitesimal-bending-share-one-boundary-convex-combination.md) would require the same small component throughout any positive radial filling.

A new motion has on the actual positive ring both
$$
 \begin{array}{ll}
 \omega_x<-1.22 &\text{at a point with }\omega_z<.70,\\
 \omega_x<-1.15 &\text{at a point with }\omega_z>2.36 .
 \end{array}
$$
Their reflected values also occur. The two projected pole degrees remain $7,10$. In this construction the four meridian lengths from the positive join to the pole are set to $1.820$ exactly. The same supported positive closure has fixed total mean curvature, common area form, all three Gram entries on the moving mirrors, $D<2.908$, reach at least $.291$, terminal material witness $>.882$ and positive unmarked displacement. A single exact metric covers the whole waist, through a genuine flat strip on each side and the initial positive continuations, as well as the two nonumbilic polar disks. Matching the metric in the remaining open sectors is still required. In particular the larger component range alone does not show that the complete six-coordinate hull test is satisfied there.

## A short flat interval with a finite effect on the shape

Use the [constant negative waist](R940-a-constant-negative-waist-with-four-long-geodesic-mirrors-and-a-supported-curve-of-inward-centers.md) with $d=.93$, $r=.292$, negative half-width $L_*=.332$ and the same notation for Fermi distance $l$ increasing toward the upper pole, angular coordinate $u$, orthonormal frame $E,D$, metric $dl^2+J^2du^2$, angular and mixed shape entries $k,m$. Write
$$
 p=1/k,\qquad q=m/k,\qquad h=J'/J .
$$
At curvature $K=0$ the two Codazzi equations are
$$
 p_l-(q/J)p_u=-(p/J)q_u+hp(1-q^2),\qquad
 q_l-(q/J)q_u=-h q(1+q^2).
$$
Let the width of this strip be $\epsilon$ and take $s$ to be arclength in the starting parallel. If $p,q$ are bounded and $\epsilon |q_s|$ is bounded there, then to leading order along the transport characteristics $du/dl=-q/J$,
$$
 q_{\rm out}=q+O(\epsilon),\qquad
 p_{\rm out}=p-\epsilon p\,q_s+O(\epsilon).
 \tag{1}
$$
Indeed the scalar $q$-equation on a characteristic is independent of its spatial derivative. The derivative with respect to initial $q$ is $1+O(\epsilon)$. For a fractional width $\rho\epsilon$, $0\le\rho\le1$, the angular flow derivative is $1-\rho\epsilon q_s+O(\epsilon)$, and $p$ is multiplied by that flow derivative and by $\exp\int h(1-q^2)\,dl$. This proves (1) with $\rho$ inserted. Uniform strict positivity of the predicted $p$ thus suffices for the whole strip to exist. The shape there has nonzero eigenvalue $(1+q^2)/p$.

Before this interval use the characteristic variables of the sine–Gordon construction,
$$
 \xi=x-y,\quad \zeta=x+y,\quad
 \phi=a-\nu,\quad \chi=a+\nu,\qquad
 p=\frac{\cot\phi+\cot\chi}{2d},\quad
 q=\frac{\cot\phi-\cot\chi}2 .
$$
In particular $k\,ds=d\sin\phi\,d\xi=d\sin\chi\,d\zeta$ on a level of $l$ wherever the corresponding angles are regular. This follows from $E=\cos\nu\,T-\sin\nu\,V$ and the principal metric. Insert a signed change $V((x-\xi_0)/\epsilon)$ of the initial angle $f$ on a short interval before solving the wave equation. At a visit by $\xi$ alone, $\phi$ changes by $V/2$ up to a uniformly small error; $\chi$ stays close to its old value. The change of $p$ contributed by the derivative term in (1) is, in the limit,
$$
 \frac{V'}{4d\sin^3\phi}\quad\text{at a }\xi\text{ visit},\qquad
 -\frac{V'}{4d\sin^3\chi}\quad\text{at a }\zeta\text{ visit}.
 \tag{2}
$$
The angles in (2) include the change of input. At a reflected visit take the derivative of the reflected profile.

To justify differentiation at this scale, each half-cone integral $I_\pm$ in $a\pm\eta$ has first derivatives bounded independently of the width, by endpoint evaluation of the integrals of the bounded sine. In $\nu=\eta+\psi$ the derivatives of $\psi$ are bounded as well. The rotated frame removes the $y$ component of the connection, and its $x$ component is $a_y-\eta_x$, bounded by integrating $a_{yy}-a_{xx}$ in $y$. The gradient defining $\psi$ has length at least one and bounded covariant derivative. Thus the only derivatives of order $1/\epsilon$ in $\phi,\chi$ come from the corresponding initial data. The uniform estimates for $W,X,N,E,D$ and the level graphs follow by the same half-cone and line integral argument as in the [two-wave proof](R940-two-characteristics-change-the-pole-degrees-of-the-same-thick-four-mirror-waist-to-three-and-six.md). The large derivative in (2) is compatible with uniform convergence of positions and normals.

## Locations and numerical bounds for the new visits

Use two further changes, supported near $.068$ and $1.383$ in the first quarter of the auxiliary initial coordinate, then reflect. Their widths are taken arbitrarily small compared with the fixed positive widths of the two earlier collisions. Equivalently first examine the limits below at the unaltered waist, then take the earlier collision widths sufficiently small, and only then the new $\epsilon$ sufficiently small. A single small adjustment of the initial plateau keeps the exact turn. All checks below have strict margins.

Here are details of the [additional enclosure script](../scripts/r940_bound_two_visits_to_each_of_two_changed_characteristics_before_the_flat_strip.js), run without arguments using the same V8 quarter verification. It tests all the retained level boxes with $|x\pm y-c|<.0004$ at the nodes for the indicated characteristic values $c$. This covers the limiting visits since $h_{\rm mesh}<.000318$. For $\phi,\chi$ the additional error radius is $.0071$ from the original $\alpha/2$ and $\nu$ bounds. The arctangent of the intrinsic component ratio for $\psi$ uses the degree-five series with input below $.026$, giving error below $2\cdot10^{-12}$. The strict intervals are
$$
 \begin{array}{c|cc}
 &\phi&\chi\\ \hline
 \xi=.068&(.209,.224)&(1.162,1.178)\\
 \xi=-.068&(.200,.216)&(1.152,1.168)\\
 \zeta=1.383&(.211,.226)&(1.106,1.122)
 \end{array}
$$
The visit $\xi=1.383$ is on the strong rotation arc. There $\phi=\chi=a_*$, with $\cot a_*\in(.2970,.2973)$ and $1.2818<a_*<1.2822$. All these crossings are unique. At a crossing the coordinate derivative along the ring is positive by the angle formulas, and the ranges at the two ends give existence. The quarter has no further visits. In particular the initial reflected input at $\zeta=.068$ cannot occur on the level. For instance $l\le y$ on the vertical path from the waist gives $y\ge .332$ there and $x\ge0$. At the strong end $\xi=Q-y_*$ and $\zeta=Q+y_*$, so $\zeta$ does not reach $2Q-1.383$. Even the crude bound $y\le1.27$ excludes $\xi=-1.383$.

For the strong **decrease** below, the script also checks $\alpha_{\rm num}>1.331$ on the previous strip nodes for which either characteristic is within $.002$ of $1.383$, and $>2.591$ where both are. These are the same nodes with $W_{\rm num}<\sinh(dL_*)+.001$ as in the waist proof. With the original $.0064$ angular error and a decrease of amplitude $1.47$, the angle stays above $.58$ there. For a double visit use $2.591-.0064-1.47>1.11$. The **increase** near $.068$ has amplitude $.075$ and can only affect points with one small initial input, so the upper angle there stays below $1.7$ by the wave formula. The changed strips do not meet the earlier collision strips on or below the rim. Indeed there $x+y$ would have to exceed $2.125$ and hence $x-y>1.423$ by the previous localization. All estimates persist on a slightly enlarged band. The new changes of $\nu$ have magnitude below $.39$ up to a vanishing error; the old positive lower bound for $\cos\nu$ exceeds $.80$ on this band away from earlier collisions. It follows that the principal curvature and $W_y>0$ checks still hold. On the new ring all the visited angles $\phi,\chi$ stay in $(0,\pi/2)$, so the changes are traversed once at each listed visit.

Finally on the original ring the interval test gives $|\omega_x|<.833$ from
$$
 \omega=c[J(kD-mE)-J'N],\qquad c=2\mathcal L/\pi .
$$
On the earlier collision and single-wave visits the strong formulas give $k\le d\tan a_*$, $|m|<.695$, $|\sin\delta|<.682$ with $\delta$ the angle from the strong axis. The radial coefficient $c(Jk\sin\gamma-J'\cos\gamma)$ lies between $-.294$ and zero. Hence $|\omega_x|\le .294+1.053(.695)(.682)<.80$ there. This proves the comparison bound $.85$ before the new changes.

## Profile choices and the four transported shapes

For both changes choose one steep leg with decreasing $V$, and one slow increasing leg with $|V'|\le .0001$. The order depends on the sign of the change. The formulas below use the limiting values of the starting angles at the indicated visits.

* At the main visit $\xi=.068$ increase $f$ by $.075$ and come back down. Use $\phi=\phi_0+V/2$, $\chi=\chi_0$. On the decreasing leg target
  $$
  p^\sharp=.305+.65q .
  $$
* At the main visit $\xi=1.383$ decrease $f$ by $1.47$ and come back up. Use $\phi=a_*+V/2$, $\chi=a_*$. On the decreasing leg target
  $$
  p^\sharp=.302+.205q .
  $$

In both cases $p^\sharp<p$ throughout the leg by substitution. Use the scalar equation
$$
 V'=-4d\sin^3\phi\,(p-p^\sharp)\lambda,\qquad 0\le\lambda\le1 .
$$
Choose $\lambda=1$ at the interior value $q=1.9$ on the first leg and $q=.665$ on the second. These values are strictly inside the respective ranges. For the first leg $q>1.97$ at $V=0$ and $q<1.79$ at $V=.075$. For the second it starts at zero and ends between $.671$ and $.674$. Such compact smooth pulses exist. In the separated coordinate obtained by dividing $-dV$ by the positive coefficient of $\lambda$, the travel distance is finite and the desired point is interior. Take a smooth speed at most one, flat at both ends, of that total integral and equal to one away from short end ramps. The slow leg can be taken as long as necessary in the rescaled variable. All supports in this variable then stay fixed.

At the main visits, (2) moves $p$ between its old value and $p^\sharp$ on the steep leg, with equality at the indicated points at the end of the flat width. On the other two visits the derivative sign is reversed, so on the steep leg $p$ can only increase. On slow legs the absolute change is below $.004$ by (2) and the angle bounds. The following inequalities include the entire flat motion in the limit.
$$
 \begin{array}{c|cc}
 &q&p\\ \hline
 \xi=.068&(1.64,2.16)&\ge .305+.65q\\
 \xi=-.068&(1.6,2.26)&>2.1\\
 \xi=1.383&[0,.68)&\ge .302+.205q\\
 \zeta=1.383&(.88,2.10)&>2.5
 \end{array}
$$
In the first and third rows the slow leg increases $p$. In the last row the decreased angle is $\chi$, whose minimum exceeds $.371$. For example the extreme lower bound on $q$ is obtained from $(\cot(.226)-\cot(.371))/2>.88$. At $\xi=1.383$ the untransported $p$ is $\cot a_*/d+q/d$. Including the slow leg it stays below $1.056$.

The projected strength of the new waves can now be read from two individual points. For the first main visit the enclosure gives $E_x>.945$, $D_x<.122$, $N_x>.296$, $D_z<.835$, $E_z>.065$, $N_z>-.552$. At $q=1.9,\ p=1.54$,
$$
 \omega_x=\frac{cJ}{p}(D_x-qE_x)-cJ'N_x<-1.228,\qquad
 \omega_z<.66 .
$$
At the strong main visit the old plane angle is $\delta=d\sin(b/2)(Q-1.383-y_*)$, in $(.777,.784)$. Thus $E_x=\sin\delta>.70$, $D_x=\sin\gamma\cos\delta<.064$, $N_x=\cos\gamma\cos\delta>.70$. At $q=.665,\ p=.302+.205(.665)$ we obtain $\omega_x<-1.16$ and $\omega_z>2.39$ from $E_z=0,D_z=\cos\gamma$. In both cases $1.051<cJ<1.053$ and $.292<cJ'<.294$.

## Retaining the support, the two degrees and the true flat band

For either main visit the displayed $p$ bounds give, for any two shape values from that visit,
$$
 p_2-r(1+q_1q_2)>0 .
$$
The same holds on the other two visits by the table. This is exactly the sign of $N_s^{(1)}\cdot Y_s^{(2)}$ for the common limiting frame, where $Y=X-rN$. In particular $(1+q^2)/p<1/r$ with strict uniform room. The azimuth sign is positive since $D_z-q E_z>0$ by the frame bounds. The strict two-point support proof with coalescing feet applies just as for the earlier collisions. The bounds off the changed visits persist. During the short flat width positions and normals change uniformly little by the shape and unit-speed bounds. Angular derivatives of frames stay bounded in Fermi coordinates by the connection and shape, and the angular transport itself has displacement $O(\epsilon)$.

For the two projections use $P=(0,0,1.3162)$, $t^P=cJ E-\omega\times(X-P)$, $G=(t^P_x,t^P_y)$, $F=(\omega_z-1,t^P_z)$. At the two weak-side visits $\xi=\pm.068$ one has $F_x<0$ and $G_y>0$. The same holds at $\zeta=1.383$. Here are details which also verify these signs during interpolation through the ranges in the table. Since $E_z>0$, $D_z<.835$, $-N_z<.822$ and $p>1.37$, we get $\omega_z<1$. For $\Delta=1.3162-X_z$,
$$
 G_y/c=J E_y+J'(N_z X_x+N_x\Delta)
 +\frac Jp[(qE_x-D_x)\Delta-(D_z-qE_z)X_x].
$$
At $\xi=\pm.068$ the script gives $E_y>.279$, $E_x>.945$, $D_x<.122$, $X_x<.716$, $N_x>0$ and $\Delta>1$. Both the first two terms together and the bracket are positive. At $\zeta=1.383$ instead use $E_y>.104$, $E_x>.991$, $D_x<.065$, $X_x<.255$, $N_x>0$ and $\Delta>1$, giving the same signs.

At $\xi=1.383$, the bound $p<1.056$ gives
$\omega_z=cJ\cos\gamma/p+cJ'\sin\gamma>1$. For the horizontal direction $e=(\cos\delta,-\sin\delta,0)$ in the rotation model,
$$
 \frac{G\cdot e}{cJ}=
 -\frac{q}{p}\Delta+
 \left(\frac{\cos\gamma}{p}+\frac{J'}{J}\sin\gamma\right)(b_x-b_*)\sin\delta>0 .
$$
Indeed $\Delta<.986$, $b_x-b_*>1.075$ and $\sin\delta>.70$. Thus each new visit lies in a fixed open half-plane for each projection. It adds no winding. The limiting comparisons have strict margins and the two original collisions stay separated, so the same homotopy argument gives unchanged degrees.

For clarity, the sharp changes of $K$ used to calculate (1) do not remain in the physical construction. At any sufficiently small **fixed positive** width with strict margins take analytic approximations of the initial curvature as in the constant negative waist proof. Use a sufficiently short smooth step from $-d^2$ to zero, then the full flat interval of width $\epsilon$, then another sufficiently short smooth step to $.001$ and a positive continuation. At either step the analytic angular local existence argument applies, with existence length independent of derivatives of the step. The entering and leaving $k,m$ can be arbitrarily close even in the required fixed angular derivative norms. The explicit interior flat flow remains analytic in angle by the regularity of its inverse and continuous in these data. The negative-to-zero shape matrices at fixed $k,m$ increase in quadratic form order, with strict endpoint bounds as already checked. For the final step the extra $.001/k$ in the radial entry is harmless. More precisely the determinant condition for $I-rS$ there is
$$
 1-rk-r(m^2+K)/k+r^2K
 = 1-r(1+q^2)/p-rK(p-r)>0 .
$$
For the main visits the first two terms give at least $.02$ by the table and $p<3$. On the other two visits $p$ is bounded by $10$: in (2) on the reflected weak-side visit the additional term is at most the first main $p-p^\sharp$ multiplied by $(\sin(.262)/\sin(.200))^3$, and on the other return visit the factor is at most $(\sin(1.2822)/\sin(.371))^3$ before using that $\phi-\chi<.18$ for the paired input angles. In the latter case use $\sin\phi/\sin\chi\le1+.18/\sin(.371)<1.50$ instead. The determinant margin follows from the other rows. On the unchanged ring and the two earlier collisions it follows from the preceding proofs. Consequently the whole extension is a regular fixed-metric band including both parabolic transitions, with the actual positive ring carrying the stated strength and degrees.

## Closing with the longer length fixed in advance

Use the [longer physical support construction](R940-a-jacobi-bound-from-the-inward-center-length-and-a-longer-four-mirror-closure-passing-it.md). Keep the upper pole center at $(0,0,1.0242)$ and the inward center subband at the new positive ring. Use the additional pairs
$$
 (\pm.55,0,B),\quad .89\le B\le.90,\qquad
 (0,\pm A,.95),\quad 0\le A\le .635 .
$$
They are inside the radius bound, with positive height and the two horizontal reflections. The first pair lies above the same strong segment as before, so the negative $N_z$ on the rim ensures separation. For the second pair compare with $(0,\pm\min(A,.53),1.024)$ in the old support estimate. The loss is at most $.105+.074<.303$. The exact polar patch remains exposed at the north normal, uniformly on this parameter rectangle. All original weighted support, normal offset and reach arguments apply.

In the strong plane the limiting length is
$$
 .292\beta_s+\sqrt{.55^2+(1.0242-B)^2}
 +\sqrt{(a_s-.55)^2+(B-z_s)^2}.
$$
It is below $1.819$ at $.89$ and above $1.822$ at $.90$ from the strong endpoint bounds $1.1027<a_s<1.1030$, $.3573<z_s<.3576$, $1.6594<\beta_s<1.6596$. The second pair does not influence this limiting support. In the weak plane the original upper comparison at $A=0$ still gives length below $1.52$. At $A=.635$ the two segments through $(.635,.95)$ give a lower bound of
$$
 .292\beta_w+\sqrt{.635^2+.0742^2}
 +\sqrt{(.635-a_w)^2+(.95-z_w)^2}>1.85 .
$$
Here the segment from the added center to $(a_w,z_w)$ has exposed normal angle less than $1.84<\beta_w$, since $.5290<a_w<.5294$, $.5291<z_w<.5295$. Thus the integral of the three-point support with the original endpoint terms gives the claimed broken-line comparison. The strong points do not affect either weak bound.

Uniform convergence of support values and the prescribed endpoint data give these opposite length signs after the small smooth choices, including the fixed nonumbilic pole perturbation. The rectangle intermediate value argument therefore gives both lengths $1.820$. The subsequent small genuine change of waist, length corrections, total mean curvature and area restoration and material angular shift work precisely as in the [four-mirror proof](R940-equal-meridian-lengths-on-all-four-mirrors-of-a-thick-sphere-with-the-exact-negative-waist.md). In the unique-geodesic argument the negative locus ends at the first flat latitude. The family of center-arc Jacobi tests also stays strict. In (1) of the longer support proof $\Delta>1.820-1.7736$ for every $.29\le r\le.292$. The square-root term alone dominates the left side at $v=1.820$, and at zero the left side is strictly negative. For intermediate radii the difference of the left side and the lower bound $.174 v^{3/2}$ is increasing, using the same endpoint intervals. This proves the claims for one actual closed motion, with the open-sector metric problem remaining.
