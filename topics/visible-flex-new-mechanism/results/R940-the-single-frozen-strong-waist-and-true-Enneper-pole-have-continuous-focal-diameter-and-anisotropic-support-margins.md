# Continuous hard-waist and hard-pole bounds on the single fourteen-step support carrier

These estimates concern the nominal circular seat of the current physical support family, its true half-height $H=1.081$, and the native polar cut of material radius .07. The fourteen ambient maps preserve these pieces. The current diameter parameter $9.267050948742597$ belongs to the interval considered below. Write $d$ for an initial diameter epigraph and $r=d/10$. The estimates allow $9.091\le d\le9.58$ on the hard pieces.

## Waist

Let $q=P/4=(\pi+6.32(1-1/300))/2$, $s_0=q-3.22$, and let $\theta$ be the outer normal angle on the first quadrant of the unit-speed waist. For $0\le s\le s_0$,
$$
 \theta=s\big[1-.08(1-(s/s_0)^2)^6\big].
$$
The next .12 is the monotone curvature transition. The terminal 3.10 belongs to the native circle of radius 300. Symmetry of the transition gives $\theta(q)=\pi/2$. The maximum of $(13u-1)(1-u)^5$ for $0\le u\le1$ is $2(10/13)^5$. Thus $\kappa_{\max}=1+.16(10/13)^5<1.04310$, and every curvature radius exceeds .95868. The straight-wall principal curvatures have magnitudes $0,\kappa(s)$.

Set $A=\int_0^q\sin\theta(s)\,ds$ and $b=\int_0^q\cos\theta(s)\,ds$. On $[0,1]$, $\sin\theta\le \kappa_{\max}s$. On the strong part $.92s\le\theta\le s$. The terminal circle satisfies $\pi/2-\theta(s)=(q-s)/300$. Consequently
$$
 3.09<A\le q-1+\kappa_{\max}/2<4.242,\qquad
 .997<\sin s_0\le b\le 1/.92+.12+3.10^2/600<1.223 .
$$
The lower bound on $A$ uses the terminal circle, where $\sin\theta\ge\cos(3.10/300)$. It follows that every wall point satisfies $2|X|<9.091$. For this last numerical inequality insert the unrounded bounds on $A,b$ and use $\pi<3.141593$.

For each $r\le.958$, the inward parallel $\gamma-rN$ bounds a regular convex planar body $K_r$. Its derivative in normal angle is $(1/\kappa-r)T$ and the normal covers the circle once. Reflection symmetry gives $K_r$ the four axis points $(\pm(A-r),0),(0,\pm(b-r))$. At a supporting point, reflecting either coordinate shows that its product with the corresponding normal coordinate is nonnegative. Therefore
$$
 N\cdot \operatorname{diag}(1,4)(\gamma-rN)
 \ge h_{K_r}(N)
 \ge {\min(A-r,b-r)\over\sqrt2}>.027 .
$$
This exceeds the .005 support floor for the fixed world matrix $\operatorname{diag}(1,.116,4)$ throughout the vertical hard wall.

## Polar disk

Set $A_p=.12$ and $C=A_p^2/3$. In the hard-disk coordinate $\zeta$ the horizontal position is $w=\zeta-C\bar\zeta^3$ and the vertical coordinate is $Y=H+L+.03+.940-.003+A_p\mathop{\rm Re}(\zeta^2)$. The selected meridian root lies in $2.10\le L\le2.30$. For $|\zeta|\le .07$ the principal curvatures have magnitude at most $.24$. The horizontal normal has length at most $.0168$ and the upward normal has vertical component exceeding $1-.017^2$. Also $|w|<.071$ and $H+L+.03+.940-.003-.0006<Y<4.35$. Hence $2|X|<8.71$. The signed support of the same diagonal matrix is bounded below by
$$
 .116(1-.017^2)(1.081+2.10+.03+.940-.003-.0006-.958)
       -4(.017)(.071+.958\cdot.017)>.36 .
$$
Reflection yields the same inequality at the lower pole.

## Exact hard traces in the ambient definition

The waist factor vanishes on $|Y|\le H$. At the pole define the protected graph through the exact inverse of $\zeta\mapsto\zeta-C\bar\zeta^3$. Both the graph height discrepancy and the radial cutoff in the world deformation then vanish on the hard disk. The formula extends with two derivatives across the cut. At the auxiliary radius $|w|=.80$ the radial cutoff already equals one on a neighborhood.

The numerical implementation uses twelve fixed-point steps. Finite iteration does not give a polynomial identity. In independent complex variables $(w,\tilde w)$ take $(z,\tilde z)\mapsto(w+C\tilde z^3,\tilde w+Cz^3)$. For $|w|,|\tilde w|\le .82$ the .83 bidisk is invariant and the contraction factor is at most $3C(.83)^2<.01$. Starting at $(w,\tilde w)$, twelve steps give coordinate error at most $C(.82)^3(.01)^{12}/.99<2.7\cdot10^{-27}$. In the real physical disk $|w|\le .80$, Cauchy's inequalities with radius .019 give first and second derivative errors at most $2E/.019$ and $8E/.019^2$ in real coordinates, with $E=2.7\cdot10^{-27}$. This controls the truncation of this inverse in exact arithmetic. Floating accumulation, the waist ODE, and the remaining geometry and integrals require their own bounds. Periodic material inputs can be defined by the dimensionless fraction of a turn, dividing stored knots by the stored period and using the exact geometric period for the nominal waist.

The entire free annulus still requires certification. A continuous focal bound and the same positive anisotropic normal support there, together with a true initial diameter bound, give the geometric part by the sphere ray criterion and the protected moving-seat construction. The two registered grids and 80,290 shifted stations give finite evidence there. A common metric on the complete sphere remains to be obtained.
