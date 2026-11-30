# R415. A through-going ruled material band precludes the required held motion of an otherwise freely posed rigid shell

Fix the complete R407 metric, including the mean of the 48 native metrics in the inlay. Keep the original **planar marked grip** pointwise fixed in its registered frame and let the complete exterior shell have any one rigid pose at each phase. Suppose the actual position is affine in the transverse material coordinate on the single rectangle
$$
 .110999\le x\le .420,\qquad |y-.005|\le .00008 .
$$
The left wing and the rest of the inlay may bend arbitrarily. Under these restrictions, if the normalized Gram error on the complete family is at most $2\,10^{-15}$, every pair of registered images has Hausdorff distance below $.054588$, while $.05D>.0549502$. At zero Gram error the distance is below $.054000$. This excludes completion through this particular class, even with a free rigid exterior pose. It places no one-part-per-million obstruction on R407/R408, and does not apply to the full Cartesian search permitting a nonaffine transverse section across this rectangle.

## One-wing geometry

Write $y_*=.005$. On its native transverse plateau the original position at each phase is exactly $r_j(x)+(y-y_*)d_j(x)$. Indeed $\gamma_y=e_j(x)$ is constant there with unit norm, so $\partial_y(\gamma_a\cdot\gamma_y)=e_{j,a}\cdot e_j=0$ and the longitudinal correction is affine too. Define $R=(r_j)/\sqrt{48}$ and $D_v=(d_j)/\sqrt{48}$ in the Euclidean product space. All three coefficients of the frozen metric are given by the Gram matrix of $R',D_v,D_v'$. Set $L=|D_v|$, $u=D_v/L$, $A=R'\cdot u$, $B=(|R'|^2-A^2)^{1/2}$, $m=R'\cdot u'/B$ and $n=(|u'|^2-m^2)^{1/2}$. On the open taper the three-vector Gram has full rank. The signed orthonormal spatial frame $v,d,N=v\times d$ with
$$
 v'=-m d+h N,\qquad d'=m v+nN,\qquad N'=-h v-nd
$$
has free twist $h$. Integrating $r'=Bv+Ad$ makes $r+(y-y_*)Ld$ an exact realization of the target on this ruled band, because each of the six scalar Gram entries agrees. This local freedom changes the right port. The quantitative derivative bound from the 12-span Bernstein proof is
$$
 \int_{.110999}^{.420}|D_v'|\,dx < .031248783.
$$
Its proof bounds the in-plane derivative by $\theta\int|a'|/\sqrt2$ and the first Cartesian component by $\sup|\mathcal U_y|\int |a''|+\sup|\mathcal U_{ya}|\int (a')^2$. Thus it bounds the unnormalized derivative as used here. Also $L\ge1$ since all native transverse derivatives have unit norm in their last two coordinates. [Exact native derivative and rank computation](../scripts/3f95_r262_unequal_entire_ruled_grip.cjs)

A separate 768-cell midpoint integration, evaluating all 48 native phases and transporting the frame by exact rotations within each frozen step, gives a sphere length of $.028708539$ and center-material length $.30900100694$. For $h=6\alpha s(1-s)/.309001$ the squared distance from the common shell's opposite port to the left grip, minus the squared left material path length, is $.0000983071$ for $\alpha=.02$ and $.0015723032$ for $\alpha=.08$. Those are numerical diagnostics of actual right-port trajectories. The following proof permits every choice of $h$ and does not use these samples. [One-wing trajectory evaluator](../scripts/3f95_strong_unequal_packet_ruled_pose.cjs)

## Quantitative whole-image bound

Use the grip frame with the midpoint of the two marks at $(0,0,0)$, the true $y_*$ material direction $e_y$ and the longitudinal direction $e_x$. Put $b=.420$, $a=.110999$. In this frame the two shell-side marks have coordinates $c\pm bQe_x$ for a single orthogonal matrix $Q$ and translation $c$. The two grip marks are $\pm ae_x$. R411 bounds the square of each constant-$y_*$ longitudinal target length by
$$
 M=95481623247336437161909293316107667995\,10^{-39}.
$$
The negative wing has the same fixed target length by the original native $x$ reflection. The *new* field requires no such reflection. The squared average of the two corresponding chord lengths is
$$
 |c|^2+(b-a)^2+ab|Qe_x-e_x|^2\le(1+\varepsilon)M .
$$
At $\varepsilon\le2\,10^{-15}$, this gives $|c|<.000072432$ and $|Qe_x-e_x|<.000335463$. [R411 fixed-material path proof](../results/R411-quantitative-fixed-grip-shell-pose-chord-obstruction.md)

For the affine actual field write its transverse derivative as $D_X(x)$. The centered second difference of the longitudinal metric entry at $y_*,y_*\pm h_0$, $h_0=.00008$, is exactly $2h_0^2|D_X'|^2$; the target has the same identity with $D_v$. The inequality $|I_{xx}-g_{xx}|\le\varepsilon g_{xx}$ and $g_{xx}<2$ imply $|D_X'|\le |D_v'|+2\sqrt\varepsilon/h_0$. For the elementary uniform bound on $g_{xx}$, the native closure has $b_0<.000177$, $|b_{0,a}|,|b_{0,aa}|<.001$. Differentiating $\gamma_y=(1+b_0q)e$ and integrating over at most $.0776$ gives $|\gamma_a|<.004$, $|\gamma_{aa}|<.00025$, $|\mathcal U|<.00032$, $|\mathcal U_a|<.000034$. The R407 bounds $|a'|<5.387$, $|a''|<168.392$ in $P_x=(1-a''\mathcal U-(a')^2\mathcal U_a,a'\gamma_a)$ suffice. The same input gives $\sqrt{(1+\varepsilon)g_{yy}}<1.1$ on the entire inlay.

The initial and final normalized transverse vectors along this material line are $e_y$ on the planar grip and $Qe_y$ at the shell seam. Since $|D_X|\ge\sqrt{1-\varepsilon}$, their chord is bounded by their spherical path length, hence by $(.031248783+2(b-a)\sqrt\varepsilon/h_0)/\sqrt{1-\varepsilon}<.031594257$. For two phases let $s_x,s_y$ be twice their respective single-phase bounds for $e_x,e_y$. The third column of $Q_1-Q_0$ has norm at most $s_x+s_y$ by the cross-product identity (the determinant sign is constant along the family). A difference of two such orthogonal matrices has equal nonzero singular values. Consequently $\|Q_1-Q_0\|_2\le\sqrt{(s_x^2+s_y^2+(s_x+s_y)^2)/2}<.063527$.

The corrected R407 static shell satisfies $|X|<.553$, $|Y-y_*|<.82004$, $|Z|<.22806$. Indeed the support smoothing uses rotations by at most $.002$ of a polygon of circumradius $.699$, adds $.012$, and has quarter advance below $.11403$. The lower $Y$ extreme is greater than $-.18$ and the upper is below $.82503$. Thus every corresponding shell point moves by at most $2\sup|c|+.553s_x+\sqrt{.82004^2+.22806^2}\|Q_1-Q_0\|_2<.054588$.

For a material inlay point $(x,y)$ use the two shell-boundary endpoints $(x,\pm W)$, $W=.0388$. Their material transverse path lengths to this point are at most $1.1(W\mp y)$. The weighted sum of the squared distances to the endpoints, with weights $(W\pm y)/(2W)$, shows that the distance from the actual point to the rigid interpolation of $(x,y,0)$ is at most $\sqrt{(1.1^2-1)(W^2-y^2)}$. Hence between any two phases the entire inlay moves by less than $.038771$, adding the corresponding rigid interpolation displacement with $|x|\le.420$, $|y-y_*|\le.0438$. The registered Hausdorff distance is bounded by these same-material displacements. The true shell contains a horizontal diameter exceeding $.85+2(.010602+.1139)=1.099004$: the smoothed top contains the polygon plus a disk of radius $.010602$, and at the equator both supporting sides advance by $h>.1139$. [Corrected shell support](../scripts/3f95_strong_unequal_packet_correlated_shell_diameter.cjs) [Directed endpoint, rotation and image bounds](../scripts/3f95_strong_unequal_packet_ruled_held_bound.cjs)
