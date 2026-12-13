# A forced change of at least 495 ppm in the straight development of the inward arm

**Proved.** The [wide inner wall](./R940-a-2478-thousandths-wide-inner-wall-with-the-entire-closed-initial-chord-test.md) passes all of the stated hard-label chord tests. Nevertheless its original developed upper leg cannot be retained. Keeping just the inner wall through height $.99$ and the terminal rim and collar in their prescribed motion already precludes a one ppm completion of that initial geometry. With the full inner wall, even 250 ppm is excluded. This holds for sufficiently small smoothing and splice errors in that construction. It concerns the specified initial surface followed by **arbitrary** smooth enough replacements at positive times obeying the reach requirement.

A more local design consequence is given below. At one ppm any new input retaining the indicated marks and $R=.995$ of reach must lose the simultaneous match of six squared distances in the initial straight development, at a relative tolerance of $.000495$. This distinguishes changing the input from changing the later registration. There is no exclusion of other initial caps or an assertion that the six numbers suffice.

## Two diagonals

Use the [inward arm](./R940-a-rotating-rigid-saddle-on-both-roofs-of-an-inward-turning-U.md) and its notation. The reach scale $R=.995$ follows from the initial diameter requirement for the original input. Indeed the right terminal axis center has limiting coordinates
$$
 X=P+B\sin\beta+(E+L)\cos\beta,\qquad
 Z=B(1-\cos\beta)+(E+L)\sin\beta .
$$
Join it to the far point of the opposite turning circle on the line through $(-P,B)$ and $(X,Z)$. The far point is on the arc because $\arctan((X+P)/(Z-B))\in(0,\beta)$. Take the corresponding core points at opposite heights $H,-H$ and extend along this slanted chord through the round offsets of radius $b$. The terminal direction lies in the end hemisphere, as $(X+P)\cos\beta+(Z-B)\sin\beta>0$. This yields
$$
 D_0\ge\sqrt{(B+\sqrt{(X+P)^2+(Z-B)^2})^2+4H^2}+2b-o(1)>9.95 .
$$
All the marked limiting points can be approximated on the smooth carriers. Here $P=1.29,B=2.24,b=1.01,H=1.30,E=1.24,L=2.2,\beta=1.95$ and $r=B-b=1.23$.

Select an inner mark $A$ at height $h$, longitudinal distance $x=E+ra$ back from the terminal rim along the inner profile. At time zero it is on the straight part. At time one it is on the turn with $a$ radians still to go, since $ra<L$. The other endpoint $B_1$ is on the terminal cross section, rounded angle $V$ from the inner side through the top. Set
$$
 y=H-h+bV,\qquad D=\sqrt{x^2+y^2},\qquad
 \lambda=x/D,\quad \nu=y/D,\quad l=D/(2R).
$$
These are developed differences in the initial straight sleeve. All table coordinates for vectors are in the terminal frame, ordered as longitudinal tangent, inward plane normal, and upward height. Normalize the displayed vector to get a unit test $w$.

| tolerance $\epsilon$ | $h$ | $a$ | $V$ | vector |
| --- | --- | --- | --- | --- |
| $.000001$ | .99 | 1.64 | 2.15 | $(.651,-.705,.281)$ |
| $.000250$ | 1.23 | 1.74 | 2.44 | $(.62,-.77,.15)$ |

The material midpoint $M$ in the developed rectangle can be tested without presuming anything about its later image. Write $\sigma=2\sqrt{\epsilon}$. Use the two neighbors at signed arclength $\pm R\sigma$ from $A$ along the wall in the forward longitudinal direction and two at those signed distances from $B_1$ in the positive transverse direction on its ring. These all lie on the specified pieces. The developed squared distances in $R$ units from $M$ to the endpoints and these four neighbors are
$$
        l^2,\quad l^2,\quad
        l^2\mp 2l\lambda\sigma+\sigma^2,\qquad
        l^2\pm 2l\nu\sigma+\sigma^2 .                               \tag{1}
$$
They are true initial distances squared up to $o(1)$ in the smooth limit. The developed segments lie in the initial straight product including on the way to the neighbors: the smaller longitudinal margin at $A$ in the two rows is $L-1.74r=.0598>R\sigma$. They have lengths below $2.16$ in reach units. For the lower bound, each limiting segment has Lipschitz tangent and almost everywhere normal acceleration. The normal chord bound passes to this limit along the segment. The Dirichlet energy comparison for length below $\pi$ in the [diagonal proof](./R940-charging-the-conormal-turn-along-a-material-diagonal-through-the-U-roof.md) then excludes any shorter competitor on the entire limiting closed body. Bounded-length competing paths on the smooth surfaces have convergent subsequences after constant-speed parametrization. This proves the lower limit, and the developed paths give the upper limit. The limiting initial directions of the two halves, oriented from $A$ to $B_1$, have components $(\lambda,\nu)$ in their respective longitudinal and transverse bases.

## The two outgoing probes

Put $J=(1+\epsilon)/(1-\epsilon)$. The common metric estimate implies bounds $1/J,J$ on ratios of squared distances. In fact use only these bounds for the final squared distances compared with (1), up to $o(1)$. Write $d$ for either final shortest distance to $M$ from an endpoint in reach units, so $l/\sqrt J-o(1)\le d\le d_++o(1)$, $d_+=l\sqrt J<2.13$. At either end let $T$ be the outgoing unit velocity toward $M$. The prescribed neighbors have displacements $\Delta_\pm=\pm\sigma U+E_\pm$ where $U$ is the positive unit direction on the marked curve and $|E_\pm|\le\sigma^2/2+o(1)$ by its limiting curvature bound, since $r,b>R$. The two neighbor distances $d_\pm^{\rm nbr}$ satisfy
$$
 (d_\pm^{\rm nbr})^2\ge d^2-2d\,T\cdot\Delta_\pm+d\cot d\,|\Delta_\pm|^2 .
$$
Here the normal chord bound in the energy comparison gives the quadratic remainder $\int_0^1(|u'|^2-d^2|u|^2)$ for the difference of the two parametrized geodesics. Subtract $\Delta_\pm\sin(d(1-s))/\sin d$ from $u$ and use the Dirichlet inequality as in the linked proof. Substituting (1) on the upper side and setting $C=-d_+\cot d_+$ gives
$$
 |T\cdot U-z|\le
 \eta+o(1),\qquad
 \eta=\frac{(J-1/J)l^2+(J+d_++C(1+\sigma/2)^2)\sigma^2}
 {2\sigma l/\sqrt J}+J^{3/2}-1
$$
with $z=\lambda$ at $A$ and $z=-\nu$ at $B_1$. Indeed $d\cot d\ge-C-o(1)$ and $Jl/d$ ranges from $\sqrt J$ to $J^{3/2}$ up to vanishing errors.

Orient both probes along the crossing, reversing the one at $B_1$. At $A,B_1$ use respectively the limiting orthonormal tangent bases
$$
 (U_A,W_A)=((\cos a,-\sin a,0),(0,0,1)),\qquad
 (U_B,W_B)=((1,0,0),(0,-\sin V,\cos V)).
$$
Write $T_j=\lambda U_j+\nu W_j$, $P_j=\nu U_j-\lambda W_j$. The first component at $A$ and the second at $B_1$ are within $\eta+o(1)$ of nominal. Each tangent is within angle $\chi_j+o(1)$ of its nominal vector **or** the reflection obtained by negating the component not tested. Here $\chi_j=\arcsin(z_j+\eta)-\arcsin z_j$, $z_A=\lambda,z_B=\nu$. All four basis projections of $w$ are positive in both rows. Thus reflecting can only decrease the nominal tangent projection and increase the absolute projection of its tangent-plane perpendicular. There is no sign assumption on the shortest paths through the unknown part.

## Cost and exclusion

Apply (1) of the linked diagonal proof to both geodesics starting at the fixed ends with tests $w,-w$ respectively. With $G(\theta)=\theta-\sin\theta$ the cost for a starting angle $\theta$ is at least
$G(\theta)-G((\theta-d)_+)$ plus $.225$ times the squared projection of the tangent-plane perpendicular, since $.25\tanh(d-1+\operatorname{arctanh}(.4))>.225$. The angle term is increasing on $[0,\pi]$. Substitute the smaller angle $\theta_j=\arccos(w\cdot T_j)-\chi_j$, positive and below $l/\sqrt J$ in both rows. The sum of the two projected advances equals $w\cdot Q+o(1)$ in original units where
$$
 Q=(E+r\sin a,-r(1-\cos a)-b(1-\cos V),H-h+b\sin V).
$$
Consequently
$$
 D\sqrt J\ge w\cdot Q + R(C_A+C_B)+o(1),\qquad
 C_j=G(\theta_j)+.225\,(|w\cdot P_j|-\chi_j)_+^2 .
$$

| $\eta$ upper | $\chi_A$ upper | $\chi_B$ upper | $D\sqrt J$ upper | $w\cdot Q$ lower | $C_A$ lower | $C_B$ lower |
| --- | --- | --- | --- | --- | --- | --- |
| .00408 | .0069 | .0053 | 4.094781 | 3.960013 | .08808 | .04881 |
| .06767 | .124 | .089 | 4.225857 | 4.10751 | .08343 | .04901 |

For example, evaluate sine and cosine by Taylor through degree 28 with error at most $3^{29}/29!$ on $[-3,3]$, inverse functions by bisection to $10^{-8}$, using the displayed upper angles of deviation for the two cost columns. Both rows contradict the inequality. The argument needs no common tangent or even uniqueness at $M$.

Finally let $J_1,J_{250}$ denote the two factors. Suppose some initial point in a redesigned cap, or anywhere on the new closed surface, had all six initial squared distances to the **second** row's labeled points within $.000495$ relatively of (1). Since
$$
 (1-.000495)/J_1>1/J_{250},\qquad (1+.000495)J_1<J_{250},
$$
the one ppm requirement would put the final six distances squared within the excluded second-row bounds. This proves the stated change for all new inputs with the same limiting final patches and available $R$. A different diameter must be checked separately if using it to infer $R$.
