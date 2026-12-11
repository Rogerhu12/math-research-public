# R1953 A full-height diagonal cut matches the upright and both terminal time windows

The smooth thick motion in R1929 can be modified to achieve **exactly the same area form and the same integrated mean curvature on three time windows**, about zero and at both ends of $[-.67,.67]$. The common area form uses one fixed set of material coordinates on the entire closed sphere. Throughout the union of these windows, the moving hard network and sixteen additional open saddle patches carry a common first form. The two displacement tests hold simultaneously on an open subinterval of this union. The entire intervening motion still has the common network metric, $D_0<9.98$ and reach at least $.999$.

The windows are obtained by strict margins and continuity. Their widths are not estimated here. This leaves two open time gaps in the scalar matching and two further independent entries of the metric on the free parts even during the matched windows.

## Whole-body signs

Use R1945 with the interval of the cut **extended to the ends** of the upright straight walls. At $q=0$ put
$$
 A_0=5.09/2-\pi/4,\quad B=6.14-\pi/2-m,\quad
 t=(A_0-m)/B,\quad P=\sqrt{1-t^2},\quad z=w+Ps,
 \qquad 0\le s\le B .
$$
In the notation of that cut take $R=2.01$, $a=1.009$, $U=\tan a$, $F=\tan f$, $p=U-t$ and $h=t-F$. Here h is a control of the cut. Vary $m,f$ on the parallelogram
$$
 \binom m f=
 \binom{.3067822116}{-.1306145233}+
 \begin{pmatrix}.0001846646&.0001571518\\
                  .0001586333&-.0007213817\end{pmatrix}
 \binom{\zeta_1}{\zeta_2},\qquad |\zeta_i|\le 1 .
$$
The determinant is nonzero. Use the true pair $(\mathcal A_T,\mathcal H_T)$ at either terminal inclination of R1949, with its integer enclosures, and let $G=(\mathcal A-\mathcal A_T,\mathcal H-\mathcal H_T)$.

The following entire-box bounds are rounded outwards.
$$
\begin{array}{c|cc}
 &\partial_{\zeta_1}&\partial_{\zeta_2}\\ \hline
 G_1 &[.006698,.007304]&[-.001159,.001155]\\
 G_2 &[-.000178,.000178]&[.003310,.004689]
\end{array}
$$
At the centre the two actual upright quantities lie in
$$
 [204.930620,204.931166],\qquad[114.204718,114.205043].
$$
Integrate the derivative bounds from the centre to each face. With the unrounded interval endpoints,
$$
 \zeta_i G_i>.005176\quad(i=1),\qquad
 \zeta_i G_i>.002908\quad(i=2),\qquad |\zeta_i|=1 .
$$
Thus a common zero exists by the rectangular intermediate value theorem. Only the sign on each pair of opposite faces is needed, so any sufficiently small continuous perturbation of both maps retains a common zero.

Here are details for reproducing the signs. Use the two uncut expressions in R1937 and add the R1945 cut increments in all eight sectors. The top and bottom endpoints of the cut add no edge of positive length. In the arc integrals, for $f\le\alpha\le a$ put
$$
 Q=P^2+(\cos\alpha+t\sin\alpha)^2,\qquad
 W=(U-t)b_1+R[\cos\alpha-\cos a-t(\sin a-\sin\alpha)] .
$$
The integrands of $\Delta A_K,\Delta H_K$ in that order are
$$
 R W(\sqrt Q-2\cos\alpha),\qquad
 R[2\psi(\tan\alpha)-E\sqrt{1+t^2}\cos\alpha]-2PW/Q ,
$$
where $E=\arccos(t^2)$. Add the straight pieces analytically, using linear W and constant v. The centre integrals use the interval midpoint formula of R1949. For the parameter derivatives, replace $\alpha$ by $f+(a-f)x$ and include $a-f$ in the integrand. Enclose the derivative by interval differentiation on each entire x cell, using the enclosing coordinate box for m and f and the exact direction of the indicated matrix column. Integrate these interval bounds directly.

Run 48784725505, job 149982000935, verified all signs with 384 cells, so neither conditional refinement was needed. The floating-point diagonal solve only proposed the decimal centre and matrix. The verification uses integer outward arithmetic at scale $10^{16}$, including the terminal bounds of R1949. Artifact 16522488438 contains `upright.json` with SHA256 `9987ef5771e7ff34221e0b4125b729b836b976c3e624785ef319c05ee2535b88`. Restore all three literal inputs with the R1839 loader and the [manifest](../notes/r1953-127.json).

## Keeping the whole geometry

At the upright setting both axis margins on the trimmed strip exceed .044. The first and last straight spans exceed .48 and 1.809. The arc clearance $R Q^{3/2}-4P$ exceeds .147 at both angle endpoints. The same inequality holds throughout by the single-maximum calculation of R1945. These are box bounds from the same certificate. The two endpoint heights now meet the old kink and the top. The incident faces there are planes. Beyond each end the extended cutting plane is redundant. At the lower end, as z decreases the cut allows increasing $x+y$ since the inward trim is beginning with positive slope, whereas the lower square has constant width. No new curved cone occurs at either vertex.

For continuity in time we need a genuine way to turn this cut off. First check the whole scaling of $(p,h)$ by $0<\lambda\le1$ at zero. Uniformly in the box,
$$
 4.26<B<4.27,\quad .340<t<.342,\quad
 1.58<U<1.60,\quad -.133<F<-.130,\quad
 1.238<p<1.260,\quad .470<h<.475 .
$$
For the lower bound on h one may use the direct certificate $h>.4712$. Denote the scaled slopes by $F_\lambda=t-\lambda h,\ U_\lambda=t+\lambda p$. The integral subtractions in the span numerators of R1945 are both at most $2.01\lambda^2(1.735)^2/2$. This suffices for the second span throughout, and for the first through $\lambda=.64$. Above that, the first subtraction is at most
$$
 2.01\left(\sqrt{1+.133^2}
       -\frac{1-.133(1.60)}{\sqrt{1+1.60^2}}\right)<1.20
       <4.26(.470)(.64).
$$
Both spans have uniform positive lower bounds. The face and edge curvature checks persist since the angular interval only shrinks.

The width $W_\lambda$ of the cut cannot exceed $W_1$ at any position. Indeed $v/\sqrt{1+v^2}$ is the affine function of s with slope $-1/R$ clamped to the interval of its two constant values. For $\lambda<1$ the clamping interval is nested in the original one. The difference $v_1-v_\lambda$ can change sign only from positive to negative. If the unclamped line of the first profile is higher, a negative difference is possible only when the second profile has already reached its lower plateau, after which the difference cannot increase. In the reverse order a positive difference is possible only on the second profile's initial plateau. The equal integrals of the two profiles now give the width claim by partial integration from the starting point. This proves a uniform margin from both axes.

To implement the cut near zero retain the R1925 onset $\delta=q$ for small q and use the chosen m there. Start at $z_L=w+10q$ and end at $z_R=H-q$. In R1945 use $B=(z_R-z_L)/P_x$ in the x plane, with the analogous choice in the y plane, and use the two fixed controls as chosen at zero. For positive sufficiently small q the straight wall assumptions hold throughout this interval. Indeed the two kinks are at $w+(\pi/4)q+O(q^2)$ and $w+(2-\pi/4)q+O(q^2)$. At the latter height the excess of the axial short circle over the high plane is $O(q^2)$ and the upper straight slope tends to $-t/P<0$, while the high plane has slope tending to zero. Thus both widths are strictly on the straight portions and the angular cut of R1925 is inactive there.

The underlying R1925 argument remains valid near zero for the whole compact range $.306\le m\le .421$. At zero the two slopes are equal, the straight lengths positive, the top is strictly below the high-plane y bound, and $r_{\rm all}=0$ in the notation of R1925. The side test at $y=.005$ has strictly negative r at zero uniformly on all heights. The short angle satisfies $T>a$ and $T-a<.4$, while $v$ tends to $\pi/2$. The axial radius test has strict margin since $1+\ell^2>1$ and $v=\pi/2$ in the limit. The angular test using $h_{\rm belt}\sin\lambda_{\rm arc}-q\cos\lambda_{\rm arc}$ has limiting upper bound zero. These are open conditions. The low corner requirement $V\ge C$ holds by the two kink expansions. All strict modified-cut checks above also persist by the compactness and one-sided join arguments of R1945.

Keep the two independent circular edges initially, remove the independent second-edge correction as in R1945, then taper the two controls to zero while keeping m fixed. After removing the cut return m continuously to the original law in this same small neighborhood. This constructs a continuous family with a uniform tube for the whole parameter box. The original terminal geometry is unchanged.

## Smooth realization and common labels

Choose the R1929 and R1945 smoothings continuously over the compact box. The arm correction in R1929 is uniform on this enlarged range since the two positive straight lengths near zero are bounded below and the straight angles stay in a compact interior interval. Use $\xi=0$ at both terminal times and the same symmetric smoothing there, so the end surfaces are congruent. The small positive-turn radius perturbation can still be strictly monotone just before the final time. The smoothings have the R1929 tube bound uniformly, by its distinct- and coincident-foot arguments, since the ideal families have unit reach and continuous core projections even at $q=0$. The initial diameter also keeps the stated strict bound.

At the three distinguished times the two scalar quantities of the smoothings converge uniformly to the ideal ones. This follows for example by applying the fixed positive parallel-layer moment comparison of R1945 on the smoothed boundaries. To identify the limits, compare the enclosed volumes at three distinct small positive offsets and at zero. Volumes converge by the uniform graph approximation and the boundary tube, and the coefficients are the required area and curvature integrals. Therefore the face signs persist for a sufficiently close fixed smoothing when the target is itself the pair of values of its smooth terminal surface. Fix a common zero of this perturbed system. We have now matched **both exact quantities** at $-Q,0,Q$ for a single smooth spatial family with the full belt motion.

For the three time neighborhoods use two additional small variations per replicated sector. Reserve compact pieces of the exposed circular regions by exact local signed distance as in R1945. Near zero one may take $ .02<\theta<.70$ on each of the two new edges and $ .02<\alpha<.77$. Near each terminal time use the R1933 rectangle in $(\theta,\beta)$. The interval of intrinsic angular coordinates can be taken the same at both ends. Choose two disjoint closed disks with slightly larger open charts in the terminal rectangle, for example within
$$
 .04<\theta<.66,\qquad
 .03<\beta<.33\quad\text{or}\quad .42<\beta<.72 .
$$
Use one congruent copy on each of the two upright strips. All these charts carry exactly the same first form on the corresponding labels by the displayed circular parametrizations. Leave room for small disjoint bump supports at two different positive $\theta$ values in the unused parts of those regions. Compact subcharts suffice for every reservation.

For each bump choose a smooth positive interior function supported in its small chart, extend by zero, and vary by its normal graph with the same coefficient on all symmetry copies. The first variations of the two integrals have densities $(\kappa_1+\kappa_2,2K_G)$. On these circular regions the two principal curvatures are $-1$ and $b_\theta=\sin\theta/(2.01-\sin\theta)$. Hence the vectors $(b_\theta-1,-2b_\theta)$ at the two distinct values are independent. For sufficiently small supports the two-by-two derivative remains invertible. The implicit function theorem supplies continuous coefficients keeping both integrals equal to the distinguished common values on all three windows. They vanish at the three distinguished times. Beyond the smaller windows taper the coefficients to zero within the larger chart neighborhoods. All perturbations can be arbitrarily small in the strong spatial $C^2$ topology. In applying R1929 first choose a slightly stronger tube bound, for example $.9995$. Small smooth perturbations retain $.999$ by the same distinct-point and local Taylor estimates. The original witness argument using the final open turn and the two belt labels is unaffected.

Finally prescribe common saddle labels in the three windows, with the sign of the angular coordinate chosen to preserve surface orientation. The R1945 disk isotopy argument works for two labeled disks in each sector. Shrink both and move centres one at a time in the connected complement of the other, using temporary positions if necessary. All corrections avoid the fixed network. At all three windows the area forms agree on the prescribed network and near the chosen disks. Each remaining connected sector has equal total area by symmetry and the whole-body equality. Apply the compactly supported relative Moser corrections of R1945 with the **same** reference form on the three windows. Their endpoint values extend across the two gaps by their defining isotopies off the network. The maps thus give one continuous material family with the properties in the statement.
