# R2005 Opposite meridian turns force a transverse normal to point back

Two closed realizations of the same metric cannot have the following data. This removes the horizontal normal sign test of R1921 as an option for the entire R1997 motion. It applies to arbitrary fillings of the moving network, well beyond the spline supports of R2001.

## The local data and the global restriction

Let $F_1,F_2$ be oriented $C^2$ isometric immersions of the same compact surface without boundary. Use the same choice of material orientation, and choose an ambient frame in each realization. On a common material arc parametrized by s suppose that, in both frames,

* $y_i=F_i\cdot e_y=0$ and $Y_i=N_i\cdot e_y=0$ for the corresponding unit normals,
* the unit tangent-plane vectors $e_y$ represent the same transverse material vector,
* $N_i=(\sin\alpha_i,0,\cos\alpha_i)$ with $\alpha_1'>0>\alpha_2'$.

Then in at least one realization there is a point with $y_i>0$ and $Y_i<0$. Neither reflection invariance off the arc nor a curvature sign or reach assumption is required.

In fact these hypotheses admit the following local version. Take a closed subarc $|s|\le d$ with unit initial speed, a number $T>0$ and $b=d/(2T)$. Follow the material flow $\Phi(s,u)$ of $V_1=\nabla y_1$ from that subarc. If $Y_i\ge0$ wherever $y_i>0$ on $0\le u\le T,\ |s|\le d-bu$, both realizations satisfy
$$
 F_i(\Phi(s,u))=F_i(\Phi(s,0))+u e_y
$$
on the entire indicated set. Arbitrarily large T contradict boundedness. For local surfaces the flow must exist through the stated time. The compact case has a complete $C^1$ vector field. The flow coordinates retain rank by transversality at zero and invertibility of the flow maps.

## A potential made from the two Gauss maps

Near the starting arc write
$$
 N_i=(\sqrt{1-Y_i^2}\sin\alpha_i,Y_i,\sqrt{1-Y_i^2}\cos\alpha_i).
$$
The pullbacks of the oriented spherical area form $d\alpha_i\wedge dY_i$ agree. This is valid already at the stated regularity. Use the same positively oriented orthonormal material frame of class $C^1$ and denote its two images by $E_{i1},E_{i2}$. The connection form $E_{i2}\cdot dE_{i1}$ is determined by the $C^1$ metric. Its distributional derivative is the sum of the coordinate wedges $dE_{i2}\wedge dE_{i1}$, by smoothing the frame entries. Expanding in the moving frame gives minus the spherical area pullback. Thus the two continuous area forms agree pointwise. This identity persists in the $C^1$ flow coordinates.

There is consequently a $C^1$ potential on a small coordinate rectangle with
$$
 dP=Y_1\,d\alpha_1-Y_2\,d\alpha_2 .
$$
Indeed this continuous form is closed in distributions by the same product rule, so one may take a primitive by smoothing on slightly larger rectangles and passing to the limit. The bottom edge has constant P. At that edge $\alpha_{i,u}=0$. To see this, $dN_i(\partial_s)$ has zero y component, and symmetry of the second form gives $dN_i(V_1)\cdot dF_i(\partial_s)=0$. Since $dF_i(V_1)=e_y$, the latter normal derivative can only be in the y direction.

By continuity on the compact initial interval, on a sufficiently short forward strip $y_i>0$ off the bottom, $\alpha_{1,s}\ge c>0$, $\alpha_{2,s}\le-c$ and $|\alpha_{i,u}|\le bc$. A single angle lift on this strip exists since the parameter rectangle is simply connected. Hence
$$
 P_s\ge c(Y_1+Y_2),\qquad |P_u|\le bP_s .
$$
From the two bottom points $s-bu,s+bu$ use straight segments to $(s,u)$. Along the first segment P cannot decrease, along the second it cannot increase. The inequalities are needed only in the shrinking strip. This makes P constant there, forcing both $Y_i=0$.

On its interior both gradients $V_i=\nabla y_i$ are parallel vector fields since the intrinsic Hessian of $y_i$ is the second form times $Y_i$. They agree at the bottom and hence everywhere by parallel transport along the flow lines. Now $dF_i(V_1)=e_y$ gives the claimed translations. In particular the tangent planes and normals are constant along these translations.

## Continuation

Take the supremum of the times reached in that same shrinking strip. If it is below T, the translations still hold through that time by continuity. On the entire compact top edge the s derivatives of the angles are still the original ones, the u derivatives vanish, and $Y_i=0$. At a positive time both $y_i$ are strictly positive. Thus there is another short rectangle with the same differential inequalities, using the very same b. Starting from this top edge advances the conclusion and contradicts the supremum. This step prevents a progressive loss of all the transverse interval before T.

## Only the positive-turn end needs the sign in a continuous motion

If the two immersions belong to one continuous spatial $C^2$ isometric motion, assume the sign only for realization 1 on the same shrinking strip. The same translations follow. At the bottom and at any compact top edge already reached, the two second forms on the s vector have opposite strict signs because the translations preserve all meridian data. This persists on a forward strip. At each material point there the second form on this vector must vanish at some intermediate time. Its determinant at that time is nonpositive, so the common intrinsic Gaussian curvature is nonpositive there.

In the flow chart write $J>0$ for the area density, with the orientation chosen as at the initial arc. Here the positive-turn convention is $dF_1(\partial_s)=(\cos\alpha_1,0,-\sin\alpha_1)$ there, as on the arms below. For each i along the curves of constant $\alpha_i$ we have
$
 \frac{ds}{du}=-\frac{\alpha_{i,u}}{\alpha_{i,s}},
 \qquad \frac{dY_i}{du}=\frac{KJ}{\alpha_{i,s}}.
$
The implicit function theorem gives these curves, with slope at most b in absolute value on the short strip. Each goes back to the bottom within the cone. Hence $Y_1\le0$. The one assumed sign gives equality throughout, implying $K=0$, and then $Y_2=0$ by the second equation. Continue as before. In this assertion the sign of the first turn refers to the actual direction just specified, with the same convention for realization 2.

There is an alternative to the transverse sign. It suffices for **every original positive-turn normal along an open subarc to support the positive-turn surface there**, with no restriction on the negative-turn end. Use a closed subarc inside it. Indeed, along the constant-$\alpha_1$ curves the original normal $n_0$ stays fixed as a longitude, and
$
 n_0\cdot\frac{dF_1}{du}
 =-\frac{Y_1}{\sqrt{1-Y_1^2}}\frac{dy_1}{du}\ge0 .
$
Here $dy_1/du$ along the characteristic is positive on a sufficiently short strip by continuity, since it is one at the bottom and the slope is bounded. Thus the original supporting planes force equality. Apply the same argument at every attained top edge, where the horizontal translations in y retain contact with the original supporting planes.

## Actual arm data

At the two R1997 extrema take the upper positive x arm in both realizations. Its tangent from the pole is $(\cos\alpha,0,-\sin\alpha)$ and the prescribed transverse vector is $e_y$. In the long state the terminal positive turn has length $\psi-\beta>\arcsin(.67)>.67$ since $\psi=\arccos(-.67)$ and $\beta<\pi/2$. In the exchanged state the negative turn has length $r-P\ge .67$ by construction. Thus on the common arclength interval between .20 and .45 before the belt both strict derivative signs hold. The interval survives the small smoothings and terminal straights, including the change in positive turning radius. A continuous closed common-metric motion retaining these labelled arcs must violate the transverse sign in the long state itself. It must also give up full supporting contact on every open subarc of this overlap. The same argument applies with y and x exchanged on the other two arms.

This does not rule out a common metric with a region of reversed transverse normal, and gives no explicit tolerance for approximate isometry. In particular the R1997 existence of thick closed shapes without a common metric in the openings is unaffected.
