# R1423. Exact Euclidean minimax for five cap marks

In a common pole frame the two endpoints of the R1421 bend with eigenvalues exchanged have five corresponding marks. They are the origin and the opposite $x$- and $y$-pairs of radii $A,B>0$ and heights $z,w$; the final radii and final heights are exchanged. This is also the quarter phase of the single initial cap after one ambient quarter rotation. Put $\delta=|A-B|$, $H=(z-w)/2$, $Z=(z+w)/2$, $d=2|Z|$. If
$$
 AB\ge 2H^2,\qquad AB\ge 2zw ,
$$
their exact minimax under the full Euclidean group is
$$
 \min\{\sqrt{\delta^2+4H^2},\,g(d,\delta)\},\quad
 g(d,\delta)=
 \begin{cases}\delta&d\le\delta,\\ (d^2+\delta^2)/(2d)&d>\delta.\end{cases}
$$
In particular this retains a positive cost in the reflected branch when matching the two rim levels would require moving the labeled pole.

Indeed let $O,b$ be an arbitrary orthogonal map and translation, and put $\gamma=O_{33}$. Averaging squared errors of the four nonpolar marks gives exactly
$$
 A^2+B^2-AB(O_{11}+O_{22})
 +|b+Z(Oe_3-e_3)|^2+2H^2(1+\gamma).
$$
The in-plane block of $O$ has singular values $1,|\gamma|$, so its trace is at most $1+|\gamma|$. For $\gamma\ge0$ drop the shift term and use $AB\ge2H^2$ to obtain the first squared bound. It is attained with the identity orientation and zero translation. For $\gamma\le0$ take $t=|b|$ and $d_\gamma=|Z|\sqrt{2(1-\gamma)}$. Besides the pole error $t$, the squared rim maximum is at least
$$
 \delta^2+(AB+2H^2)(1+\gamma)+(d_\gamma-t)_+^2 .
$$
This expression is nondecreasing from $\gamma=-1$ to 0 because the derivative of its last term is at least $-2Z^2$, and $AB+2H^2-2Z^2=AB-2zw\ge0$. Thus minimize $\max(t,\sqrt{\delta^2+(d-t)_+^2})$ over $t\ge0$, yielding $g$. It is attained by the horizontal-reflection matrix $\mathrm{diag}(1,1,-1)$ and the optimal signed vertical translation (if $d\le\delta$, translate by $2Z$; otherwise by $\mathrm{sign}(Z)g$). The proof does not constrain the minimizer in advance to an axial rigid motion. In the positive-orientation branch, the origin and the four marks all respect the displayed bound.

On the same explicit cap family consider $K_0=1,\ a=17/10,\ y=13/30$. Let $x=(y,0),(0,y)$ in the R1421 formula. These give $A=.49887259259\ldots,\ B=.77487863642\ldots,\ z=-.50114823267\ldots,\ w=-.20630374885\ldots$. The following coarse rational intervals already prove the margins. They follow by inserting the rational $a,y$ in the R1421 formulas and comparing the positive square roots by squaring: $A\in(.49887,.49888)$, $B\in(.77487,.77489)$, $z\in(-.50116,-.50114)$, $w\in(-.20632,-.20629)$, $C\in(4.9634,4.9636)$. Both hypotheses hold, the ordinary price exceeds .4038, and the reflected price exceeds .4074. Thus $C\delta_5>2.004$. The capsule diameter is at most $4y(1-y^2/3)<1.626$. In a closing radial-mirror design the two initial outward meridians make angles $\mathrm{atan2}(-U_z,U_\rho)=1.91376\ldots,\ .57350\ldots$. Their signed net turns to the first vertical mirror waist in that orientation are $-.34296\ldots,\ +.99730\ldots$, modulo full turns. The two circumferential curvatures are .46293… and 2.22757… . These data describe a distinct undeformed whole cap and its fixed radial germ. They do not establish a common closed extension.

## Independent directed calculation and scope

From computations/reverse_6b811939/circle_front run `node exact_cap_five_mark_certificate.js`. It uses only the already-published112-bit directed arithmetic in `../threefold_interval_v2.js`, and checks every sign and the two minimax hypotheses before converting its bounds to display decimals. Root's full independent execution returned ordinary price .40387201669772244, reflected price .40756663169393925 and Cδ₅=2.004600142187202; the exact comparison is Cδ₅>501/250.

The cap is an open disk. The shorter initial turning angles do not prove that a closed mirror continuation has geometric room: [R1424](R1424-equal-meridian-and-five-mark-obstructions-for-reflected-elliptic-caps.md) excludes the reflected radial closure of this particular word by equal meridian length and thickness, and limits the specified five marks for the whole elliptic family. A nonmirror closure or a different full material witness requires its own argument.
