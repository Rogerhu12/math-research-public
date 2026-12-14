# The tenth reference meets both linear thresholds on the entire sphere

**Proved for the linear model.** There is a smooth embedded reference sphere $X$ with diameter $D\le2.054$, reach at least $.226$, and a smooth infinitesimal isometry $V$ such that the following two inequalities hold together, with $e=.344$ and $Y_q=X+qV$:
$$
 \begin{aligned}
 \inf_{Q\in O(3),\,b\in\mathbb R^3}\ \max_x
       |QY_e(x)+b-Y_{-e}(x)|&>.618567>.30115 D,\\
       \sup_{x,\ |q|\le e}\|S_X(x)+q\dot S(x)\|_{\rm op}
                                 &<4.855<.99722\,\frac{10}{D}.
 \end{aligned}                                                           \tag{1}
$$
Here $\dot S$ is the derivative at $q=0$ of the actual shape operator. The first estimate is for actual positions under every rigid registration. The second concerns the linearized shape, and **both use the diameter of the reference**. All $Y_q$ are immersions, and the endpoint forms are exactly equal since
$$
                g_q=g_X+q^2\langle dV,dV\rangle.
$$
The intermediate forms therefore vary. The two endpoint images are related by a quarter turn with relabeling. Actual nonlinear curvature, distant contacts, the initial endpoint diameter and an entire motion with one static metric require further work. In particular (1) is no assertion of a macroscopic exact flex.

## Reference and regular field

Use the construction and normalization (4) and (5) of the [ninth rolling window](R940-an-exact-second-mode-and-separated-higher-returns-in-the-ninth-rolling-window.md), with
$$
             \alpha=t+\sum_{j=1}^{28}p_j\sin(2jt).
$$
Here $10^9 p_j$ in order from $j=2$ to 28 are the rows read consecutively:
$$
 \begin{array}{rrrrr}
   515544633&-308762901&-93899932&-63642447&993353\\
    31260915& -14699957&-10413404&1724798&8528152\\
    14096990&   2084588&-4335906&1295006&872143\\
     3706146&   -429691&-3242159&-811624&-63219\\
     1204437&    581330& -713077&164461&551107\\
      789719&    657277
 \end{array}
$$
There exists an exact zero $u(\pi/2)=0$ for
$$
                    .099655384064<p_1<.099655384072.                         \tag{2}
$$
As in the ninth reference, $r'=\cos\alpha=c$, $z'=-\sin\alpha=-s$ with $r(0)=z(\pi/2)=0$. For clarity the regular frequency two solves
$$
   u'=sf,\quad f'=3\alpha'u/(rs^2),\quad
   w=(rf+3uc/s)/4,\quad w/t^2\to1 .
$$
In the cylindrical frame the variation is
$V=(u\cos2\theta,-u\sin2\theta/2,w\cos2\theta)$.
Reflect $u$ oddly and $w$ evenly about the equator, using (2). The polar regularity and the linear isometry equations are proved by the same regular system as in the ninth window. At $t=.900$ the bounds are
$$
 \begin{aligned}
     .7744119&<u<.7744121,\\
     .4567626&<w<.4567628 .
 \end{aligned}                                                            \tag{3}
$$
At the equator $-.3673844<w<-.3673842$. On the whole sphere the absolute angular, mixed and meridian amplitudes of $\dot S$ are bounded respectively by $9.28,7.59,12.06$. The joint bound (1) will use the dependence between these entries.

## Eight actual marks

Use four points spaced by quarter turns starting at $\theta=0$ on $t=.900$, and their four antipodes. Write $E$ for the average over these eight labels. Antipodal pairing fixes $V$ and negates $X$. Quarter turns give $EV=0$, and
$$
  E(XX^\top)=\operatorname{diag}(r^2/2,r^2/2,z^2),\qquad
  E(VV^\top)=\operatorname{diag}(u^2/2,u^2/2,w^2) .
$$
At these labels $r>e|u|$, $z>e|w|$. For the first, $r(.900)>.5824$ from the same integration, or from the recorded interval of the radius. For the second, the last $.2$ of the meridian before the equator has $\sin\alpha(t)\ge\cos(4.13(\pi/2-t))$ by the geometric estimate below. Its integral exceeds $.17$ and $\sin\alpha$ is positive on the remaining interval. Thus for any orthogonal $Q$,
$$
 \begin{aligned}
 E|QY_e+b-Y_{-e}|^2
   &=|b|^2+E|(Q-I)X|^2+e^2 E|(Q+I)V|^2\\
   &=|b|^2+4e^2(u^2+w^2)
       + E|(Q-I)X|^2-e^2 E|(Q-I)V|^2\\
   &\ge 4e^2(u^2+w^2) .
 \end{aligned}
$$
The last inequality follows from the two diagonal matrices above. The first bound of (1) follows from (3).

## Integer verification of the rolling and resonance estimates

The [standalone integer calculation](../scripts/r940_a_complete_linear_joint_bound_below_the_diameter_budget_at_the_tenth_reference.js) uses the following changes to the geometric and Taylor checks of the ninth window.

* The central coefficient is $10^9p_1=99655384$, with the same allowance of $10^{-6}$ in $p_1$. On the signed meridian a mesh of 8192 equal steps gives $|\alpha'|<4.13$, including the entire window, and $\sum (2j)^2|p_j|+4.13^2<180$. With $h=2\pi/8192$, the coordinate trapezoidal error at a quarter node before centering the height is at most $(\pi/2)180 h^2/12+10^{-17}$. Add $(\pi/2)10^{-6}$ for the coefficient variation. Even after the vertical shift the position error is below $.00005$. For the diameter allow this plus $h/2$ at each point. For meridian pairs at arc distance at least $\pi(.226)$, the sample squared distances in truncated microunits are at least $290538694480$. This clears distance $2(.226)+.000780+.000104$, paying for $h$, both position errors and truncations. The short-arc normal comparison and revolution argument in the [original rolling proof](R940-eight-smooth-references-with-a-true-rolling-radius-and-the-polar-price-of-their-alternating-modes.md) then give the claimed true tube.
* The initial radius is $t_0=10^{-11}$. Now $.5<k=\alpha'(0)<1.5$ and $\sum(2j)^3|p_j|<1900$. Up to $t_0$ one has $|\alpha'-k|\le950t^2$, $|s/(kt)-1|<640t^2$ and $|r/t-1|<t^2$. The two-row polar coefficient matrix in the ninth proof differs from its constant part by at most $4000t^2$ in maximum row-sum norm. The same integral estimate bounds the relative errors in $u,f$ by $2100t^2$. This justifies the starting allowance $10^{-17}$. Throughout this initial segment $|A|,|M|,|N|<2.01$ and the linear norm bound in (1) follows directly.
* With the same outward integer arithmetic at scale $10^{118}$ the Taylor degree is 22, step at most $\min(t/80,1/350)$ on the two endpoint shoots and $\min(t/80,1/550)$ on the full interval (2). Shorten steps at $.900$ and $\pi/2$. Use $5h$ to widen $s,c$ in remainder calculations. Both $r,s$ stay strictly positive after initialization. The left value of $u(\pi/2)$ is greater than $3.7\cdot10^{-12}$, and the right value is less than $-2.1\cdot10^{-12}$. Continuous dependence proves (2). The integration over the entire closed interval (2) gives (3) and the quoted individual bounds by whole-step enclosures.

## Uniform joint bound through radial interpolation

Write $K=\alpha'$, $L=s/r$ for the two reference principal curvatures in this section. At each fixed $t$, test both signs $\sigma$ for
$$
  4.855 I-\sigma
  \begin{pmatrix} K+eN\cos2\theta & eM\sin2\theta\\
                   eM\sin2\theta & L+eA\cos2\theta\end{pmatrix}>0 .
$$
Switching $q$ from $e$ to $-e$ adds a quarter turn to the angle. Convexity gives the bound for all $|q|\le e$. As in the ninth proof the routine named `good` bounds the determinant from below by a quadratic in $|\cos2\theta|$, checking both endpoints and the possible interior minimum along with the diagonal signs. It applies directly to the entire step whenever that test succeeds on the whole interval enclosure.

For the other steps use the following interpolation estimate. For each of the five functions $K,L,A,M,N$ compute the Taylor coefficient of degree two with the base point ranging over the **entire** step of length $h$, with independent coordinate scaled by $h$. Denote upper bounds on the absolute values of these coefficients by $K_2,L_2,A_2,M_2,N_2$. Thus for example $K_2\ge h^2\sup|K''|/2$. Compute the coefficients by degree-two products and quotient recurrences from
$$
                 A=3u/(r^2 s),\qquad M=3(uc/s-rf)/(2r^2),\qquad
                 N=-ArK/s .
$$
The matrix interpolation error in operator norm is bounded by the maximum absolute row sum, hence by
$$
             \eta=\tfrac14\max\{K_2+e(N_2+M_2),L_2+e(A_2+M_2)\}.
$$
Indeed the scalar linear interpolation error is bounded by $h^2\sup |f''|/8$. Test both endpoints of this step with threshold $4.855-\eta$, rounding $\eta$ up. The left test uses the stored start coefficients. The right test is at the next start or the shortened endpoint. The two endpoint matrices and their convex combinations clear the reduced threshold, yielding the original bound over the entire step. This calculation uses interpolation on 623 of 2668 steps in the full-interval integration. It avoids any unpriced spatial or angular gap. The strict shape bound extends over the other hemisphere by symmetry, completing (1).

The native [run 49223698658](https://github.com/Rogerhu12/math-research-public/actions/runs/49223698658), job 151430960609 at revision 8e8da128f2ecbd70f74c0364f016a4f9dbbda116, passed all integer checks. The program SHA-256 was 0011ba9472c95124b89d49746aff9af5531b1fbb26411c14d4bf4f9accc7b87f.
