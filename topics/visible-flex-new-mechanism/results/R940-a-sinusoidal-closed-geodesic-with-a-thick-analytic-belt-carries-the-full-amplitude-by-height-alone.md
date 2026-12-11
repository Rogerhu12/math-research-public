# A nonplanar closed geodesic carrying the full material amplitude by height alone

Here the two horizontal semiaxes are **equal**. A fourth-order rotary reflection interchanges the two lids, so only one meridional problem is required. We construct an analytic $K=1/4$ belt, with room for a full diameter of $2.15$, and prescribe a general one-disk completion problem. This is a new starting geometry for the intrinsic circle action. The belt has boundary and the action on the unmodified carrier preserves its image.

## The missing fourth harmonic

For a unit-speed closed geodesic in $dr^2+f(r)^2du^2$ with $f(0)=1,f'(0)=0$, write $T=X_u$, $V=X_r$ and $N=T\times V$ on the geodesic. With our signs
$$
 T'=-kN,\qquad V'=-mN,\qquad N'=kT+mV.
$$
Write $B=T_z$, $A=V_z$. Where $k\ne0$, every stationary point of $B$ is also stationary for $A$. If $B=b\sin 2u$ and $k$ never vanishes, taking both height jets to have trigonometric degree at most two would force $A'=\lambda B'$ by the four distinct zeros and the degree bound. Then $V-\lambda T$ is constant by continuity, since $N_z$ is nonzero off these four points. Its scalar product with $T$ is $-\lambda$, so closure forces $\lambda=0$. This makes $V$ constant. In its perpendicular plane the unit tangent has one projected component proportional to $\sin 2u$. The proportionality has absolute value one by the nonvanishing of $k$ and periodicity of the tangent angle with nonzero winding. The other component must then be $\pm\cos 2u$ with a single sign by differentiability. This would double cover a circle.

Use instead
$$
 b=.65,\quad a=\sqrt{1-b^2},\quad s=\sin 2u,\quad t=\cos 2u,\quad
 B=bs,\quad h=\sqrt{1-B^2},\quad A=a-ct^2,\quad q=\sqrt{b^2+2ac-c^2t^2}.
$$
Thus $h^2-A^2=q^2t^2$. The new term of frequency four permits a nonconstant transverse height jet. Choose $c\in(.413,.414)$ by
$$
 \phi(0)=0,\quad \phi'=\frac{2bA}{h^2 q},\qquad \phi(\pi/4)=\pi/4.
$$
For fixed $u$ the integrand strictly decreases with $c$, since its logarithmic derivative is $-t^2/A-A/q^2$. The explicit enclosures below prove existence.

Let $e=(\cos\phi,\sin\phi,0)$, $d=(-\sin\phi,\cos\phi,0)$ and $Z$ the vertical unit vector. Put
$$
 T=h d+B Z,\qquad N=(A e+qtB d)/h-qtZ,\qquad V=N\times T.
$$
Direct differentiation gives exactly the equations above with
$$
 k=2b/q,\qquad m=4cs/q.
$$
In particular $V_z=A$, and $T\times V=N$. Reflecting the turn integrand shows $\phi(\pi/2-u)=\pi/2-\phi(u)$ and $\phi(u+\pi/2)=\phi(u)+\pi/2$. Integrate $X'=T$ starting at $(p,0,-b/2)$ with
$$
 p=\int_0^{\pi/4}h(\sin\phi+\cos\phi)\,du.
$$
The first quarter ends at $(0,p,b/2)$, with $X_z=-bt/2$ throughout. For $U(x,y,z)=(-y,x,-z)$ this gives $X(u+\pi/2)=UX(u)$, $N(u+\pi/2)=UN(u)$, $V(u+\pi/2)=-UV(u)$. The two independent vertical mirrors also hold. The horizontal projection has strictly positive speed and strictly increasing tangent angle of total turn $2\pi$, so is simple and strictly convex.

## A genuine analytic belt

Take $f(r)=\cos(r/2)$. For the positive-sign shape operator $dN$ in the orthonormal frame $(f^{-1}\partial_u,\partial_r)$ write its matrix as $(k,m;m,l)$ with $l=(1/4+m^2)/k$. Use the two Codazzi equations
$$
 k_r=f^{-1}m_u+(f'/f)(l-k),\qquad
 m_r=f^{-1}l_u-2(f'/f)m .
$$
These follow from $\nabla_{e_1}e_1=-(f'/f)e_2$, $\nabla_{e_1}e_2=(f'/f)e_1$, $\nabla_{e_2}e_i=0$. Our data have $k>1.26$. Analytic Cauchy existence and uniqueness apply directly to the solved system for $(k,m)$, giving a uniform positive width on the compact initial circle. Gauss holds by definition. Integrate the compatible frame and position on the universal cover using the given initial frame and point. Its translate by $2\pi$ agrees at the initial point with the same frame and is therefore identical. The same uniqueness gives
$$
 F(u+\pi/2,-r)=UF(u,r)
$$
and both mirrors. In particular these are actual matching surfaces on an open neighborhood of the join. For a different analytic even $f$ with $f(0)=1$, the same construction works with $-f''/f$ replacing $1/4$.

On the initial circle $1.26<k<1.40$, $|m|<1.62$ (maximize at $t=0$) and $0<l<2.29$, giving operator norm below $3.53$. At radius $R=.215$ there is strict focal room. The metric is independent of $u$, so the entire continuous quarter-period shift is exactly isometric on the belt.

## Global rolling and diameter margins

For two points on the waist take the shorter arclength $0<d\le\pi$. For $d\le.8$, integrating $T(s)\cdot T(t)\ge1-1.4^2(s-t)^2/2$ bounds the squared chord below by $d^2(1-1.4^2d^2/12)$. Its component in any unit direction orthogonal to the initial tangent is at most $.7d^2$ in absolute value. This gives the strict tangent-ball inequality at either end.

For $d\ge.8$ the projection turns by $\alpha\le\pi$. If $\alpha\le1.25$, its component in the middle tangent direction is at least $.8(.75)\cos(.625)>.48$. Otherwise the radius of projected curvature is $h/\phi'>.75/1.86$ by $|T'|<1.40$ and $h>.759$ (indeed $h\phi'\le |T'|$). Integrating in tangent angle gives a chord at least $2(.75/1.86)\sin(.625)>.47$. Both exceed $2R$.

Hence on a sufficiently narrow compact subbelt the reach is at least $.215$, including at its edges. Here are details for this passage. If the assertion failed along widths tending to zero there would be two nearest points at distance less than $R$ from a common point. The unit direction to that point at the first foot is orthogonal to the angular tangent even on a boundary component. The equidistance identity and the strict chord estimates rule out distinct limiting feet. In a common local lift of two coalescing parameters, write their difference as $v$. Its first-order image has nonpositive scalar product with the unit direction since the straight parameter segment stays in the closed strip. At $r=0$ the Christoffel symbols vanish and the operator norm above bounds the normal part of the second differential. Thus the chord has squared norm $(1+o(1))|v|^2$ while its component in the given direction is at most $(3.53+o(1))|v|^2/2$, contradicting equidistance since $.215(3.53)<1$. Embeddedness follows by the same compactness and local regularity, starting from the simple waist.

For clarity we give reproducible scalar enclosures of the initial data. We obtain
$$
 .8365<p<.8375,\qquad |X|<.923,\qquad X\cdot N>.593.
$$
Consequently $|X-RN|<.803$. By taking the belt narrow its points stay inside radius $.93$ and its inward centers inside $.81$. No outer diameter above $2.15$ is forced by these inward centers.

Use $n=4096$ equal cells in $[0,\pi/4]$ of length $D=\pi/(4n)$, and denote the turn integrand by $w(u,c)$. On this octant $w$ increases with $u$ by differentiating its logarithm in $t^2$, which gives $-c/A-b^2/h^2+c^2/(2q^2)<0$. The average of left values at $.413$ is in $(1.00030,1.00032)$, that of right values at $.414$ in $(.99921,.99923)$. In the following recurrence subscripts $-$ and $+$ are lower and upper endpoints of intervals. All operations can be done with rational intervals, bounding $\pi$ by $3.141592653589793238$ and that number plus $10^{-18}$, square roots by bisection to width $10^{-17}$, and sine and cosine on $[0,1.58]$ by Taylor through degree 32 with remainder $1.58^{33}/33!$.

1. Start $L=H=0$. In each cell $[u_i,u_{i+1}]$ use $[L,H+D w(u_{i+1},.413)]$ for $\phi$. Increment $L$ by $D w(u_i,.414)$ and $H$ by $D w(u_{i+1},.413)$. Bound $s,t$ by endpoint values and form $B,h,A,q$ as above with interval $c$.
2. Store the intervals $I=D h\sin\phi$, $J=D h\cos\phi$ for that cell. Summing $I+J$ gives the enclosure of $p$. Start $x$ at this sum and $y=0$. In order, the cell ranges are $[x_- -I_+,x_+]$, $[y_-,y_++J_+]$. After using them set $x\gets x-I$, $y\gets y+J$.
3. For each range bound $x^2+y^2+(bt/2)^2$ above by $.923^2$, and bound
$$
 xA\cos\phi/h-xqtB\sin\phi/h+y(A\sin\phi+qtB\cos\phi)/h+bt^2q/2
$$
below by $.593$ using the displayed grouping. The other octants follow by symmetry.

## The one free disk and the two rigid signs

Seek one cap on $r\ge0$ with first data $X,V$ and second normal derivative $-lN$ at zero. Its other second derivatives there are $-kN,-mN$. It need only have both vertical mirrors, a regular pole on the vertical axis and a radial metric with the given initial derivatives. For $r<0$ take $U F(u-\pi/2,-r)$, using the actual positive cap on the right. All derivatives through order two match. This construction can use the initial jets alone without keeping the constant-curvature neighborhood. Every pair on the resulting closed carrier reduces to a pair on the first lid or to one point on it against one on its rotated reflection.

Suppose the poles are fixed during the intrinsic quarter-period shift with separation $H\ge .80$. The two axis orbits on the waist have $S=2p^2$, $m=p^2$, $h=b^2$ in the [two-sign test](./R940-a-single-envelope-over-both-actual-lids-can-determine-the-exact-quarter-period-material-displacement.md). The proper lower bound is $b$ since $2p^2>b^2$. The improper lower bound is at least $b$ since
$$
 H^2\ge .64>b^2+b^4/(2p^2).
$$
In particular a completion with initial diameter at most $2.15$ has material displacement at least $.65>.3(2.15)$, even though the projected axis lengths coincide. The same conclusion holds for any modification leaving these marks unaltered at the two placements. A pair of entire disks still needs common metric control, all contact orders and the diameter bound. A separate change of image is essential, since the quarter-period material shift on a closed carrier alone has zero unmarked displacement.
