# R463. An exact moving spatial annulus of uniformly positive width

The fixed b11c metric equals the original unmarked rotational metric near the outer equator. In signed meridian arclength it is $ds^2+f(s)^2du^2$. Write $R=f(0)$, $K=-f''(0)/R$, and $f'(0)=0$. Each side has the original analytic one-sided metric. The integer target kernel at commit 8a428a5a uses the defining shooting condition $P(1)=0$ and 65,536 signed Volterra panels. It gives $1.4945980<R<1.4946945$ and $-.603677<K<-.602861$.

For $0\le t\le1$, set $z=2t/15$, $\epsilon=2\arctan z$, $A=(1+\cos\epsilon)/2$, and $B=(1-\cos\epsilon)/2$. Prescribe the periodic material curve
$$
\Gamma_{xy}=R(Ae^{iu}-Be^{5iu}/5),\qquad \Gamma_z=R\sin(\epsilon)\sin(2u)/2.
$$
Its derivative is the circular tangent of length $R$ rotated about $(\cos3u,\sin3u,0)$ by $\epsilon$. Thus $|\Gamma_u|=R$ exactly. The horizontal projection has strictly positive polar derivative. At the four labels $u=\pi/4+j\pi/2$, the terminal heights alternate between $H$ and $-H$, with $H=30R/229>.19579886$. The height of any rigid position of the original equator is a linear combination of $1,\cos u,\sin u$, whose alternating mean on the labels vanishes. The labelled change is at least $H$ for all Euclidean alignments. The four terminal points have zero centroid and covariance eigenvalues $R_*^2/2,R_*^2/2,H^2$, where $R_*=R(A+B/5)>1.4737$. Their maximum distance to any affine plane is at least $H$.

Set $m=3$, $k=m-1$, $\omega=ku$, $a=k-m\cos\epsilon$, $d=m\sin\epsilon$, and $q=a^2+d^2\sin^2\omega$. The curvature and torsion are
$$
\kappa=\sqrt q/R,\qquad \tau=\frac{d\cos\omega}{R}\left(1+\frac{ka}{q}\right).
$$
Indeed, set $n=(\cos mu,\sin mu,0)$, $v=\cos\epsilon\,e_\theta(mu)+\sin\epsilon\,e_z$, and $W=-\sin\epsilon\,e_\theta(mu)+\cos\epsilon\,e_z$. For $T=\sin\omega\,n+\cos\omega\,v$ and $U=\cos\omega\,n-\sin\omega\,v$, differentiation gives $T'=aU-d\sin\omega W$, $U'=-aT-d\cos\omega W$, and $W'=d(\sin\omega T+\cos\omega U)$. These identities give the two formulas by the Frenet determinant.

The equator is an intrinsic geodesic. Choose its principal normal $N$ as surface normal and its binormal as positive meridian tangent. The required shape operator on the orthonormal meridian and latitude vectors is
$$
\begin{pmatrix}(K+\tau^2)/\kappa & -\tau\\ -\tau & \kappa\end{pmatrix}.
$$
Run **node scripts/3f95_strong_waist_fivefold_equatorial_shape.cjs** from the topic root. The $2^{112}$ integer kernel covers all $(t,\sin^2\omega)$ with $256\times128$ rectangles. It gives $.5989160<\kappa<.7975267$, $|\tau|<.650195$, and absolute value of each signed principal curvature below $.952045$. The alternative $m=4$, $\tan(\epsilon/2)=1/5$ already requires $|\tau|>3.4309388$ at $u=0$.

The analytic Gauss–Codazzi equations eliminate the meridian–meridian entry using the strictly positive latitudinal entry. The two remaining equations solve for the meridian derivatives of the mixed and latitudinal entries. Analytic Cauchy existence with the time parameter, compactness in $(t,u)$, periodic uniqueness, and integration of the compatible Gauss–Weingarten system from the given periodic frame provide a positive common width on both sides. At the join the arclength two-jets agree. Writing $B_F$ for the Frenet binormal, they are
$$
F_s=B_F,\quad F_u=RT,\quad F_{ss}=(K+\tau^2)N/\kappa,\quad
F_{su}=-R\tau N,\quad F_{uu}=R^2\kappa N.
$$
The resulting annulus realizes the restriction of the *same* b11c at every time.

For sufficiently small positive common half-width $w$ the annulus including both boundaries has reach at least $.4$. For a parameter gap $0<\delta\le\pi$, the equatorial chord has length at least $2R\cos\epsilon\sin(\delta/2)$, using the horizontal expression and $|\sin(5\delta/2)|\le5\sin(\delta/2)$. Its component along any unit vector perpendicular to the initial tangent is at most $R^2\sup\kappa\,\delta^2/2$. Twice that component divided by squared chord is below $2.112864$ uniformly, as verified by the same kernel. For annuli of shrinking width and pairs whose angular gap stays bounded away from zero, compactness gives the strict bound $2.5$ since every limiting unit vector of a boundary normal cone is perpendicular to the equatorial tangent.

For the remaining pairs take the straight segment in the material rectangle, put $d=(\Delta s,\Delta u)$ and $|d|_0^2=\Delta s^2+R^2\Delta u^2$. At its initial material point any unit vector $\nu$ of the normal cone satisfies $\nu\cdot DF\,d\le0$, including an outward conormal component on either edge. When $w,\delta\to0$ the chord is at least $(1-o(1))|d|_0$. The tangential second derivative is $o(1)|d|_0^2$, from the Christoffel symbols and $f'(0)=0$. The normal second derivative is at most $(.952045+o(1))|d|_0^2$ in absolute value by uniform continuity on the two sides. Taylor integration gives the quotient strictly below $2.5$ also for these pairs. The same local chord lower bound and the embedded limiting ring give injectivity for sufficiently small width. Two distinct nearest points at distance less than $.4$ would violate the quotient inequality at either point. This proves the reach assertion for the surface with boundary.

Every point of the initial annulus lies within $w$ of its equatorial plane by its unit-speed meridian. Under all Euclidean alignments, the four-point plane estimate therefore gives unlabelled Hausdorff change at least $H-w$ for the annulus. Its initial diameter is at most $2R+2w$. For sufficiently small positive $w$, both normalized geometry thresholds hold on the annulus. The analytic argument gives existence of a common width. A numerical lower bound for this width and continuation to a connected boundaryless surface remain open. In particular the relative position of this annulus in any proposed closed extension requires a separate unlabelled shape witness.

## Normalized bounds on the bounded annulus

Take any $0<w<\min(w_0,.01)$ in the signed *unit* meridian arclength coordinate, so that each point on the initial annulus is within $w$ of the initial circle. The initial diameter is at most $2R+2w<3.009389$. Its reach at every time is at least $.4$, with $\operatorname{reach}/D>.1329$. Labelled displacement is greater than $.19579886$, hence $\delta_{\rm mat}/D>.0650$. Under all Euclidean motions, the Hausdorff displacement is greater than $.18579886$, hence $\delta_E/D>.0617$. For example these rational comparisons follow upon multiplying $3.009389$ by the displayed ratio floors. The endpoints $s=\pm w$ are boundaries of this object. No particular positive value of $w_0$ has been numerically certified.

The exact definition uses the true shooting root and the true $f(0)$. The finite producer's scalar shooting approximation gives $R_{\rm num}=1.4946461230314694$, $K_{\rm num}=-.6032701818396541$ at the equator. It is a separate computation. Exact isometry on the common analytic collar follows from the Gauss–Codazzi initial value problem above.

The two reproducible source commits are 8a428a5a587db153a08dd379b5034ca62d22da98 and 8318bf4f5e72411232b2b8d2d7940dc757d6dde7. The integer dependencies use the original shooting and $2^{112}$ interval arithmetic. From the topic directory run **node scripts/3f95_strong_waist_equatorial_target_and_increments.cjs 65536**, followed by **node scripts/3f95_strong_waist_fivefold_equatorial_shape.cjs**.
