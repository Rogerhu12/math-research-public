# R1913 One physical sector with exact joining collars and a five-phase full metric and thickness test

Use R1905 with \(d=5.09,\ Q=.67,\ w=1.004/Q,\ L=6.14\). One material sector determines the other seven by the x and y mirrors and J. We give an explicit dense parametrization for the filling problem with the actual registrations, and record two numerical trials on the piecewise circular model. The trials fail the metric and thickness tests. The complete registered spheres of R1909 are a separate existence construction.

## A map with the prescribed collars

Use \(s\in[0,L]\) from the pole and \(u\in[0,1]\) from the negative y meridian to the positive x meridian. At zero arclength this is a polar chart, at the rim it uses \(X=du\). Write
\[
 \sigma(v)=t^3(10-15t+6t^2),\qquad t=\max(0,\min(v,1)),
 \quad z=\sigma((s-.28)/(L-1.38)),\quad \omega=\sigma((u-.012)/.976).
\]
Let
\[
 a(s,v)=s[(1-z)\cos(\pi v/2)+z],\qquad
 b(s,v)=(1-z)s\sin(\pi v/2)+zdv .
\]
With \(P_0,P_1\) the actual R1905 curves parametrized from the pole, set
\[
 A=P_0(a(s,u))+b(s,u)e_x,\qquad
 B=P_1(a(s,1-u))-b(s,1-u)e_y .
\]
Write \([A,B]=(1-\omega)A+\omega B\). For \(l=L-s\) put
\[
 h=.31\tanh(l/.31),\qquad g=\sigma(1-l/3.8).
\]
Let P be the belt formula at \((du,w+h)\) and \(A_0,B_0\) its two affine panel formulas extended to those same coordinates. The base map is
\[
 F=[A,B]+g(P-[A_0,B_0]).                                      \tag{1}
\]
It has no division by a support function, and permits the reversed side with negative radial support.

Here are the joining checks for the genuine smooth R1905 data.

1. In a sufficiently small polar neighborhood both arms are in the common plane, and (1) is exactly the plane in polar coordinates. It is regular in the two ordinary coordinates of that plane.
2. Near \(u=0\), P equals \(A_0\), since the panel margin \(B_{\rm rim}>.3153\) in R1905 loses at most \(.67\cdot.31\), leaving more than \(.012d\). Thus (1) is precisely A, with the true extruded metric \(da^2+db^2\) independent of k. The Jacobian of \((a,b)\) with respect to \((s,u)\) at \(u=0\) is \(f=(1-z)\pi s/2+zd>0\) for \(s>0\). Near zero use the polar chart, elsewhere use compactness to obtain a uniform positive strip width. At the other edge use \(1-u\) and B. The inverse coordinates agree across the mirrors by evenness of a and oddness of b in the edge variable.
3. At the rim \(a=s,\ b=dv\) on a collar. Both arms contain an initial straight from that rim. Through second order there \(h=l,\ g=1\), so the two affine contributions cancel with \(A_0,B_0\) through order two. This matches \(P(du,w+l)\), including the mixed derivative on the moving angular cuts.
4. For an actual open isometric belt collar, replace \(h,g\) by \(l,1\) on a sufficiently short interval from zero, interpolating back with a scaled smooth cutoff before the ends of the initial straights. The modified h remains at most .31. These changes are arbitrarily small in \(C^2\) since \(h-l\) and \(g-1\) vanish through second order. All the edge checks still hold and now the whole belt is continued exactly on a positive width.

The collars join on the same material surface for all phases. This is a statement about the boundary and its neighborhoods. No global rank or injectivity claim for (1) is required. The remaining Cartesian perturbations can be compactly supported in the interior. On nested collars tending to the edges, tensor cubic splines of this kind are dense in \(C^2\) for perturbations already zero in a neighborhood of the boundary. For instance approximate on a larger interior rectangle by tensor splines from smoothing with a cubic B-spline kernel on a uniform lattice and its standard partition of unity. More explicitly, with mesh h use coefficients equal to the values of the extended perturbation at the lattice points and centred cardinal cubic basis functions. Differentiation through order two replaces coefficients by the corresponding divided finite differences, with shifted lower-order nonnegative basis functions still summing to one. The differences converge uniformly to the desired derivatives at nearby points. The support expands by only a fixed number of mesh widths. Uniformity holds for compact continuous parameter families. In this class a sector embedding with adequate margins can therefore be approximated without spending any joint accuracy at the collars.

As an independent integral constraint, for every smooth regular filling the two meridians and the straight material rim are geodesics. Their three inner angles at the mouths and pole are right angles, so Gauss–Bonnet gives
\(\int_{\rm sector} K\,dA=\pi/2\).
All the prescribed patches are flat. This total curvature must come from the free region.

## Five simultaneous phases in the circular limit

Both runs use \(k=-.67,-.335,0,.335,.67\), (1) with its original h and g, the exact circular turns with the smoothing widths set to zero, and the R1905 counterturn and horizontal lengths. This piecewise \(C^1\) limit already has the correct first derivatives at the rim. It lacks the open straight and smooth transition layers used for the second-order assertion above. There is no inference of an achieved smooth two-jet or reach value from this calculation.

Each time has separate Cartesian tensor coefficients with zero initial values and a common material grid. In each direction a clamped cubic basis on \([.002,L-.002]\) or \([.002,.998]\) drops three boundary functions at each end and extends by zero. The Gram rows are evaluated in \(\partial_s,\partial_u/f\) with f from the collar calculation. The geometric second derivatives of the base use central differences with steps \(10^{-4},10^{-4}/3\) along the two coordinates. The spline derivatives are analytic. Frozen factors \(1/f\) in second derivatives are sufficient after normal projection. 

The least squares objective centres all three first-form rows about their simultaneous mean, weights by \(\sqrt{f/\operatorname{mean}f}\) and gives the mixed row the additional factor \(\sqrt 2\). There are weak identity residuals, penalties on eigenvalues of I outside \([.46,2.1]\), and negative eigenvalue penalties on \(I\pm .998\,II\), where I denotes the computed first form. Opposite rolling centres of radius .998 are compared in both orders with the nearest sampled centre among all eight copies, including a belt mesh of \(46\times17\) and 101 positions along each meridian in the representative sector. The initial time has an additional penalty for projected widths over 9.988 on 179 directions. These are finite tests. The separate diameter report computes the maximum over hull vertices of the sampled copies and the rolling comparison there uses radius .999.

Damped Gauss–Newton steps use the exact spline variation of the normal and of both forms, differentiating the active nearest-centre and projection choices at the current iterate. Up to eight damping trials per step are allowed. The triples below give curvature weight, rolling weight and number of steps.

| Trial | Interior controls | Fit grid | Stages | Shifted grid |
|---|---:|---:|---|---:|
| coarse | \(6\times5\) | \(19\times17\) | \((.12,0,12),(.28,.20,20),(.65,.70,18)\) | \(39\times35\) |
| wide | \(9\times7\) | \(25\times21\) | \((.15,.03,20),(.35,.45,25),(.80,.90,25)\) | \(51\times43\) |

Both schedules finished, through steps 50 and 70 respectively. The shifted grids move the within-cell parameter from .5 to .419 and reduce the first base difference step to \(6\cdot10^{-5}\). They score the original fitted coefficients with no further solve.

Let E denote the largest absolute generalized eigenvalue of \(I_k-\bar I\) relative to the mean \(\bar I\), and RMS the root mean square of the two eigenvalues over phases and nodes. The curvature column is the largest sampled absolute principal curvature. The deficit is \(1.998\) minus the smallest sampled opposite centre distance.

| Trial and evaluation | E | RMS | Curvature | Deficit | Initial diameter |
|---|---:|---:|---:|---:|---:|
| coarse start | .938655 | .178465 | 11.1161 | 1.18281 | 10.43679 |
| coarse fit | .578915 | .102122 | 1.97333 | .62308 | 10.14549 |
| coarse shifted | .575093 | .102280 | 2.36401 | .66209 | 10.14997 |
| wide start | .944094 | .178561 | 11.4371 | 1.17041 | 10.43850 |
| wide fit | .597390 | .104754 | 2.28247 | .53334 | 10.19871 |
| wide shifted | .632346 | .104764 | 2.33051 | .56031 | 10.20489 |

The shifted wide quadrature gives sector areas between 23.0913 and 24.7177, Gaussian integrals between 1.5736 and 1.6213 and a least Gram eigenvalue near .2431. The principal curvatures exceed the desired limit on the sampling scale and the opposing balls overlap appreciably. The largest sampled error relative to the mean increases on changing the basis and weights. Neither schedule is evidence of a converging sequence to a single g. This leaves open both the smooth interior and the distinct area-registered construction of R1909.

## Reproduction

Run 48770633721, job 149933547460, artifact 16516176348. The 42,936-byte ZIP SHA256 is ded47ed7dcfb679ecb6e0148e071f15b21e08fa4b21134c42ea721eb5f81c8d2. Recover the two source literals with scripts/r1839/restore_workflow_sources.py and notes/r1913-face.json. Run whole_face.py with double_turn.py beside it, Python 3.11, NumPy 2.2.6, SciPy 1.15.3, OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1.

* face_trace.txt SHA256 2a8b33ceb27ee5f08a0d15ef871e94ef03dfcfd3661c41b89a3205b2045f8a33
* face_report.json SHA256 b722977d4e26119bce8710cc42f89114cf7377e8af4eca1d1ec9c56b9a3aa0cf
* face_coeff.npz SHA256 a59ea7c9509aaa1bdaad935c636cb290fa656cdbfd923106649096f3f685e864
