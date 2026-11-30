# R1167. An entire periodic isometric collar at both moving caps of the R1165 metric, and the finite transverse width forced deeper in the real shoulder

Fix the complete initial embedding $F_0$ and metric $g_*=(F_0)^*e$ of R1165, including both of its narrow pre-bent strips. We change the subsequent *shape of the caps*, not the input metric. There is now an exact isometric motion on each complete marked inner disk together with an exterior collar of one fixed positive width and **all** longitudes, including where the actual initial curvature changes sign, the initially flat traces, the transition from a rigid cap piece and the original two characteristic tangencies of a planar circular rim. Each has four further open passages reaching $l=2.00$. All data on each overlap are from the same surface. The whole original cap translations, parameter range, long fixed lower grip and one common initial metric are retained.

There is a price for the subsequent continuation. At radius $1.42$, two points with transverse separation $2\cdot10^{-5}$ cannot both keep their respective flank rigid motions, even allowing relative Gram error $10^{-6}$ and the required closed-surface reach. On the same actual input the exact obstruction even holds at separation $.00080$. This result allows a wider free two-dimensional field. The full exact motion has not been extended over the whole $2.85$ channels and the common turn.

## 1. Entire caps, one later cap clock, unchanged true starting geometry

Use the $X,Y,Z$, $r_f=1.01$, $A=1.37$, $y_1=.045$, $y_2=.085$ and $e_y=10^{-5}$ of R1165. On each of the *original* strip cores $|Y-y_j|<e_y/2$ the fixed graph function $g(Y)$ has $g''=-.54$. We use $g_*$ solely for the first fundamental form. Choose the normalized nonnegative smooth even mollifier proportional to $\exp(-1/(1-(16x)^2))$ on $|x|<1/16$, zero elsewhere. Let $\Xi$ be the cumulative integral from $-\infty$ of its convolution with $4\mathbf 1_{[-1/8,1/8]}$. Then $\Xi=0$ up to $-3/16$, $\Xi=1$ from $3/16$ on, and $0\le\Xi'\le4$. In R1165 (5) replace just the later $Y$-angular profile and amplitude by
$$
 f_1(Y)=\frac12\sum_{j=1}^2\Xi((Y-y_j)/e_y),\qquad \mu_1=2\,10^{-9}.
 \tag{1}
$$
The meridional and axial motions are unchanged. The physical angles of a lower and upper cap directrix are respectively $-\mu_1(2t/\pi)f_1$ and its opposite. The finite endpoint angle increment across each pre-bent strip has absolute value $\Delta=\mu_1/2=10^{-9}$. The large upper-rim rise still comes from the original channel path. The angle in (1) is used to pose the nonplanar gates and is not its source.

For all $\mu\in[0,\mu_1]$, substituting that $\mu$ in (1) gives exactly the same $G_0$ and $g_*$ as R1165. In (5) its $\max|\theta|$ is below the old value, and $\max|\theta_Y|\le \mu_1(2/e_y)=.00040<.000438$. The $Z$ and mixed estimates in R1165 (8) depend only on $\max|\theta|$ at fixed $Z$ and on the known cutoff $S_z$. Thus the entire closed comparison still has its signed tube of radius $1$, $D_0<9.90$, held displacement greater than $1.990$, pointwise fixed planar open grip of diameter at least $2$ and positive full Euclidean quotient distance. The new smooth cutoff introduces no third-derivative mark. The same complete relative Gram upper and lower bounds in R1165 apply. We use this field for the complete comparison and for the exact cap data only.

At any cap where $S_z=s=\pm1$, outside the tiny active windows the angle in (1) is a constant on each $Y$ interval. On that interval its entire inner cap is the restriction of a *single fixed world rigid motion at that phase*: the cap directrix satisfies
$$
 C_t(Y)=R_\theta (Y,sg(Y))+c(t)
$$
with a constant $c(t)$ determined by its actual integrated prefix. The rotation fixes the world $X$ direction. For the upper cap include its actual axial translation. Both marks lie in the zero-angle region, where precisely the prescribed original poses are retained. This description gives all the relative rigid translations; it is not admissible to rotate the plateaus independently about arbitrarily selected axes. Within the windows the inner cap has the actual same-metric cylindrical deformation (6),(7) of R1165.

## 2. A symmetric regular-singular Cauchy problem covering the active windows

Let $x=\phi$ be the original material angle and $y=r-r_f$ on the exterior side of a single entrance. On a strictly smaller angular neighborhood inside $|Y-y_j|<e_y/2$, the true exterior metric satisfies
$$
     D=-K\det g_*=y^3 k(x,y),\qquad k>0,\qquad y\ge0 .          \tag{2}
$$
Indeed the first nonzero reference meridional Hessian term on the exterior is $-4c_1y^3dr^2$, $c_1>0$, and the second independent component in the lower graph is $+.54dY^2$. At the four lower entrances $r_X\ne0$. The coordinates have nonzero Jacobian and the upper graph is the reflected one. This is R1165 (10),(11); shrink to retain the strict sign. The fixed tensors on this exterior one-sided small rectangle are smooth, have bounded derivatives to each finite order and are analytic before the later boundary clock. Its $y$ width and angular extent can be chosen so that it contains the entire varying part $|.997r_f\sin x-y_j|\le3e_y/16$ at the entrance as well as open intervals on both sides of it. Compactness and the large open margin to $e_y/2$ suffice. The compactly supported later motion need not be analytic.

Orient each patch from its true cap data. Write $a=II_{xx}$, $b=II_{xy}$, $c=II_{yy}$. At the incoming edge $|a|$ is bounded below uniformly for all phases by the actual cylinder curvature in (7) and $|Y_x|>.99$ on these windows. In particular it stays nonzero on the two plateau neighborhoods of the compactly supported angle variation, because the initial $g''=-.54$ there. Gauss gives $c=(b^2-D)/a$. Define
$$
 \rho=1/a,\qquad q=b/a,\qquad w=\sqrt D=y^{3/2}\sqrt{k},\qquad v=w\rho .
$$
Use the Christoffel symbols of the fixed metric in these very coordinates, and put
$$
 U(q)=\Gamma^x_{yx}+(\Gamma^y_{yx}-\Gamma^x_{xx})q-\Gamma^y_{xx}q^2,\quad
 V(q)=\Gamma^x_{yy}+(\Gamma^y_{yy}-\Gamma^x_{yx})q-\Gamma^y_{yx}q^2 .
$$
In fact the two Codazzi equations are $a_y-b_x=U(q)/\rho+\Gamma^y_{xx}D\rho$ and $b_y-c_x=V(q)/\rho+\Gamma^y_{yx}D\rho$. Thus the equations with smooth coefficients at $y=0$ in the unsymmetrized variables are
$$
 \begin{split}
 \rho_y&=q\rho_x-\rho q_x-U(q)\rho-\Gamma^y_{xx}D\rho^3,\\
 q_y&=q q_x-D\rho\rho_x-D_x\rho^2+V(q)-qU(q)
           +D\rho^2(\Gamma^y_{yx}-q\Gamma^y_{xx}).
 \end{split}                                                     \tag{3}
$$
In particular all the terms of the second source that depend on $\rho$ carry $D$ or $D_x$. This is an actual coefficient condition and cannot be inferred solely from coalescence of two speeds.

For $y>0$ the exactly equivalent system becomes
$$
 \begin{split}
 v_y={}&qv_x-vq_x+\frac{3}{2y}\,v+
       [k_y/(2k)-qk_x/(2k)-U(q)]v-\Gamma^y_{xx}v^3,\\
 q_y={}&qq_x-vv_x+V(q)-qU(q)+
          [\Gamma^y_{yx}-q\Gamma^y_{xx}-k_x/(2k)]v^2 .
 \end{split}                                                     \tag{4}
$$
Its principal matrix in $(v,q)$ is the symmetric matrix with diagonal $q$ and off diagonal $-v$. Its only unbounded coefficient is the *constant projection* $3v/(2y)$ in the first component. The original incoming $\rho(x,0)$ is essential independent data, even though the symmetrized variable vanishes at $y=0$.

Here are existence, traces and localization details. Continue the coefficient functions and the incoming $\rho,q$ smoothly in $x$ to a circle containing a slightly larger interval than the one of interest, retaining $k>0$ there. Use a slightly larger original patch of the actual geometric coefficients before making this auxiliary extension. A short finite dependency cone from the region to be used will stay inside that original patch; the auxiliary extension need not be an intrinsic metric outside it. The initial traces of $\rho,q$ are the smooth functions determined by (1) and the actual cap, with all finite angular norms and their bounds uniform in phase. In (3) determine the coefficients of a polynomial $(\rho^a,q^a)$ in $y$ through order $p$, for instance $p=5$, by equating each derivative at zero from that system. There is no division by $y$ in this recursion. The residual in either row of (3) is $O(y^p)$ in any fixed finite angular Sobolev norm. With $v^a=w\rho^a$, this gives a residual bounded by $Cy^p$ also in (4), since the first residual acquires the extra factor $w$.

Start the regular system (4) at $y=\epsilon>0$ with these polynomial data $(v^a,q^a)(\epsilon)$. For an integer $m\ge4$ use the ordinary periodic $H^m$ energy for the difference $B=(v,q)-(v^a,q^a)$. While $\|B\|_{H^m}\le1$, its norm satisfies
$$
  \frac{d}{dy}\|B\|_{H^m}\le
       \left(\frac{3}{2y}+C_m\right)\|B\|_{H^m}+C_m y^p .       \tag{5}
$$
The principal matrix is symmetric without differentiating a $y$-dependent symmetrizer. Commuting angular derivatives in its two entries costs first angular derivatives in $L^\infty$ and the usual one-dimensional product norms; the difference of principal matrices multiplies a bounded derivative of the approximate state. All remaining nonsingular coefficients have bounded spatial derivatives on the compact neighborhood. The singular projection commutes exactly with every angular derivative and has operator norm $3/(2y)$. These facts prove (5) with its stated exponent, independent of the initial $\epsilon$. On a common sufficiently small $y$ interval, integration from $\epsilon$ yields $\|B(y)\|_{H^m}\le C'_m y^{p+1}$ because $p-3/2>-1$. The regular symmetric hyperbolic continuation criterion and a bootstrap give this common interval for all $\epsilon$ and all phases.

For two starts at $\epsilon'<\epsilon$, their difference at $\epsilon$ is $O(\epsilon^{p+1})$. The analogous homogeneous estimate in $H^{m-1}$ on $[\epsilon,y]$ is at most $C(y/\epsilon)^{3/2}$ times that initial discrepancy. This proves convergence on positive intervals and prescribed traces at zero; in particular $v/w-\rho^a=O(y^{p-1/2})$ and $q-q^a=O(y^{p+1})$ in $H^{m-1}$. Thus $a=1/\rho$, $b=q/\rho$ and $c=(q^2-D\rho^2)/\rho$ have their actual incoming values and $a$ stays away from zero. The estimates converge uniformly in phase and the nonsingular positive-start systems depend continuously on it. They give continuous second form and the material regularity needed for integrating the frame up to the cap. One may choose $m$ larger at the outset to take the finite number of derivatives used below. Further radial regularity follows from (3) and the positive trace of $|\rho|$. Uniqueness in this construction uses the fixed $\rho_0,q_0$ and the indicated asymptotics, not arbitrary solutions prescribed only by $v(0)=0$.

In a subarc on which a plateau rigid motion holds, the cap and the rigid continuation of the true reference have the same full incoming Cauchy data. On an open subarc inside the pre-bent strip both have $a\ne0$. The rigid solution of (3) has the same Taylor coefficients through order $p$. For (4) one obtains the same difference estimate on a shrinking dependency interval using a boundary speed above $\sup(|q|+|v|)$; the outward boundary flux then has the favorable sign by symmetry. At $\epsilon$ the discrepancy on the slightly larger common subarc is $O(\epsilon^{p+1})$. Taking $\epsilon\downarrow0$ eliminates it on a true **two-dimensional open overlap**. Equivalently one can extend matching data on the larger arc and use finite propagation at each positive start before taking the limit. The resulting agreement is of both shape coefficients and of the Gauss-eliminated third, on the actual metric. It is not an assumption about a freely spliced Cartesian cutoff.

## 3. Both complete periodic post-cap collars and eight long passages

There are four disjoint active windows on each head, at the two signs of $X$ for each $y_j$. On their angular complements continue the actual plateau motions of §1 by applying each corresponding rigid motion to the original surface. This is legitimate across *all* such angles, including the two tangencies $Y_x=0$ and the angular sign-change fronts of $K$ outside the active cores. No local PDE theorem is required there. At each boundary §2 agrees with that rigid continuation on an open overlap. Decrease the common radial width once for the finitely many windows so those overlaps retain positive size. The fundamental equations integrate with exactly the cap position and frame on every window. On all overlaps the two first-order reconstruction systems agree and the initial positions and frames do, so the Cartesian positions do also. The full $2\pi$ seam closes on a plateau by its true cap rigid motion. On the whole mouth use the common frame and the matching $II$ for the six Cartesian jets. Thus this gives actual isometries of both complete disks and complete positive-width, all-angle exterior collars of *one fixed* $g_*$, uniformly through the original phase period. No narrow piece is substituted for an unresolved angular seam inside this stated collar.

These complete collars attach to the long real tongues. In the smaller central half of each active window use $X,Y$ of R1165 (10). For the new smooth clock the exterior solution of §2 agrees with its continued cap cylinder in $II_{\phi\phi},II_{\phi r}$ through third radial order. This follows directly by comparing the Taylor coefficients in (3) or the original covariant Codazzi system, since the cylindrical metric differs from the source by $O(y^4)$ and $K\det g_*=O(y^3)$ as in R1165 §5. Here the $p=5$ error, divided by $w$ when recovering $\rho$, is $O(y^{9/2})$, sufficient for this comparison. Consequently $II_{XY}=O(y^3)$ and $II_{XX}=(K\det(g_*|_{X,Y})+II_{XY}^2)/II_{YY}$ has strictly the original sign just outside the cap. On the full true line $Y=y_j$, the original inverse-metric graph Hessian test of R1165 §4 proves the reference $II_{XX}$ retains its sign all the way across the taper and beyond $l=2.00$. Continue the two actual $Y$-evolution Cauchy data along that line with the interpolation of R1165 §5. Start that interpolation *after* a positive overlap with the complete collar in these central windows, by first keeping a slightly smaller complete collar. Keep the two functions unchanged on the initial open segment. The strictly hyperbolic, noncharacteristic $Y$-evolution on this long compact interval gives an open tube through its entire length, and uniqueness on the initial overlap gives the very same immersion as the collar. The other windows and plateau boundaries remain disjoint after restricting the new transverse widths. The known cap frame determines every outgoing frame and position, and both cap positions retain their physical relative axial translation.

The widths of the full collars depend on the fixed core widths and coefficients. The result actually recovers the omitted longitudes at the cap mouths; it does not propagate all those longitudes to $l=2.00$. As $\mu\downarrow0$ with the same $g_*$ these exact pieces converge in $C^2$ to the corresponding original pieces with the prescribed upper translation, by (5) and the regular continuation on the tongues. The compact-enlargement and separation argument of R1165 §5 then yields the same $.996$ signed normal-product radius on the retained *partial* pieces for sufficiently small positive $\mu$. The complete comparison has radius $1$ already for the stated (1); no complete compatible exact outside field has been inferred.

## 4. Where the two plateau motions must cease to be rigid, even at one part per million

At the final phase of (1) use the lower cap and either core. Write $H=Z_c(1.01)$ for its unbent plane height. By $Q(v)+Q(1-v)=1$ in the R1165 definition of its sine slope,
$$
              H\ge .36\sin\omega/2>.0566 .
$$
Fix $X=1.003\sqrt{1.42^2-(y_j/.997)^2}$. Choose two actual material addresses with this same $X$ and $Y_\pm=y_j\pm W$, where $e_y\le W\le .004$. They lie in the initial lower outgoing graph, with $r$ within $.001$ of $1.42$. On this part $Z_0'(r)=\tan\alpha_0<-.329$, starting from $Z_0(A)=0$. Set $\zeta(Y)=Z_0(r(X,Y))-H$. Then $-.16<\zeta<-.072$. The two points belong to the two different constant cap angles extended in $Y$. The original chord in the $(Y,Z)$ plane has horizontal component $2W$ and absolute vertical slope below $.023$: $Z_0'$ is below $.333$ in magnitude, $|r_Y|\le .09/(.997^2\cdot1.419)$, and $|g'|<.000022$. Hence $2W\le d_0<2.001W$ for its length. The entire material path at this $X$ has reference length below $2.001W$ by the very same derivative bound.

Suppose that the two points were both to follow the rigid extensions of their respective adjacent cap pieces. Remove the common earlier rigid motion. Write $\gamma(Y)=(Y,-g(Y))$, $\theta_L$ for the earlier marked cap angle and $\theta_R=\theta_L-\Delta$. With $e_z=(0,1)$ within this two-plane the new chord minus the old is exactly
$$
    E=\int_{Y_-}^{Y_+}(R_{\theta(Y)-\theta_L}-I)\gamma'(Y)\,dY
              +(R_{-\Delta}-I)\zeta(Y_+)\,e_z .                 \tag{6}
$$
Indeed the two rigid extensions carry each point at height offset $\zeta$ by exactly that rotation relative to the actual cap directrix there. This derives the translation difference from the true integrated prefix, including its nonzero original $g'$. The first term of (6) has norm at most $2.001W\Delta$. The horizontal component of the last term is $\zeta(Y_+)\sin\Delta<0$ and the vertical component has magnitude at most $.08\Delta^2$. The unit old chord points horizontally to the right with horizontal cosine above $.9997$. Projecting (6) and using $|d+E|\le |d|+\widehat d\cdot E+|E|^2/(2|d|)$ for the old chord vector $d$ gives
$$
                    |d+E|\le d_0-.062\,\Delta .                 \tag{7}
$$
In detail the main loss exceeds $.0719\Delta$, the integral costs at most $.0081\Delta$, and $|E|\le.169\Delta$ with $d_0\ge2\cdot10^{-5}$ and $\Delta=10^{-9}$. There is strict numerical room in (7).

Compare this with a closed embedded surface of relative metric error $\varepsilon\le10^{-6}$ and reach $\rho\ge .1D_0$. Here $D_0>8$ from two opposite $X$-axis far mouths of the true initial channels ($Y=0$, $B_0\ge A+S\cos\omega$), so $\rho>.8$. Its true shortest intrinsic distance $s$ between these two material marks satisfies $\sqrt{1-\varepsilon}\,d_0\le s\le 2.002W$, by comparison of *all* material path lengths and the fixed-$X$ path just described. Its minimizing geodesic has spatial curvature at most $1/\rho$, independent of which material path it follows. Its actual world chord therefore has length at least
$$
  2\rho\sin(s/(2\rho))\ge s-s^3/(24\rho^2)
                \ge d_0-1.002\,\varepsilon W-.524 W^3 .        \tag{8}
$$
For $W=e_y$ and $\varepsilon=10^{-6}$ the allowable loss is less than $1.01\,10^{-11}$ while (7) requires at least $6.2\,10^{-11}$. More generally every $W$ from $10^{-5}$ through $.00005$ is excluded at that tolerance: the right side loss in (8) is still less than $5.02\,10^{-11}$. At $\varepsilon=0$ every such $W$ through $.00040$ is excluded, since $.524(.00040)^3<3.36\,10^{-11}$. Thus an exact branch cannot keep both indicated plateau motions as closely spaced rigid flanks at this deeper radius, even though the motions are exactly right for the cap and its first entire collar. At least one selected flank must be freed at each of these separations. This is a local-in-label necessary consequence for the given finite terminal pose, not a lower bound on the metric error of competitors releasing those two positions. It does not forbid the long free tongues, whose positions deeper in the shoulder were determined by the actual Codazzi integrations instead of by these two rigid extrapolations.

The nonlinear all-angle collar, the long spatial exits and the physical widening constraint all refer to the same $g_*$ with (1). They leave a coupled wider angular return and a single macroscopic outer turn to solve; none of (3)–(8) equates two independently developed far-circle frames.
