# R2069 A spherical edge prevents reversal of the neighboring cylinder even in the limit

One end of R1997 has a cylinder continuing from a marked arm into a free sector, followed transversely by a sphere at the high corner. **This initial geometry alone prevents uniformly thick motions of distortion tending to one** with the opposite marked arm bend at the other time. No final shape past that arm is prescribed. No assumption of supporting contact or of a transverse sign is made. The proof uses the intermediate times, but needs no uniform modulus of continuity in time.

## The initial chart and the required other arm

Take the end at which the upper x arm is long. Write $q=.67$, $h=\sqrt{1-q^2}$, $\psi=\arccos(-q)$ and use R1997 coordinates. Let s be arclength from the belt towards the pole, $.20<s<.45$. Put $\alpha=\psi-s$. The circular limit contains the following chart, with extensions and with N the outward normal.

* For $0\le y\le B$ it is $(A,y,C)+N$, $N=(\sin\alpha,0,\cos\alpha)$.
* For $y=B+z$ with $0\le z\le z_0$ it is $(A,B,C)+N$, $N=(\cos z\sin\alpha,\sin z,\cos z\cos\alpha)$, where $z_0>0$.

Indeed the x crease has the two x-plane normals of R2065, and $\beta<\alpha<\psi$ strictly, since $\psi-\beta>.67$. Up to B the high-plane r is nonpositive. At B the additional normal $(0,h,q)$ gives the spherical extension for small positive z by strictness in the other two coefficients. The chart metric is
$$
 dy^2+\phi(y)^2ds^2,\qquad
 \phi=1\ (y\le B),\qquad\phi=\cos(y-B)\ (y>B).
$$
At the exchanged end prescribe only the marked $y=0$ arc with its outward normals, in the limit
$$
 (O,0,Z)-N,\qquad N=(\sin(P+s),0,\cos(P+s)),\quad P=\arccos q .
$$
This is the true reverse unit bend by $r-P\ge .67$ in R1997, where r here denotes its angle parameter. O and Z are constant on this arc.

The claimed exclusion applies to any sequence of closed motions with reach at least $.94$ throughout, whose initial charts converge to the displayed chart in length ratios with the indicated positions and normals, and whose final marked arcs and normals converge as stated, all up to choices of ambient frame. Length ratios between the initial and each successive realization are required to tend uniformly to one in both directions on the same labels. For example a vanishing uniform spectral error to a common metric would suffice. The initial convergence holds for arbitrarily fine R1997 approximations by the local graph convergence in R1929. The chart can be adjusted on the axial strip to take the true s labels by the same small material corrections. Changes restricted to the belt, end straights and separated high-corner rectangles of R2065 can stay off this chart.

The reach bound here is weaker than the required bound for these approximations. Indeed $.84<cS<.85$ gives $C>1.52$, $3.08<A<3.09$, $.30<B<.325$. At the long extreme $X=m+R_c\sin\alpha_0$, $Z_0=R_c(1-\cos\alpha_0)$ with $\alpha_0=.38965$ the initial cap angle. Thus $Z_0+\cos\alpha_0\ge1$. The long straight satisfies $b>3.82$ using $\psi<2.31$, $U<.394$, and $b\cos\beta<A$. Consequently $b\sin\beta>2.24$ and $H>4.76$. The two poles alone suffice.

## Limits at freely chosen times

Take any one time from each motion. On compact subcharts pass to uniform limits F and N after translation. Positions are equicontinuous by the length bound and normals by the curvature bound $1/.94$. For nearby chart points of intrinsic distance d in the displayed metric,
$$
 2\rho\sin(d/(2\rho))\le|\Delta F|\le d,\qquad \rho=.94.
$$
This follows as in R1977. Short paths cannot shorten by leaving the extended chart, and the reach chord bound applies in every realization.

The limits are uniformly $C^{1,1}$ for F with the displayed metric. Here are details for the curved part of this argument. For the $C^{1,1}$ metric g above, the squared distance from x to $x+w$ is
$$
 g_x(w,w)+\tfrac12(\partial_wg)_x(w,w)+O(|w|^4)
$$
uniformly on compact subcharts. Indeed the constant speed minimizer has velocity $w+O(|w|^2)$ by its bounded Christoffel symbols and speed $O(|w|)$. In the energy the constant-coefficient linear velocity error integrates to zero. The squared distance between $x\pm w$ is likewise $4g_x(w,w)+O(|w|^4)$ by symmetry of the linear term. The chord bounds give the same expansions for squared spatial chords, hence centred second differences bounded by $C|w|^2$ by the parallelogram identity. Mollification gives the stated regularity with uniform constants. The limiting N is a unit normal by the tangent-ball inequalities. Its derivative has operator norm at most $1/\rho$ in g.

On the terminal chart the whole cylinder through $y=B$ is forced. For detail let $f=F_z$. The flat metric gives $\det D^2 f=0$ almost everywhere as in R1977. On $y=0$ we have $f_y=0$ by orthogonality to the given tangent and normal, and $f_s=\sin(P+s)$ strictly increasing. Apply the R1977 null-slice argument, reversing sign if needed, to any compact s interval and the rectangle through B. Thus $f(s,y)=f(s,0)$ throughout, first for almost every s and then by continuity. The horizontal projection now has metric $\cos^2(P+s)ds^2+dy^2$. The cosine is strictly positive. In its Euclidean coordinates the projection is rigid since all second derivatives are normal to a full planar basis almost everywhere. The arm is therefore translated in the transverse direction, and at $y=B$ its N is unchanged from the arm by continuity. In particular across any bottom chord of the spherical part, $\Delta N=-\Delta F$ at this end. Initially $\Delta N=\Delta F$ there.

## Why the sign cannot change

Fix a sufficiently small square of side e in the spherical part with its bottom edge on $y=B$. Use its two bottom vertices as material labels. By the endpoint limits, at some intermediate time in each sufficiently late motion
$$
 \Delta N\cdot\Delta F=0
$$
for this chord. Pass to a limit at these times. On the square the almost everywhere Gauss equation gives determinant one for $dN$ relative to $dF$. This follows by differentiating the connection form weakly as in R2005, or by mollifying the $C^{1,1}$ immersion locally in the open square. The connections converge in local finite $L^p$ and the quadratic terms converge in $L^1$. The two eigenvalues are thus of one sign at each regular point and have magnitudes between $\rho$ and $1/\rho$. No constancy of that sign is assumed. The operator differs from a scalar by at most $(1/\rho-\rho)/2<.062$.

Use $E_1=F_s,E_2=F_y$ at the bottom left as fixed orthonormal axes. Write $u=N\cdot E_1,v=N\cdot E_2$. Choose e so the two F derivatives differ from their starting values by less than $.01$, possible uniformly by the limit estimate above. Then
$$
 |u_y|,|v_s|<.08,\qquad |Du|,|Dv|\le1.07,\qquad
 \det D(u,v)>.9
$$
almost everywhere. The last determinant is exactly the tangential projection determinant of $dF$ since the relative determinant is one. The directional bounds hold on the boundary as Lipschitz bounds by continuity. At bottom left $u=0$, and at bottom right $|u|\le .02e$ by the zero chord product and $|\Delta F/e-E_1|<.01$. Thus $|u|\le .10e$ on both vertical edges and $|u|\le1.10e$ on the two horizontal ones. Stokes for Lipschitz functions gives
$$
 .9 e^2 <\int\det D(u,v)=\oint u\,dv
 \le(2\cdot .10\cdot1.07+2\cdot1.10\cdot .08)e^2 .
$$
This contradiction proves the claim. A common-metric completion retaining the arm motion must change the approach to the spherical edge already at the long end. The result supplies no numerical lower bound on the necessary distortion.
